import fs from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import {Workbook, SpreadsheetFile} from '@oai/artifact-tool';

// Only the audited, complete payload can be rendered as a final workbook.
const root=fileURLToPath(new URL('../../../../../results/SHANXI/retailer/workbooks/',import.meta.url)).replace(/\/$/,'');
const run=fileURLToPath(new URL('../../../../../results/SHANXI/retailer/lookback_7d/agent_full_period_v4/',import.meta.url)).replace(/\/$/,'');
const previewDir=`${run}/workbook_previews`;
const data=JSON.parse(await fs.readFile(`${run}/workbook_payload.json`,'utf8'));
if(!data.audit.complete_full_period || data.scored_days!==361 || data.scenario_count!==50 || data.weeks!==52) throw new Error('Full audited period required');
await fs.mkdir(previewDir,{recursive:true});
const wb=Workbook.create();
const main=wb.worksheets.add('四方法比较');
const raw=wb.worksheets.add('逐场景利润');
const periods=wb.worksheets.add('分期比较');
const policies=wb.worksheets.add('策略修改记录');
const solver=wb.worksheets.add('求解核对');
const ink='#24334A',blue='#344C6B',soft='#EEF3F8',muted='#5A6878',red='#A62F2B';
const names={with_attribution:'有归因自适应',without_attribution:'无归因自适应',fixed:'固定策略',rolling_stochastic:'滚动随机优化'};
const columns={with_attribution:'C',without_attribution:'D',fixed:'E',rolling_stochastic:'F'};
const pairs=[['with_attribution','without_attribution','G'],['with_attribution','fixed','H'],['with_attribution','rolling_stochastic','I'],['without_attribution','fixed','J'],['without_attribution','rolling_stochastic','K'],['rolling_stochastic','fixed','L']];
const checks=[];
function put(s,c,v){s.getRange(c).values=[[v]];}
function setup(s,range){s.showGridLines=false;const r=s.getRange(range);r.format.font={name:'Arial',size:11,color:ink};r.format.rowHeight=23;r.format.verticalAlignment='center';}
function title(s,c,v){put(s,c,v);s.getRange(c).format.font={name:'Arial',size:16,bold:true,color:ink};s.getRange(c).format.rowHeight=32;}
function header(s,range,values){const r=s.getRange(range);r.values=[values];r.format.fill=blue;r.format.font={name:'Arial',size:11,bold:true,color:'#FFFFFF'};r.format.wrapText=true;r.format.horizontalAlignment='center';r.format.rowHeight=40;}
function section(s,c,v){put(s,c,v);s.getRange(c).format.font.bold=true;s.getRange(c).format.rowHeight=28;}
function note(s,range,v){s.mergeCells(range);const r=s.getRange(range);r.values=[[v]];r.format.font={name:'Arial',size:11,color:muted};r.format.wrapText=true;r.format.rowHeight=31;}
function negative(s,range){s.getRange(range).conditionalFormats.add('cellIs',{operator:'lessThan',formula:0,format:{font:{color:red}}});}
function verify(sheet,cell,expected,tol=1e-7){checks.push({sheet,cell,expected,tol});}
function date(s){return new Date(`${s}T00:00:00Z`);}
function periodName(x){if(x.scope==='full_period')return '全期361天';if(x.scope_type==='week')return `第${x.scope.slice(5)}周`;return x.scope.slice(6);}

