"""Weekly original attribution -> advice -> refinement -> extraction -> code loop.

Both ablations share forecasts, settlement, lookback, cadence and LLM stages.
Only the attribution branch receives constraint/dual/counterfactual diagnostics.
"""
from __future__ import annotations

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

import argparse
import ast
from concurrent.futures import ProcessPoolExecutor,as_completed
from contextlib import redirect_stdout, nullcontext
import io
import json
import os
Path = _workspace.WorkspacePath
import sys
import time
from datetime import datetime, timezone

import httpx
import numpy as np
import pandas as pd
from openai import OpenAI

from scenarios import ROOT,DEFAULT_RUN
from trading import ORIGINAL,load_module,load_strategy,parameters,validate_decision,settle,dispose
from agent_file_calls import AgentFileCalls
from economic_revision import monetary_attribution
from economic_gate import validate_generated_economics

COT=(ROOT / _workspace.resolve_path('code/attribution/code/llm'))
for folder in ('reflection','refinement','extract','code_refine'):
    sys.path.insert(0,str(COT/folder))
from strategy_client import StrategyAdvisor
from refinement_client import StrategyRefinerLite
from extract_client import ModelExtractor
from code_refine_client import CodeRefiner

ATTRIBUTION=load_module((COT / _workspace.resolve_path('code/attribution/code/llm/attribution/attribution_shanxi_retailor.py')),'shanxi_original_attribution')
REQUEST_GATE=None

class LLMQuotaError(RuntimeError):
    """Provider billing quota is exhausted; retain checkpoints and stop calls."""

CONTRACT='''
本轮实验接口约定：
1. 仅实现 solve_strategy(params) 及必要辅助函数；不得读取文件、联网或读取任何目录中的真实值。
2. params 的当期输入是 forecast_load、lt_price、da_price（24 点预测），并提供此前最多 7 日的
   history_forecast、history_actual、history_errors，形状 (历史日数,24,3)，最后维依次为负荷、中长期价、日前价。
   history_errors=预测−实际，三列单位为 MW、元/MWh、元/MWh。不得引用未来真值或潜在场景标签。
3. 保留 params 的 bid_quantity_upper_bound、bid_price_upper_bound、bid_price_lower_bound 作为共同外部申报范围；
   保留两段等量申报。允许改进优化内部的预测校正、风险裕量、目标或约束，不得改变独立结算规则。
4. 独立结算固定使用 theta_minus=.30、theta_plus=1.08、gamma_minus=.20、gamma_plus=.55、
   kappa=(1.5,1.2,1.1,.9)，按真实中长期价格重新出清。利润是原结算成本的相反数。
   请明确区分优化器的风险参数与不可改变的真实结算系数。
5. 返回字典至少包含 Q_bid(24)、Q_bid_segment(24,2)、P_bid(24,2)、Q_LT_clear(24)、obj_value、_model。
   _model 是已求得最优解且尚未 dispose 的 Gurobi 模型。保留可解释的变量和约束名称。
   Q_bid 明确表示两段总申报量，各段为其一半；出清量是各段按买方报价不低于出清价判断后的合计。
   原数学说明中单段/总量符号有混用，必须以当前代码、上述接口及独立结算函数为准。
6. 本周更新窗口为7日；建议仅使用窗口前3日，窗口后4日留作按时间顺序的经济验收，不提供给建议生成。
   更新结果用于随后7日（最后一段可能不足7日）。风险项须在同一联合情景中统一计算收益和真实考核，不因敏感性高直接加惩罚。
   两分支调用预算和流程相同。不能用未来利润验证、挑选或承诺本次改进必然更优。
7. 允许根据历史残差建立可解释的鲁棒或随机模型；只能使用固定种子，避免无法复现的求解内随机抽样。
8. 输出精炼、可执行的建议及模型；如果历史证据不足，允许保留原结构。每个公式后说明符号含义。
'''

def jsonable(x):
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,np.generic):return x.item()
    if isinstance(x,dict):return {k:jsonable(v) for k,v in x.items() if k!='_model'}
    if isinstance(x,(list,tuple)):return [jsonable(v) for v in x]
    return x

