"""File handoff for the active Codex Agent; no provider client or API call.

The caller writes a request and stops at an unanswered step. The active agent
reads the request, performs the reasoning, and writes the response text. On
resume, completed steps replay exactly and every intermediate remains on disk.
Previously paid, recorded responses can also be replayed without another call.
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

from datetime import datetime, timezone
import json
Path = _workspace.WorkspacePath


class AgentResponseRequired(RuntimeError):
    pass


class _NoNetworkClient:
    def close(self):
        pass


class AgentFileCalls:
    def __init__(self, folder, branch, contract=''):
        self.folder=Path(folder);self.folder.mkdir(parents=True,exist_ok=True)
        self.branch=branch;self.phase='';self.count=0
        self.contract=contract
        self.cfg={'MODEL':'Codex Agent via saved files','BASE_URL':None}
        self.client=_NoNetworkClient()

    def stage(self,name):
        self.phase=name;self.count=0

    def attach(self,cls):
        obj=object.__new__(cls);obj.verbose=False;obj.use_cot=True;obj._call=self.call
        return obj

    def call(self,messages,temperature=.1,retry=3):
        self.count+=1
        stem=f'agent_{self.phase}_{self.count:02d}'
        completed=self.folder/f'{stem}.json'
        if completed.exists():return json.loads(completed.read_text())['response']
        archived=self.folder/f'llm_{self.phase}_{self.count:02d}.json'
        if archived.exists():return json.loads(archived.read_text())['response']
        messages=[dict(message) for message in messages]
        if messages and self.contract:
            messages[0]['content']+='\n'+self.contract
        if messages and self.branch=='without_attribution':
            messages[0]['content']+='\n本分支未提供归因模块结果。仅依据一般历史反馈改进，不虚构对偶、约束敏感性或反事实归因数据。'
        request=self.folder/f'{stem}.request.json'
        response=self.folder/f'{stem}.response.txt'
        packet=dict(backend='active_codex_agent',branch=self.branch,stage=self.phase,
            step=self.count,messages=messages,response_path=str(response),external_api_calls=0,
            instructions='由当前对话中的 Agent 阅读、推理并写入回复；保留推理所用证据、建议、模型与代码等任务产物，不伪造外部模型调用或 usage。')
        if not request.exists():request.write_text(json.dumps(packet,ensure_ascii=False,indent=2))
        if not response.exists():
            raise AgentResponseRequired(f'Agent response needed; no API called. Read {request} and write {response}')
        content=response.read_text().strip()
        if not content:raise AgentResponseRequired(f'Agent response is empty: {response}')
        completed.write_text(json.dumps(dict(**packet,response=content,
            completed_at=datetime.now(timezone.utc).isoformat()),ensure_ascii=False,indent=2))
        return content