const scopeList=[{scope:'full_period',scope_type:'full_period'},...Array.from({length:52},(_,i)=>({scope:`week_${i+1}`,scope_type:'week'})),...data.monthly_summary.filter(x=>x.method==='with_attribution').map(x=>({scope:x.scope,scope_type:'month'}))];
const scenarioRows=[];const ranges=new Map();
for(const scope of scopeList){
  const rows=data.scenarios.filter(x=>x.scope===scope.scope).sort((a,b)=>a.scenario_id-b.scenario_id);
  if(rows.length!==50 || rows.some((x,i)=>x.scenario_id!==i+1))throw new Error(`Scenario coverage: ${scope.scope}`);
  const start=6+scenarioRows.length;ranges.set(scope.scope,{start,end:start+49});
  scenarioRows.push(...rows.map(x=>[periodName(x),x.scenario_id,x.with_attribution,x.without_attribution,x.fixed,x.rolling_stochastic]));
}
const rawEnd=5+scenarioRows.length;
setup(raw,`A1:L${rawEnd}`);title(raw,'A2','逐场景累计利润与配对差');
put(raw,'A3','金额：元；每行代表一条完整轨迹在指定期间的累计利润。全期、周、月是不同汇总口径，请勿跨期间相加。');
put(raw,'A4','来源：agent_full_period_v4/four_method_profit_by_scenario.csv；逐日结算另存 comparison_daily.csv。');
raw.getRange(`A1:A${rawEnd}`).format.columnWidth=18;raw.getRange(`B1:B${rawEnd}`).format.columnWidth=9;raw.getRange(`C1:L${rawEnd}`).format.columnWidth=22;
header(raw,'A5:L5',['期间','场景','有归因（元）','无归因（元）','固定（元）','滚动（元）','有归因−无归因','有归因−固定','有归因−滚动','无归因−固定','无归因−滚动','滚动−固定']);
raw.getRange(`A6:F${rawEnd}`).values=scenarioRows;
raw.getRange(`G6:L${rawEnd}`).formulas=scenarioRows.map((_,i)=>{const r=i+6;return [`=C${r}-D${r}`,`=C${r}-E${r}`,`=C${r}-F${r}`,`=D${r}-E${r}`,`=D${r}-F${r}`,`=F${r}-E${r}`];});
raw.getRange(`B6:B${rawEnd}`).setNumberFormat('000');raw.getRange(`C6:L${rawEnd}`).setNumberFormat('#,##0.00');raw.freezePanes.freezeRows(5);negative(raw,`G6:L${rawEnd}`);
for(const {start} of ranges.values())if(start>6)raw.getRange(`A${start}:L${start}`).format.borders={top:{style:'medium',color:'#C4CFDB'}};

setup(main,'A1:H36');main.tabColor=blue;
main.getRange('A1:A36').format.columnWidth=43;main.getRange('B1:B36').format.columnWidth=9;main.getRange('C1:E36').format.columnWidth=18;main.getRange('F1:H36').format.columnWidth=15;
title(main,'A2','山西售电商：完整期间四方法比较');
put(main,'A3','2024-07-14 至 2025-07-09；50 条共同预测轨迹；共 361 天');
put(main,'A4','7 天窗口，每周改进；历史前 3 天推理、后 4 天验证。');
main.getRange('A3:A4').format.font={name:'Arial',size:11,color:muted};
put(main,'G3','元 / 万元');put(main,'H3',10000);put(main,'G4','95% t 临界值');put(main,'H4',data.confidence_interval.t_critical);main.getRange('H4').setNumberFormat('0.0000');
put(main,'G5','外部模型调用');put(main,'H5',0);
function stats(row,col,label,reference,countWins=false){
  const range=`'逐场景利润'!${col}6:${col}55`;
  put(main,`A${row}`,label);main.getRange(`B${row}:E${row}`).formulas=[[
    `=COUNT(${range})`,`=AVERAGE(${range})/$H$3`,`=C${row}-$H$4*STDEV(${range})/SQRT(B${row})/$H$3`,`=C${row}+$H$4*STDEV(${range})/SQRT(B${row})/$H$3`]];
  main.getRange(`C${row}:E${row}`).setNumberFormat('0.0000');
  if(countWins)main.getRange(`F${row}:H${row}`).formulas=[[`=COUNTIFS(${range},">0.01")`,`=COUNTIFS(${range},"<-0.01")`,`=B${row}-F${row}-G${row}`]];
  for(const [c,k] of [['C','mean_profit'],['D','ci95_low'],['E','ci95_high']])verify(main,`${c}${row}`,reference[k]/10000);
  if(countWins){verify(main,`F${row}`,reference.wins,0);verify(main,`G${row}`,reference.losses,0);verify(main,`H${row}`,reference.ties,0);}
}
section(main,'A6','完整期间累计利润（万元，均值与95%置信区间）');
header(main,'A7:E7',['方法','场景数','平均利润','95%下限','95%上限']);
Object.keys(names).forEach((method,i)=>stats(8+i,columns[method],names[method],data.full_period_summary.find(x=>x.method===method)));
main.getRange('A8:E9').format.fill=soft;
section(main,'A14','配对累计利润差（前者减后者，万元）');
put(main,'A15','先计算同一场景内的方法差额，再对50条差额求均值和95%区间。');main.getRange('A15').format.font.color=muted;
header(main,'A16:H16',['配对比较','场景数','平均差额','95%下限','95%上限','前者胜出','前者落后','相同']);
pairs.forEach(([left,right,col],i)=>stats(17+i,col,`${names[left]} − ${names[right]}`,data.full_period_paired_comparisons.find(x=>x.left===left&&x.right===right),true));
main.getRange('A17:H17').format.fill=soft;
put(main,'A24','归因增益的配对 t 统计量（自由度49）');
main.getRange('C24').formulas=[["=AVERAGE('逐场景利润'!G6:G55)/(STDEV('逐场景利润'!G6:G55)/SQRT(COUNT('逐场景利润'!G6:G55)))"]];main.getRange('C24').setNumberFormat('0.0000');
verify(main,'C24',data.primary_comparison.mean_profit/data.primary_comparison.standard_error);
main.mergeCells('A25:H26');main.getRange('A25').formulas=[['=IF(D17>0,"在这50条完整轨迹上，有归因减无归因的配对95%区间高于0。",IF(E17<0,"在这50条完整轨迹上，有归因减无归因的配对95%区间低于0。","有归因减无归因的配对95%区间包含0，未检出显著归因增益。"))']];main.getRange('A25:H26').format.font.bold=true;main.getRange('A25:H26').format.wrapText=true;
note(main,'A29:H29','利润沿用原实验结算口径，为结算成本的相反数，不含各方法相同的固定零售收入。胜负容差为0.01元。');
note(main,'A30:H30','区间表示同一真实市场历史下、50条合成预测轨迹的均值不确定性；不是轨迹分位区间，也不是未来市场利润区间。');
note(main,'A31:H31','归因模块的主要对照是有归因减无归因。相对固定或滚动基线的改进还包含两种自适应共有的报价与建模变化。');
note(main,'A32:H32','前三周沿用原Gurobi结果；第4—52周新增4900份提案。每场景、每周、每分支一份，未通过历史验收即回退固定策略。');
note(main,'A33:H33','场景和早期结果曾用于诊断，本次属于探索性延续。第5周起由分支隔离的proposal generator并行编写；提案数量相同，不代表推理时间完全相同。');
note(main,'A34:H34','第52周含最后4天。周/月及六组比较的区间均为逐项区间，未做多重比较调整；原结果与逐场景中间记录保留。');

