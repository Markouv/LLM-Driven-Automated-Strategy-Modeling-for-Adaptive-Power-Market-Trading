"""Adapters preserving the original retailer decisions and settlement convention."""
from __future__ import annotations

# Locate the repository from this file or the notebook working directory.
import sys as _workspace_sys
from pathlib import Path as _WorkspaceNativePath
_workspace_start = _WorkspaceNativePath(globals().get("__file__", ".")).resolve()
_workspace_candidates = (_workspace_start, *_workspace_start.parents,
                         _WorkspaceNativePath.cwd(), *_WorkspaceNativePath.cwd().parents)
_workspace_code = next(p for base in _workspace_candidates for p in (base, base / "code")
                       if (p / "rule_parsing").is_dir() and (p / "attribution").is_dir()
                       and (p / "utils" / "code" / "workspace_paths.py").is_file())
for _workspace_import_dir in (_workspace_start.parent, _workspace_code):
    if str(_workspace_import_dir) not in _workspace_sys.path:
        _workspace_sys.path.insert(0, str(_workspace_import_dir))
from utils.code import workspace_paths as _workspace


import ast
import importlib.util
Path = _workspace.WorkspacePath
import types

import gurobipy as gp
from gurobipy import GRB
import numpy as np

from scenarios import ROOT

ORIGINAL = (ROOT / _workspace.resolve_path('code/attribution/code/strategies/SHANXI/retailer'))

def load_module(path,name):
    spec=_workspace.mapped_call(importlib.util.spec_from_file_location, [1], name,Path(path));module=importlib.util.module_from_spec(spec)
    import sys
    sys.modules[name]=module;spec.loader.exec_module(module)
    return module

SETTLEMENT=load_module(ORIGINAL/'settlement.py','shanxi_original_settlement')

class _ExposeModel(ast.NodeTransformer):
    """Expose the existing solved model to attribution; never change its algebra."""
    def visit_FunctionDef(self,node):
        if node.name!='solve_strategy':return node
        model_names=[]
        for part in ast.walk(node):
            if isinstance(part,ast.Assign) and isinstance(part.value,ast.Call):
                f=part.value.func
                if isinstance(f,ast.Attribute) and f.attr=='Model':
                    model_names.extend(t.id for t in part.targets if isinstance(t,ast.Name))
        if not model_names:return node
        name=model_names[0]
        already_exposes_model=any(isinstance(p,ast.Constant) and p.value=='_model' for p in ast.walk(node))
        class Inside(ast.NodeTransformer):
            def visit_FunctionDef(self,part):
                return self.generic_visit(part) if part.name=='solve_strategy' else part
            def visit_Return(self,ret):
                if already_exposes_model:return ret
                if isinstance(ret.value,ast.Name):
                    assign=ast.Assign(targets=[ast.Subscript(value=ret.value,slice=ast.Constant('_model'),ctx=ast.Store())],value=ast.Name(name,ast.Load()))
                    return [assign,ret]
                if isinstance(ret.value,ast.Dict):
                    ret.value.keys.append(ast.Constant('_model'));ret.value.values.append(ast.Name(name,ast.Load()))
                return ret
            def visit_Assign(self,part):
                if any(isinstance(t,ast.Name) and t.id==name for t in part.targets) and isinstance(part.value,ast.Call):
                    quiet=ast.Expr(ast.Call(ast.Attribute(ast.Name(name,ast.Load()),'setParam',ast.Load()),[ast.Constant('OutputFlag'),ast.Constant(0)],[]))
                    threads=ast.Expr(ast.Call(ast.Attribute(ast.Name(name,ast.Load()),'setParam',ast.Load()),[ast.Constant('Threads'),ast.Constant(1)],[]))
                    limit=ast.Expr(ast.Call(ast.Attribute(ast.Name(name,ast.Load()),'setParam',ast.Load()),[ast.Constant('TimeLimit'),ast.Constant(60)],[]))
                    return [part,quiet,threads,limit]
                return part
        node=Inside().visit(node)
        return node

def load_strategy(code_or_path,name='active_strategy'):
    source=Path(code_or_path).read_text() if isinstance(code_or_path,Path) else code_or_path
    tree=ast.parse(source)
    # File-oriented CLI entrypoints are not needed by the explicit in-memory interface.
    tree.body=[n for n in tree.body if not (isinstance(n,ast.If) and '__name__' in ast.unparse(n.test))]
    tree=ast.fix_missing_locations(_ExposeModel().visit(tree))
    module=types.ModuleType(name);module.__file__=str(ORIGINAL/'strategy_old.py')
    exec(compile(tree,name,'exec'),module.__dict__)
    return module.solve_strategy

