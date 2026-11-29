"""Re-solve saved accepted strategies in an independent directory; no authors/API."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from common import *
from engine import save_solve,bounds

def one(task):
    asset,branch,i,target=task;f,a,dates=data();week=(i-14)//7+1
    source=folder(asset,branch,week)/'accepted_strategy.py';base=OUT/'baseline'/asset/str(dates[i])
    bd=read(base/'distribution.json');alpha=read(base/'selection.json')['selected_alpha']
    d=validate(policy(source)(f[i].copy(),f[i-7:i].copy(),a[i-7:i,:,0].copy(),np.asarray(bd['scenarios']),alpha))
    dest=Path(target)/asset/branch/str(dates[i]);save_solve(asset,d,a[i],dest,dict(actual=a[i],history_dates=dates[i-7:i],forecast=f[i],history_forecasts=f[i-7:i],history_actuals=a[i-7:i]))
    old=folder(asset,branch,week)/'deployment'/str(dates[i]);diff=read(dest/'settlement.json')['profit_aud']-read(old/'settlement.json')['profit_aud']
    assert abs(diff)<.001,(asset,branch,dates[i],diff)
    return dict(asset=asset,branch=branch,date=dates[i],profit_difference_aud=diff,source=str(source))

def main():
    p=argparse.ArgumentParser();p.add_argument('--output',required=True,type=Path);p.add_argument('--start',default='2025-02-01');p.add_argument('--end',default='2026-01-31');p.add_argument('--workers',type=int,default=2);args=p.parse_args()
    target=args.output.resolve()
    assert target!=OUT and OUT not in target.parents and target!=BASE and BASE not in target.parents,'Use a separate replay directory'
    _,_,dates=data();tasks=[(asset,branch,i,str(target)) for i,date in enumerate(dates) if args.start<=date<=args.end and i>=14 for asset in ASSETS for branch in BRANCHES]
    results=[]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for n,r in enumerate(pool.map(one,tasks),1):
            results.append(r)
            if n%100==0:print('Replayed',n,flush=True)
    write(target/'replay_summary.json',dict(status='passed',records=results,count=len(results),external_api_calls=0))
    print('Saved replay',target,'cases',len(results))
if __name__=='__main__':main()
