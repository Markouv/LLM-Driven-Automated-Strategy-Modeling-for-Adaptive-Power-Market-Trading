"""Numerical settlement primitives for hand-authored proposal generator policies.

This module contains no policy catalogue, candidate generator, parameter search,
or attribution-dependent rule. Each weekly policy is authored in a separate file.
"""
from __future__ import annotations
import numpy as np


def inputs(params):
    current = np.column_stack([params['forecast_load'], params['lt_price'], params['da_price']])
    hf = np.asarray(params.get('history_forecast', np.empty((0,24,3))), float)
    ha = np.asarray(params.get('history_actual', np.empty((0,24,3))), float)
    return current, hf, ha, np.asarray(params['bid_quantity_upper_bound'], float)


def physical_cost(quantity, cleared, outcomes):
    load, lt, da = (outcomes[..., j] for j in range(3))
    delta = lt-da
    pos, neg = np.maximum(delta,0), np.maximum(-delta,0)
    return (delta*cleared + 1.5*pos*np.maximum(.30*load-quantity,0)
            +1.2*neg*np.maximum(quantity-1.08*load,0)
            +1.1*pos*np.maximum(.20*load-cleared,0)
            +.9*neg*np.maximum(cleared-.55*load,0))


def pack(current, q, prices, objective, count):
    segment=np.repeat((q/2)[:,None],2,axis=1)
    return dict(Q_bid=q,Q_bid_segment=segment,P_bid=prices,
        Q_LT_clear=(segment*(prices>=current[:,1,None])).sum(axis=1),
        obj_value=float(objective),internal_scenarios=int(count))


def expected_cap(current, upper, outcomes, weights=None):
    """Exact convex optimization with the original fixed cap bidding rule."""
    x=np.asarray(outcomes,float)
    assert x.ndim==3 and x.shape[1:]==(24,3) and np.isfinite(x).all()
    w=np.ones(len(x))/len(x) if weights is None else np.asarray(weights,float)
    assert len(w)==len(x) and np.all(w>=0) and w.sum()>0
    w=w/w.sum()
    load=x[:,:,0]
    knots=np.clip(np.concatenate([np.zeros((1,24)),upper[None],.30*load,1.08*load,.20*load,.55*load]),0,upper)
    q=knots[:,None,:]
    cost=(physical_cost(q,q*(x[None,:,:,1]<=2000),x[None])*w[None,:,None]).sum(axis=1)
    idx=cost.argmin(axis=0);chosen=knots[idx,np.arange(24)]
    return pack(current,chosen,np.full((24,2),2000.),cost[idx,np.arange(24)].sum(),len(x))


def expected_two_price(current, upper, outcomes, weights=None, price_grid=None):
    """Exact equal-volume two-price SAA; clearing uses the same joint outcomes.

    Empirical clearing patterns change only at observed LT prices. Enumerating
    all feasible pairs and all quantity hinges is exact for the finite sample.
    """
    x=np.asarray(outcomes,float)
    assert x.ndim==3 and x.shape[1:]==(24,3) and np.isfinite(x).all()
    w=np.ones(len(x))/len(x) if weights is None else np.asarray(weights,float)
    assert len(w)==len(x) and np.all(w>=0) and w.sum()>0
    w=w/w.sum();qout=np.zeros(24);pout=np.zeros((24,2));objective=0.
    for h in range(24):
        obs=x[:,h];load,lt=obs[:,0],obs[:,1]
        price=np.unique(np.r_[0.,2000.,lt[(lt>=0)&(lt<=2000)]]) if price_grid is None else np.unique(price_grid)
        assert np.all((price>=0)&(price<=2000))
        # Equal empirical objectives prefer the higher bid pair, retaining the
        # original cap policy instead of inventing an unsupported price cutoff.
        pairs=np.array(sorted([(a,b) for i,a in enumerate(price) for b in price[i:]],key=lambda z:(-sum(z),-z[1])))
        frac=(pairs[:,:,None]>=lt[None,None,:]).mean(axis=1)
        knots=np.clip(np.r_[0.,upper[h],.30*load,1.08*load,.20*load,.55*load,.40*load,1.10*load],0,upper[h])
        q=knots[None,:,None]
        values=(physical_cost(q,q*frac[:,None,:],obs[None,None])*w).sum(axis=-1)
        a,b=np.unravel_index(values.argmin(),values.shape)
        qout[h]=knots[b];pout[h]=pairs[a];objective+=values[a,b]
    return pack(current,qout,pout,objective,len(x))


def fixed(params):
    current,hf,ha,upper=inputs(params)
    return expected_cap(current,upper,current[None])

# Module alias for imports in saved policy source.
import sys as _compat_sys
_compat_sys.modules.setdefault('agent_replay_support', _compat_sys.modules[__name__])