def parameters(forecast,history_forecast=None,history_actual=None,upper=None):
    forecast=np.asarray(forecast)
    out=dict(lt_price=forecast[:,1].copy(),da_price=forecast[:,2].copy(),forecast_load=forecast[:,0].copy(),
        num_time_steps=24,num_days=1.,num_segments=2,
        bid_quantity_upper_bound=1.2*forecast[:,0] if upper is None else np.asarray(upper).copy(),
        bid_price_upper_bound=np.full(24,2000.),bid_price_lower_bound=np.zeros(24),alpha_0=.60)
    # Do not override policy-specific optimizer defaults. The independent original
    # settlement function always uses the unchanged market coefficients.
    if history_forecast is not None:
        # Named arrays contain strictly earlier, already settled days, in chronological order.
        out['history_forecast']=np.asarray(history_forecast).copy()
        out['history_actual']=np.asarray(history_actual).copy()
        out['history_errors']=out['history_forecast']-out['history_actual']
    return out

def validate_decision(result,params):
    q=np.asarray(result['Q_bid'],dtype=float);seg=np.asarray(result['Q_bid_segment'],dtype=float)
    p=np.asarray(result['P_bid'],dtype=float)
    assert q.shape==(24,) and seg.shape==p.shape==(24,2),'Output shapes'
    assert all(np.isfinite(a).all() for a in (q,seg,p)),'Non-finite decision'
    assert (q>=-1e-5).all() and (seg>=-1e-5).all(),'Negative quantity'
    assert (q<=np.asarray(params['bid_quantity_upper_bound'])+1e-5).all(),'Bid exceeds common input upper bound'
    assert np.allclose(seg.sum(axis=1),q,atol=1e-5),'Segment total'
    assert np.allclose(seg[:,0],seg[:,1],atol=1e-5),'Segments must have equal quantities'
    assert (p>=-1e-5).all() and (p<=2000+1e-5).all(),'Price bounds'

def settle(result,actual):
    values=SETTLEMENT.settle_retailor_result(result,lt_price=actual[:,1].tolist(),
        da_price_actual=actual[:,2].tolist(),load_actual=actual[:,0].tolist())
    values['profit']=-values['total_settlement']
    return values

def rolling_stochastic(params,history_forecast,history_actual):
    """Exact sample-average LP using the 7 preceding joint 24-hour residual blocks.

    Bid prices remain at the original 2000 cap, so each scenario's price-clearing
    indicator is known. Eliminating those fixed binaries gives an equivalent LP.
    All scenarios share a single bid; no outcome-dependent bids are permitted.
    """
    current=np.column_stack([params['forecast_load'],params['lt_price'],params['da_price']])
    residual=np.asarray(history_forecast)-np.asarray(history_actual)
    outcomes=np.maximum(current[None,:,:]-residual,0.)
    return solve_sample_average(params,outcomes)

def solve_sample_average(params,outcomes):
    outcomes=np.asarray(outcomes);K=len(outcomes);T=24
    m=gp.Model('retailor_fixed_model_rolling_saa');m.Params.OutputFlag=0;m.Params.Threads=1
    upper=np.asarray(params['bid_quantity_upper_bound'])
    q=m.addVars(T,lb=0,ub={h:float(upper[h]) for h in range(T)},name='Q_bid')
    d=m.addVars(K,T,lb=0,name='Q_def');e=m.addVars(K,T,lb=0,name='Q_exc')
    dn=m.addVars(K,T,lb=0,name='Q_dev_neg');dp=m.addVars(K,T,lb=0,name='Q_dev_pos')
    cost=gp.LinExpr()
    for k in range(K):
        for h in range(T):
            load,lt,da=outcomes[k,h];delta=lt-da
            cleared=int(lt<=2000)*q[h]
            m.addConstr(d[k,h]>=.30*load-q[h]);m.addConstr(e[k,h]>=q[h]-1.08*load)
            m.addConstr(dn[k,h]>=.20*load-cleared);m.addConstr(dp[k,h]>=cleared-.55*load)
            cost+=(delta*cleared+1.5*max(delta,0)*d[k,h]+1.2*max(-delta,0)*e[k,h]
                   +1.1*max(delta,0)*dn[k,h]+.9*max(-delta,0)*dp[k,h])/K
    m.setObjective(cost,GRB.MINIMIZE);m.optimize()
    if m.Status!=GRB.OPTIMAL:raise RuntimeError(f'SAA optimization status {m.Status}')
    bid=np.array([q[h].X for h in range(T)])
    result=dict(Q_bid=bid,Q_bid_segment=np.repeat((bid/2)[:,None],2,axis=1),P_bid=np.full((T,2),2000.),
                Q_LT_clear=bid*(np.asarray(params['lt_price'])<=2000),obj_value=float(m.ObjVal),internal_scenarios=K)
    m.dispose();return result

def dispose(result):
    model=result.pop('_model',None)
    if model is not None:model.dispose()
