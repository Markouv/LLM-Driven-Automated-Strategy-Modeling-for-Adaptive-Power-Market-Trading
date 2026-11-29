"""Generate one proposal from a prepared historical packet using an external API.

The experiment controller prepares inputs and performs acceptance/deployment.
This entry uses the original StrategyAdvisor client, submits one proposal, and
does not evaluate its economic performance. It never rewrites archived cases.
"""
from __future__ import annotations

import argparse
import ast
from datetime import datetime, timezone
import importlib
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
EXPERIMENTS = ROOT / 'attribution/code/experiments'
BRANCHES = ('with_attribution', 'without_attribution')
CONFIG = {
    'anem-thermal': ('ANEM/shared/australia_adaptive', 'engine', 'build_distribution'),
    'anem-storage': ('ANEM/shared/australia_adaptive', 'engine', 'build_distribution'),
    'pjm-storage-pv': ('PJM/storage_pv/pjm_storage_pv_50', 'record_proposal', 'build_distribution'),
    'shanxi-retailer-3d': ('SHANXI/retailer/shanxi_retailor_50', 'record_three_day_proposals', 'solve_strategy'),
    'shanxi-retailer-7d': ('SHANXI/retailer/shanxi_retailor_50', 'record_full_policy_proposals', 'solve_strategy'),
    'shanxi-retailer-14d': ('SHANXI/retailer/shanxi_retailor_50', 'record_fourteen_day_proposals', 'solve_strategy'),
    'shanxi-thermal': ('SHANXI/thermal/shanxi_fire_50', 'record_proposals', 'make_distribution'),
}


def prepared_payload(case: Path, experiment: str):
    """Read only the controller's permitted packet, never validation or truth files."""
    import numpy as np
    packet = json.loads((case / 'agent_input.json').read_text())
    branch = packet['branch']
    if branch not in BRANCHES:
        raise ValueError('Unknown experiment branch')
    payload = {'experiment': experiment, 'historical_feedback': packet}
    for name in ('previous_strategy.py', 'previous_proposal.py'):
        if (case / name).is_file():
            payload[name] = (case / name).read_text()
    inputs = 'author_inputs.npz' if experiment.startswith('anem-') else 'proposal_inputs.npz'
    with np.load(case / inputs, allow_pickle=False) as arrays:
        payload['historical_arrays'] = {key: arrays[key].tolist() for key in arrays.files}
    if branch == 'with_attribution':
        payload['attribution_report'] = json.loads((case / 'attribution_report.json').read_text())
    return packet, payload


def validate_response(value, inherited, function):
    required = ('source', 'evidence', 'expected_effect', 'uncertainty')
    if not isinstance(value, dict) or any(not isinstance(value.get(k), str) or not value[k].strip() for k in required):
        raise ValueError('Response must include source, evidence, expected_effect and uncertainty')
    tree = ast.parse(value['source'])
    if not any(isinstance(n, ast.FunctionDef) and n.name == function for n in tree.body):
        raise ValueError(f'A complete {function} function is required')
    source_kind = value.get('source_kind', 'previous_strategy.py')
    if source_kind not in ('previous_strategy.py', 'previous_proposal.py') or source_kind not in inherited:
        raise ValueError('Choose an available inherited strategy')
    if source_kind == 'previous_proposal.py' and not value.get('source_kind_reason'):
        raise ValueError('Continuing a rejected proposal requires an explicit reason')
    if ast.dump(tree) == ast.dump(ast.parse(inherited[source_kind])):
        raise ValueError('The proposal must change executable source')
    return value


