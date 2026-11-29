"""Build a portable local report with a searchable record/evidence audit."""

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

import html
import json
Path = _workspace.WorkspacePath
from aggregate import aggregate

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
result = aggregate()
records = json.loads((OUT / "records.json").read_text())
units = {}
references = {}
for doc, data in records.items():
    for unit in data["units"]:
        units[doc + "::" + unit["id"]] = unit
    for ref in data["references"]:
        references[doc + "::" + ref["id"]] = doc + "::" + ref["unit"]
names = {"gpt": "GPT", "claude": "Claude", "gemini": "Gemini", "grok": "Grok",
         "qwen": "Qwen", "deepseek": "DeepSeek", "kimi": "Kimi", "seed": "Seed"}
tables = []
for market, stats in result["summary"].items():
    rows = []
    for row in stats["models"]:
        cells = "".join(f'<td>{v["coverage_pct"]:.2f}% <small>({v["covered"]}/{v["reference_count"]})</small></td>' for v in row["rounds"])
        rows.append(f'<tr><th>{names[row["model"]]}</th>{cells}</tr>')
    tables.append(f'<section><h2>{market}</h2><p>第三轮 GPT 人工 yes：{stats["raw_reference_count"]} 条；语义去重后固定分母：{stats["reference_count"]} 条。</p><table><thead><tr><th>模型</th><th>第一轮</th><th>第二轮</th><th>第三轮</th></tr></thead><tbody>{"".join(rows)}</tbody></table></section>')
payload = json.dumps({"classes": result["classes"], "units": units, "references": references,
                      "unresolved": result["unresolved"], "names": names}, ensure_ascii=False).replace("<", "\\u003c")
