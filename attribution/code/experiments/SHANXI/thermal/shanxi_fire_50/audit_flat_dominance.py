"""Independent review of the risk-neutral flat-bid dominance reduction.

Artificial data only.  No external API, policy generation, or optimizer call.
The algebraic reference uses the public settlement constants but does not call
model.clear/settle; a separate small integration check calls the environment.
"""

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

Path = _workspace.WorkspacePath
import json
import time

import numpy as np

import model
from audit_environment_independent import decision

ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
DEST = (ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/thermal/supporting/model_validation'))


def compensation(c, q, p, rt):
    return (np.maximum(q-p, 0) * np.maximum(np.minimum(c, 398.4)-rt, 0)
            + np.maximum(p-q, 0) * np.maximum(rt-np.maximum(c, 282.2), 0))


def compare_hours(c, q, da, rt, forced, active):
    accepted = da[:, None]-c+1e-9 >= .01
    count = accepted.sum(axis=1)
    flat_p = np.where(accepted, 300., 90.)
    flat_p[forced] = 90.
    original_p = 90.+21.*count
    original_p[forced] = 90.
    original_c = c[np.arange(len(c)), np.minimum(count, 9)]
    original_c[forced] = c[forced, 0]
    original_comp = compensation(original_c, q, original_p, rt)*active
    flat_comp = compensation(c, q[:, None], flat_p, rt[:, None])*active[:, None]
    average_p = flat_p.mean(axis=1)
    average_comp = flat_comp.mean(axis=1)
    difference = average_comp-original_comp
    energy_difference = (da-rt)*(average_p-original_p)
    assert np.max(np.abs(average_p-original_p)) < 1e-10
    assert difference.min() >= -1e-7
    assert (difference+energy_difference).min() >= -1e-7
    return dict(cases=len(c), min_compensation_difference_cny=float(difference.min()),
                min_profit_difference_cny=float((difference+energy_difference).min()),
                strictly_improved_cases=int(np.sum(difference > 1e-7)),
                forced_cases=int(forced.sum()), inactive_fr_cases=int(np.sum(active == 0)),
                acceptance_count_histogram=np.bincount(count, minlength=11).tolist())


def combine(records):
    return dict(cases=sum(r['cases'] for r in records),
                min_compensation_difference_cny=min(r['min_compensation_difference_cny'] for r in records),
                min_profit_difference_cny=min(r['min_profit_difference_cny'] for r in records),
                strictly_improved_cases=sum(r['strictly_improved_cases'] for r in records),
                forced_cases=sum(r['forced_cases'] for r in records),
                inactive_fr_cases=sum(r['inactive_fr_cases'] for r in records),
                acceptance_count_histogram=np.sum([r['acceptance_count_histogram'] for r in records], axis=0).tolist())


def hourly_search(rng):
    records=[]
    for unused in range(10):
        n=100_000
        c=np.sort(rng.integers(0, 150001, (n, 10)), axis=1)*.01
        # Include duplicates, every acceptance count, epsilon boundaries,
        # endpoint delivery, both FR states, and forced precursor hours.
        c[:1000]=0.;c[1000:2000]=1500.;c[2000:3000]=300.
        q=rng.uniform(90., 300., n);q[:n//10]=90.;q[n//10:n//5]=300.
        da=rng.uniform(-500., 3000., n)
        chosen=c[np.arange(n), rng.integers(0, 10, n)]
        da[:n//2]=chosen[:n//2]+rng.choice([0., .009999998, .009999999, .01, .010000001, .01000001], n//2)
        rt=rng.uniform(-500., 3000., n)
        rt[:n//10]=rng.choice([0., 282.19, 282.2, 282.21, 398.39, 398.4, 398.41, 1500.], n//10)
        forced=rng.integers(0, 2, n).astype(bool)
        active=rng.integers(0, 2, n)
        records.append(compare_hours(c, q, da, rt, forced, active))
    random=combine(records)
    records=[]
    quotes=[np.zeros(10), np.full(10,1500.), np.full(10,300.),
            np.array([0.,.01,100.,282.19,282.2,398.4,398.41,1000.,1499.99,1500.])]
    for c0 in quotes:
        da0=np.unique(np.r_[-100.,0.,.01,1500.,1500.01,2000.,
            (c0[:,None]+np.array([0.,.009999998,.009999999,.01,.010000001,.01000001])[None,:]).ravel()])
        q0=np.r_[np.arange(90.,301.,21.),90.0001,194.99,195.,195.01,299.9999]
        rt0=np.unique(np.r_[-500.,0.,282.19,282.2,282.21,398.39,398.4,398.41,1500.,3000.,c0])
        grid=np.array(np.meshgrid(q0,da0,rt0,[0,1],[0,1],indexing='ij')).reshape(5,-1)
        q,da,rt,forced,active=grid
        records.append(compare_hours(np.tile(c0,(len(q),1)),q,da,rt,forced.astype(bool),active))
    return dict(random=random,boundary=combine(records))


def environment_check(rng):
    worst=0.;cases=0
    for length in model.ONLINE_LENGTHS:
        for repeat in range(3):
            quotes=np.sort(rng.integers(0,150001,10))*.01
            actuals=np.empty((3,24,3))
            actuals[:,:,0]=rng.uniform(90.,300.,(3,24))
            actuals[:,:,1]=rng.uniform(-10.,1700.,(3,24))
            actuals[:,:,2]=rng.uniform(-100.,1800.,(3,24))
            weights=rng.uniform(.01,1.,3);weights/=weights.sum()
            for fr in (False,True):
                original=decision(length,quotes,fr)
                original_profit=np.array([model.settle(original,a)['profit'] for a in actuals])
                flat_profit=np.array([[model.settle(decision(length,[c]*10,fr),a)['profit']
                    for a in actuals] for c in quotes])
                difference=flat_profit.mean(axis=0)-original_profit
                worst=min(worst,float(difference.min()))
                assert difference.min()>=-1e-7
                assert (flat_profit@weights).max()>=weights@original_profit-1e-7
                cases+=1
    return dict(joint_daily_cases=cases,internal_outcomes_per_case=3,
                min_scenario_average_profit_difference_cny=worst,
                all_17_commitment_lengths_and_fr_on_off=True)


def candidate_cents(outcomes):
    candidates={0,150000}
    for da in outcomes[:,:,1].ravel():
        # Use the literal environment predicate, independently of the model's
        # threshold helper; algebraic floating-point rearrangement is unsafe.
        m=max(-1,min(150000,int(np.floor((float(da)-.01+1e-9)*100.))))
        while m>=0 and not da-m*.01+1e-9>=.01:m-=1
        while m<150000 and da-(m+1)*.01+1e-9>=.01:m+=1
        candidates.update((max(0,min(150000,m)),max(0,min(150000,m+1))))
    for kink in np.r_[282.2,398.4,outcomes[:,:,2].ravel()]:
        if 0<=kink<=1500:
            candidates.update((int(np.floor(kink*100.)),int(np.ceil(kink*100.))))
    return np.array(sorted(candidates),dtype=int)


def all_lattice_profits(outcomes, weights):
    quotes=np.arange(150001)*.01
    n=len(quotes)
    normal=np.zeros((24,n));comp=np.zeros((24,n))
    precursor=np.zeros(24);precursor_comp=np.zeros((24,n))
    for weight,day in zip(weights,outcomes):
        for h,(q,da,rt) in enumerate(day):
            p=np.where(da-quotes+1e-9>=.01,300.,90.)
            cost=225.*90.+260.*(q-90.)+15000.
            normal[h]+=weight*(da*p+rt*(q-p)-cost)
            comp[h]+=weight*compensation(quotes,q,p,rt)
            precursor[h]+=weight*(da*90.+rt*(q-90.)-cost)
            precursor_comp[h]+=weight*compensation(quotes,q,90.,rt)
    profits=[]
    for length in model.ONLINE_LENGTHS:
        value=normal[:length].sum(axis=0)
        if length<24:value+=precursor[length-1]-normal[length-1]
        for period,(start,end) in enumerate(model.PERIODS):
            if end<=length:
                value+=comp[start:end].sum(axis=0)+model.FR_PAYMENT[period]
                if length==end and length<24:value+=precursor_comp[length-1]-comp[length-1]
        profits.append(value)
    return np.asarray(profits)


def candidate_check(rng):
    results=[]
    for scenario_count in (1,3,4):
        outcomes=np.empty((scenario_count,24,3))
        outcomes[:,:,0]=rng.uniform(90.,300.,(scenario_count,24))
        outcomes[:,:,1]=rng.uniform(-50.,2000.,(scenario_count,24))
        outcomes[:,:,2]=rng.uniform(-100.,2000.,(scenario_count,24))
        # Non-cent prices and exact cent/boundary values are both included.
        outcomes[:,0:6,1]=[0.,.01,300.009999999,300.01,1500.,1500.01]
        outcomes[:,0:6,2]=[0.,282.2,282.200001,398.399999,398.4,1500.]
        weights=rng.uniform(.01,1.,scenario_count);weights/=weights.sum()
        candidates=candidate_cents(outcomes)
        profits=all_lattice_profits(outcomes,weights)
        full=profits.max(axis=1)
        reduced=profits[:,candidates].max(axis=1)
        difference=full-reduced
        assert np.max(np.abs(difference))<1e-7
        results.append(dict(scenarios=scenario_count,all_cent_prices=150001,
            candidate_prices=len(candidates),commitments=17,
            max_optimal_profit_difference_cny=float(np.max(np.abs(difference))),
            original_lattice_best_profit_cny=float(full.max()),
            candidate_best_profit_cny=float(reduced.max())))
    return results


def cvar_limitation():
    # For fixed legal commitment L=3, x=0 in both methods.  A half-clearing
    # curve hedges opposite RT realizations; each flat curve clears 90 or300.
    scenarios=np.tile(np.array([195.,300.,300.]),(2,24,1))
    scenarios[0,0,2]=100.;scenarios[1,0,2]=500.
    original=decision(3,[0.]*5+[1500.]*5,False)
    original_profit=[model.settle(original,a)['profit'] for a in scenarios]
    flat_low=[model.settle(decision(3,[0.]*10,False),a)['profit'] for a in scenarios]
    flat_high=[model.settle(decision(3,[1500.]*10,False),a)['profit'] for a in scenarios]
    assert original_profit==[-12150.,-12150.]
    assert flat_low==[8850.,-33150.]
    assert flat_high==[-33150.,8850.]
    return dict(commitment_hours=3,scenario_weights=[.5,.5],risk_aversion=1.,risk_alpha=.5,
        original_curve=[0.]*5+[1500.]*5,original_scenario_profits_cny=original_profit,
        flat_low_scenario_profits_cny=flat_low,flat_high_scenario_profits_cny=flat_high,
        original_lower_tail_profit_cny=min(original_profit),
        best_flat_lower_tail_profit_for_this_commitment_cny=max(min(flat_low),min(flat_high)),
        conclusion='The risk-neutral proof does not extend to lower-tail CVaR with multiple outcomes; retain full ten-quote MILP there. Single-outcome CVaR equals its profit and can use the exact reduction.',
        scope='A counterexample for a fixed legal commitment; no assertion about its global CVaR optimum across all commitments.')


def main():
    started=time.perf_counter()
    rng=np.random.default_rng(2026112408)
    report=dict(status='passed',model_version=model.MODEL_VERSION,
                scope='Independent review of risk-neutral flat-bid exact reduction; artificial inputs only',
                hourly_dominance=hourly_search(rng),
                environment_integration=environment_check(rng),
                complete_cent_lattice_comparison=candidate_check(rng),
                cvar_limitation=cvar_limitation(),
                optimizer_calls=0,external_api_calls=0,
                source=str(Path(__file__).resolve()))
    report['runtime_seconds']=time.perf_counter()-started
    DEST.mkdir(parents=True,exist_ok=True)
    target=DEST/'independent_flat_dominance_review.json'
    target.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(report,indent=2,ensure_ascii=False))


if __name__=='__main__':main()
