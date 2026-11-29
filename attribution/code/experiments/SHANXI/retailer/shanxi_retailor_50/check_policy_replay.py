"""Independent optimization and proposal-interface checks, no profit tuning."""
import ast
import gurobipy as gp
from gurobipy import GRB
import numpy as np
from policy_replay_support import expected_two_price,expected_cap
from run_policy_replay import OUT,BRANCHES,folder,data,load_policy,jwrite
from trading import parameters,validate_decision


def independent_milp(obs,upper,w,prices=None):
    m=gp.Model();m.Params.OutputFlag=0;m.Params.Threads=1
    q=m.addVar(ub=float(upper));p=m.addVars(2,lb=0,ub=2000)
    if prices is not None:
        for s in range(2):m.addConstr(p[s]==prices[s])
    objective=gp.LinExpr()
    for k,(load,lt,da) in enumerate(obs):
        delta=lt-da;xp=m.addVars(2,vtype=GRB.BINARY);clear=m.addVars(2,lb=0)
        for s in range(2):
            big=5000.
            m.addConstr(p[s]-lt>=-big*(1-xp[s]))
            m.addConstr(p[s]-lt<=big*xp[s]-1e-5*(1-xp[s]))
            m.addConstr(clear[s]<=q/2);m.addConstr(clear[s]<=upper*xp[s]/2)
            m.addConstr(clear[s]>=q/2-upper*(1-xp[s])/2)
        c=clear[0]+clear[1];sl=m.addVars(4,lb=0)
        m.addConstr(sl[0]>=.30*load-q);m.addConstr(sl[1]>=q-1.08*load)
        m.addConstr(sl[2]>=.20*load-c);m.addConstr(sl[3]>=c-.55*load)
        objective+=w[k]*(delta*c+1.5*max(delta,0)*sl[0]+1.2*max(-delta,0)*sl[1]+1.1*max(delta,0)*sl[2]+.9*max(-delta,0)*sl[3])
    m.setObjective(objective,GRB.MINIMIZE);m.optimize()
    assert m.Status==GRB.OPTIMAL
    v=m.ObjVal;m.dispose();return v


def main():
    rng=np.random.default_rng(20261122);checks=[]
    for k in range(12):
        obs=np.column_stack([rng.uniform(70,140,4),rng.uniform(200,500,4),rng.uniform(200,500,4)])
        if k==0:obs[:,1]=[0.,300.,2000.,2100.]
        if k==1:obs[:,2]=obs[:,1]
        upper=float(rng.uniform(80,170));w=rng.uniform(.2,1,4);w/=w.sum()
        x=np.repeat(obs[:,None,:],24,axis=1);current=x.mean(0);bounds=np.full(24,upper)
        exact=expected_two_price(current,bounds,x,w)['obj_value']/24
        reference=independent_milp(obs,upper,w)
        checks.append(abs(exact-reference));assert checks[-1]<1e-4,(k,exact,reference)
        capped=expected_cap(current,bounds,x,w)['obj_value']/24
        reference_cap=independent_milp(obs,upper,w,[2000,2000])
        checks.append(abs(capped-reference_cap));assert checks[-1]<1e-4
        restricted=expected_two_price(current,bounds,x,w,price_grid=[0.,2000.])['obj_value']/24
        refs=[independent_milp(obs,upper,w,pp) for pp in ([0,0],[0,2000],[2000,2000])]
        checks.append(abs(restricted-min(refs)));assert checks[-1]<1e-4
    count=0
    for branch in BRANCHES:
        for sid in range(1,51):
            path=folder(branch,sid,1)/'proposal.py';tree=ast.parse(path.read_text())
            for node in ast.walk(tree):
                if isinstance(node,ast.Import):assert all(n.name=='numpy' for n in node.names)
                if isinstance(node,ast.ImportFrom):assert node.module=='policy_replay_support'
            f,a,dates=data(sid);params=parameters(f[2],f[:2],a[:2]);before={k:v.copy() for k,v in params.items() if isinstance(v,np.ndarray)}
            r=load_policy(path)(params);validate_decision(r,params)
            assert all(np.array_equal(params[k],v) for k,v in before.items());count+=1
    report=dict(status='passed',independent_gurobi_objective_checks=len(checks),maximum_objective_error_cny=max(checks),
        authored_policy_interfaces=count,no_input_mutation=True,external_api_calls=0)
    jwrite(OUT/'numerical_solver_checks.json',report);print(report)


if __name__=='__main__':main()
