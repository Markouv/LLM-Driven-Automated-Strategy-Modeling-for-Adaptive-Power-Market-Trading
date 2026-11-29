"""Explicit reviewer decisions for PJM M11/M15 semantic comparison.

Selections below are authored after reading records; grouping only retrieves
records sharing an annotation and never itself decides a match.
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
from collections import defaultdict
import json
from prepare import core_reason

BASE=_workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
DATA=json.loads((BASE/'records.json').read_text())
RESULT={'market':'pjm','reviewed_documents':[], 'reference_equivalence_groups':[],
        'matches':[], 'unresolved':[], 'review_notes':[]}
DOC=''
GROUPS={}
UNITS={}

def select(doc):
    global DOC,GROUPS,UNITS
    DOC=doc;UNITS={u['id']:u for u in DATA[doc]['units']}
    groups=defaultdict(list)
    for u in DATA[doc]['units']:
        if u['model']!='gpt':groups[core_reason(u['record'].get('check_reason','')) or u['record']['description']].append(u['id'])
    GROUPS={i:ids for i,ids in enumerate(groups.values(),1)}

def add(unit, refs, reason, valid_rounds=None):
    if isinstance(refs,int):refs=[refs]
    assert unit in UNITS, (DOC,unit)
    for ref in refs:
        record={'reference':f'{DOC}::R{ref:03d}', 'model':UNITS[unit]['model'],
                'alternatives':[[f'{DOC}::{unit}']], 'reason':reason}
        if valid_rounds is not None:record['valid_rounds']=valid_rounds
        RESULT['matches'].append(record)

def group(number,refs,reason,exclude=()):
    for unit in GROUPS[number]:
        if unit not in exclude:add(unit,refs,reason)

def bundle(units,refs,reason):
    if isinstance(refs,int):refs=[refs]
    assert len({UNITS[u]['model'] for u in units})==1
    for ref in refs:
        RESULT['matches'].append({'reference':f'{DOC}::R{ref:03d}',
            'model':UNITS[units[0]]['model'], 'alternatives':[[f'{DOC}::{u}' for u in units]],'reason':reason})

def equivalent(refs,reason):
    RESULT['reference_equivalence_groups'].append({'members':[f'{DOC}::R{r:03d}' for r in refs],'reason':reason})

def uncertain(refs,models,reason):
    RESULT['unresolved'].append({'document':DOC,'references':[f'{DOC}::R{r:03d}' for r in refs],
        'models':models,'reason':reason})

def cross(reference,units,reason,valid_rounds=None):
    resolved=[]
    for uid in units:
        d,u=uid.split('::')
        resolved.append(next(x for x in DATA[d]['units'] if x['id']==u))
    assert len({u['model'] for u in resolved})==1
    rec={'reference':reference,'model':resolved[0]['model'],'alternatives':[units],'reason':reason}
    if valid_rounds is not None:rec['valid_rounds']=valid_rounds
    RESULT['matches'].append(rec)


select('pjm_m11_clean_part1')
equivalent([2,3],'Both state five-minute RT LMP settlement of actual output minus the corresponding DA schedule; hourly indexing differs only by notation.')
equivalent([71,121],'Same aggregate ELR Regulation limit of 25% of the Regulation requirement.')
equivalent([82,116],'Same offline-to-Regulation requirements: minimum run ≤30 min and startup plus notification ≤10 min.')
equivalent([100,123],'Same conjunction of market offer >1000 and >lowest applicable cost offer excluding BOR credit.')
equivalent([104,124],'Same interval performance <25% forfeits Regulation and LOC credits; contrapositive eligibility wording is equivalent.')
group(1,1,'DA scheduled hourly quantity times corresponding nodal DA LMP.')
group(2,[2,3],'RT nodal LMP multiplies five-minute actual-minus-DA scheduled quantity, with matching interval indexing.')
add('claude.E34.v3',1,'Explicit DA hourly scheduled-quantity settlement in the same two-settlement statement.')
group(3,4,'Capability-component clearing price multiplies Regulation MW and performance; mileage component is separate.',exclude=['kimi.O3.v3'])
add('claude.E35.v3',5,'Explicit actual/historic mileage ratio times Regulation MW, RMMCP and interval performance.')
# Claude LOC is excluded pending reconciliation of the generated duplicate
# performance multiplier; the matching annotation alone cannot repair it.
# Grok includes shoulder LOC but omits the required two-interval before/after
# window, so its otherwise detailed geometric LOC does not cover full R007.
group(6,8,'Resource-specific BOR credit is included as a payment conditional on eligibility and dispatch reason.')
add('grok.O5.v3',8,'BORCA-derived already-allocated resource credit represented as BOR revenue; no claim that allocation weights determine gross credit.')
add('claude.O8.v3',36,'No-load cost divided by applicable economic/emergency maximum is included for pool-scheduled intervals.')
add('claude.O9.v3',34,'Minimum five-minute amortization period and applicability only within minimum-run window are explicit.')
add('kimi.I10.v3',[33,34],'Applicable economic/emergency maximum and emergency trigger, five-minute minimum and minimum-run amortization are explicit.')
add('claude.E24.v3',34,'Startup cost period uses minimum five minutes and is included only during minimum-run period.')
group(11,41,'The 1000–2000 composite-offer reasonableness branch and lower bound are explicitly stated.')
add('claude.E3.v3',26,'Complete ATM clipping and fallback to SE MW without prior dispatch are explicit.')
add('deepseek.I5.explicit_and_implicit_constraints..v3',26,'Corrected ATM two-segment procedure and piecewise achievable-band formulation.')
group(14,78,'Submitted Regulation capability must not exceed certified tested capability.')
group(15,59,'Both Regulation price and offered quantity non-negativity.',exclude=['gemini.I1.v3'])
add('grok.E2.v3',59,'Both price and quantity non-negativity explicitly included.')
group(16,65,'Price-based Regulation offer cap of 100 dollars/MWh; applies to that offer type only.')
group(17,60,'Regulation receives priority over reserves when a resource is economic for both.',exclude=['qwen.E10.v3'])
add('qwen.E10.v3',75,'System inability to fulfill both requirements resolved in favor of Regulation.')
add('seed.E7.v3',53,'All reference prerequisites: electrical PJM location, 0.1 MW, AGC, telemetry, testing and performance.')
group(19,[54,104,124],'Separately states historic 40% disqualification and interval 25% loss of both credits.')
add('claude.E12.v3',79,'Optional minimum offer cannot exceed offered MW; also encodes zero-or-minimum clearing.')
add('seed.E3.v3',79,'Submitted minimum Regulation MW ≤ submitted offer MW.')
group(21,69,'Uses intersection of economic and Regulation limits.',exclude=['kimi.E9.v3'])
group(22,[82,116],'Both offline-to-Regulation thresholds are explicit: MRT ≤30 min, startup+notification ≤10 min.')
group(23,[71,121],'ELR aggregate Regulation participation ≤25% of requirement.')
add('grok.I6.v3',[70,80,120],'Explicit non-hydro Fixed Gen exclusion, zero self-scheduled merit price and zero ELR LOC.')
add('claude.E17.v3',[55,56,57],'Daily deadline and separate hourly/half-hourly 35-minute update windows explicitly distinguished.')
add('grok.E7.v3',[55,56,57],'Daily, hourly and half-hourly deadlines explicitly distinguished.')
add('qwen.E4.v3',[55,56,57],'Corrected daily, hourly and half-hourly submission windows.')
add('seed.E5.v3',56,'Hourly MW and limits updates before hour minus 35 minutes.')
add('seed.E6.v3',57,'Availability updates before half-hour interval minus 35 minutes.')
add('seed.E4.v3',55,'Daily cost offer deadline is day-before 14:15.')
add('deepseek.I8.v3',[55,56],'Daily Regulation and hourly update deadlines explicitly listed.')
group(26,[67,118],'Failed TPS final offer equals the lesser submitted valid cost/price offer.',exclude=['claude.I31.v3'])
add('grok.E10.v3',[66,80],'Complete pass-TPS selection branch and self-Regulation zero ranking override.')
group(27,[100,123],'Both offer-price tests jointly trigger BOR ineligibility.')
group(28,101,'Owner preselects one of the three capped offer methods for constrained/quick-start reliability dispatch over the whole operating day.')
group(30,[45,47,48],'Reserve penalty enters shortage LMP; 2000+1700 energy limit plus signed congestion/loss terms.')
group(31,44,'Affected emergency region reserve shortage product prices and caps of 2 and 1.5 times penalty explicitly given.')
add('claude.E26.v3',86,'Maximum adjusted mileage offer sets RMMCP and RMCCP is RMCP minus RMMCP.',valid_rounds=[2,3])
add('claude.E27.v3',85,'Highest rank/merit price among cleared regulating resources sets RMCP when demand met.')
group(34,[76,113],'Effective MW equals capability times historic performance and sums to meet Regulation requirement.')
group(35,54,'Historic score below 40% disqualifies Regulation participation.')
group(36,70,'Fixed Gen flag excludes non-hydro dispatchable resources; hydro exception retained.')
bundle(['claude.E32.v3','claude.E33.v3'],21,'Generation and ELR timing eligibility branches jointly cover the reference.')
add('grok.E4.v3',21,'Both resource-type timing branches, commitment and excluded types are explicit.')
add('qwen.E1.v3',21,'Both generation and ELR fast-start timing branches are explicit.')
add('deepseek.E5.v3',21,'Both timing branches, dispatch commitment and common exclusions explicitly preserved.')
add('kimi.E16.v3',21,'Generation/ELR timing conditions encoded by the resource-type branch.')
group(40,95,'Two five-minute shoulder intervals immediately before and after Regulation service.')
add('claude.O5.v3',95,'Shoulder intervals explicitly counted before and after service.',valid_rounds=[2,3])
add('grok.O4.v3',6,'All synchronized, non-synchronized and secondary reserve revenue components are separately priced.')
add('seed.O4.v3',6,'Reserve service awarded quantities times applicable product clearing prices.')
bundle(['claude.I11.v3','claude.I12.v3'],109,'Up- and down-ramp constraints together give the two-sided inter-interval limit.')
group(45,109,'Both upward and downward inter-interval ramp limits.',exclude=['claude.I11.v3','claude.I12.v3','kimi.E14.v3','kimi.E15.v3'])
bundle(['kimi.E14.v3','kimi.E15.v3'],109,'Separate ramp-up and ramp-down inequalities jointly match.')
group(50,17,'PJM membership is explicitly required for energy-market participation.')
add('claude.I25.v3',[92,120],'All four zero-LOC categories explicitly included, including ELR.')
group(54,[50,51,52,125],'All duration branches and DA-price existence fallback are explicit and mutually exclusive.')
group(55,80,'Self-scheduled Regulation has zero merit-order price overriding submitted offer.')
group(56,68,'Available resource with absent Regulation offer price defaults to zero.')
group(63,17,'Membership/market-seller eligibility required before submitting offers.')
group(64,61,'Validated operating cost plus applicable 12-dollar adder bounds cost-based Regulation offer.')
add('grok.E5.v3',64,'No supporting parameters means offer capped at the 12-dollar margin adder.')
add('grok.E8.v3',69,'Most restrictive economic and Regulation operating limits used.')
group(66,[19,20],'Integer relaxation only for already dispatch-committed eligible fast-start units; no new pricing commitment.')
group(67,43,'Maximum emergency generation may set LMP only when actually loaded by PJM.')
group(69,102,'All four maximum-generation emergency stages and step-dependent LMP outcomes explicitly given.')
group(70,103,'Both minimum-generation emergency stages and corresponding price rules explicitly given.')
group(72,69,'Regulation range subject to most restrictive applicable economic and Regulation bounds.')
add('grok.I9.v3',[107,108],'Energy plus independently reserved/Regulation capability constrained by same available capacity; algebraic rearrangement yields residual headroom.')
add('grok.I10.v3',[50,51,52,87,88,125],'Duration-dependent energy replacement prices and assigned-Regulation ≤24h/>24h price branches explicitly stated.')
add('qwen.E9.v3',[23,24,25],'Transmission, flexible reserve demand and inflexible ancillary assignments all explicitly enforced.')
add('deepseek.E11.v3',23,'Net flows including generation, load and transactions obey transmission limits.')
group(81,32,'Composite energy offer adds amortized startup and no-load terms to incremental energy offer.')
add('seed.O10.v3',36,'Applicable economic/emergency maximum divisor and pool-scheduled no-load inclusion are explicit.')
group(83,[54,104,124],'Historic disqualification threshold and interval forfeiture threshold separately encoded.')
group(84,[37,65,117],'Real-time marginal energy cap, separate price-based Regulation cap, and screened composite-offer pricing explicitly distinguished.')
group(85,22,'Supply plus imports equals demand plus exports and losses.')
group(86,[25,76,113],'Effective Regulation MW uses historic score and meets demand; product-specific reserve requirements also included.')
group(93,[104,124],'Interval score below 25% forfeits both Regulation and LOC credit.')
group(97,[82,116],'Earlier correct version retains both offline Regulation timing thresholds.')
group(98,32,'Earlier correct composite offer version includes incremental plus startup and no-load components with minimum-run indicator.')
group(100,[66,67,80,118],'Earlier correct full TPS branch selection and self-scheduling zero-merit rule.')
add('kimi.E10.v3',37,'Real-time pricing incremental energy offer cap is 2000 dollars/MWh.')
add('grok.E3.v3',37,'Cap applies to energy offers used in LMP pricing, not final LMP.')
add('deepseek.E10.v3',42,'Composite-offer reasonableness screening at over-2000 threshold together with pricing cap.')
add('claude.O6.v3',[100,123],'BOR objective explicitly encodes both conjunctive market-offer ineligibility tests.')
add('deepseek.O9.v3',[100,123],'BOR description explicitly retains both ineligibility price tests.')
uncertain([4,5,7],['gemini','kimi'],'Generated settlement performance symbols are defined as historic performance in their parameter sections; cannot use check_reason to substitute interval performance. Require scope adjudication or another complete matching output.')
uncertain([7],['claude'],'LOC_{g,t} is already performance-adjusted in variables_and_parameters, while objective multiplies by PS again; human yes is retained but exact semantic equivalence to GPT requires resolving double-adjustment notation.')
RESULT['reviewed_documents'].append(DOC)
RESULT['review_notes'].append('M11 part1: inspected all GPT reference generated descriptions/formulas, all non-GPT correct version descriptions and grouped human annotations, selected complete formulas/calculation methods and substantive parameter diffs. Unlisted same-document matches are absent or only partial under the full-reference criterion; cross-document alternatives still require market-wide integration. Compound generation-cost objectives are not matched solely by sharing cost-topic labels.')

select('pjm_m11_clean_part2')
equivalent([15,45],'Same ELR reserve shutdown-cost field must be zero; objective aggregation adds no new nonzero term.')
equivalent([18,75],'Same event SR shortfall charge: RT SRMCP times min(shortfall,capped assignment).')
equivalent([19,76],'Same retroactive SR refund with the same lookback duration definition.')
equivalent([21,79],'Same failed Secondary Reserve DA buyback / RT-only forfeiture branches.')
equivalent([43,102],'Available SR resource with missing offer price uses zero.')
equivalent([44,101],'NSR and Secondary offer prices fixed at zero and not submitted decision prices.')
group(2,[8,9],'PJM calls an otherwise unscheduled resource for reserves; applicable LOC, startup, no-load and energy recovery explicitly listed.')
group(3,78,'Non-performing NSR receives capacity credit only for actual response in assigned event intervals.')
group(4,[21,79],'Both DA buyback at RT Secondary price and RT-only payment forfeiture branches included.')
group(6,13,'Cold/intermediate/hot startup cost selected for each actual offline-to-online event.')
bundle(['claude.O13.v3','claude.O14.v3'],16,'Condense startup component plus condense-to-generation transition cost jointly present.')
add('claude.O7.v3',10,'Explicit distinguishes energy-use merit-order ratio from actual offer-curve opportunity-cost integral.')
add('qwen.O5.v3',9,'Applicable startup, no-load and energy cost recovery on otherwise unscheduled reliability reserve call.')
for m in ['claude','gemini','kimi']:
    bundle([f'{m}.E1.v3',f'{m}.E2.v3'] if m!='kimi' else ['kimi.E3.v3','kimi.E4.v3'],50,'Online SR and incremental 30-minute Secondary capability formulas jointly cover both reference branches.')
for m in ['claude','gemini','kimi']:
    bundle([f'{m}.E3.v3',f'{m}.E4.v3'] if m!='kimi' else ['kimi.E5.v3','kimi.E6.v3'],51,'Offline NSR and incremental Secondary capability formulas jointly preserve startup/notification and capability subtraction.')
bundle(['claude.E5.v3','claude.E6.v3'],52,'Synchronous-condenser SR and Secondary formulas jointly retain condense-to-generation time and all limits.')
add('grok.E6.v3',[50,51,52],'All online, offline and synchronous-condenser paired capability formulas explicitly included.')
add('seed.E3.explicit_and_implicit_constraints.2.v3',50,'Full paired online SR and Secondary expressions with approved product maxima and SR subtraction.')
bundle(['seed.E8.v3','seed.E9.v3'],50,'Separate exact online capability formulas jointly cover the reference.')
bundle(['seed.E8.v3','seed.I5.v3'],50,'Exact online SR formula plus complete Secondary formula.')
add('seed.E3.explicit_and_implicit_constraints.3.v3',51,'Paired offline NSR and Secondary formulas retain startup, notification, product-specific maximum and NSR subtraction.')
bundle(['seed.E10.v3','seed.E11.v3'],51,'Exact offline capability formulas jointly cover the reference.')
group(15,53,'Full-energy-offer hydro capability equals max(0,min(EcoMax−EcoMin,ReserveOfferMW)).')
add('claude.E8.v3',54,'Partial-energy-offer hydro maximum energy equals EcoMax minus self-scheduled reserve offer.')
add('qwen.I6.v3',95,'Hydro self-scheduled reserve plus energy limited by EcoMax.')
group(17,26,'Reserve participation capability threshold is 0.1 MW.')
group(18,[41,42,100],'Cost-based SR price is nonnegative and capped at expected penalty.',exclude=['gemini.E6.v3','kimi.I2.v3','gemini.E5.v3','seed.E4.v3'])
add('gemini.E5.v3',41,'Cost-based SR offer capped at expected penalty.')
add('gemini.E6.v3',42,'SR price nonnegativity.')
bundle(['gemini.E5.v3','gemini.E6.v3'],100,'Expected-penalty upper bound and nonnegative lower bound jointly match.')
add('kimi.I2.v3',42,'SR price nonnegativity.')
add('seed.E4.v3',[42,100],'SR offer lower and expected-penalty upper bounds.')
group(19,[44,101],'NSR and Secondary offers are fixed at zero, not their clearing prices.')
bundle(['claude.E12.v3','claude.E13.v3','claude.E14.v3'],64,'All three product clearing price caps jointly specified.')
bundle(['kimi.E17.v3','kimi.E18.v3','kimi.E19.v3'],64,'Three product caps of 1700,1275,850 jointly specified.')
group(23,[65,103],'Same-location SR ≥ NSR ≥ Secondary price ordering.')
group(24,61,'Cascading shadow-price sums explicitly define all three product clearing prices.')
group(25,[60,96],'Complete nested product substitution hierarchy with SR in all three, NSR in two and Secondary only in 30-minute requirement.')
bundle(['claude.E25.v3','claude.E26.v3'],58,'Both reserve demand curve steps, 850/300 penalty factors, reliability requirement and +190+additional MW specified.')
group(32,99,'Same-interval RT Reserve/Regulation mutual exclusion.',exclude=['claude.I32.v3'])
group(32,62,'Mutual exclusion together with Regulation-first priority.',exclude=['claude.I32.v3','qwen.E9.v3'])
group(40,91,'Secondary reserve can convert to energy after ten and within thirty minutes.')
group(41,27,'RPM/FRR eligible capacity resources must offer full applicable ten-/thirty-minute capability with approved-outage exception.')
group(42,46,'DA reserve offer deadline is 11:00 day-before.')
group(43,47,'RT reserve daily deadline 14:15 day-before with permitted hourly-update exception.')
group(44,48,'All permitted hourly parameters including self-schedule status and opt-in SR price share the 65-minute deadline.',exclude=['qwen.E12.v3','kimi.E15.v3'])
group(45,49,'Approved SR Maximum and Secondary Maximum MW may update within operating hour.')
group(46,[18,75],'Exact capped SR shortfall charge formula and event non-performance trigger.')
group(47,80,'Failed offline-generation Secondary performance zeros current/prior assignments starting at later last-online/day-start.')
group(48,81,'ELR Secondary failure zeros specified prior and subsequent intervals with correct later/earlier endpoints.')
bundle(['claude.E46.v3','claude.E47.v3'],86,'Physical bilateral reserve minimum 0.1 MW and buyer-report/seller-confirm deadline day+1 13:30 jointly encoded.')
group(53,70,'NSR ten-minute achieved output maintained until min(event end,start+30 min).')
group(55,33,'Hydro/ESR/hybrid/ELR withdrawal requires zero MW and unavailable status at least 65 minutes before hour.')
group(59,83,'Ramp Rate MW Limits cannot update after DA bidding closes.')
bundle(['claude.E63.v3','claude.E64.v3','claude.E65.v3'],[67,106,107,108],'All product-specific suspension price cases jointly cover zero/adjacent-hour-average/corresponding-DA replacement logic.')
add('claude.E69.v3',25,'All NSR excluded types plus distinct DA/RT pumped-hydro restrictions are explicit.')
group(67,29,'At least one physical unit online makes aggregate online and excludes NSR.',exclude=['qwen.E8.v3'])
add('grok.E4.v3',30,'Online hydro/hybrid/ESR aggregate must include available offline units in synchronized reserve offer.')
add('claude.E72.v3',34,'Self-scheduling explicitly limited to synchronized reserves.')
add('kimi.E11.v3',35,'Eligible self-scheduled synchronized reserve quantity equals submitted offer MW.')
group(69,[15,45],'ELR reserve shutdown cost fixed to zero.')
add('claude.I6.v3',[89,90],'Cleared assignment limited by applicable offered or PJM-calculated product capability.')
group(76,89,'Cleared reserve MW cannot exceed offered MW for that product.',exclude=['claude.I6.v3'])
group(87,104,'Reserve clearing prices are nonnegative (no claim about energy LMP).')
bundle(['claude.I21.v3','claude.I22.v3','claude.I23.v3','claude.E70.v3'],24,'Metered-boundary, emergency-only, availability and technical-type/exemption exclusions jointly cover reference eligibility.')
group(92,57,'At most one reserve sub-zone is active at any time.')
group(102,56,'Pumped storage must offer reserve capability supplied by curtailing pumping.')
group(104,1,'DA SR hourly clearing price times awarded SR quantity.')
group(105,2,'DA NSR hourly clearing price times awarded NSR quantity.')
group(106,3,'DA Secondary hourly clearing price times awarded Secondary quantity.')
add('gemini.O5.v3',5,'RT NSR price times RT awarded NSR quantity.')
add('gemini.O6.v3',6,'RT Secondary price times RT awarded Secondary quantity.')
add('grok.O1.v3',1,'SR revenue explicitly includes DA and RT reserve markets and corresponding price/award product.')
add('grok.O2.v3',[2,5],'NSR price/award revenue explicitly applies to DA and RT markets.')
add('grok.O3.v3',[3,6],'Secondary price/award revenue explicitly applies to DA and RT markets.')
add('deepseek.O2.v3',[5,6],'RT product- and location-specific NSR/Secondary price times award over five-minute intervals.')
add('seed.O2.v3',[5,6],'RT all-product award-price settlement includes explicit five-minute duration.')
group(110,64,'All product-specific caps 1700,1275,850 explicitly listed.')
group(114,[18,75],'Exact event shortfall charge component is preserved within the combined penalty expression.')
add('deepseek.E11.v3',[19,76,77],'Full lookback definition and under-ten-minute event refund exception explicit.')
add('grok.E2.v3',24,'Complete metered-boundary, emergency-only, resource-type/exemption and unavailable-resource exclusions.')
add('grok.E5.v3',91,'Secondary product converts after ten and within thirty minutes.')
group(117,[53,54,55,56,95],'All stated hydro branches: full-offer reserve capability, partial-offer energy/reserve split, full EcoMax and pumping must-offer.')
group(118,[15,41,42,43,44,45,100,101,102],'Cost-based nonnegative SR price capped at expected penalty, missing price default, other reserve prices and ELR shutdown cost zero.')
group(119,[46,47],'DA 11:00 and RT 14:15 reserve deadlines; hourly updates retain explicit exception.')
add('grok.E9.v3',[48,49,114],'All eligible 65-minute fields, within-hour product maxima and hourly-over-daily update precedence.')
add('grok.E10.v3',58,'Two demand curve penalty levels and all requirement increments explicitly stated.')
group(126,67,'Suspension replacement price depends on duration, reserve assignment and product-specific rule.')
group(129,59,'Joint energy/reserve total-production-cost minimization with requirements and network constraints.')
group(137,50,'Complete paired online ten-/thirty-minute capability expressions.',exclude=['deepseek.I7.explicit_and_implicit_constraints.4.v3'])
group(138,51,'Complete paired offline capability expressions including startup/notification and NSR subtraction.')
add('qwen.E7.v3',28,'Hydro/ESR/hybrid/ELR require explicit offers rather than automatic default participation.')
add('qwen.E7.v2',28,'Earlier correct version explicitly requires offers for all four resource classes.')
group(142,[1,2,3],'DA per-product per-location hourly award-price revenue for all three reserve products.')
group(145,26,'Minimum 0.1 MW reserve capability for participation.')
group(146,28,'Hydro/ESR/hybrid/ELR all require explicit reserve offers.')
group(153,92,'Online and offline states mutually exclusive and exhaustive.')
group(154,12,'Energy generation cost represented by applicable marginal-cost/offer times dispatched energy.')
group(155,14,'No-load cost incurred per online interval independent of output level.')
group(158,26,'Reserve participation capability threshold 0.1 MW.')
group(160,54,'Partial-energy-offer pumped storage maximum energy equals EcoMax minus reserve offer.')
group(167,86,'Physical bilateral reserve reporting/confirmation deadline and minimum 0.1 MW stated together.')
bundle(['grok.O1.v3','grok.O2.v3','grok.O3.v3'],[61,64],'All three product-specific shadow-price cascades and clearing price caps jointly specified in revenue definitions.')
add('claude.E8.v3',95,'Maximum energy equals EcoMax minus reserve; actual energy cannot exceed this maximum.')
uncertain([11],['claude'],'Hydro LOC output contains contradictory all-unit-offline text in one formula versus all-units-operating exclusion in description; do not let annotation silently repair generated condition.')
uncertain([1,2,3,4,5,6],['qwen'],'Generic reserve revenue expressions do not separately identify DA and RT market quantities; market-specific equivalence requires parameter/context adjudication.')
uncertain([4],['gemini','grok','deepseek','seed'],'RT SR revenue uses cleared awards without explicitly including self-scheduled SR; check actual quantity definition before treating as full reference coverage.')
RESULT['reviewed_documents'].append(DOC)
RESULT['review_notes'].append('M11 part2: all generated GPT reference descriptions/formulas and all correct candidate descriptions reviewed; capability bundles and settlement branches checked with formulas. Generic market-revenue labels are not counted as explicit DA/RT coverage without identification. Product/window-specific omissions remain uncovered rather than repaired using human check_reason.')

select('pjm_m15_clean_part1')
equivalent([78,104],'Both restrict the storage-loss component of Regulation offers to storage resources; non-storage component is zero.')
equivalent([79,105],'Both require zero Regulation VOM increase for energy-market participants to avoid duplicate recovery.')
add('grok.O1.v3',1,'All startup cost components, performance factor, soak/no-soak windows and temperature categories are explicit.')
add('kimi.O1.v3',1,'Full startup cost components, adjusted fuel, soak/no-soak windows and temperature categories.')
for unit in ['grok.O2.v3','grok.E3.v3','qwen.O3.v3','kimi.O2.v3']:
    add(unit,2,'No-load synchronized-zero-output cost includes performance-adjusted heat input and the fuel, operating, maintenance and emission components.')
for unit in ['grok.O3.v3']:
    add(unit,3,'Complete incremental-cost decomposition including tax-credit deduction, opportunity cost, and sloped/stepped/block methodology.')
bundle(['claude.O7.v3','claude.E22.v3','claude.E23.v3'],6,'Major/minor and approved/default maintenance, all five unit formats, production-variable eligibility and no-double-count allocation jointly stated.')
add('claude.O8.v3',10,'Energy-market opportunity adder explicitly refers to the Section 12 methodology.')
add('kimi.O8.optimization_objective..v3',[11,14,77],'Capability cost expressly identifies low-load fuel/heat-rate degradation and risk adder in the range zero to twelve dollars per MWh.')
add('kimi.O9.v3',[12,16,79,105],'Mileage cost has all three eligible components and mileage-ratio conversion, with VOM restricted to Regulation-only resources.')
add('kimi.E123.v3',[78,104],'Energy-storage-loss component explicitly zero for non-storage resources.')
add('claude.O9.v3',[17,83,84,85,86,87],'Demand-resource cap, expected-penalty product and all three component definitions, including qualifying-event hours, are generated explicitly.')
add('claude.O9.v1',[84,85,86,87],'Earlier objective type is revenue, so only its explicitly generated expected-penalty and component equations are reused, not its cost-cap interpretation.')
bundle(['claude.O9.v1','claude.E33.v3'],17,'Earlier expected-penalty definition plus explicit Demand Resource cost cap jointly supply the full reference.')
for unit in ['claude.E33.v3','kimi.O10.v3','kimi.E14.v3']:
    add(unit,[83,84],'Explicit Demand Resource cost cap at the product of average penalty, nonperformance rate and event probability.')
add('gemini.O6.v3',84,'Expected-penalty product explicitly names all three components; no unsupported component ratios inferred.')
add('seed.I2.v3',[83,84,86,88],'Demand Resource cost cap, zero shutdown cost and nonperformance complement explicit; event-hours qualification is not supplied.')
add('seed.E12.v3',83,'Demand Resource synchronized reserve cost bounded by published expected nonperformance penalty.')
add('seed.O6.v3',88,'Demand Resource shutdown cost explicitly zero in generated cost expression.')
add('kimi.O10.v3',88,'Demand Resource shutdown cost expressly zero.')
group(10,19,'Generated monotone incremental-offer condition agrees with the reference slope interpretation.',exclude=['kimi.E1.v3'])
group(11,18,'Generator offer curve has at most ten points.')
add('qwen.E3.v3',18,'Description explicitly also limits generator offer curves to ten points.')
add('claude.O4.v3',[18,19,91],'Description defines maximum ten points, monotone offer curve and the first-derivative heat-rate rule.')
add('grok.O3.v3',[9,10,18,91,92],'Tax-credit subtraction, opportunity-cost component, ten points and derivative/difference-quotient cost methods explicitly stated.')
add('kimi.O3.v3',[9,10,91],'Tax credit is subtracted; opportunity cost and sloped derivative method explicit.')
add('kimi.E4.v3',[47,49,91],'Method-specific zero/nonzero first segments and derivative rule explicitly given; signed tax parameter requires separate adjudication for full cost formula.')
add('seed.O4.optimization_objective..v3',[9,10,52],'Generated cost decomposition includes tax-credit adjustment, energy opportunity costs and normal-operation fuel for no-load cost.')
add('claude.E3.v3',47,'Sloped offer starts at zero MW.')
group(14,81,'All three incremental-markup limits are explicit below 2000: ten percent, one hundred, and resulting total at most 2000.')
group(15,82,'Zero markup above 2000; targets that also cover equality entail the strict-above reference branch.')
group(5,[81,82],'The complete piecewise incremental-markup limits are generated.',exclude=['claude.I25.v3'])
add('seed.O1.v3',[81,82],'Piecewise formula explicitly enforces all below-cap limits and zero at/above cap.')
add('claude.E14.v3',45,'Fuel-specific emission rates for dual-fuel or mixed-fuel operation.')
add('claude.O6.v3',45,'Different approved emission rates used for each fuel or fuel mix.')
add('deepseek.E8.v3',45,'Dual-fuel emission rates explicitly differentiated by fuel.')
add('kimi.O6.v3',45,'Emission rate is fuel-specific and weighted by actual fuel mix.')
group(19,42,'Heat-input-weighted fuel price and weights summing to one are generated.',exclude=['claude.I31.v3','qwen.I6.v3'])
bundle(['kimi.O6.v3','kimi.I9.v3'],102,'Heat-content-weighted fuel cost and matching fuel-specific weighted emissions jointly express both mixture calculations.')
group(20,36,'Both gas pipeline penalties and ratable-take balancing charges excluded.')
add('claude.E17.v3',37,'Storage/park-and-loan tariff balancing costs may be included only once incurred.')
add('claude.E18.v3',[24,25],'Both nuclear/steam annual review and CT/diesel/CC longer-of-12-months/1000-hour update with five-year maximum are explicit.')
add('grok.E6.v3',[23,24],'Explicit heat-input-curve alternative sets performance factor to one; steam/nuclear update is annual.')
add('grok.I2.v3',26,'Engineering-judgment overrides exceeding three months require maintained documentation.')
group(22,33,'Fuel-cost calculation method change is limited to once per rolling twelve months with stated required-change exception.')
add('claude.E20.v3',34,'Monthly review and forty-day maximum gap both stated.')
group(25,54,'Production-variable maintenance costs only, with fixed costs excluded.',exclude=['grok.I3.v3','seed.E7.v3'])
add('grok.I3.v3',99,'Only production-attributable variable costs may enter cost-based offers; fixed operating costs excluded.')
add('deepseek.E7.v3',[59,99],'Variable operating costs require PJM/IMM prior approval; default adders allowed as a distinct permitted option.')
add('kimi.I6.v3',59,'Operating adders cannot be used before PJM approval; stronger prior-approval rule covers the non-default case.')
add('claude.E23.v3',55,'Multiple maintenance payment bases split the original cost to prevent double counting.')
group(27,61,'Major-maintenance adder format changes at most once per calendar year.')
group(28,63,'Operating-cost format changes at most once per calendar year.')
add('claude.E26.v3',58,'Default minor-maintenance selection requires at least ten years of major-maintenance history.')
add('claude.E28.v3',71,'Operating-adder formats limited to dollars per MMBtu or per MWh.')
add('claude.O7.v3',71,'Operating-cost adder explicitly limited to the two permitted unit formats.')
add('kimi.O5.optimization_objective..v3',71,'Operating-cost allocation bases are exactly MMBtu and MWh.')
group(34,77,'Regulation margin/risk adder capped at twelve dollars per MWh.')
add('seed.E10.v3',77,'Twelve-dollar Regulation margin limit explicit; heat-rate-to-cost unit conversion remains unresolved for R013.')
group(36,88,'Demand Resource shutdown costs zero.')
group(38,50,'Cogeneration needed for host/internal load cannot include startup or no-load costs.')
add('claude.E38.v3',32,'Opted-out resources use last closing index all hours; total-heat versus marginal-heat formula in R031 remains unresolved.')
add('claude.E40.v3',20,'Historical heat-curve data above physical minimum, excluding startup, soak and shutdown.')
add('claude.E41.v3',53,'At least two variable-output and one fixed-output heat-curve data points.')
add('claude.E42.v3',[62,64],'Approved maintenance and operating adders restricted to their matching approved offer components.')
add('kimi.O11.v3',[62,64],'Maintenance/operating adders explicitly allocated by approved format to the corresponding offer component.')
add('claude.E43.v3',65,'Expiration-year June 15 submission and December 31 approval dates both explicit.')
add('claude.E44.v3',[44,96],'Expired emission approval forces zero adder until approval is renewed.')
group(48,[79,105],'Energy-market participants have zero Regulation VOM increase.')
add('claude.E49.v3',43,'REC/PTC treatment documentation condition included in generated description and formula; reference uses same positive-offer branch.')
add('deepseek.E5.v3',[35,95],'Fuel cost uses approved or temporary methodology with verifiable contract/spot prices and locational delivery cost.')
add('claude.I27.v3',[89,90],'Strictly ordered nonoverlapping MW boundaries imply ordered curve and its first point is lowest.')
add('claude.I34.v3',56,'Same-plant, same-technology shared maintenance adder uses all included units operating history.')
add('kimi.I10.v3',107,'All cost calculations require maintained reviewable supporting documentation; no positive undocumented cost is authorized.')
add('seed.E2.v3',47,'Sloped offer first segment begins at zero MW.')
add('seed.E3.v3',49,'Stepped offer first segment has positive MW quantity.')
add('seed.E5.v3',52,'No-load fuel must be normal-operation fuel, including units with distinct startup fuel.')
add('seed.O5.v3',[16,79,105],'VOM increase applies only to Regulation-only resources, explicitly zero for energy-market participants.')
uncertain([1,2,5],['claude'],'TFRC decomposition includes embedded maintenance/operating/emission amounts; exact allocation versus separate reference adders needs cost-unit reconciliation before using additional bundles.')
uncertain([13],['claude','gemini','kimi','seed'],'Reference writes a cost upper bound while candidate factors constrain heat rate; Kimi adds output/bandwidth conversion absent from reference. Resolve unit normalization before asserting full formula coverage.')
uncertain([31],['claude'],'Reference expression is incremental heat rate times index, while candidate labels total heat-input-curve times index as offer price; total-cost versus per-MWh normalization is not explicit.')
uncertain([3,92],['kimi'],'The separate method constraint uses +C_tax while the cost objective subtracts TaxCredits; without signed-parameter identification do not assume the full constraint matches the reference.')
uncertain([19],['kimi'],'Description says monotone slope, but formula compares price slopes rather than the reference nondecreasing marginal prices; source/variable interpretation requires adjudication.')
uncertain([76],['claude','gemini','grok','qwen','deepseek','kimi','seed'],'GPT R076 labels the non-steady-state factor a capability cost, while its formula is identical to the mileage-related R013; do not silently merge product scopes or repair the generated reference using its annotation.')
RESULT['reviewed_documents'].append(DOC)
RESULT['review_notes'].append('M15 part1: all 107 GPT records and all correct target descriptions/formulas reviewed, including full cost calculation methods. Compound objectives require all stated components/methods; generic cost names and annotation-only details are not used as coverage. Parameter changes were reviewed: Claude maintenance-period domain, Gemini indexing, Grok maintenance basis and PF indexing, and DeepSeek/Seed removed unsupported operational parameters. Confirmed matches above do not rely on those changed definitions.')

select('pjm_m15_clean_part2')
equivalent([10,17],'Both require the wind Fuel Cost Policy to specify REC/PTC treatment and explicitly do not prescribe a numerical pricing formula; R010 uses symbolic policy-defined components only.')
equivalent([23,82],'Same battery/flywheel performance factor fixed at one.')
equivalent([42,74],'Same peak/off-peak arithmetic average of valid non-null hourly basis ratios, with identical full averaging formula.')
equivalent([62,87],'Same absence of required current cumulative data prohibits calculating or including an opportunity-cost adder.')
add('claude.O2.v3',[1,58,59,73],'Full IMM calculation method explicitly states net-energy-revenue maximization, binding/earliest rolling shadow price, three forecasts and nonnegative adder.')
bundle(['claude.O1.v3','claude.O3.v3','claude.O4.v3','claude.O2.v3'],56,'Forecasted revenue, marginal operating costs and each new startup cost jointly form the stated constrained IMM net-revenue objective.')
bundle(['claude.O3.v3','claude.E48.v3'],2,'Hourly marginal cost times MWh plus complete fuel/heat/emission/VOM/maintenance/FMU formula; E48 makes heat-rate conversion explicit.')
bundle(['claude.E48.v3','claude.E49.v3','claude.O3.v3'],78,'Complete cost formula and persistent historical noneconomic-offer/dispatch adjustment condition jointly cover reference.')
add('deepseek.O2.optimization_objective..v3',2,'Complete fuel, heat rate, emission, VOM, maintenance and FMU energy-cost calculation, including pound-to-ton conversion.')
bundle(['deepseek.O1.v3','deepseek.O2.optimization_objective..v3','deepseek.O4.v3'],1,'Three-forecast constrained net-revenue optimization plus explicit hourly forecasted revenue and short-run marginal cost.')
bundle(['deepseek.O1.v3','deepseek.O2.optimization_objective..v3','deepseek.O3.v3','deepseek.O4.v3'],56,'Explicit constrained net-revenue optimization combines forward energy revenue, complete marginal cost and per-start startup cost.')
add('claude.O7.v3',[6,7,15,16,27],'Full wind rolling-year maintenance definition and eligibility/exclusion list; storage maintenance examples and capacity-offer exclusion also explicit.')
add('claude.E40.v3',[6,15,16],'Wind rolling twelve-month cost over same-period MWh, with complete eligible maintenance categories and capital exclusion.')
for unit in ['qwen.E4.v3','deepseek.E11.v3','qwen.O5.v3','deepseek.O6.v3','seed.O8.v3']:
    add(unit,15,'Explicit wind twelve-month historical maintenance cost divided by MWh from the same period.')
add('grok.E13.v3',[16,27],'Full wind maintenance eligibility categories and explicit storage capacity-offer maintenance exclusion.')
add('claude.E41.v3',27,'Storage maintenance excludes costs recoverable in capacity offers, including straight-time labor.')
add('claude.O9.v3',[8,29,30,31,32],'Full accepted-hour rolling loss formula and both storage thermal Regulation-cost components fixed to zero.')
add('grok.E7.v3',[8,29,30,31,32],'Hourly ratio averaged over last 168 accepted-offer hours, with both thermal Regulation components zero.')
add('grok.O6.v3',[29,30],'Both thermal Regulation cost increase components explicitly zero for batteries/flywheels; its averaging notation is not used to repair missing accepted-hour specification.')
for unit in ['qwen.O7.v3','qwen.E6.v3','claude.E9.v3']:
    add(unit,[31,32],'Explicit arithmetic mean of hourly RT-bus-price times net energy over each hourly offer, using last 168 accepted-offer hours.')
add('kimi.O5.v3',32,'Calculation method explicitly defines the sample as the last 168 hours with accepted Regulation offers; varying-denominator formula remains separate unresolved item.')
add('claude.O10.v3',[9,28],'Storage synchronized-reserve cost capped at the posted product of average penalty, average nonperformance and qualifying-event probability.')
add('claude.E8.v3',[9,28],'Full three-factor storage reserve cap; original symbol definitions explicitly identify posted penalty and qualifying-event probability.')
group(16,28,'Battery/flywheel synchronized-reserve cost capped at expected nonperformance penalty.')
for unit in ['claude.O6.v3','claude.O6.v1','grok.O8.v3','grok.O8.v2','claude.E42.v3','kimi.O4.optimization_objective..v3']:
    add(unit,[10,17],'Wind Fuel Cost Policy must explicitly account for both RECs and PTCs; policy may define the adjustment.')
add('deepseek.O5.v3',17,'Both wind REC and PTC credits explicitly accounted for within the Fuel Cost Policy.')
add('kimi.I3.v3',17,'Wind exception expressly states that its Fuel Cost Policy must account for REC and PTC adjustments.')
add('claude.E1.v3',[11,12],'Wind heat rate not applicable and performance factor fixed to one.')
add('claude.E2.v3',[18,19,20],'Solar heat rate not applicable, performance factor one and fuel cost zero.')
bundle(['claude.E1.v3','claude.E2.v3'],81,'Wind and solar performance factors both fixed to one.')
add('grok.E8.v3',[11,12,13,14,18,19,20,21,22,25,81],'Explicit wind/solar heat-rate, PF, startup/fuel and all nonthermal no-load branches.')
for unit in ['qwen.E2.v3','kimi.I5.v3','seed.E1.v3']:
    add(unit,[12,19,23,81,82],'Performance factor fixed to one for each named wind, solar, battery and flywheel class.')
add('claude.E5.v3',[23,82],'Battery/flywheel performance factor fixed to one.')
for unit in ['claude.O4.v3','qwen.O3.v3','deepseek.O3.v3','seed.O6.v3','grok.O3.v3','qwen.E3.v3','kimi.O3.v3','deepseek.E7.v3']:
    add(unit,13,'Wind startup cost equals station-service cost.')
for unit in ['claude.O5.v3','gemini.O4.optimization_objective..v3','gemini.I1.v3','grok.O4.v3','qwen.O4.v3','qwen.E1.v3','deepseek.O9.v3','deepseek.E10.v3','kimi.I4.v3','seed.O7.v3','seed.E4.v3']:
    add(unit,[14,22,25],'No-load costs explicitly zero for wind, solar, battery and flywheel units.')
add('gemini.O4.optimization_objective..v2',[14,22,25],'Second-round original C_nl parameter expressly sets wind/solar/storage costs to zero; first-round parameter did not.',valid_rounds=[2])
add('claude.E4.v3',[14,22],'Wind and solar no-load costs both zero.')
add('claude.E7.v3',25,'Battery/flywheel no-load costs zero.')
add('qwen.E1.v3',[11,13,18,21,24],'Generated corrected rule states heat-rate inapplicability, wind station-service startup and zero solar/storage startup fuel-related costs.')
for unit in ['claude.O6.v3','claude.O6.v1','grok.O8.v3','grok.O8.v2','seed.O4.v3','kimi.I3.v3','seed.E2.v3']:
    add(unit,20,'Solar fuel cost explicitly zero.')
group(12,21,'Solar start fuel and total fuel-related startup costs both zero.')
group(14,24,'Battery/flywheel start fuel and total fuel-related startup costs both zero, without suppressing charging costs.')
for unit in ['claude.O6.v3','claude.O6.v1','grok.O8.v3','grok.O8.v2','seed.O4.v3']:
    add(unit,26,'Battery/flywheel charging-cost methodology must be identified in Fuel Cost Policy.')
add('seed.O6.v3',[21,24],'Startup fuel-related components explicitly zero for solar/battery/flywheel.')
add('seed.E3.v3',[21,24],'Description scopes zero to fuel-related startup costs for solar and storage; symbol C_start is read under that explicit definition.')
group(18,[29,30],'Both named storage thermal Regulation cost increases fixed to zero.')
add('claude.E11.v3',[33,34],'Storage-loss method change requires prior approval; twelve-month frequency restriction retains regulatory-action exception.')
add('grok.I7.v3',33,'Storage-loss methodology change requires approval under the stated method process.')
add('claude.E12.v3',35,'All three opportunity-cost eligibility classes, supporting documentation and one-year force-majeure cap explicit.')
bundle(['claude.E47.v3','claude.E14.v3','claude.E15.v3'],36,'Defined long-/short-term methods plus approval-before-use for alternative cost methodology.')
group(21,37,'Submitted cost-based offer may be lower but cannot exceed computed offer.')
group(22,38,'Long-term opportunity cost recalculated at least every seven days.')
group(23,39,'Short-term opportunity cost recalculated every day.')
add('grok.E11.v3',39,'Separate daily short-term recalculation branch explicit.')
group(25,73,'Computed negative opportunity cost is set to zero.')
add('qwen.O6.v3',73,'Negative opportunity-cost adder explicitly floored at zero.')
add('seed.O13.v3',[59,72,73],'Three forecast-specific shadow prices averaged; submitted adder cannot exceed calculated maximum and negative mean is floored.')
add('seed.O13.v1',[59,72,73],'Earlier correct version retains three-forecast averaging, maximum allowable adder and zero floor.')
add('kimi.O6.v3',[59,73],'Three forecast-specific shadow prices averaged with zero floor.')
add('gemini.O5.v3',59,'Three forward LMP/fuel forecast opportunity costs averaged.')
add('deepseek.O4.v3',59,'Three forecast-specific shadow prices averaged.')
add('deepseek.O4.v1',59,'Earlier correct objective explicitly retains the IMM three-forward-forecast average.')
add('claude.O2.v2',[59,73],'Earlier correct objective explicitly averages three shadow prices and applies zero floor.')
add('claude.E20.v3',[64,65],'Both runtime branches and alternative first-/two-hour tests explicit; margin parameters are per-MWh and output is EcoMax, so startup/EcoMax normalization is consistent.')
for unit in ['grok.E3.v3','grok.E3.v2']:
    add(unit,[64,65,66],'Both commitment runtime branches and continuation-hour one-/two-hour net-revenue test explicitly generated.')
add('claude.E21.v3',66,'Beyond-minimum-runtime continuation tests one hour or that hour plus next; no new startup cost.')
add('claude.E22.v3',54,'Adjacent blocks at least twice MRT are split without charging another startup.')
add('claude.E23.v3',53,'Incremental-hour extension requires greater value than another block and is capped at twice MRT.')
bundle(['claude.E23.v3','claude.E22.v3'],84,'Minimum-runtime block construction with incremental-hour exception and adjacent split startup treatment.')
bundle(['grok.E2.v3','grok.E3.v3'],84,'Contiguous runtime-constrained blocks, incremental extension and no extra startup for attached hours explicitly combined.')
bundle(['grok.E2.v3','grok.E3.v2'],84,'Same block construction and startup treatment in earlier correct normalized-margin version.')
bundle(['claude.E24.v3','claude.I1.v3'],[46,68],'Outage forces commitment to zero in all three scenarios, and output bound forces zero generation.')
bundle(['claude.I3.v3','claude.I1.v3'],68,'Planned outage commitment-zero rule plus output/commitment bound.')
group(33,[40,41],'Both zero-hub-price branches explicit: double zero gives one; nonzero bus gives excluded null.')
bundle(['claude.E25.v3','claude.E26.v3'],[42,74],'Peak/off-peak monthly averaging combined with explicit excluded-null observation rule.')
bundle(['grok.E9.v3','grok.E10.v3'],[42,74],'Peak/off-peak monthly averaging plus explicit null-exclusion rule.')
add('kimi.I11.v3',[41,42,74],'Generated basis rule excludes hub-zero/bus-nonzero ratios and averages only retained peak/off-peak observations; no double-zero branch inferred.')
add('claude.I30.v3',75,'All three historical mappings preserve peak/off-peak and align weekends/holidays.')
add('grok.I8.v3',75,'Three historical years mapped preserving peak/off-peak, holidays and weekends.')
add('claude.E28.v3',[44,50],'Dual-fuel weighted delivered price stated separately for long- and short-term branches.')
add('claude.I16.v3',43,'Generated description defines daily volatility as daily historical delivered fuel price over its monthly average; original symbol definition gives ratio.')
group(38,48,'Short-term ordinary fuel price equals day-ahead fuel price plus delivery adder.')
add('claude.E30.v3',49,'Missing short-term fuel price uses previous available value.')
add('claude.E31.v3',[45,52],'Both historical opportunity-cost calculations keep startup separate from hourly unit operating costs.')
add('claude.E34.v3',59,'Three IMM forecast opportunity costs averaged.')
group(42,[62,87],'Missing up-to-date emissions/run-hours/starts prevents calculating and including opportunity cost.')
group(71,[62,87],'Opportunity-cost inclusion conditional on current required cumulative data.')
add('claude.E37.v3',[60,61],'Routine/requested current data required; inadequate temporal detail triggers generation-history times heat/emission-rate estimate.')
add('grok.I5.v3',60,'Required current emissions/hours/starts must be provided.')
add('claude.I14.v3',83,'Storage efficiency strictly positive and at most one.')
bundle(['claude.I1.v3','claude.I2.v3'],69,'Both economic output limits linked to commitment.')
group(53,69,'Output satisfies economic minimum/maximum while online and zero offline.',exclude=['claude.I1.v3','claude.I2.v3','claude.I20.v3','gemini.I2.v3','qwen.I1.v3','deepseek.I1.v3','kimi.I1.v3'])
group(55,85,'Startup requires at least the resource-specific consecutive minimum runtime; reference applies this for MRT greater than one.')
add('kimi.E2.v3',85,'Consecutive minimum-runtime constraint with explicit horizon indexing.')
bundle(['claude.I6.v3','claude.I7.v3'],86,'Daily start limit and rolling seven-day weekly limit jointly cover both constraints.')
for unit in ['gemini.E6.v3','deepseek.I8.v3','kimi.E4.v3']:
    add(unit,86,'Description explicitly imposes both applicable daily and weekly start limits; formula is period-indexed shorthand.')
bundle(['claude.I8.v3','claude.I9.v3','claude.I10.v3','claude.I6.v3','claude.I7.v3'],70,'Separate run-hours, emissions, heat/fuel and starts limits cover all applicable limitation categories.')
add('claude.I11.v3',76,'Dual-fuel weights nonnegative and sum to one.')
add('grok.I4.v3',57,'Optimization period follows permit, OEM/insurer or PJM/MMU-approved fuel-supply period.')
add('grok.I1.v3',72,'Every submitted cost component, including opportunity cost, cannot exceed its computed allowed value.')
group(87,72,'Submitted opportunity-cost adder cannot exceed computed maximum.')
uncertain([47,55],['claude'],'Original OC_s parameter floors each scenario before averaging, whereas reference floors only the final three-year mean. E18/E19 and E17 do not unambiguously remove this difference.')
uncertain([3],['claude','grok','seed'],'GPT reference mixes total-dollar energy margin with startup/EcoMax; annotations propose normalization but generated record does not establish it. Do not substitute the corrected source formula.')
uncertain([4],['claude','grok','qwen','deepseek','kimi','seed'],'Charging cost/efficiency appears in candidates but complete reference additionally specifies forward/contract pricing, delivery and volatility policy; no complete same-model bundle confirmed.')
uncertain([31],['kimi','deepseek'],'Generated loss denominator is one unit-level Q_reg with no hourly index, while reference uses each accepted hour offer. Need explicit constant-offer assumption or corrected denominator before full match.')
uncertain([32],['deepseek'],'Generated text says last 168 consecutive hours with accepted offers; unclear whether this means last 168 accepted observations or a contiguous natural-time window.')
uncertain([47,55],['grok'],'Lowest-block average output does not identify whether it applies to long-term, short-term or both; do not infer method scope solely from shared human reason.')
uncertain([51],['claude'],'Description applies daily delivery adjustment after weighted/scaled fuel cost but formula multiplies delivery by volatility; same full-record inconsistency prevents unqualified match.')
uncertain([77],['claude'],'Description says constant contractual fuel and no volatility; formula adds separate delivery charge not present in reference contracted-price definition. Need confirmation whether reference price already includes delivery.')
RESULT['reviewed_documents'].append(DOC)
RESULT['review_notes'].append('M15 part2: all 87 reference records and all 112 groups of correct non-GPT outputs read with generated formulas/calculation methods. Earlier corrected versions explicitly considered. Gemini C_nl acquired renewable/storage-zero definition only in round 2, so that parameter-dependent match is round-limited. Other parameter changes (Kimi charging-sign scope, Seed heat-rate applicability, Qwen ramp removal and Gemini fixed/variable typing) were inspected; no unsupported full-round reuse is made on those fields. GPT has no non-reference unique human-yes content versions in these four documents.')

# Explicit cross-document decisions; no automatic propagation by lexical score.
for r in [43,44,53]:
    cross(f'pjm_m10_clean::R{r:03d}',['pjm_m11_clean_part2::claude.E17.v3'],'Complete SR/NSR/Secondary product-to-service hierarchy, including all three nested service quantities.')
cross('pjm_m10_clean::R040',['pjm_m11_clean_part2::grok.E5.v3'],'Synchronized product explicitly requires synchronized equipment and full conversion within ten minutes.')
for r in [45,54]:
    cross(f'pjm_m10_clean::R{r:03d}',['pjm_m11_clean_part1::seed.E7.v3'],'Regulation eligibility explicitly confined to resources electrically within PJM RTO.')
for r in [14,15,75]:
    cross(f'pjm_m12_clean::R{r:03d}',['pjm_m11_clean_part1::gemini.E1.v3','pjm_m11_clean_part1::gemini.E2.v3'],'Upper and lower Regulation limits both include the full cleared Regulation quantity; together give symmetric headroom/footroom and range at least twice the award.')
cross('pjm_m12_clean::R075',['pjm_m11_clean_part1::kimi.I5.v3'],'Minimum of upper and lower economic headroom is algebraically equivalent to the two symmetric setpoint inequalities.')
for unit in ['grok.E6.v3','qwen.E3.v3']:
    cross('pjm_m12_clean::R078',[f'pjm_m11_clean_part1::{unit}'],'AGC governor/control, receiving/responding to dispatch signals and PJM MW telemetry are explicit continuing qualification prerequisites.')
RESULT['reference_equivalence_groups'].append({'members':['pjm_m11_clean_part1::R054','pjm_m12_clean::R026','pjm_m12_clean::R045'],'reason':'Same Regulation eligibility threshold on historic performance: at least 40 percent, with disqualification below 40 percent.'})
for unit in ['claude.E38.v3','grok.E12.v3','deepseek.E15.v3','kimi.E7.v3','seed.E16.v3']:
    cross('pjm_m15_clean_part1::R019',[f'pjm_m15_clean_part2::{unit}'],'Generator incremental cost curve is explicitly nondecreasing across successive blocks/output levels.')
for unit in ['claude.E5.v3','gemini.E1.v3','qwen.I1.v3','deepseek.E2.v3','seed.I1.v3']:
    cross('pjm_m15_clean_part2::R069',[f'pjm_m15_clean_part1::{unit}'],'Both economic output limits multiplied by unit online status; same physical dispatch constraint across cost-development sections.')
for unit in ['claude.I9.v3','grok.I4.v3','qwen.I4.v3','seed.I3.v3']:
    cross('pjm_m15_clean_part2::R085',[f'pjm_m11_clean_part1::{unit}'],'Same consecutive minimum-run obligation following a unit startup.')
RESULT['review_notes'].append('Cross-document pass: complete M11 rules add M10 hierarchy/boundary and M12 symmetric-Regulation/qualification matches; M15 sections share dispatch/cost-curve rules. Generic capacity expressions containing only synchronized reserve were not promoted to references requiring all reserve products plus ramp/communicated-limit feasibility. M11 part2 original parameter changes were inspected: ramp indexing/type changes, Grok NSR eligibility repair, Seed offered-MW/time scope and penalty definitions, Qwen zero NSR/Secondary prices. Existing confirmed matches rely on their explicit generated rules rather than overwritten parameter annotations.')

# Candidate-level ambiguities with another unambiguous covering alternative do
# not make the whole reference/model result unresolved. Keep their evidence in
# notes, and retain only reference/model pairs lacking any confirmed alternative.
RESULT['rejected_candidates']=[]
def reject(doc,refs,model,reason,unit=None):
    if isinstance(refs,int):refs=[refs]
    ids={f'{doc}::R{r:03d}' for r in refs}
    kept=[]
    for m in RESULT['matches']:
        applies=m['reference'] in ids and m['model']==model
        if unit is not None:applies=applies and m['alternatives']==[[f'{doc}::{unit}']]
        if applies:RESULT['rejected_candidates'].append({**m,'rejection_reason':reason})
        else:kept.append(m)
    RESULT['matches']=kept

reject('pjm_m11_clean_part1',60,'claude','Priority/mutual exclusion alone omits the reference shared-capacity expression.')
reject('pjm_m11_clean_part1',60,'deepseek','Priority/mutual exclusion alone omits the reference shared-capacity expression.')
reject('pjm_m11_clean_part1',60,'kimi','Priority/mutual exclusion alone omits the reference shared-capacity expression.')
reject('pjm_m11_clean_part1',[71,121],'claude','Target limits performance-weighted effective MW, whereas reference limits assigned ELR MW; no equivalence of these quantities established.')
reject('pjm_m11_clean_part1',21,'kimi','Target mixes minimum-run/minimum-down with an OR and does not preserve distinct generation versus ELR eligibility branches.')
reject('pjm_m11_clean_part1',61,'kimi','Cost bound alone does not state submitted-parameter validation and rejection process.')
for model in ['claude','grok','qwen','deepseek','kimi']:
    reject('pjm_m11_clean_part1',65,model,'Standalone cap candidate lacks some combination of nonnegativity and optional-offer branch; full bundles, where available, replace it.')
reject('pjm_m11_clean_part1',[67,118],'kimi','Target gives only an upper bound, with no parameter definition setting final offer exactly to the lesser submitted value.')
reject('pjm_m11_clean_part1',26,'deepseek','Generated ATM rule omits the explicit no-previous-dispatch fallback ATM=SE.')
reject('pjm_m11_clean_part1',[76,113],'deepseek','Generated effective-MW calculation uses interval performance; reference explicitly uses historic performance.')
reject('pjm_m11_clean_part1',64,'grok','Target gives the no-parameters twelve-dollar cap but omits individual missing-parameter default-to-zero requirement.')
reject('pjm_m11_clean_part1',69,'claude','Bounds being inside economic limits alone do not establish the full most-restrictive intersection rule.','claude.I19.v3')
reject('pjm_m11_clean_part1',69,'grok','Separate physical/regulation bounds do not establish exact most-restrictive intersection.','grok.I2.v3')
reject('pjm_m11_clean_part1',107,'grok','Joint capacity expression requires a companion explicit ramp rule.','grok.I9.v3')
reject('pjm_m11_clean_part1',117,'deepseek','Price cap/screening output requires companion LPC pricing-use statement.','deepseek.E10.v3')
select('pjm_m11_clean_part1')
bundle(['claude.E6.v3','claude.E7.v3','claude.I31.v3'],65,'Nonnegative prices, price-offer cap and permitted missing-price-offer fallback jointly show optional bounded price offer.')
bundle(['grok.E2.v3','grok.E10.v3'],65,'Nonnegative capped price offer plus explicit absence/fallback branch.')
bundle(['grok.E2.v3','grok.E10.v1'],65,'Same optional capped price offer in the earlier correct TPS version.')
bundle(['grok.I9.v3','grok.I3.v3'],107,'Total energy/Regulation/reserve capacity and explicit up/down ramp feasibility jointly stated.')
add('grok.I9.v3',60,'Complete shared energy/ancillary capacity inequality with explicit Regulation-over-reserve priority.')
bundle(['deepseek.E10.v3','deepseek.O7.v3'],117,'Reasonableness-screened capped composite offer is explicitly used in LPC price formation.')
bundle(['deepseek.E10.v3','deepseek.O7.v2'],117,'Earlier corrected composite-cost output likewise states LPC pricing use.')
reject('pjm_m11_clean_part2',54,'claude','Partial-energy hydro maximum bound omits mandatory self-scheduled reserve and EcoMax adjustment condition.','claude.E8.v3')
reject('pjm_m11_clean_part2',54,'kimi','Candidate is only pumped storage and omits ordinary hydro and mandatory self-schedule/updated-EcoMax conditions.','kimi.E20.v3')
reject('pjm_m11_clean_part2',64,'kimi','NSR and Secondary caps are stated only during shortages; reference applies general maximum clearing-price bounds.')
reject('pjm_m11_clean_part2',67,'claude','Detailed suspension branches omit no-assignment/default and missing-DA-price fallback cases required by the general reference.')
reject('pjm_m11_clean_part2',106,'claude','Explicit zero-price branches do not cover every product/assignment branch where the reference requires zero.')
reject('pjm_m11_clean_part2',107,'claude','Formula uses current affected hour h±1 while text refers to the hours adjacent to the entire suspension; no explicit boundary-index interpretation resolves this.')
select('pjm_m11_clean_part2')
bundle(['grok.O1.v3','grok.O2.v3','grok.O3.v3'],60,'Each product objective explicitly enumerates the corresponding services; together preserve full three-level hierarchy.')
for r in [43,44,53]:
    cross(f'pjm_m10_clean::R{r:03d}',['pjm_m11_clean_part2::grok.O1.v3','pjm_m11_clean_part2::grok.O2.v3','pjm_m11_clean_part2::grok.O3.v3'],'Three product objectives explicitly enumerate full corresponding service hierarchy and price components.')
uncertain([107],['claude'],'Suspension-average formula indexes current h±1 although description refers to pre/post-suspension boundary hours; a boundary-index interpretation is not explicit.')

# Keep clear scope/condition omissions as rejected examples, not ambiguities.
filtered=[]
for item in RESULT['unresolved']:
    if item['document']=='pjm_m11_clean_part1' and item['references'][0] in [f'pjm_m11_clean_part1::R{r:03d}' for r in [4,5,7]] and item['models']==['gemini','kimi']:
        RESULT['rejected_candidates'].append({**item,'models':['gemini'],'rejection_reason':'Historic performance is explicitly different from the interval settlement score.'})
        item={**item,'models':['kimi'],'reason':'Generated score has only a resource index and is reused for historic eligibility; interval settlement versus historic scope is not unambiguously identified.'}
    if item['document']=='pjm_m15_clean_part2' and item['references']==['pjm_m15_clean_part2::R004']:
        RESULT['rejected_candidates'].append({**item,'rejection_reason':'Known incomplete coverage: forward/contract pricing, delivery and volatility conditions are absent from a complete matching bundle.'})
        continue
    if item['document']=='pjm_m15_clean_part1' and item['references']==['pjm_m15_clean_part1::R076']:
        item={**item,'models':['claude','gemini','kimi','seed']}
    filtered.append(item)
RESULT['unresolved']=filtered
RESULT['review_notes'].append('Final M11 formula audit removed incomplete matches: missing ATM fallback, historic/interval score mismatch, branch-specific eligibility, standalone optional-price caps, incomplete hydro self-schedule and suspension cases. Rejected alternatives are retained with concrete reasons. The parameter definition of Claude Final Offer explicitly supplies its exact lesser-offer equality, so its otherwise inequality-form TPS rule is supported. Clear omissions are distinguished from genuine formula/scope ambiguities.')
positive_pairs={(m['reference'],m['model']) for m in RESULT['matches']}
remaining=[]
for item in RESULT['unresolved']:
    for ref in item['references']:
        models=[m for m in item['models'] if (ref,m) not in positive_pairs]
        if models:remaining.append({**item,'references':[ref],'models':models})
RESULT['unresolved']=remaining

if __name__=='__main__':
    (BASE/'pjm_review.json').write_text(json.dumps(RESULT,ensure_ascii=False,indent=2))
    print('matches',len(RESULT['matches']),'equivalence groups',len(RESULT['reference_equivalence_groups']))