page = '<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<title>GPT 参照正确覆盖率与逐条证据</title>\n<style>\n:root{font-family:system-ui,-apple-system,"PingFang SC",sans-serif;color:#192b3b;background:#f5f7fa}body{max-width:1160px;margin:32px auto;padding:0 24px;line-height:1.7}h1{font-size:29px;line-height:1.3}h2{font-size:22px}h3{font-size:17px}section,.intro{background:white;padding:22px 28px;border:1px solid #dde3ea;border-radius:10px;margin:20px 0}table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}th,td{text-align:left;padding:10px;border-bottom:1px solid #e2e7ed}thead th{color:#527085}small,.muted{color:#627285}label{display:inline-flex;flex-direction:column;font-size:13px;margin:0 16px 14px 0;gap:4px}select,input,button{font:inherit;border:1px solid #bdcbd8;border-radius:5px;padding:8px;background:white;color:inherit}input{min-width:280px}button{cursor:pointer;margin-right:10px}details{border-top:1px solid #dde3ea;padding:15px 0}summary{cursor:pointer;font-weight:600;overflow-wrap:anywhere}pre{white-space:pre-wrap;overflow-wrap:anywhere;padding:12px;background:#f2f5f8;font-size:12px;line-height:1.6}.tag{font-size:12px;padding:2px 7px;border-radius:4px;margin-right:10px;background:#e3f1e9;color:#21633e}.no{background:#f0ebdf;color:#805a18}.evidence{border-left:3px solid #a4c1d4;margin:16px 0;padding-left:16px}a{color:#17649c}.note{color:#705818;background:#fff9e9;padding:12px 16px;border-radius:6px}@media(max-width:700px){body{padding:0 12px}section,.intro{padding:16px}table{font-size:12px}th,td{padding:8px 4px}small{display:block}h1{font-size:24px}}\n</style>\n<h1>GPT 参照正确覆盖率</h1><p class="muted">固定使用 GPT 第三轮；比较 8 个模型 × 3 轮 × 3 个市场。</p>\n<div class="intro"><p><strong>口径：</strong>确认正确覆盖率 = 完整覆盖的去重参照条数 ÷ GPT 第三轮人工正确输出的去重参照条数 × 100%。目标输出只采用当轮人工 <code>check_label=yes</code> 的记录。市场内允许跨文件匹配，也允许多条正确输出共同完整覆盖一条复合参照；同一参照只计一次。</p><p>参照按完整生成记录去重，未拆成新的原子命题。部分覆盖、条件缺失及存在歧义的对应未计入确认覆盖分子。语义相似度只用于检索候选，不用于判定。</p><p class="note">原有正确性标签来自用户提供的人工核验；本次语义去重及跨模型对应由助手辅助审查，仍有待裁定的歧义。这是当前口径下的保守确认结果，不是独立专家完成的语义金标准。GPT 第三轮 100% 来自参照构造，不代表覆盖了规则原文的全部内容。</p><p>复算：运行 <code>python3 code/rule_parsing/code/reference_coverage/build_report.py</code>。完整对应保存在 <code>coverage_audit.json</code>；原始生成内容及来源路径保存在 <code>records.json</code>。</p></div>\n__TABLES__\n<section><h2>逐条查看参照与覆盖证据</h2><p class="muted">“未确认完整覆盖”包含缺失、部分覆盖和有歧义的候选，不等于该模型的生成记录被人工判为错误。</p>\n<label>市场<select id="market"><option>ner</option><option>pjm</option><option>shanxi</option></select></label>\n<label>模型<select id="model"><option value="claude">Claude</option><option value="gpt">GPT</option><option value="gemini">Gemini</option><option value="grok">Grok</option><option value="qwen">Qwen</option><option value="deepseek">DeepSeek</option><option value="kimi">Kimi</option><option value="seed">Seed</option></select></label>\n<label>轮次<select id="round"><option value="3">第三轮</option><option value="2">第二轮</option><option value="1">第一轮</option></select></label>\n<label>覆盖状态<select id="status"><option value="all">全部</option><option value="yes">已确认完整覆盖</option><option value="no">未确认完整覆盖</option></select></label>\n<label>查找参照<input id="query" placeholder="输入编号或参照正文关键词"></label>\n<p id="count"></p><div id="items"></div><button id="prev">上一页</button><button id="next">下一页</button></section>\n<section><h2>歧义与需复核记录</h2><p>下列记录保留原人工标签；没有通过推测补全生成内容。已由其他独立证据覆盖的参照，仍可计入确认覆盖。</p><div id="issues"></div></section>\n<script type="application/json" id="data">__DATA__</script>\n<script>\nconst D=JSON.parse(document.querySelector(\'#data\').textContent);const $=id=>document.getElementById(id);let page=0;const size=30;\nfunction esc(v){return String(v??\'\').replace(/[&<>"\']/g,c=>({\'&\':\'&amp;\',\'<\':\'&lt;\',\'>\':\'&gt;\',\'"\':\'&quot;\',"\'":\'&#39;\'}[c]));}\nfunction unitHTML(uid){const u=D.units[uid],r=u.record;return `<h3>${esc(uid)}</h3><p>${esc(r.description)}</p>${r.calculation_method?`<p>${esc(r.calculation_method)}</p>`:\'\'}<pre>${esc(r.math_expression??r.formulation??\'\')}</pre><p class="muted">该内容版本的人工 yes 轮次：${[...new Set(u.instances.map(i=>i.round))].sort().join(\'、\')}</p><details><summary>来源与原人工核验说明</summary><p>${esc(r.check_reason??\'\')}</p><pre>${esc(u.instances.map(i=>`轮次 ${i.round} · ${i.section} · ${i.position}\\n${i.source}`).join(\'\\n\\n\'))}</pre></details>`;}\nfunction render(){const market=$(\'market\').value,m=$(\'model\').value,r=$(\'round\').value,status=$(\'status\').value,q=$(\'query\').value.trim().toLowerCase();let rows=D.classes.filter(c=>c.market===market).filter(c=>status===\'all\'||c.coverage[m][r].confirmed===(status===\'yes\')).filter(c=>!q||c.members.some(id=>(id+\' \'+JSON.stringify(D.units[D.references[id]].record)).toLowerCase().includes(q)));page=Math.max(0,Math.min(page,Math.ceil(rows.length/size)-1));$(\'count\').textContent=`共 ${rows.length} 条去重参照 · 第 ${page+1} / ${Math.max(1,Math.ceil(rows.length/size))} 页`;$(\'items\').innerHTML=rows.slice(page*size,(page+1)*size).map(c=>{const v=c.coverage[m][r],ref=D.units[D.references[c.members[0]]].record;return `<details><summary><span class="tag ${v.confirmed?\'\':\'no\'}">${v.confirmed?\'已确认\':\'未确认\'}</span>${esc(c.class_id)} · ${esc(ref.description)}</summary><p>同一参照的记录：${esc(c.members.join(\'；\'))}</p>${c.members.map(id=>unitHTML(D.references[id])).join(\'\')}<h3>${esc(D.names[m])} 第 ${r} 轮</h3>${v.confirmed?v.evidence.map(e=>`<div class="evidence"><p><strong>对应理由：</strong>${esc(e.reason)}</p><p class="muted">下面同组证据须同时成立；不同证据组任一成立即可覆盖。</p>${e.units.map(unitHTML).join(\'\')}</div>`).join(\'\'):\'<p>在本次审查中未找到足以确认完整覆盖的正确输出组合。</p>\'}</details>`}).join(\'\');$(\'prev\').disabled=page===0;$(\'next\').disabled=(page+1)*size>=rows.length;}\nfor(const id of [\'market\',\'model\',\'round\',\'status\',\'query\'])$(id).addEventListener(id===\'query\'?\'input\':\'change\',()=>{page=0;render()});$(\'prev\').onclick=()=>{page--;render()};$(\'next\').onclick=()=>{page++;render()};\n$(\'issues\').innerHTML=D.unresolved.map(x=>`<details><summary>${esc(x.document??\'\')} ${esc(x.reference??(x.references??[]).join(\'、\'))} · ${esc(x.model??(x.models??[]).join(\'、\'))}</summary><p>${esc(x.reason??x.issue)}</p><pre>${esc(JSON.stringify(x,null,2))}</pre></details>`).join(\'\');render();\n</script></html>'
page = page.replace("__TABLES__", "\n".join(tables)).replace("__DATA__", payload)
(OUT / "coverage_report.html").write_text(page)
print("Wrote", OUT / "coverage_report.html")
