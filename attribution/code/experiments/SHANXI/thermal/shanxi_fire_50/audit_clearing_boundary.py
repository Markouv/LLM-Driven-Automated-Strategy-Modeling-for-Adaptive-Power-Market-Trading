"""Independent regression for literal DA-clearing floating point boundaries.

Artificial inputs only.  Includes two small Gurobi solves of the same known
counterexample; no formal experiment or external model API is used.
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
from audit_flat_dominance import all_lattice_profits
from audit_environment_independent import decision

ROOT=_workspace.WorkspacePath(_workspace.PROJECT_ROOT)
DEST=(ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/thermal/supporting/model_validation'))


def boundary_arrays(cents):
    price=np.asarray(cents)*.01
    offsets=[-1e-8,-2e-9,-1.1e-9,-1e-9,-.9e-9,-.1e-9,0.,.1e-9,.9e-9,1e-9,1.1e-9,2e-9,1e-8]
    for offset in offsets:yield f'offset_{offset}',price+.01+offset
    tie=price+.01-1e-9
    yield 'nextafter_tolerance_tie_down',np.nextafter(tie,-np.inf)
    yield 'nextafter_tolerance_tie_up',np.nextafter(tie,np.inf)


def main():
    started=time.perf_counter()
    threshold=model.clearing_threshold_cents
    cents=np.arange(150001,dtype=np.int64)
    price=cents*.01
    summary=[]
    for label,da in boundary_arrays(cents):
        # Reference is the literal environment expression, not a rearrangement.
        accepted=da-price+1e-9>=.01
        expected=np.where(accepted,cents,cents-1)
        got=np.asarray(threshold(da),dtype=np.int64)
        errors=np.flatnonzero(got!=expected)
        assert not len(errors),(label,int(errors[0]),int(got[errors[0]]),int(expected[errors[0]]))
        summary.append(dict(boundary=label,cases=len(cents),mismatches=0))
    rng=np.random.default_rng(2026112409)
    da=rng.uniform(-500.,3000.,1_000_000)
    last=np.asarray(threshold(da),dtype=np.int64)
    assert np.all((last>=-1)&(last<=150000))
    assert np.all((last==-1)|(da-last*.01+1e-9>=.01))
    assert np.all((last==150000)|~(da-(last+1)*.01+1e-9>=.01))
    representative_cents=[0,1,28219,28220,28221,39839,39840,39841,149999,150000]
    candidate_checks=0
    for bid in representative_cents:
        for label,one_da in boundary_arrays(np.array([bid])):
            da0=float(one_da[0]);expected_last=bid if da0-bid*.01+1e-9>=.01 else bid-1
            actual=np.tile([200.,da0,100.],(1,24,1))
            candidates=set(model.exact_flat_price_cents(actual).tolist())
            required={max(0,min(150000,expected_last)),max(0,min(150000,expected_last+1))}
            assert required<=candidates,(bid,label,required,candidates)
            found=model.clear(decision(24,[bid*.01]*10),actual[0,:,1])['p'][0]
            assert found==(300. if expected_last>=bid else 90.)
            candidate_checks+=1
    # Previous implementation omitted 398.39 from this input's candidates.
    actual=np.tile([200.,0.,0.],(1,24,1))
    actual[0,:6,1]=398.409999999;actual[0,:6,2]=100.
    all_values=all_lattice_profits(actual,[1.])
    candidates=model.exact_flat_price_cents(actual)
    full_optimum=float(all_values.max());candidate_optimum=float(all_values[:,candidates].max())
    assert abs(full_optimum-candidate_optimum)<1e-7
    results={}
    for name,optimizer in [('exact_reduction',model.optimize),('native_full_curve',model._optimize_full_curve)]:
        solved=optimizer(actual,options=dict(time_limit=30.,threads=1,mip_gap=0.,absolute_gap_cny=.01))
        realized=model.settle(solved,actual[0])['profit']
        assert solved['certificate']['optimal']
        assert abs(realized-full_optimum)<.001,(name,realized,full_optimum)
        results[name]=dict(profit_cny=realized,online_hours=solved['online_hours'],
                           quotes=solved['c_E'],certificate=solved['certificate'])
    report=dict(status='passed',model_version=model.MODEL_VERSION,
                reference='Literal da - (bid_cents*0.01) + 1e-9 >= 0.01; original clear semantics preserved',
                all_cent_boundary_checks=summary,
                total_exact_boundary_checks=sum(item['cases'] for item in summary),
                arbitrary_DA_neighbor_checks=len(da),candidate_and_clear_checks=candidate_checks,
                regression=dict(actual_inputs=actual[0].tolist(),
                    pre_fix_candidates_cny=[0.,100.,282.2,398.4,398.41,1500.],
                    pre_fix_best_profit_cny=231920.14999841,
                    full_cent_lattice_best_profit_cny=full_optimum,
                    corrected_candidate_best_profit_cny=candidate_optimum,
                    original_missing_optimal_bid_cny=398.39,
                    corrected_candidates_cny=(candidates*.01).tolist(),
                    solver_results=results),
                optimizer_calls=2,external_api_calls=0,
                runtime_seconds=time.perf_counter()-started,
                source=str(Path(__file__).resolve()))
    DEST.mkdir(parents=True,exist_ok=True)
    target=DEST/'independent_clearing_boundary_review.json'
    target.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='regression'},indent=2,ensure_ascii=False))
    print(json.dumps({'regression_optimal_profit_cny':full_optimum,
                     'solver_profits_cny':{name:r['profit_cny'] for name,r in results.items()},
                     'report':str(target)},ensure_ascii=False))


if __name__=='__main__':main()
