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

file_path = _workspace.resolve_path('code/rule_parsing/results/SHANXI/round_2/result_shanxi_jiesuan_20260609_refine_eval/deepseek_rule_shanxishanxi_jiesuan_constraint_eval.json')

with _workspace.open_file(file_path, "r", encoding="utf-8") as f:
    data = json.load(f)

model_name = "gemini"
save_tag = True
test_str = data[model_name]['explicit_constraints']


def repair_truncated_by_last_evaluation_reason(json_string: str) -> str:
    """
    当大模型输出被截断时，定位倒数最后一个:
        "evaluation_reason": "..."
    并将其后的内容替换为:
        \n    }\n  ]\n}
    """
    marker = '"evaluation_reason": "'
    last_pos = json_string.rfind(marker)
    if last_pos == -1:
        return json_string

    # 从 marker 后开始，找到该字符串值结束的引号（忽略转义引号）
    i = last_pos + len(marker)
    escaped = False
    end_quote_pos = -1
    while i < len(json_string):
        ch = json_string[i]
        if escaped:
            escaped = False
        elif ch == "\\":
            escaped = True
        elif ch == '"':
            end_quote_pos = i
            break
        i += 1

    # 没找到结束引号，说明连 evaluation_reason 本身都截断了，无法按该规则修复
    if end_quote_pos == -1:
        return json_string

    return json_string[: end_quote_pos + 1] + "\n    }\n  ]\n}"


def repair_unescaped_quotes_in_json_strings(json_string: str) -> tuple[str, int]:
    """
    修复 JSON 字符串值中的裸双引号。

    思路：
    - 按字符扫描 JSON；
    - 仅在字符串内部处理未转义的 `"`；
    - 如果该 `"` 后面跟着的下一个非空白字符不是合法的字符串结束符
      （对象 key 后的 `:`，或 value 后的 `, } ]`），则认为它是字符串内容的一部分，
      自动替换为 `\"`。
    """
    valid_terminators = {":", ",", "}", "]"}
    result = []
    in_string = False
    escaped = False
    repaired_count = 0
    i = 0

    while i < len(json_string):
        ch = json_string[i]

        if not in_string:
            result.append(ch)
            if ch == '"':
                in_string = True
                escaped = False
            i += 1
            continue

        if escaped:
            result.append(ch)
            escaped = False
            i += 1
            continue

        if ch == "\\":
            result.append(ch)
            escaped = True
            i += 1
            continue

        if ch == '"':
            j = i + 1
            while j < len(json_string) and json_string[j] in " \t\r\n":
                j += 1

            next_non_ws = json_string[j] if j < len(json_string) else ""
            if next_non_ws == "" or next_non_ws in valid_terminators:
                result.append(ch)
                in_string = False
            else:
                result.append('\\"')
                repaired_count += 1
            i += 1
            continue

        result.append(ch)
        i += 1

    return "".join(result), repaired_count