const pScopes=scopeList.slice(1);const pEnd=5+pScopes.length;
setup(periods,`A1:L${pEnd}`);title(periods,'A2','各周与各月利润比较');
put(periods,'A3','金额：万元。四种方法列为场景均值；区间和胜出场景数对应“有归因减无归因”。');
put(periods,'A4','周与月为不同分组，请勿交叉加总；每一期均保留全部50条轨迹。');
periods.getRange(`A1:A${pEnd}`).format.columnWidth=14;periods.getRange(`B1:C${pEnd}`).format.columnWidth=16;periods.getRange(`D1:D${pEnd}`).format.columnWidth=8;periods.getRange(`E1:L${pEnd}`).format.columnWidth=19;
header(periods,'A5:L5',['期间','起日','止日','天数','有归因均值','无归因均值','固定均值','滚动均值','归因差额均值','95%下限','95%上限','有归因胜出']);
for(const [i,scope] of pScopes.entries()){
  const r=i+6,ref=data.summary.find(x=>x.scope===scope.scope),p=data.paired_comparisons.find(x=>x.scope===scope.scope&&x.left==='with_attribution'&&x.right==='without_attribution'),b=ranges.get(scope.scope);
  periods.getRange(`A${r}:D${r}`).values=[[periodName(scope),date(ref.start_date),date(ref.end_date),ref.days]];
  const refRange=c=>`'逐场景利润'!${c}${b.start}:${c}${b.end}`;
  periods.getRange(`E${r}:L${r}`).formulas=[['C','D','E','F','G'].map(c=>`=AVERAGE(${refRange(c)})/'四方法比较'!$H$3`).concat([
    `=I${r}-'四方法比较'!$H$4*STDEV(${refRange('G')})/SQRT(COUNT(${refRange('G')}))/'四方法比较'!$H$3`,
    `=I${r}+'四方法比较'!$H$4*STDEV(${refRange('G')})/SQRT(COUNT(${refRange('G')}))/'四方法比较'!$H$3`,
    `=COUNTIFS(${refRange('G')},">0.01")`])];
  Object.keys(names).forEach((m,j)=>verify(periods,`${'EFGH'[j]}${r}`,data.summary.find(x=>x.scope===scope.scope&&x.method===m).mean_profit/10000));
  verify(periods,`I${r}`,p.mean_profit/10000);verify(periods,`J${r}`,p.ci95_low/10000);verify(periods,`K${r}`,p.ci95_high/10000);verify(periods,`L${r}`,p.wins,0);
}
periods.getRange(`B6:C${pEnd}`).setNumberFormat('yyyy-mm-dd');periods.getRange(`E6:K${pEnd}`).setNumberFormat('0.0000');periods.freezePanes.freezeRows(5);negative(periods,`I6:K${pEnd}`);
periods.getRange('A58:L58').format.borders={top:{style:'medium',color:'#C4CFDB'}};

