"""Read-only numerical review of auxiliary risk-objective certificates.

Reads isolated internal distributions and artificial cases only.  No actual
data, realized trading result, policy, or final optimization result is read.
No LP or MILP is created or solved; existing certificates are reconstructed.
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
import math
import time

import numpy as np

from audit import independent_settlement
from audit_flat_dominance import all_lattice_profits, candidate_cents
from model import _flat_profit_table, ONLINE_LENGTHS
from risk_bound_experiment import _project_tail_probability
from risk_bounds import _feasible_tail_probability

ROOT=_workspace.WorkspacePath(_workspace.PROJECT_ROOT)
VALIDATION=(ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/thermal/supporting/model_validation'))


def risk_value(profits,weights,risk,alpha):
    remaining=1-alpha;tail=0.
    for i in sorted(range(len(profits)),key=lambda j:profits[j]):
        mass=min(remaining,float(weights[i]));tail+=mass*float(profits[i]);remaining-=mass
        if remaining<=0:break
    return (1-risk)*float(np.dot(weights,profits))+risk*tail/(1-alpha)


def read_case(name,npz_path,json_path,full_support=False):
    report=json.loads(json_path.read_text())
    with _workspace.mapped_call(np.load, [0], npz_path,allow_pickle=False) as saved:
        assert set(saved.files)=={'outcomes','weights'}
        outcomes=saved['outcomes'];input_weights=saved['weights']
    weights=np.array(report['scenario_weights'])
    assert np.allclose(weights,input_weights/input_weights.sum(),atol=2e-15,rtol=0)
    risk=report['risk_aversion'];alpha=report['risk_alpha']
    cents=candidate_cents(outcomes)
    # Independent cash-flow arithmetic over all 150001 integer prices for each
    # internal scenario; retain the independently derived physical endpoints.
    table=np.stack([all_lattice_profits(outcomes[s:s+1],[1.])[:,cents].T
                    for s in range(len(outcomes))],axis=2)
    common_table=_flat_profit_table(outcomes,cents*.01)
    table_difference=float(np.max(np.abs(table-common_table)))
    assert table_difference<1e-6
    certificates=[report['global_convex_hull_upper']]+report['fixed_commitment_upper_certificates']
    checked=[]
    for certificate in certificates:
        label=certificate['label']
        values=table.reshape(-1,len(weights)) if label=='all_commitments' else table[:,ONLINE_LENGTHS.index(certificate['online_hours']),:]
        q=np.array(certificate['feasible_tail_probability'])
        assert np.max(np.maximum(-q,0))==0
        assert abs(q.sum()-1)<2e-14
        assert np.max(np.maximum(q-weights/(1-alpha),0))<2e-14
        effective=(1-risk)*weights+risk*q
        assert np.all(effective>=0)
        assert np.max(np.abs(effective-certificate['effective_probability']))<2e-15
        maximum=float(np.max(values@effective))
        upper=certificate['certified_upper_cny']
        assert maximum<=upper+1e-8
        assert abs(maximum+certificate['rounding_allowance_cny']-upper)<1e-6
        checked.append(dict(label=label,independent_dual_support_cny=maximum,
                            recorded_upper_cny=upper,upper_headroom_cny=upper-maximum))
    lower_profits=np.array([independent_settlement(report['lower_action'],day)['profit'] for day in outcomes])
    lower=risk_value(lower_profits,weights,risk,alpha)
    assert abs(lower-report['feasible_lower_cny'])<1e-6
    result=dict(case=name,internal_scenarios=len(outcomes),weights=weights.tolist(),
        risk_aversion=risk,risk_alpha=alpha,price_endpoints=len(cents),flat_actions=len(cents)*17,
        table_maximum_difference_cny=table_difference,certificates_checked=len(checked),
        bound_checks=checked,independent_feasible_lower_cny=lower,
        recorded_upper_cny=report['certified_upper_cny'],
        original_bound_gap_cny=report['certified_upper_cny']-lower,
        source_internal_distribution=str(npz_path),no_actual_key=True)
    if full_support:
        q=np.array(report['global_convex_hull_upper']['feasible_tail_probability'])
        effective=(1-risk)*weights+risk*q
        complete=all_lattice_profits(outcomes,effective)
        index=np.unravel_index(np.argmax(complete),complete.shape)
        result.update(full_cent_support_cny=float(complete.max()),full_cent_prices=150001,
            full_cent_commitments=17,support_maximizer=dict(online_hours=ONLINE_LENGTHS[index[0]],bid_cny=index[1]*.01),
            maximum_abs_profit_cny=float(np.abs(table).max()),
            effective_weight_sum=float(effective.sum()),
            candidate_support_cny=checked[0]['independent_dual_support_cny'])
        assert abs(result['full_cent_support_cny']-result['candidate_support_cny'])<1e-7
    return result


def probability_projection_check():
    rng=np.random.default_rng(2026112415)
    max_mass=0.;max_cap=0.;max_negative=0.;max_implementation_difference=0.
    for unused in range(20000):
        k=int(rng.integers(1,65))
        weights=rng.random(k)**rng.choice([1.,3.,10.,30.])
        weights[rng.random(k)<.15]=0
        if weights.sum()==0:weights[0]=1.
        weights/=weights.sum()
        alpha=float(rng.choice([1e-12,1e-8,.01,.5,.75,.9,.99,1-1e-12]))
        cap=weights/(1-alpha)
        raw=rng.normal(1./k,1.,k)
        q=_project_tail_probability(raw,cap)
        module_q=_feasible_tail_probability(raw,cap)
        max_implementation_difference=max(max_implementation_difference,float(np.max(abs(q-module_q))))
        max_mass=max(max_mass,float(abs(q.sum()-1)))
        max_cap=max(max_cap,float(np.maximum(q-np.minimum(1.,cap),0).max()))
        max_negative=max(max_negative,float(np.maximum(-q,0).max()))
    assert max_implementation_difference==0
    assert max_mass<2e-14 and max_cap<2e-14 and max_negative==0
    return dict(cases=20000,scenario_count_range=[1,64],zero_weights_included=True,
        near_zero_and_near_one_alpha_included=True,
        maximum_mass_residual=max_mass,maximum_cap_violation=max_cap,
        maximum_negativity=max_negative,prototype_module_max_difference=max_implementation_difference)


def main():
    started=time.perf_counter()
    case_folder=VALIDATION/'risk_case_014_week02'
    case=read_case('without014_week02_internal_distribution',case_folder/'internal_distribution_only.npz',
                   case_folder/'risk_bound_diagnostic.json',full_support=True)
    artificial=[]
    for name in ['identical_two','opposite_spreads','full_curve_hedge','synthetic_joint_K7']:
        folder=VALIDATION/'risk_bound_prototype'
        artificial.append(read_case(name,folder/(name+'_artificial.npz'),folder/(name+'.json')))
    projected=probability_projection_check()
    module=json.loads((VALIDATION/'risk_module_preintegration/case_014_module_certificate.json').read_text())
    assert module['final_native_solve_required'] and not module['direct_action_return_permitted']
    assert module['original_normalized_weights_preserved'] and not module['actual_data_consumed']
    assert abs(module['upper_bound_cny']-case['recorded_upper_cny'])<1e-10
    margin=.001;rhs=case['recorded_upper_cny']+margin
    result=dict(status='passed_for_redundant_risk_objective_cut_and_feasible_MIP_start_only',
        target_case=case,artificial_cases=artificial,projection_stress=projected,
        recommended_additional_margin_cny=margin,recommended_cut_rhs_cny=rhs,
        optional_upward_rounded_cut_rhs_cny=math.ceil(rhs*1e6)/1e6,
        required_use=['Keep the original complete ten-bid native MILP and original risk objective.',
            'Apply the cut to the mean/CVaR risk objective, never to the mean-profit expression.',
            'Use only the single feasible flat action and matching eta/shortfall as a MIP start; never execute a convex mixture.',
            'Final decision and optimality certificate must come from the native Gurobi solve.',
            'Preserve internal outcomes, weights, risk parameters and the clearing/acceptance protocols.'],
        numerical_scope='Recomputed probability-feasible numerical bound, not interval arithmetic. The additional 0.001 CNY margin is conservative for the reviewed 014 data and exceeds observed arithmetic and probability residuals by many orders.',
        limitations=['A changed redundant cut/start can change selection among equal internal-objective optima; no identity of individual bids is asserted.',
            'The prototype flag suggesting direct replacement must not be used by the production integration.'],
        native_model_modified=False,actual_data_or_realized_trading_profits_read=False,
        optimizer_calls=0,external_api_calls=0,runtime_seconds=time.perf_counter()-started,
        source=str(Path(__file__).resolve()))
    target=case_folder/'independent_risk_bound_review.json'
    target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(dict(status=result['status'],reviewed_certificates=case['certificates_checked']+sum(c['certificates_checked'] for c in artificial),
        full_cent_support_cny=case['full_cent_support_cny'],recommended_cut_rhs_cny=rhs,
        recommended_additional_margin_cny=margin,projection_stress=projected,
        runtime_seconds=result['runtime_seconds'],output=str(target)),ensure_ascii=False,indent=2))


if __name__=='__main__':main()
