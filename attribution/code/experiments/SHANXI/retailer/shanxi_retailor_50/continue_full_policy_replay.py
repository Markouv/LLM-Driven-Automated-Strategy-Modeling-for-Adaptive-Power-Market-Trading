"""Advance the experiment only when the proposal generators have submitted their proposals.

This coordinator never authors policies. It waits at each information barrier.
"""
import argparse
from datetime import datetime
import json
import time
from zoneinfo import ZoneInfo
from run_full_policy_replay import OUT, folder, prepare, evaluate, jwrite


def count(branch,week,filename):
    return sum((folder(branch,sid,week)/filename).exists() for sid in range(1,51))


def state(week,phase):
    value=dict(week=week,phase=phase,updated_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat())
    jwrite(OUT/'controller_state.json',value)
    print(json.dumps(value),flush=True)


def wait_proposals(branch,week):
    while count(branch,week,'proposal.py')<50 or count(branch,week,'agent_decision.json')<50:
        time.sleep(3)


def main():
    p=argparse.ArgumentParser();p.add_argument('--start-week',type=int,default=4);p.add_argument('--workers',type=int,default=4)
    args=p.parse_args()
    for week in range(args.start_week,53):
        if all(count(b,week,'completed.json')==50 for b in ('without_attribution','with_attribution')):continue
        try:
            if count('without_attribution',week,'agent_input.json')<50:
                state(week,'preparing_without_attribution');prepare('without_attribution',week,args.workers)
            state(week,'ready_without_attribution')
            if week == 4: wait_proposals('without_attribution',week)
            if count('with_attribution',week,'agent_input.json')<50:
                state(week,'preparing_with_attribution');prepare('with_attribution',week,args.workers)
            state(week,'ready_with_attribution')
            wait_proposals('without_attribution',week);wait_proposals('with_attribution',week)
            state(week,'evaluating');evaluate(week,args.workers);state(week,'completed')
        except Exception as exc:
            jwrite(OUT/'controller_failure.json',dict(week=week,type=type(exc).__name__,message=str(exc)))
            state(week,'technical_failure');raise
    state(52,'all_completed')


if __name__=='__main__':main()
