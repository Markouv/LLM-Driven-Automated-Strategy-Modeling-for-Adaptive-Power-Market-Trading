"""Check provenance, fixed-pool arithmetic, report tables and browser filters."""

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

import json,re,subprocess,tempfile
from collections import Counter
Path = _workspace.WorkspacePath
from prepare import flatten,signature

B=_workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
def verify():
    source=json.loads((B/'source_instances.json').read_text())
    audit=json.loads((B/'union_coverage_audit.json').read_text())
    report=(B/'union_coverage_report.html').read_text()
    units=source['units'];cache={};sections={};original_counts=Counter()
    for uid,u in units.items():
        for inst in u['instances']:
            path=inst['source'];key=(path,u['model'],inst['section'])
            if path not in cache:cache[path]=json.loads(Path(path).read_text())
            if key not in sections:sections[key]=dict(flatten(cache[path][u['model']][inst['section']]))
            original=sections[key][inst['position']]
            assert original['check_label']=='yes',(uid,inst)
            assert signature(original)==signature(u['generated']),(uid,inst)
            assert original.get('check_reason','')==inst['check_reason'],(uid,inst)
            original_counts[inst['round']]+=1
    assert dict(original_counts)=={1:3677,2:4026,3:4147}
    assigned=set();positives=0
    for atom in audit['atoms']+audit['earlier_only_atoms']:
        any_third=False
        for model,byround in atom['coverage'].items():
            for rnd,result in byround.items():
                assert result['confirmed']==bool(result['evidence']),(atom['id'],model,rnd)
                if result['confirmed']:positives+=1
                for evidence in result['evidence']:
                    u=units[evidence['unit']]
                    assert u['market']==atom['market'] and u['model']==model
                    assert any(i['round']==int(rnd) and i['check_label']=='yes' for i in u['instances'])
                    assigned.add((evidence['unit'],int(rnd)))
                if rnd=='3' and result['confirmed']:any_third=True
        assert atom['reference_pool_member']==any_third
    assert assigned=={(uid,i['round']) for uid,u in units.items() for i in u['instances']}
    expected=[]
    for market,stats in audit['summary'].items():
        pool=[a for a in audit['atoms'] if a['market']==market]
        assert stats['reference_count']==len(pool)
        for row in stats['models']:
            for result in row['rounds']:
                hit=sum(bool(a['coverage'][row['model']][str(result['round'])]['evidence']) for a in pool)
                assert hit==result['covered']
                expected.append((f'{100*hit/len(pool):.2f}',str(hit),str(len(pool))))
    rendered=re.findall(r'<td>([0-9.]+)% <small>\((\d+)/(\d+)\)</small></td>',report)
    assert len(rendered)==72 and rendered==expected
    payload=re.search(r'<script type="application/json" id="data">(.*?)</script>',report,re.S).group(1)
    script=re.findall(r'<script>(.*?)</script>',report,re.S)[0]
    data=json.loads(payload)
    assert data['rows']==audit['atoms'] and data['outside']==audit['earlier_only_atoms']
    harness=r'''
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const data=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const source=fs.readFileSync(process.argv[3],'utf8');
const values={market:'ner',model:'gpt',round:'3',status:'all',pool:'reference',query:''};
const els={};for(const id of [...Object.keys(values),'data','count','items','prev','next'])
els[id]={value:values[id]??'',textContent:id==='data'?JSON.stringify(data):'',innerHTML:'',disabled:false,addEventListener(){}};
const ctx=vm.createContext({document:{getElementById(id){assert(els[id],id);return els[id]}}});
vm.runInContext(source,ctx);let combinations=0;
for(const pool of ['reference','outside'])for(const market of ['ner','pjm','shanxi'])for(const m of Object.keys(data.names))for(const r of ['1','2','3'])for(const status of ['all','yes','no']){
 Object.assign(els.pool,{value:pool});els.market.value=market;els.model.value=m;els.round.value=r;els.status.value=status;els.query.value='';
 vm.runInContext('page=0;render()',ctx);
 const expected=(pool==='reference'?data.rows:data.outside).filter(a=>a.market===market).filter(a=>status==='all'||a.coverage[m][r].confirmed===(status==='yes')).length;
 assert(els.count.textContent.startsWith(`共 ${expected} 条`),`${pool} ${market} ${m} ${r} ${status}: ${els.count.textContent}`);
 assert.strictEqual(els.next.disabled,expected<=15);assert.strictEqual(els.prev.disabled,true);
 if(expected>15){els.next.onclick();assert(els.count.textContent.includes('第 2 /'));assert.strictEqual(els.prev.disabled,false);els.prev.onclick();}
 combinations++;
}
els.pool.value='reference';els.market.value='ner';els.model.value='gpt';els.round.value='3';els.status.value='all';
els.query.value='__absent_rule_498576__';vm.runInContext('page=0;render()',ctx);assert(els.count.textContent.startsWith('共 0 条'));assert.strictEqual(els.items.innerHTML,'');
els.query.value=data.rows.find(a=>a.market==='ner').id;vm.runInContext('page=0;render()',ctx);assert(!els.count.textContent.startsWith('共 0 条'));
console.log(`Verified ${combinations} filter combinations, pagination and searches.`);
'''
    with tempfile.TemporaryDirectory(prefix='union-report-') as temp:
        p=Path(temp);(p/'data.json').write_text(payload);(p/'report.js').write_text(script);(p/'verify.cjs').write_text(harness)
        subprocess.run(['node','--check',str(p/'report.js')],check=True)
        subprocess.run(['node',str(p/'verify.cjs'),str(p/'data.json'),str(p/'report.js')],check=True)
    print('Verified original human labels:',dict(sorted(original_counts.items())))
    print('Verified',positives,'positive model/round/rule decisions,',len(audit['atoms']),'reference rules, and 72 summary cells.')

if __name__=='__main__':verify()
