"""Count reviewed source-rule matches against every raw GPT round-3 yes row.

No semantic deduplication, similarity threshold, label imputation, or target-rate
adjustment is performed. A reference row contributes at most once per model/round.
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

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
MODELS = ['gpt','claude','gemini','grok','qwen','deepseek','kimi','seed']
REVIEW_FILES = ['ner_source_review.json','parent_source_review.json']
EXPECTED = {'ner':287,'pjm':579,'shanxi':308}

def aggregate(write=True, allow_incomplete=False):
    src=json.loads((OUT/'source_instances.json').read_text())
    refs,units=src['references'],src['units']
    ev=defaultdict(dict)
    reviews=[]
    for name in REVIEW_FILES:
        review=json.loads((OUT/name).read_text())
        if not allow_incomplete:
            assert review.get('status')=='complete',(name,'review not complete')
        reviews.append((name,review))
    reviewed={d for _,r in reviews for d in r.get('reviewed_documents',[])}
    if not allow_incomplete:
        assert reviewed==set(src['rule_texts']),('documents not reviewed',set(src['rule_texts'])-reviewed)
    def put(rid,model,rnd,uids,reason,origin):
        key=tuple(sorted(set(uids)))
        ev[(rid,model,rnd)][key]={'units':list(key),'reason':reason,'review_file':origin}
    for rid,ref in refs.items():
        u=units[ref['unit']]
        assert u['model']=='gpt'
        assert any(i['round']==3 and i['check_label']=='yes' for i in u['instances'])
        for rnd in {i['round'] for i in u['instances']}:
            put(rid,'gpt',rnd,[ref['unit']],
                '同一生成正文，且对应轮次的原始人工标签为yes。','identical_generated_content')
    count=0
    for name,review in reviews:
        for match in review['matches']:
            rid,model=match['reference'],match['model']
            assert rid in refs and model in MODELS,(name,match)
            rounds=set(match.get('valid_rounds',[1,2,3]))
            assert rounds<={1,2,3}
            for alternative in match['alternatives']:
                assert alternative
                valid=rounds.copy()
                for uid in alternative:
                    assert uid in units,(name,uid)
                    u=units[uid]
                    assert u['model']==model and u['market']==refs[rid]['market'],(name,rid,uid)
                    assert all(i['check_label']=='yes' for i in u['instances'])
                    valid&={i['round'] for i in u['instances']}
                specific=next((x.get('source_rules',[]) for x in match.get('source_evidence',[])
                    if set(x['units'])==set(alternative)),[])
                reason='；'.join(specific) if specific else match['reason']
                for rnd in valid:
                    put(rid,model,rnd,alternative,reason,name)
            count+=1
    # Reviewed aliases only share witnesses. Every original reference is still
    # individually counted below, including all members of an alias component.
    parent={rid:rid for rid in refs}
    def root(rid):
        while parent[rid]!=rid:
            parent[rid]=parent[parent[rid]]
            rid=parent[rid]
        return rid
    aliases=[]
    rejected=[]
    for name,review in reviews:
        rejected.extend(review.get('rejected_source_matches',[]))
        for group in review.get('source_rule_aliases',[]):
            members=group['members']
            assert len(members)>1 and all(r in refs for r in members)
            assert len({refs[r]['market'] for r in members})==1
            for rid in members[1:]:parent[root(rid)]=root(members[0])
            aliases.append(dict(group,review_file=name))
    components=defaultdict(list)
    for rid in refs:components[root(rid)].append(rid)
    for members in components.values():
        if len(members)<2:continue
        for model in MODELS:
            for rnd in [1,2,3]:
                combined={}
                for rid in members:
                    for key,e in ev[(rid,model,rnd)].items():
                        combined[key]=dict(e,matched_via_reference=rid)
                for rid in members:
                    for key,e in combined.items():
                        if key not in ev[(rid,model,rnd)]:
                            ev[(rid,model,rnd)][key]=dict(e,reason='经审查为同一原文规则的参照记录之间沿用对应；各参照仍分别计数。 '+e['reason'])
    # Remove redundant larger bundles if an independently reviewed subset already
    # suffices. This changes evidence display only, never a coverage boolean.
    for key,vals in ev.items():
        redundant=[a for a in vals if any(set(b)<set(a) for b in vals)]
        for a in redundant:del vals[a]
    summary={}
    detail=[]
    for market,denom in EXPECTED.items():
        rids=sorted(r for r,v in refs.items() if v['market']==market)
        assert len(rids)==denom,(market,len(rids))
        rows=[]
        for model in MODELS:
            rounds=[]
            for rnd in [1,2,3]:
                covered=sum(bool(ev[(r,model,rnd)]) for r in rids)
                rounds.append({'round':rnd,'covered':covered,'reference_count':denom,
                               'coverage_pct':round(100*covered/denom,6)})
            rows.append({'model':model,'rounds':rounds})
        assert rows[0]['rounds'][2]['covered']==denom
        summary[market]={'raw_reference_count':denom,'reference_count':denom,'models':rows}
        for rid in rids:
            detail.append({'reference':rid,'market':market,'reference_unit':refs[rid]['unit'],
              'coverage':{m:{str(rnd):{'confirmed':bool(ev[(rid,m,rnd)]),
                'evidence':list(ev[(rid,m,rnd)].values())} for rnd in [1,2,3]} for m in MODELS}})
    result={'metric':'GPT-round-3-relative correct source-rule coverage, without deduplication',
      'analysis_status':'complete' if not allow_incomplete else 'provisional',
      'source_correctness':'User-provided independent human check_label=yes; preserved without reclassification',
      'source_matching':'Assistant-reviewed correspondence to specific original rules; not independently human-validated matching',
      'reference_unit':'Every original GPT round-3 human-yes rule record, including duplicates',
      'matching_policy':'Correct parsing of the same specific source rule suffices; no full-GPT-expression requirement; one output may cover multiple corresponding reference rows. A chapter citation alone does not suffice.',
      'summary':summary,'review_status':{n:{'status':r.get('status'),
          'reviewed_documents':r.get('reviewed_documents',[]),'review_notes':r.get('review_notes',[])} for n,r in reviews},
      'source_rule_aliases':aliases,'rejected_source_matches':rejected,
      'pending_matches':[dict(x,review_file=n) for n,r in reviews for x in r.get('pending',[])],
      'match_annotation_count':count,'references':detail}
    if write:
        assert not allow_incomplete,'Never publish provisional report'
        (OUT/'source_coverage_audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
        (OUT/'source_coverage_summary.json').write_text(json.dumps({k:v for k,v in result.items() if k!='references'},ensure_ascii=False,indent=2))
    return result

if __name__=='__main__':
    r=aggregate()
    for market,s in r['summary'].items():
        print(market,'fixed raw reference',s['reference_count'])
        for row in s['models']:
            print(row['model'],' | '.join(f'{v["coverage_pct"]:.2f}% ({v["covered"]}/{v["reference_count"]})' for v in row['rounds']))
