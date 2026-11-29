"""Check original counts, one-group membership, all 72 cells and HTML controls."""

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
import subprocess
Path = _workspace.WorkspacePath
from aggregate_intact_ratio import aggregate

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
EXPECTED = {
    'ner': [[281,287,287],[213,217,219],[23,26,27],[46,60,62],
            [19,27,27],[69,86,88],[74,86,89],[56,67,74]],
    'pjm': [[564,579,579],[474,492,499],[72,93,100],[153,174,178],
            [104,122,131],[158,195,208],[153,168,183],[175,204,217]],
    'shanxi': [[304,308,308],[183,203,204],[70,82,89],[113,126,130],
               [56,71,77],[119,125,131],[90,111,120],[108,117,120]]
}


def main():
    result = aggregate(write=False)
    saved = json.loads((OUT / 'intact_ratio_audit.json').read_text())
    assert result == saved, 'Saved audit is stale.'
    page = (OUT / 'intact_ratio_report.html').read_text()
    displayed = re.findall(r'(\d+\.\d+)% <small>\((\d+)/(\d+)\)</small>', page)
    expected_cells = []
    for market, stat in result['summary'].items():
        for i, row in enumerate(stat['models']):
            assert [v['raw_yes'] for v in row['rounds']] == EXPECTED[market][i]
            for v in row['rounds']:
                expected_cells.append((f'{v["ratio_pct"]:.2f}', str(v['raw_yes']), str(v['denominator'])))
    assert len(displayed) == 72 and displayed == expected_cells
    assert result['verified_raw_yes_instances'] == 11850
    # Execute the actual page script with a minimal DOM; exercise all filters.
    js = r'''
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const page=fs.readFileSync(process.argv[2],'utf8');
const payload=page.match(/<script type="application\/json" id="data">([\s\S]*?)<\/script>/)[1];
const source=page.match(/<\/script><script>([\s\S]*?)<\/script>/)[1];
const values={market:'ner',view:'groups',model:'all',round:'3',query:''};
const el={};for(const id of ['data','market','view','model','round','query','count','items','prev','next'])el[id]={value:values[id]||'',textContent:id==='data'?payload:'',innerHTML:'',disabled:false,addEventListener(){}};
const context={document:{getElementById:id=>el[id]},assert};vm.createContext(context);vm.runInContext(source,context);
vm.runInContext(`
let cases=0;
for(const market of ['ner','pjm','shanxi'])for(const model of ['all',...Object.keys(D.names)]){
 $('market').value=market;$('model').value=model;$('query').value='';$('view').value='groups';render();
 assert.equal(selectedRows().length,D.groups.filter(g=>g.market===market&&(model==='all'||g.models.includes(model))).length);assert($('round').disabled);cases++;
 for(const rnd of ['1','2','3']){
  $('view').value='raw';$('round').value=rnd;render();
  const expected=Object.values(D.units).filter(u=>u.market===market&&(model==='all'||u.model===model)).reduce((n,u)=>n+u.instances.filter(i=>i.round===Number(rnd)).length,0);
  assert.equal(selectedRows().length,expected);assert(!$('round').disabled);cases++;
 }
}
$('market').value='pjm';$('model').value='all';$('view').value='groups';$('query').value='';page=0;render();const first=$('items').innerHTML;$('next').onclick();assert.notEqual(first,$('items').innerHTML);$('prev').onclick();assert.equal(first,$('items').innerHTML);
const sample=D.groups.find(g=>g.market==='pjm');$('query').value=sample.id;page=0;render();assert(selectedRows().some(g=>g.id===sample.id));
$('query').value='unfindable_unique_query_743681';render();assert.equal(selectedRows().length,0);assert($('prev').disabled&&$('next').disabled);
assert.equal(esc('<script>'), '&lt;script&gt;');
globalThis.checkedCases=cases;
`,context);
process.stdout.write('HTML filter cases: '+context.checkedCases+'; pagination/search/escaping passed.\n');
'''
    completed = subprocess.run(['node', '-', str(OUT / 'intact_ratio_report.html')],
                               input=js, text=True, capture_output=True, check=True)
    print(completed.stdout.strip())
    print('Verified 11,850 original yes instances, all third-round records in exactly one group, and 72 report cells.')
    print('Fixed denominators:', {m: s['denominator'] for m, s in result['summary'].items()})


if __name__ == '__main__':
    main()