def feedback(forecast,actual,dates,start,solve,outdir,with_attribution):
    outdir.mkdir(parents=True,exist_ok=True)
    # Hold out the final four historical days from the reasoning stages.
    # Completed feedback artifacts remain untouched by the caller's cache.
    window_start=start-7;proposal_end=start-4
    errors=(forecast[window_start:proposal_end]-actual[window_start:proposal_end]).reshape(-1,3)
    stats={}
    for j,var in enumerate(('load','lt_price','da_price')):
        err=errors[:,j]
        stats[var]=dict(bias=float(err.mean()),sd=float(err.std(ddof=1)),mae=float(abs(err).mean()),
                       q05=float(np.quantile(err,.05)),median=float(np.median(err)),q95=float(np.quantile(err,.95)))
    period_rows=[];history=[]
    for day in range(window_start,proposal_end):
        earlier=max(0,day-7)
        pred=parameters(forecast[day],forecast[earlier:day],actual[earlier:day])
        real=parameters(actual[day],forecast[earlier:day],actual[earlier:day],upper=pred['bid_quantity_upper_bound'])
        result=solve(pred)
        try:
            validate_decision(result,pred)
            period_rows.append(dict(date=str(dates[day]),**settle(result,actual[day])))
        finally:dispose(result)
        history.append((pred,real))
    common=dict(information_end=str(dates[proposal_end-1]),historical_days=3,available_window_days=7,
                held_out_validation_days=4,error_sign='forecast minus actual',
                units=dict(load='MW',lt_price='CNY/MWh',da_price='CNY/MWh'),
                forecast_error_statistics=stats,realized_daily_performance=period_rows)
    common_text=json.dumps(common,ensure_ascii=False,indent=2)
    (outdir/'historical_feedback.json').write_text(common_text)
    if not with_attribution:
        return '一般历史反馈（不含归因模块输出）：\n'+common_text+'\n'+CONTRACT
    monetary=monetary_attribution(forecast[window_start:proposal_end],actual[window_start:proposal_end],
                                 dates[window_start:proposal_end])
    (outdir/'economic_attribution_report.json').write_text(json.dumps(monetary,ensure_ascii=False,indent=2))
    models=[]
    def tracked_solve(params):
        result=solve(params);models.append(result);return result
    batch=ATTRIBUTION.BatchAttributor(tracked_solve)
    stream=io.StringIO()
    try:
        with redirect_stdout(stream):
            frame=batch.run_batch(history,period_ids=[str(x) for x in dates[window_start:proposal_end]])
            batch.print_batch_report(frame)
        if 'error' in frame and frame['error'].notna().any():
            raise RuntimeError('Attribution failed for one or more historical days')
        frame.to_csv(outdir/'attribution_summary.csv',index=False)
        diagnostics=stream.getvalue();(outdir/'attribution_report.txt').write_text(diagnostics)
    finally:
        for result in models:dispose(result)
    note='主指标为同一真实市场独立结算的货币反事实贡献。下方旧归因器的目标值差异、跨量纲原始MAE、对偶变化只作辅助结构描述，不用于判定利润损失大小或直接增加风险惩罚。'
    return ('共同历史反馈：\n'+common_text+'\n货币归因主报告：\n'+json.dumps(monetary,ensure_ascii=False,indent=2)
            +'\n归因诊断补充：\n'+note+'\n'+diagnostics+'\n'+CONTRACT)

def credentials():
    cfg={}
    for n in ast.walk(ast.parse(((COT / _workspace.resolve_path('code/attribution/code/llm/reflection/strategy_client.py'))).read_text())):
        if isinstance(n,ast.Assign) and isinstance(n.value,ast.Constant):
            for target in n.targets:
                if isinstance(target,ast.Name) and target.id in ('API_KEY','BASE_URL','MODEL'):cfg[target.id]=n.value.value
    # A task-specific local config allows replacement without editing archived clients.
    config_path=Path(__file__).with_name('llm_config.local.json')
    if config_path.exists():cfg.update(json.loads(config_path.read_text()))
    elif os.environ.get('SHANXI_LLM_API_KEY'):
        cfg['API_KEY']=os.environ['SHANXI_LLM_API_KEY']
        cfg['BASE_URL']=os.environ.get('SHANXI_LLM_BASE_URL',cfg['BASE_URL'])
        cfg['MODEL']=os.environ.get('SHANXI_LLM_MODEL',cfg['MODEL'])
    return cfg