def request_proposal(case, experiment, payload, *, client=None, model=None):
    """Cache a single response before submission; failed parsing cannot trigger a new call."""
    cache = case / 'api_completion.json'
    if cache.exists():
        return json.loads(cache.read_text())
    if (case / 'proposal.py').exists():
        raise FileExistsError('A proposal already exists; no economic re-proposal is allowed')
    key = os.environ.get('ATTRIBUTION_API_KEY') or os.environ.get('OPENAI_API_KEY')
    model = model or os.environ.get('ATTRIBUTION_MODEL')
    endpoint = os.environ.get('ATTRIBUTION_BASE_URL') or os.environ.get('OPENAI_BASE_URL', 'https://api.openai.com/v1')
    if not model or (client is None and not key):
        raise ValueError('Set ATTRIBUTION_MODEL and OPENAI_API_KEY (or ATTRIBUTION_API_KEY)')
    contract = (Path(__file__).parent / 'PROPOSAL_API.md').read_text()
    messages = [
        {'role': 'system', 'content': contract},
        {'role': 'user', 'content': json.dumps(payload, ensure_ascii=False)},
    ]
    owned_client = client is None
    if owned_client:
        sys.path.insert(0, str(Path(__file__).parent / 'reflection'))
        from strategy_client import StrategyAdvisor
        advisor = StrategyAdvisor(api_key=key, base_url=endpoint, model=model, use_cot=False, verbose=False)
        client = advisor.client.with_options(max_retries=0)
    try:
        response = client.chat.completions.create(model=model, messages=messages,
                                                  response_format={'type': 'json_object'})
        content = response.choices[0].message.content
        record = dict(model=model, returned_model=response.model, endpoint=endpoint,
                      completed_at=datetime.now(timezone.utc).isoformat(),
                      response=content, usage=response.usage.model_dump() if response.usage else None,
                      finish_reason=response.choices[0].finish_reason, external_api_calls=1)
        cache.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')
        return record
    finally:
        if owned_client:
            client.close()


def submit(case, experiment, packet, proposal, completion):
    """Use the existing submission checks; acceptance remains with the controller."""
    directory, module_name, _ = CONFIG[experiment]
    sys.path.insert(0, str(EXPERIMENTS / directory))
    module = importlib.import_module(module_name)
    # Submission uses exactly this prepared case. The controller owns the run.
    module.folder = lambda *args: case
    branch, week = packet['branch'], int(packet['week'])
    sid = int(packet.get('scenario_id', 1))
    evidence = proposal['evidence']
    source_kind = proposal.get('source_kind', 'previous_strategy.py')
    if experiment.startswith('anem-'):
        import common
        run = case.parents[2]
        module.OUT = common.OUT = run
        asset = 'thermal' if experiment == 'anem-thermal' else 'battery'
        module.record(asset, branch, week, proposal['source'], evidence,
                      proposal['expected_effect'], proposal['uncertainty'])
    elif experiment == 'pjm-storage-pv':
        module.OUT = case.parents[2]
        module.record(branch, week, sid, evidence, proposal['source'],
                      expected_effect=proposal['expected_effect'], uncertainty=proposal['uncertainty'],
                      author='External model API', source_kind=source_kind,
                      source_kind_reason=proposal.get('source_kind_reason'))
    else:
        previous = (case / source_kind).read_text()
        module.record(branch, week, sid,
                      evidence + '\nExpected effect: ' + proposal['expected_effect'] +
                      '\nUncertainty: ' + proposal['uncertainty'],
                      edits=[(previous, proposal['source'])], source_kind=source_kind)
    decision_path = case / 'agent_decision.json'
    decision = json.loads(decision_path.read_text())
    decision.update(author='External model API', model=completion['returned_model'],
                    external_api_calls=completion['external_api_calls'],
                    generation_record='api_completion.json', context_is_blinded=False)
    decision_path.write_text(json.dumps(decision, ensure_ascii=False, indent=2) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--experiment', choices=CONFIG, required=True)
    parser.add_argument('--case-directory', type=Path, required=True)
    args = parser.parse_args()
    case = args.case_directory.resolve()
    if case.is_relative_to(ROOT / 'attribution/results'):
        raise ValueError('Use a newly prepared experiment outside the archived results directory')
    packet, payload = prepared_payload(case, args.experiment)
    if (case / 'proposal.py').exists() and (case / 'agent_decision.json').exists():
        raise FileExistsError('This case already has a submitted proposal')
    completion = request_proposal(case, args.experiment, payload)
    proposal = validate_response(json.loads(completion['response']),
                                 payload, CONFIG[args.experiment][2])
    submit(case, args.experiment, packet, proposal, completion)
    print(json.dumps(dict(submitted=str(case / 'proposal.py'), proposal_count=1)))


if __name__ == '__main__':
    main()
