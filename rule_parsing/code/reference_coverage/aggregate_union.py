"""Fixed eight-model, third-round, deduplicated source-rule union benchmark.

Independent source provisions are defined in the three reviewed atom registries.
The aggregator never infers equivalence from shared outputs or similarity scores:
a composite output can witness several atoms without merging them.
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

import json
from collections import defaultdict
Path = _workspace.WorkspacePath

OUT=_workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
MODELS=['gpt','claude','gemini','grok','qwen','deepseek','kimi','seed']
MARKETS=['ner','pjm','shanxi']

def aggregate(write=True,allow_incomplete=False):
    source=json.loads((OUT/'source_instances.json').read_text())
    units=source['units']
    atoms=[]
    outside=[]
    statuses={}
    issues=[]
    total_seen=set()
    raw_counts={}
    assigned=defaultdict(set)
    for market in MARKETS:
        path=OUT/f'{market}_union_review.json'
        review=json.loads(path.read_text())
        assert review['market']==market
        if not allow_incomplete:assert review['status']=='complete',(market,review.get('status'))
        expected_docs={d for d in source['rule_texts'] if d.startswith(market+'_')}
        if not allow_incomplete:
            assert set(review['reviewed_documents'])==expected_docs,(market,'incomplete document review')
        statuses[market]={'status':review['status'],'reviewed_documents':review['reviewed_documents'],
                         'review_notes':review.get('review_notes',[])}
        issues.extend(dict(x,market=market) for x in review.get('pending',[]))
        eligible={uid for uid,u in units.items() if u['market']==market}
        third={uid for uid in eligible if any(i['round']==3 for i in units[uid]['instances'])}
        raw_counts[market]={str(rnd):{m:sum(i['round']==rnd for uid in eligible
            if units[uid]['model']==m for i in units[uid]['instances']) for m in MODELS} for rnd in [1,2,3]}
        for atom in review['atoms']:
            aid=atom['id']
            assert aid not in total_seen,('duplicate atom ID',aid)
            total_seen.add(aid)
            assert atom['statement'].strip() and atom['anchors'],aid
            for anchor in atom['anchors']:
                assert anchor['document'] in expected_docs,(aid,anchor)
                assert anchor.get('clause') or anchor.get('note'),(aid,'missing source anchor')
            evidence=defaultdict(dict)
            third_contributors=set()
            for item in atom['evidence']:
                uid=item['unit']
                assert uid in eligible,(aid,uid,'not a correct output of this market')
                u=units[uid]
                yes_rounds={i['round'] for i in u['instances']}
                rounds=set(item.get('rounds',yes_rounds))
                assert rounds and rounds<=yes_rounds,(aid,uid,rounds,yes_rounds)
                assert all(i['check_label']=='yes' for i in u['instances'])
                for rnd in rounds:
                    evidence[(u['model'],rnd)][uid]={'unit':uid,'reason':item.get('reason','同一具体原文规则的人工正确解析。')}
                    assigned[(market,rnd)].add(uid)
                if 3 in rounds:third_contributors.add(u['model'])
            assert atom['evidence'],(aid,'atom without witness')
            record={'id':aid,'market':market,'statement':atom['statement'],
                    'anchors':atom['anchors'],'reference_pool_member':bool(third_contributors),
                    'third_round_contributors':sorted(third_contributors,key=MODELS.index),
                    'coverage':{m:{str(rnd):{'confirmed':bool(evidence[(m,rnd)]),
                         'evidence':list(evidence[(m,rnd)].values())} for rnd in [1,2,3]} for m in MODELS}}
            if third_contributors:atoms.append(record)
            else:outside.append(record)
        missing=third-assigned[(market,3)]
        if not allow_incomplete:assert not missing,(market,'third-round correct outputs not atomized',sorted(missing))
        statuses[market]['unassigned_third_round_units']=sorted(missing)
        statuses[market]['unassigned_earlier_units']={str(rnd):sorted({uid for uid in eligible
             if any(i['round']==rnd for i in units[uid]['instances'])}-assigned[(market,rnd)]) for rnd in [1,2]}
        if not allow_incomplete:
            assert not any(statuses[market]['unassigned_earlier_units'].values()),(market,
                'earlier correct outputs not reviewed',statuses[market]['unassigned_earlier_units'])
    if not allow_incomplete:
        assert not issues,('unresolved atomization or matching decisions',issues)
    summary={}
    for market in MARKETS:
        pool=[a for a in atoms if a['market']==market]
        denom=len(pool)
        assert denom>0
        rows=[]
        for model in MODELS:
            rounds=[]
            for rnd in [1,2,3]:
                count=sum(a['coverage'][model][str(rnd)]['confirmed'] for a in pool)
                rounds.append({'round':rnd,'covered':count,'reference_count':denom,
                               'coverage_pct':round(100*count/denom,6)})
            rows.append({'model':model,'rounds':rounds})
        assert all(any(a['coverage'][m]['3']['confirmed'] for m in MODELS) for a in pool)
        summary[market]={'raw_third_round_correct_records':sum(raw_counts[market]['3'].values()),
            'reference_count':denom,'earlier_only_atom_count':sum(a['market']==market for a in outside),
            'models':rows}
    result={'metric':'Correct coverage of the deduplicated independent source-rule union of all eight models in round 3',
      'analysis_status':'provisional' if allow_incomplete else 'complete',
      'reference_round':3,'reference_models':MODELS,
      'correctness':'User-supplied independent human check_label=yes, unchanged',
      'atomization_and_matching':'Assistant-reviewed source-rule splitting, deduplication and correspondence; not independently human-validated matching',
      'scope':'Separate fixed reference union for ner, pjm and shanxi; all three rounds use that same market denominator',
      'counting_policy':'One binary hit per model/round/independent rule. Multiple outputs for one rule count once; one composite output may witness multiple explicitly expressed rules. Shared outputs do not merge independent rules.',
      'summary':summary,'raw_correct_record_counts':raw_counts,'review_status':statuses,
      'pending_matches':issues,'atoms':atoms,'earlier_only_atoms':outside}
    if write:
        assert not allow_incomplete
        (OUT/'union_coverage_audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
        (OUT/'union_coverage_summary.json').write_text(json.dumps({k:v for k,v in result.items() if k not in ['atoms','earlier_only_atoms']},ensure_ascii=False,indent=2))
    return result

if __name__=='__main__':
    result=aggregate()
    for market,s in result['summary'].items():
        print(market,'third-round records',s['raw_third_round_correct_records'],'unique independent rules',s['reference_count'])
        for row in s['models']:
            print(row['model'],' | '.join(f'{v["coverage_pct"]:.2f}% ({v["covered"]}/{v["reference_count"]})' for v in row['rounds']))
