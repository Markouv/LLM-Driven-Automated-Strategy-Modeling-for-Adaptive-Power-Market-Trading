"""Minimal API probe using the same local credential loader as the experiment."""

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

from datetime import datetime
Path = _workspace.WorkspacePath
from zoneinfo import ZoneInfo
import json
import sys
import httpx
from openai import OpenAI
from adaptive import credentials

cfg=credentials()
result={"checked_at":datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        "endpoint":cfg['BASE_URL'],"requested_model":cfg['MODEL']}
client=OpenAI(api_key=cfg['API_KEY'],base_url=cfg['BASE_URL'],
              http_client=httpx.Client(timeout=45),timeout=45,max_retries=0)
try:
    response=client.chat.completions.create(model=cfg['MODEL'],
        messages=[{"role":"user","content":"Return only the word OK."}],max_tokens=128)
    result.update(available=True,response=response.choices[0].message.content,
                  returned_model=response.model,
                  usage=response.usage.model_dump() if response.usage else None)
except Exception as error:
    result.update(available=False,error_type=type(error).__name__,
                  http_status=getattr(error,'status_code',None),
                  message=str(error).replace(cfg['API_KEY'],'[REDACTED]')[:1500])
finally:
    client.close()
target=Path(__file__).with_name('llm_probe_result.json')
target.write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps(result,ensure_ascii=False),flush=True)
sys.exit(0 if result['available'] else 1)