def try_parse_and_save(json_string: str, success_message: str):
    io_json = json.loads(json_string)
    data[model_name]['explicit_constraints'] = io_json

    if save_tag:
        with _workspace.open_file(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    print(success_message)
    print(f"✅ 成功修复并保存文件: {file_path}")
    return io_json

try:
    if "```json\n" in test_str:
        json_str = test_str.split("```json\n")[1].split("\n```")[0]
    elif "```json" in test_str:
        json_str = test_str.split("```json")[1].split("```")[0]
    else:
        json_str = test_str.strip()
    
    # 修复 JSON 字符串中的无效转义序列
    def fix_invalid_escapes(json_string):
        r"""
        修复 JSON 字符串中的无效转义序列。 
        JSON 只支持这些转义序列：\", \\, \/, \b, \f, \n, \r, \t, \uXXXX
        其他单独的 \ 后面跟的字符需要转义成 \\
        """
        # 有效 JSON 转义字符
        valid_escapes = set(['"', '\\', '/', 'b', 'f', 'n', 'r', 't'])
        
        result = []
        i = 0
        while i < len(json_string):
            if json_string[i] == '\\':
                # 检查下一个字符
                if i + 1 < len(json_string):
                    next_char = json_string[i + 1]
                    # 如果是 \u，检查是否是有效的 \uXXXX 格式
                    if next_char == 'u':
                        # 检查后面是否有4位十六进制数字
                        if i + 5 < len(json_string) and all(c in '0123456789abcdefABCDEF' for c in json_string[i+2:i+6]):
                            # 有效的 \uXXXX，保留
                            result.append(json_string[i:i+6])
                            i += 6
                            continue
                        else:
                            # 无效的 \u，转义反斜杠
                            result.append('\\\\')
                            result.append(next_char)
                            i += 2
                            continue
                    # 如果是有效转义字符，保留
                    elif next_char in valid_escapes:
                        result.append(json_string[i:i+2])
                        i += 2
                        continue
                    else:
                        # 无效转义，将 \ 转义成 \\
                        result.append('\\\\')
                        result.append(next_char)
                        i += 2
                        continue
                else:
                    # 反斜杠在字符串末尾，转义它
                    result.append('\\\\')
                    i += 1
            else:
                result.append(json_string[i])
                i += 1
        
        return ''.join(result)
    
    # 修复字符串中的无效转义
    json_str = fix_invalid_escapes(json_str)
    io_json = try_parse_and_save(json_str, "✅ JSON 解析成功")
    
except IndexError as e:
    print(f"错误: 无法从结果中提取JSON字符串")
    print(f"原始结果开头: {test_str[:200]}")
    raise
except json.JSONDecodeError as e:
    print(f"JSON解析错误: {e}")
    print(f"错误位置: line {e.lineno}, column {e.colno}, char {e.pos}")
    
    # 显示错误位置附近的上下文
    lines = json_str.split('\n')
    if e.lineno <= len(lines):
        error_line = lines[e.lineno - 1]
        print(f"\n错误所在行 (第 {e.lineno} 行):")
        print(error_line)
        if e.colno <= len(error_line):
            print(' ' * (e.colno - 1) + '^' + f' (column {e.colno})')
            print(f"\n错误附近的上下文:")
            start = max(0, e.colno - 10)
            end = min(len(error_line), e.colno + 10)
            print(f"  {lines[e.lineno - 2]}")
            print(f"  {error_line[start:end]}")
            print(f"  {' ' * (e.colno - start - 1)}^")

    # 先尝试修复 value 字符串中的裸双引号，如：
    # "evaluation_reason": "规则里写了"包括线损"这样的字样"
    quote_repaired_json_str, repaired_count = repair_unescaped_quotes_in_json_strings(json_str)
    quote_fix_succeeded = False
    if repaired_count > 0:
        try:
            io_json = try_parse_and_save(
                quote_repaired_json_str,
                f"✅ 已自动修复字符串中的裸双引号，共修复 {repaired_count} 处"
            )
            quote_fix_succeeded = True
        except json.JSONDecodeError as e2:
            print(f"❌ 裸双引号自动修复后仍解析失败: {e2}")
            json_str = quote_repaired_json_str

    # 若仍失败，再按“最后一个 evaluation_reason 后截断补尾”的规则尝试自动修复
    if not quote_fix_succeeded:
        repaired_json_str = repair_truncated_by_last_evaluation_reason(json_str)
        if repaired_json_str != json_str:
            try:
                io_json = try_parse_and_save(
                    repaired_json_str,
                    "✅ 已按最后一个 evaluation_reason 自动修复截断JSON"
                )
            except json.JSONDecodeError as e2:
                print(f"❌ 截断自动修复后仍解析失败: {e2}")
                raise
        else:
            print("❌ 未找到可用于修复的截断结构，且裸双引号修复也未成功")
            raise