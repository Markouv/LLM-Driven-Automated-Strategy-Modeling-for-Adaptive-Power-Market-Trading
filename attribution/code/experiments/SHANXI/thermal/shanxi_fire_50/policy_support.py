"""Numerical inputs for explicitly Agent-authored policies.

No candidate generator, strategy selector, solver, file or network access.
Public columns are Q (online delivery proxy), DA, RT.
"""
import ast
from functools import lru_cache
import numpy as np

FIXED_SOURCE = '''import numpy as np
from policy_support import inputs, point, safe_ratio

def make_distribution(params):
    return point(params)
'''

def inputs(params):
    return (np.asarray(params['current'],float).copy(),
            np.asarray(params.get('history_forecast',np.empty((0,24,3))),float).copy(),
            np.asarray(params.get('history_actual',np.empty((0,24,3))),float).copy())

def safe_ratio(actual,forecast):
    actual,forecast=np.asarray(actual,float),np.asarray(forecast,float)
    return np.divide(actual,forecast,out=np.ones(np.broadcast_shapes(actual.shape,forecast.shape)),where=forecast>1e-9)

def point(params):
    return dict(outcomes=np.asarray(params['current'],float)[None].copy(),weights=np.ones(1))

def normalize(spec):
    if not isinstance(spec,dict): spec={'outcomes':spec}
    x=np.asarray(spec['outcomes'],float).copy()
    if x.ndim!=3 or x.shape[1:]!=(24,3) or not len(x) or not np.isfinite(x).all():
        raise ValueError('Policy must return finite K x 24 x 3 outcomes')
    w=np.asarray(spec.get('weights',np.ones(len(x))),float)
    if w.shape!=(len(x),) or not np.isfinite(w).all() or np.any(w<0) or w.sum()<=0:
        raise ValueError('Nonnegative finite outcome weights required')
    before=x.copy();x[:,:,0]=np.clip(x[:,:,0],90.,300.);x[:,:,1:]=np.maximum(x[:,:,1:],0.)
    result=dict(outcomes=x,weights=w/w.sum(),projection_counts=(x!=before).sum((0,1)).tolist())
    for key in ('risk_aversion','risk_alpha'):
        if key in spec: result[key]=float(spec[key])
    if not 0<=result.get('risk_aversion',0.)<=1 or not 0<result.get('risk_alpha',.9)<1:
        raise ValueError('Invalid supported risk parameters')
    return result

@lru_cache(maxsize=12000)
def checked_policy(source):
    tree=ast.parse(source)
    helpers={'inputs','point','safe_ratio'}
    forbidden={'open','exec','eval','compile','__import__','globals','locals','getattr','setattr','delattr','vars','dir','input','breakpoint'}
    attrs={'load','loads','loadtxt','genfromtxt','fromfile','save','savez','savez_compressed','savetxt','tofile','dump','dumps','ctypes','ctypeslib','memmap','f2py','DataSource','random'}
    for n in ast.walk(tree):
        if isinstance(n,ast.Import):
            if any(a.name!='numpy' or a.asname!='np' for a in n.names):raise ValueError('Only numpy import allowed')
        elif isinstance(n,ast.ImportFrom):
            if n.module!='policy_support' or n.level or any(a.name not in helpers or a.asname for a in n.names):raise ValueError('Policy helper import differs')
        elif isinstance(n,ast.Name):
            if n.id in forbidden or n.id.startswith('__'):raise ValueError('Policy I/O/dynamic access forbidden')
        elif isinstance(n,ast.Attribute):
            if n.attr.startswith('_') or n.attr in attrs:raise ValueError('Policy I/O/dynamic attribute forbidden')
        elif isinstance(n,(ast.Global,ast.Nonlocal,ast.ClassDef,ast.AsyncFunctionDef)):
            raise ValueError('Policy outside numerical interface')
    if sum(isinstance(n,ast.FunctionDef) and n.name=='make_distribution' for n in tree.body)!=1:
        raise ValueError('Exactly one make_distribution function required')
    tree.body=[n for n in tree.body if not isinstance(n,(ast.Import,ast.ImportFrom))]
    namespace={'np':np,'inputs':inputs,'point':point,'safe_ratio':safe_ratio}
    exec(compile(tree,'saved_fire_policy','exec'),namespace)
    return namespace['make_distribution'],ast.dump(tree,include_attributes=False)

def evaluate_source(source,current,hf,ha):
    function,_=checked_policy(source)
    return normalize(function(dict(current=current,history_forecast=hf,history_actual=ha)))