const policyRows=[...data.weekly_comparison].sort((a,b)=>a.week-b.week||a.scenario_id-b.scenario_id),policyEnd=policyRows.length+5;
if(policyRows.length!==2600)throw new Error('All 2600 paired policy records required');
setup(policies,`A1:J${policyEnd}`);title(policies,'A2','逐场景每周策略修改与验收');
put(policies,'A3','每行含两分支的提案名称及部署状态；代码、依据、归因报告、验收和每日交易另存于对应场景/周目录。');
put(policies,'A4','信息截止日为部署前一日；提案推理仅使用7天历史中的前3天。未通过4天验证即回退固定策略。');
policies.getRange(`A1:B${policyEnd}`).format.columnWidth=9;policies.getRange(`C1:C${policyEnd}`).format.columnWidth=16;policies.getRange(`D1:E${policyEnd}`).format.columnWidth=48;policies.getRange(`F1:G${policyEnd}`).format.columnWidth=16;policies.getRange(`H1:J${policyEnd}`).format.columnWidth=18;
header(policies,'A5:J5',['场景','周次','信息截止日','有归因修改','无归因修改','有归因验收','无归因验收','配对差（万元）','报量不同小时','报价不同小时']);
policies.getRange(`A6:G${policyEnd}`).values=policyRows.map(x=>[x.scenario_id,x.week,date(x.information_end),x.with_title,x.without_title,x.with_accepted?'部署修改':'回退固定',x.without_accepted?'部署修改':'回退固定']);
policies.getRange(`H6:H${policyEnd}`).formulas=policyRows.map(x=>[`='逐场景利润'!G${ranges.get(`week_${x.week}`).start+x.scenario_id-1}/'四方法比较'!$H$3`]);
policies.getRange(`I6:J${policyEnd}`).values=policyRows.map(x=>[x.changed_quantity_hours,x.changed_price_hours]);
policies.getRange(`A6:A${policyEnd}`).setNumberFormat('000');policies.getRange(`C6:C${policyEnd}`).setNumberFormat('yyyy-mm-dd');policies.getRange(`H6:H${policyEnd}`).setNumberFormat('0.0000');policies.getRange(`D6:E${policyEnd}`).format.wrapText=true;policies.getRange(`A6:J${policyEnd}`).format.rowHeight=43;policies.freezePanes.freezeRows(5);negative(policies,`H6:H${policyEnd}`);
policies.getRange(`A6:C${policyEnd}`).format.horizontalAlignment='center';
// Chinese proposal titles vary greatly in length; reserve enough wrapped lines.
const textWidth=s=>Array.from(s).reduce((n,c)=>n+(c.charCodeAt(0)>255?1:.55),0);
for(const [i,x] of policyRows.entries()){
  const lines=Math.ceil(Math.max(textWidth(x.with_title),textWidth(x.without_title))/22);
  policies.getRange(`A${i+6}:J${i+6}`).format.rowHeight=Math.max(43,15*lines+8);
}
policyRows.forEach((x,i)=>verify(policies,`H${i+6}`,(x.with_profit-x.without_profit)/10000));

const solverRows=data.solver_comparison_by_scenario.filter(x=>x.stage==='deployment').sort((a,b)=>a.scenario_id-b.scenario_id||a.method.localeCompare(b.method));
if(solverRows.length!==100)throw new Error('100 full-period solver reference trajectories required');
setup(solver,'A1:J108');title(solver,'A2','Gurobi 与事后枚举参考的比较');
put(solver,'A3','金额：元；比较相同策略、相同内部情景下的执行决策。枚举只在Gurobi完成后核查，不选择执行策略。');
put(solver,'A4','来源：solver_comparison_by_scenario.csv（deployment）；全期基线另有36,100个日模型的状态与质量核查。');
solver.getRange('A1:A108').format.columnWidth=9;solver.getRange('B1:B108').format.columnWidth=21;solver.getRange('C1:E108').format.columnWidth=24;solver.getRange('F1:J108').format.columnWidth=21;
header(solver,'A6:J6',['场景','方法','Gurobi利润（元）','枚举参考（元）','利润差（元）','最大日目标差（元）','最大报量差','最大报价差','报量不同小时','报价不同小时']);
for(const [i,x] of solverRows.entries()){
  const r=i+7;solver.getRange(`A${r}:B${r}`).values=[[x.scenario_id,names[x.method]]];
  solver.getRange(`C${r}`).formulas=[[`='逐场景利润'!${columns[x.method]}${x.scenario_id+5}`]];put(solver,`D${r}`,x.enumeration_profit_cny);solver.getRange(`E${r}`).formulas=[[`=C${r}-D${r}`]];
  solver.getRange(`F${r}:J${r}`).values=[[x.maximum_absolute_objective_difference_cny,x.max_quantity_difference,x.max_price_difference,x.changed_quantity_hours,x.changed_price_hours]];
  verify(solver,`E${r}`,x.signed_profit_difference_cny,1e-5);
}
solver.getRange('A7:A106').setNumberFormat('000');solver.getRange('C7:D106').setNumberFormat('#,##0.00');solver.getRange('E7:H106').setNumberFormat('0.00E+00');solver.freezePanes.freezeRows(6);
solver.getRange('A7:A106').format.horizontalAlignment='center';

