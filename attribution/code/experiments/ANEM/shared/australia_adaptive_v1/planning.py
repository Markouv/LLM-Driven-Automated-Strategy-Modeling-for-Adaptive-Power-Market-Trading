"""Common optional risk preferences; never change cash or physical constraints."""
import numpy as np
import gurobipy as gp
from gurobipy import GRB

def objective(model, expected, exposure, scenarios, weights, options, starts=0., throughput=0.):
    o=options or {};risk=float(o.get('risk_weight',0));tail=float(o.get('tail_mass',.25))
    start=float(o.get('startup_premium',0));cycle=float(o.get('throughput_premium',0))
    assert not set(o)-{'risk_weight','tail_mass','startup_premium','throughput_premium'}
    assert 0<=risk<=2 and .1<=tail<=.5 and 0<=start<=1 and 0<=cycle<=100
    penalty=gp.LinExpr(start*starts+cycle*throughput)
    if risk:
        sc=np.asarray(scenarios);w=np.asarray(weights);mean=w@sc
        eta=model.addVar(lb=-GRB.INFINITY,name='risk_eta')
        excess=model.addVars(len(sc),lb=0,name='risk_excess')
        for s in range(len(sc)):
            loss=.5*.9762*gp.quicksum(float(mean[t]-sc[s,t])*exposure[t] for t in range(48))
            model.addConstr(excess[s]>=loss-eta,name=f'risk_shortfall_{s}')
        penalty+=risk*(eta+gp.quicksum(float(w[s])*excess[s] for s in range(len(sc)))/tail)
    model.setObjective(expected-penalty,GRB.MAXIMIZE)
    return penalty

def empirical_tail(losses,weights,mass):
    remaining=mass;value=0.
    for i in np.argsort(losses)[::-1]:
        use=min(remaining,weights[i]);value+=use*losses[i];remaining-=use
        if remaining<=1e-12:break
    return float(value/mass)
