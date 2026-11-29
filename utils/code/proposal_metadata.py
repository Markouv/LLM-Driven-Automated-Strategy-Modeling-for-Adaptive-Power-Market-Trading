"""Read-only consistency checks for saved submissions and new API completions."""
from __future__ import annotations

import json


def generation_matches(case, decision):
    """A new API submission must reference its actual saved completion.

    Historical submissions with zero recorded provider calls retain that value.
    No network request, strategy execution or economic evaluation occurs here.
    """
    calls = decision.get('external_api_calls')
    if calls == 0:
        return not decision.get('generation_record')
    if calls != 1 or decision.get('generation_record') != 'api_completion.json':
        return False
    try:
        completion = json.loads((case / 'api_completion.json').read_text())
        proposal = json.loads(completion['response'])
        return (completion['external_api_calls'] == calls
                and completion['returned_model'] == decision['model']
                and proposal['source'] == (case / 'proposal.py').read_text())
    except (OSError, ValueError, KeyError, TypeError):
        return False