// Reserve full title/subtitle areas instead of relying on text overflowing
// neighboring empty cells; the main-sheet parameter cells remain separate.
main.mergeCells('A2:H2');main.mergeCells('A3:F3');main.mergeCells('A4:F4');
main.mergeCells('A6:E6');main.mergeCells('A14:H14');main.mergeCells('A15:H15');
for(const [s,last] of [[raw,'L'],[periods,'L'],[policies,'J'],[solver,'J']]){
  for(const r of [2,3,4])s.mergeCells(`A${r}:${last}${r}`);
}
wb.recalculate();
function assertAll(){for(const c of checks){const actual=c.sheet.getRange(c.cell).values[0][0];if(typeof actual!=='number'||!Number.isFinite(actual)||Math.abs(actual-c.expected)>c.tol)throw new Error(`${c.sheet.name}!${c.cell}: ${actual} != ${c.expected}`);}}
assertAll();
// Recalculation check: perturb a full-trajectory input, then restore exactly.
const original=raw.getRange('D6').values[0][0],prior=main.getRange('C17').values[0][0];raw.getRange('D6').values=[[original+10000]];wb.recalculate();
if(Math.abs(main.getRange('C17').values[0][0]-prior+.02)>1e-7)throw new Error('Paired mean did not recalculate');
raw.getRange('D6').values=[[original]];wb.recalculate();assertAll();
const scan=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:100},summary:'Final formula error scan'});
await fs.writeFile(`${run}/workbook_formula_scan.json`,scan.ndjson);
const inspection=await wb.inspect({kind:'table',range:'四方法比较!A7:H22',include:'values,formulas',tableMaxRows:16,tableMaxCols:8,maxChars:4500});await fs.writeFile(`${run}/workbook_inspection.json`,inspection.ndjson);
const longestTitleIndex=policyRows.reduce((best,x,i)=>Math.max(textWidth(x.with_title),textWidth(x.without_title))>Math.max(textWidth(policyRows[best].with_title),textWidth(policyRows[best].without_title))?i:best,0);
const longestTitleRow=longestTitleIndex+6;
const previewSelection=new Set(process.argv.slice(2));
for(const [sheetName,range,file] of [['四方法比较','A1:H26','main.png'],['四方法比较','A29:H34','definitions.png'],['逐场景利润','A2:L13','scenario.png'],['分期比较','A2:L13','periods.png'],['分期比较','A54:L62','last_week_months.png'],['策略修改记录','A2:J12','policies.png'],['策略修改记录','A481:J486','continuation_policies.png'],['策略修改记录',`A${Math.max(5,longestTitleRow-1)}:J${Math.min(policyEnd,longestTitleRow+1)}`,'longest_policy_titles.png'],['求解核对','A2:J15','solvers.png']]){
  if(previewSelection.size&&!previewSelection.has(file))continue;
  const blob=await wb.render({sheetName,range,scale:1.4,format:'png'});await fs.writeFile(`${previewDir}/${file}`,new Uint8Array(await blob.arrayBuffer()));
}
const output=`${root}/山西售电商_完整361天_Gurobi四方法利润与配对置信区间.xlsx`;
await(await SpreadsheetFile.exportXlsx(wb)).save(output);
await fs.copyFile(new URL(import.meta.url),`${run}/source_snapshot/build_full_period_workbook.mjs`);
await fs.writeFile(`${run}/workbook_checks.json`,JSON.stringify({verified_statistics_and_references:checks.length,scenario_rows:scenarioRows.length,paired_strategy_rows:policyRows.length,solver_trajectory_rows:solverRows.length,recalculation:'passed',all_original_inputs_restored:true,formula_scan:scan.ndjson,exported:true,output},null,2));
console.log(JSON.stringify({output,verified_statistics_and_references:checks.length,formula_scan:scan.ndjson}));