class RecordedCalls:
    def __init__(self,folder,branch):
        self.folder=folder;self.branch=branch;self.phase='';self.count=0
        self.cfg=credentials()
        self.client=OpenAI(api_key=self.cfg['API_KEY'],base_url=self.cfg['BASE_URL'],
            http_client=httpx.Client(timeout=240),timeout=240,max_retries=0)
    def call(self,messages,temperature=.1,retry=3):
        self.count+=1;path=self.folder/f'llm_{self.phase}_{self.count:02d}.json'
        if path.exists():return json.loads(path.read_text())['response']
        messages=[dict(m) for m in messages]
        messages[0]['content']+='\n'+CONTRACT
        if self.branch=='without_attribution':
            messages[0]['content']+='\n本分支未提供归因模块结果。请仅依据一般历史反馈改进；不虚构对偶、约束敏感性或反事实归因数据。'
        for attempt in range(retry):
            try:
                began=time.monotonic()
                print(json.dumps(dict(event='llm_started',branch=self.branch,folder=str(self.folder),phase=self.phase,call=self.count,attempt=attempt+1)),flush=True)
                with REQUEST_GATE if REQUEST_GATE is not None else nullcontext():
                    response=self.client.chat.completions.create(model=self.cfg['MODEL'],messages=messages,temperature=temperature)
                content=response.choices[0].message.content
                if not content:raise RuntimeError('LLM response was empty')
                path.write_text(json.dumps(dict(model=self.cfg['MODEL'],endpoint=self.cfg['BASE_URL'],temperature=temperature,
                    messages=messages,response=content,usage=response.usage.model_dump() if response.usage else None,
                    returned_model=response.model,finish_reason=response.choices[0].finish_reason,
                    elapsed_seconds=time.monotonic()-began,completed_at=datetime.now(timezone.utc).isoformat()),ensure_ascii=False,indent=2))
                print(json.dumps(dict(event='llm_completed',branch=self.branch,folder=str(self.folder),phase=self.phase,call=self.count,elapsed_seconds=round(time.monotonic()-began,2),response_characters=len(content))),flush=True)
                return content
            except Exception as exc:
                if isinstance(exc, LLMQuotaError):raise
                if getattr(exc,'status_code',None)==402:
                    raise LLMQuotaError('LLM quota exhausted (HTTP 402 / insufficient_user_quota); completed stages retained') from None
                if getattr(exc,'status_code',None) in (401,403):
                    raise RuntimeError(f'LLM authentication failed (HTTP {exc.status_code}); no adaptive results fabricated') from None
                if attempt==retry-1:raise
                time.sleep(15 if getattr(exc,'status_code',None)==429 else 2**attempt)
        raise RuntimeError('LLM retry loop exhausted')
    def stage(self,name):self.phase=name;self.count=0
    def attach(self,cls):
        obj=object.__new__(cls);obj.verbose=False;obj.use_cot=True;obj._call=self.call
        return obj

def check_code_inputs(code):
    tree=ast.parse(code)
    tree.body=[n for n in tree.body if not (isinstance(n,ast.FunctionDef) and n.name=='main')
               and not (isinstance(n,ast.If) and '__name__' in ast.unparse(n.test))]
    # This checks the causal data interface, preventing generated code from reading
    # the full data files instead of the supplied available-information parameters.
    for n in ast.walk(tree):
        if isinstance(n,ast.Call):
            if isinstance(n.func,ast.Name) and n.func.id in ('open','eval','exec','__import__'):
                raise ValueError('Generated strategy must obtain all market data from params')
            if isinstance(n.func,ast.Attribute) and n.func.attr in ('read_csv','read_excel','read_json','read_parquet','read_text','read_bytes','load','loads','urlopen','getenv'):
                raise ValueError('Generated strategy attempted external data access')
    return ast.unparse(tree)

def validate_candidate(generated,validation_params):
    result=None
    try:
        checked=check_code_inputs(generated)
        strategy=load_strategy(checked)
        result=strategy(validation_params);validate_decision(result,validation_params)
        if result['_model'].Status!=2:raise ValueError('Candidate is not optimal')
        ATTRIBUTION.GurobiStateExtractor.extract_state(result,validation_params)
    finally:
        if result is not None:dispose(result)

