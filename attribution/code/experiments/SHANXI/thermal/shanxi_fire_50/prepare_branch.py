"""Prepare the next independent branch while another branch is still solving.

Uses the identical runner and its information boundaries.  No validation or
deployment is permitted here; the shared 100-proposal barrier remains intact.
"""
import argparse
from datetime import datetime
from zoneinfo import ZoneInfo
from io_utils import OUT,BRANCHES,folder,require,write_json
from runner import pool_run,prepare_one

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('branch',choices=BRANCHES);p.add_argument('week',type=int)
    p.add_argument('--workers',type=int,default=2);a=p.parse_args()
    require(2<=a.week<=52,'Branch overlap applies only after a completed previous deployment')
    require(all((folder(a.branch,s,a.week-1)/'completed.json').exists() for s in range(1,51)),
        'Every previous deployment in this branch must be complete')
    require((OUT/'baselines/all_baselines_completed.json').exists(),'Baselines must be complete')
    marker=OUT/'scheduling_events'/f'week_{a.week:02d}_{a.branch}_prepare.json'
    if not marker.exists():
        write_json(marker,dict(branch=a.branch,week=a.week,started_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
            purpose='Overlap branch-local history preparation with the other branch solver',
            unchanged='same inputs, dates, author configuration, proposal budget and global100-proposal validation barrier'),frozen=True)
    pool_run(prepare_one,[(a.branch,a.week,s) for s in range(1,51)],a.workers)
    print(f'Prepared branch {a.branch}, week {a.week}: 50 cases; no validation or deployment run.',flush=True)
