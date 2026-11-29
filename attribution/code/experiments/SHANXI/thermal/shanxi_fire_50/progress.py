"""Compact non-economic progress snapshot, suitable for author coordination."""
import json
from io_utils import OUT,BRANCHES,read_json

def status():
    state=read_json(OUT/'controller_state.json') if (OUT/'controller_state.json').exists() else {'stage':'not_started'}
    week=state.get('week')
    result=dict(controller=state,groundtruth_days=len(list((OUT/'baselines/groundtruth').glob('20*.json'))),
        fixed_days=len(list((OUT/'baselines/fixed').glob('*/20*.json'))),
        rolling_days=len(list((OUT/'baselines/rolling_stochastic').glob('*/20*.json'))))
    if week:
        result['branches']={b:{name:len(list((OUT/b).glob(f'*/week_{week:02d}/{file}'))) for name,file in
            [('ready','authoring_ready.json'),('submitted','agent_decision.json'),('complete','completed.json')]} for b in BRANCHES}
    return result

if __name__=='__main__':print(json.dumps(status(),ensure_ascii=False))