def improve(report,current_model,current_code,folder,branch,validation_params,validator=None):
    folder.mkdir(parents=True,exist_ok=True)
    status_file=folder/'accepted.json'
    if status_file.exists():
        info=json.loads(status_file.read_text());return (folder/'accepted_strategy.py').read_text(),(folder/'accepted_model.txt').read_text(),info
    hf=np.asarray(validation_params.get('history_forecast',[]));ha=np.asarray(validation_params.get('history_actual',[]))
    interface_params=(parameters(hf[3],hf[:3],ha[:3]) if hf.shape==ha.shape==(7,24,3)
                      else validation_params)
    # The user requested that future reasoning be performed by the active Agent.
    # Keep the old provider implementation for archive provenance, but do not
    # instantiate it in the experiment. Missing responses produce saved tasks.
    calls=AgentFileCalls(folder,branch,contract=CONTRACT)
    advisor=calls.attach(StrategyAdvisor);refiner=calls.attach(StrategyRefinerLite)
    extractor=calls.attach(ModelExtractor);coder=calls.attach(CodeRefiner)
    try:
        calls.stage('advice');advice=advisor.advise(report,current_model=current_model,current_code=current_code)
        (folder/'advice.txt').write_text(advice)
        calls.stage('refinement');revised=refiner.refine(advice,current_strategy=current_model)
        (folder/'refined_strategy.txt').write_text(revised)
        calls.stage('extraction');model=extractor.extract(revised)
        (folder/'mathematical_model.txt').write_text(model)
        calls.stage('code');generated=coder.refine(model,current_code)['new_code']
        errors=[];accepted=False
        for attempt in range(3):
            (folder/f'candidate_{attempt}.py').write_text(generated)
            result=None
            try:
                (validator or validate_candidate)(generated,interface_params)
                accepted=True;break
            except Exception as exc:
                errors.append(f'{type(exc).__name__}: {exc}')
                if attempt<2:
                    calls.stage(f'interface_repair_{attempt}')
                    fixed=calls.call([{'role':'system','content':'修复策略接口或运行错误。保持所提策略逻辑，输出完整的 ```python 代码块。'},
                        {'role':'user','content':f'{CONTRACT}\n错误：{errors[-1]}\n候选代码：\n```python\n{generated}\n```'}])
                    generated=coder._extract_code(fixed)
            finally:
                if result is not None:dispose(result)
        economic=None
        if accepted:
            economic=validate_generated_economics(load_strategy(check_code_inputs(generated)),validation_params)
            (folder/'economic_acceptance.json').write_text(json.dumps(economic,ensure_ascii=False,indent=2))
            accepted=economic['passed']
        info=dict(accepted_new_code=accepted,interface_errors=errors,economic_acceptance=economic,
                  validation='interface plus last-four-day chronological economic acceptance; proposals use only first three historical days',model=calls.cfg['MODEL'])
        code=generated if accepted else (ORIGINAL/'strategy_old.py').read_text()
        new_model=model if accepted else ((COT / _workspace.resolve_path('code/data/rules/SHANXI/rule_shanxi/Retailor/strategy_optimal.txt'))).read_text()
        (folder/'accepted_strategy.py').write_text(code);(folder/'accepted_model.txt').write_text(new_model)
        status_file.write_text(json.dumps(info,ensure_ascii=False,indent=2))
        return code,new_model,info
    finally:calls.client.close()

