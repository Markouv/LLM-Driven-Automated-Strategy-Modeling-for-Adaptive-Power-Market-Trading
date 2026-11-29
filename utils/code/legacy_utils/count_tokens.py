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

import tiktoken

def count_tokens(model_name: str, text: str):
    try:
        encoding = tiktoken.encoding_for_model(model_name)
    except KeyError:
        # 未识别的模型名时回退到通用编码
        encoding = tiktoken.get_encoding("cl100k_base")
    tokens = encoding.encode(text)
    return len(tokens)

if __name__ == "__main__":
    with _workspace.open_file("rules/rule3_guangdong_jiaoyi/rule3_guangdong_jiaoyi_chunk3.txt", "r", encoding="utf-8") as f:
        rule_text = f.read()
    # print(list(tiktoken.model.MODEL_TO_ENCODING.keys()))
    print(count_tokens("cl100k_base", rule_text))