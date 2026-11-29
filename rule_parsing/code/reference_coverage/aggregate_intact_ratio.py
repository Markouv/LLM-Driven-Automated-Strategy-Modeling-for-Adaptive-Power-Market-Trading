"""Raw human-yes counts divided by the fixed intact-record third-round union.

No semantic coverage numerator is used. Original JSONs are read, not modified.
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
import re
Path = _workspace.WorkspacePath
from collections import Counter
from prepare import flatten, signature, MODELS, SECTIONS

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
MARKETS = ['ner', 'pjm', 'shanxi']


def original_counts():
    text = (ROOT / '规则解析三轮结果.md').read_text()
    paths = list(dict.fromkeys(s for s in re.findall(r'<(/[^>]+\.json)>', text)
                              if s.endswith('_mathematical_model.json')))
    assert len(paths) == 39
    counts, yes, documents = Counter(), {}, set()
    for name in paths:
        path = Path(name)
        rnd = path.parent.name.count('_refine_eval') + 1
        doc = re.sub(r'_\d{8}(?:_refine_eval)*$', '', path.parent.name.removeprefix('result_'))
        market = doc.split('_')[0]
        assert rnd in (1, 2, 3) and market in MARKETS
        assert (doc, rnd) not in documents
        documents.add((doc, rnd))
        data = json.loads(path.read_text())
        for model in MODELS:
            for section in SECTIONS:
                for pos, rec in flatten(data.get(model, {}).get(section, [])):
                    label = rec.get('check_label', 'unmatched')
                    counts[(market, model, rnd, label)] += 1
                    if label == 'yes':
                        key = (str(path), model, section, str(pos))
                        assert key not in yes, key
                        yes[key] = {'record': rec, 'market': market, 'round': rnd}
    assert len({d for d, _ in documents}) == 13
    return counts, yes, paths


def aggregate(write=True):
    counts, raw_yes, paths = original_counts()
    src = json.loads((OUT / 'source_instances.json').read_text())
    units = src['units']
    observed = set()
    for uid, unit in units.items():
        for inst in unit['instances']:
            key = (inst['source'], unit['model'], inst['section'], str(inst['position']))
            assert key in raw_yes and key not in observed, (uid, key)
            observed.add(key)
            raw = raw_yes[key]
            assert raw['round'] == inst['round'] and raw['market'] == unit['market']
            assert inst['check_label'] == raw['record']['check_label'] == 'yes'
            assert signature(unit['generated']) == signature(raw['record']), uid
            assert inst.get('check_reason', '') == raw['record'].get('check_reason', ''), uid
    assert observed == set(raw_yes)

    groups, summaries, review_status = [], {}, {}
    for market in MARKETS:
        review = json.loads((OUT / f'{market}_intact_review.json').read_text())
        assert review['market'] == market and review['reference_round'] == 3
        assert review['status'] == 'complete', (market, review['status'])
        assert not review.get('pending'), (market, review['pending'])
        if 'review_progress' in review:
            progress = review['review_progress']
            assert progress['base_groups_reviewed'] == progress['base_groups_total']
        expected = {u for u, x in units.items() if x['market'] == market
                    and any(i['round'] == 3 for i in x['instances'])}
        assigned, ids = set(), set()
        for g in review['groups']:
            assert g['id'] not in ids and g['units'] and g['summary'] and g['reason']
            ids.add(g['id'])
            assert len(g['units']) == len(set(g['units']))
            for u in g['units']:
                assert u in expected and u not in assigned, (market, g['id'], u)
                assigned.add(u)
            enriched = dict(g, market=market)
            enriched['raw_third_round_members'] = sum(
                sum(i['round'] == 3 for i in units[u]['instances']) for u in g['units'])
            enriched['models'] = [m for m in MODELS if any(units[u]['model'] == m for u in g['units'])]
            groups.append(enriched)
        assert assigned == expected, (market, len(assigned), len(expected))
        denom = len(review['groups'])
        assert denom > 0
        raw_third = sum(counts[(market, m, 3, 'yes')] for m in MODELS)
        assert sum(g['raw_third_round_members'] for g in groups if g['market'] == market) == raw_third
        rows = []
        for model in MODELS:
            rows.append({'model': model, 'rounds': [{
                'round': rnd, 'raw_yes': counts[(market, model, rnd, 'yes')],
                'denominator': denom,
                'ratio_pct': counts[(market, model, rnd, 'yes')] / denom * 100,
                'raw_no': counts[(market, model, rnd, 'no')],
                'unmatched': counts[(market, model, rnd, 'unmatched')]
            } for rnd in (1, 2, 3)]})
        summaries[market] = {
            'denominator': denom, 'raw_third_round_yes': raw_third,
            'third_round_content_versions': len(expected), 'models': rows,
            'gpt_third_round_reaches_90': counts[(market, 'gpt', 3, 'yes')] / denom >= .9
        }
        review_status[market] = {k: review[k] for k in
            ('status', 'review_notes', 'review_decisions', 'review_progress') if k in review}

    result = {
        'metric': 'correct_parsing_count_ratio', 'metric_zh': '正确解析数量比',
        'definition': 'Raw check_label=yes record count / eight-model third-round intact-record deduplicated union count × 100%.',
        'reference_round': 3, 'sections': list(SECTIONS),
        'models': MODELS, 'markets': MARKETS, 'source_files': paths,
        'verified_raw_yes_instances': len(raw_yes),
        'summary': summaries, 'review_status': review_status, 'groups': groups,
        'units': units, 'rule_texts': src['rule_texts'],
        'interpretation': [
            'The numerator retains original multiplicity and does not require matching a denominator group.',
            'The denominator retains whole generated records; no compound record is split into new records.',
            'Equivalent complete source-rule scopes are merged; formula input expansions alone do not add a scope.',
            'This is not coverage or recall and can exceed 100%; values are never capped.',
            'Original correctness labels were supplied by the user; grouping is assistant-reviewed, not new independent human annotation.',
            'Previous reports and original source files are preserved.'
        ]
    }
    if write:
        (OUT / 'intact_ratio_audit.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
        brief = {k: v for k, v in result.items() if k not in ('groups', 'units', 'rule_texts')}
        (OUT / 'intact_ratio_summary.json').write_text(json.dumps(brief, ensure_ascii=False, indent=2) + '\n')
    return result


if __name__ == '__main__':
    r = aggregate()
    print(json.dumps({'raw_yes_verified': r['verified_raw_yes_instances'],
                     'summary': r['summary']}, ensure_ascii=False, indent=2))