def one_branch(task):
    run,namespace,sid,branch,prepare_only,max_weeks=task;run=Path(run)
    archive=_workspace.mapped_call(np.load, [0], run/'truth.npz');actual=archive['actual'];dates=archive['dates']
    forecast=_workspace.mapped_call(np.load, [0], run/f'scenarios/{namespace}/{namespace}_{sid:03d}.npz')['forecast']
    folder=run/'adaptive'/namespace/f'{sid:03d}'/branch;folder.mkdir(parents=True,exist_ok=True)
    code=(ORIGINAL/'strategy_old.py').read_text();model=((COT / _workspace.resolve_path('code/data/rules/SHANXI/rule_shanxi/Retailor/strategy_optimal.txt'))).read_text()
    all_rows=[]
    for start in range(7,len(actual),7):
        if max_weeks and (start//7)>max_weeks:
            return dict(scene=sid,branch=branch,status='development_segment_completed',weeks=max_weeks,scored_days=len(all_rows))
        week=folder/f'week_{start:03d}';week.mkdir(parents=True,exist_ok=True)
        solver=load_strategy(code,f'{branch}_{sid}_{start}')
        report_path=week/'feedback.txt'
        if report_path.exists():report=report_path.read_text()
        else:
            report=feedback(forecast,actual,dates,start,solver,week,branch=='with_attribution')
            report_path.write_text(report)
        if prepare_only:return dict(scene=sid,branch=branch,status='initial_feedback_prepared',information_end=str(dates[start-1]))
        previous_solver=solver
        check_params=parameters(forecast[start-1],forecast[start-7:start],actual[start-7:start])
        new_code,new_model,status=improve(report,model,code,week,branch,check_params)
        solver=load_strategy(new_code,f'{branch}_{sid}_{start}_updated')
        weekly_csv=week/'realized_daily.csv'
        if weekly_csv.exists():rows=_workspace.mapped_call(pd.read_csv, [0], weekly_csv).to_dict(orient='records')
        else:
            rows=[];bids=[]
            for day in range(start,min(start+7,len(actual))):
                p=parameters(forecast[day],forecast[day-7:day],actual[day-7:day]);result=None;fallback=False;error=''
                try:
                    result=solver(p);validate_decision(result,p)
                except Exception as exc:
                    if result is not None:dispose(result)
                    fallback=True;error=f'{type(exc).__name__}: {exc}';result=previous_solver(p);validate_decision(result,p)
                rows.append(dict(scenario_id=sid,date=str(dates[day]),method=branch,update_start=str(dates[start]),
                    information_end=str(dates[start-1]),new_code_accepted=status['accepted_new_code'],daily_fallback=fallback,
                    fallback_reason=error,**settle(result,actual[day])))
                bids.append(dict(date=str(dates[day]),Q_bid=jsonable(result['Q_bid']),
                                 Q_bid_segment=jsonable(result['Q_bid_segment']),P_bid=jsonable(result['P_bid'])))
                dispose(result)
            pd.DataFrame(rows).to_csv(weekly_csv,index=False)
            (week/'decisions.json').write_text(json.dumps(bids,ensure_ascii=False))
        all_rows.extend(rows);code=new_code;model=new_model
        print(json.dumps(dict(event='weekly_update_completed',namespace=namespace,scene=sid,branch=branch,
                              start_day=start,information_end=str(dates[start-1]),scored_days=len(rows),
                              new_code_accepted=status['accepted_new_code'],fallback_days=sum(bool(r['daily_fallback']) for r in rows))),flush=True)
    target=run/'results'/namespace;target.mkdir(parents=True,exist_ok=True)
    pd.DataFrame(all_rows).to_csv(target/f'{branch}_{sid:03d}.csv',index=False)
    return dict(scene=sid,branch=branch,status='completed',profit=float(sum(r['profit'] for r in all_rows)))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',type=Path,default=DEFAULT_RUN)
    p.add_argument('--namespace',choices=['dev','formal'],required=True);p.add_argument('--count',type=int,default=1)
    p.add_argument('--workers',type=int,default=2);p.add_argument('--prepare-only',action='store_true')
    p.add_argument('--max-weeks',type=int,default=0,help='Development smoke test only; 0 runs the full trajectory.')
    p.add_argument('--branch',choices=['with_attribution','without_attribution','both'],default='both');a=p.parse_args()
    branches=['with_attribution','without_attribution'] if a.branch=='both' else [a.branch]
    if a.namespace=='formal' and a.max_weeks:p.error('Formal experiments must run all weeks; use dev for smoke tests.')
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        tasks=[(str(a.run),a.namespace,s,b,a.prepare_only,a.max_weeks) for s in range(1,a.count+1) for b in branches]
        futures=[pool.submit(one_branch,task) for task in tasks]
        failed=[]
        for f in as_completed(futures):
            try:print(json.dumps(f.result(),ensure_ascii=False),flush=True)
            except Exception as exc:
                failed.append(str(exc))
                print(json.dumps(dict(status='blocked_or_failed',error=str(exc)),ensure_ascii=False),flush=True)
        if failed:raise SystemExit(f'{len(failed)} branch runs failed; successful runs and weekly checkpoints were retained.')
