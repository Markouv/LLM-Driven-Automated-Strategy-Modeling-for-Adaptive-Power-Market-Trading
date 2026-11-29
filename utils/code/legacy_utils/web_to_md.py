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

from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import time
import re
import os
import httpx
from collections import deque
from openai import OpenAI

try:
    import requests
except ImportError:
    print("❌ requests未安装，请运行: pip install requests")
    raise

# ==========================================
# LLM API 配置 (请替换为你使用的模型API信息)
# ==========================================
# 这里使用通用的 OpenAI 接口格式，支持 OpenAI, DeepSeek, Kimi, 阿里等几乎所有大模型
LLM_API_KEY = os.environ.get("OPENAI_API_KEY", "")
LLM_MODEL = "gpt-4o" # 推荐使用便宜且速度快的模型，如 gpt-4o-mini, deepseek-chat 等

client = OpenAI(
    api_key=LLM_API_KEY,
    http_client=httpx.Client(
        transport=httpx.HTTPTransport(proxy=os.environ.get("LLM_PROXY") or None),
        timeout=180.0,
    ),
)

rules_dic = {
    "pjm_m06": {
        "name": "Financial Transmission Rights",
        "url": "https://www.pjm.com/pjmfiles/directory/manuals/m06/index.html",
        "output_file": "rules/pjm_m06_sections.md",
    },
    "pjm_m10": {
        "name": "Pre-Scheduling Operations",
        "url": "https://www.pjm.com/pjmfiles/directory/manuals/m10/index.html",
        "output_file": "rules/pjm_m10_sections.md",
    },
    "pjm_m11": {
        "name": "Energy & Ancillary Services Market Operations",
        "url": "https://www.pjm.com/pjmfiles/directory/manuals/m11/index.html",
        "output_file": "rules/pjm_m11_sections.md",
    },
    "pjm_m12": {
        "name": "Balancing Operations",
        "url": "https://www.pjm.com/pjmfiles/directory/manuals/m12/index.html",
        "output_file": "rules/pjm_m12_sections.md",
    },
    "pjm_m15": {
        "name": "Cost Development Guidelines",
        "url": "https://www.pjm.com/pjmfiles/directory/manuals/m15/index.html",
        "output_file": "rules/pjm_m15_sections.md",
    }
}

extract_rule = "pjm_m06"

def clean_text_with_llm(raw_text: str) -> str:
    """
    Calls the LLM to clean, denoise, and format the raw scraped text.
    """
    if not raw_text or len(raw_text.strip()) < 50:
        return raw_text.strip()

    prompt = f"""
    You are an expert AI assistant specializing in power systems and electricity market operations (e.g., PJM).
    Below is raw text scraped from a PJM official manual webpage. It contains a mix of core market rules and irrelevant web noise (navigation menus, footers, sidebars, copyright notices, etc.).

    Your task is to:
    1. **Extract Core Content**: Accurately extract all text related to electricity market rules, definitions, equations, and operational procedures.
    2. **Denoise**: Completely remove all irrelevant web artifacts (e.g., "Back to Top", breadcrumbs, UI text, page numbers, and disclaimers).
    3. **Format**: Reformat the cleaned text using clear Markdown. Preserve the original hierarchical structure, including bulleted lists, bold emphasis, and section headers. Use appropriate Markdown blockquotes or code blocks for formulas if necessary.
    4. **Preserve Technical Accuracy**: Do not alter, paraphrase, or translate any technical terminology or market logic. It is critical to maintain the exact original phrasing for market mechanisms, pricing nodes, penalty structures, and the specific distinctions between terms like cleared quantities versus bid quantities.
    5. **Language**: Keep the entire output in the original English. Output strictly the Markdown text with no conversational filler, pleasantries, or introductory phrases.

    Raw Text:
    \"\"\"
    {raw_text[:20000]}
    \"\"\"
    """
    
    try:
        response = client.chat.completions.create(
            model=LLM_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1, # Low temperature for strict factual adherence
            timeout=30
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"\n⚠️ LLM Cleaning failed (falling back to raw text): {e}")
        return raw_text

def extract_title_and_body(html: str):
    soup = BeautifulSoup(html, "html.parser")

    for selector in [
        "main",
        "article",
        ".topic-content",
        ".content-body",
        ".section-content",
        ".content",
        "#content",
    ]:
        node = soup.select_one(selector)
        if node and node.get_text(strip=True):
            body_text = node.get_text("\n", strip=True)
            break
    else:
        body_text = soup.get_text("\n", strip=True)

    title = None
    for tag in ["h1", "h2", "title"]:
        t = soup.find(tag)
        if t and t.get_text(strip=True):
            title = t.get_text(strip=True)
            break

    return title or "", body_text

def _normalize_section_path(href: str) -> str:
    """
    提取并归一化章节路径：Sections/xxx.html
    """
    if not href:
        return ""
    href = href.strip()
    match = re.search(r"Sections/[^\"'<> ]+", href)
    if match:
        return match.group(0).lstrip("#")
    return ""

def _collect_section_paths_from_html(html: str):
    """
    从 HTML 中提取所有 Sections/xxx.html 链接路径
    """
    seen = set()
    ordered = []

    def add_path(href: str):
        path = _normalize_section_path(href)
        if not path or path in seen:
            return
        seen.add(path)
        ordered.append(path)

    soup = BeautifulSoup(html, "html.parser")
    for a in soup.find_all("a", href=True):
        add_path(a.get("href", ""))
    for area in soup.find_all("area", href=True):
        add_path(area.get("href", ""))
    for attr in ["data-url", "data-href", "data-topic", "data-src", "data-target", "data-link"]:
        for tag in soup.find_all(attrs={attr: True}):
            add_path(tag.get(attr, ""))

    for href in re.findall(r"(#?Sections/[^\"'<> ]+)", html):
        add_path(href)

    return ordered

def _collect_section_paths(page):
    """
    由于目录可能在 iframe/frameset 中，遍历所有 frame 抓取 Sections/ 链接
    """
    seen = set()
    ordered = []

    def add_path(href: str):
        path = _normalize_section_path(href)
        if not path or path in seen:
            return
        seen.add(path)
        ordered.append(path)

    for frame in page.frames:
        try:
            try:
                for _ in range(3):
                    toggles = frame.locator("[aria-expanded='false'], .collapsed, .toc-toggle, .expand, .tree-toggle")
                    count = toggles.count()
                    if count == 0:
                        break
                    for i in range(count):
                        try:
                            toggles.nth(i).click()
                        except Exception:
                            pass
                    time.sleep(0.3)
            except Exception:
                pass
            html = frame.content()
        except Exception:
            continue
        for path in _collect_section_paths_from_html(html):
            add_path(path)

    if not ordered:
        try:
            html = page.content()
            for path in _collect_section_paths_from_html(html):
                add_path(path)
        except Exception:
            pass

    return ordered

def main(extract_rule):
    sections = []

    # 确保输出目录存在
    _workspace.mapped_call(os.makedirs, [0], os.path.dirname(rules_dic[extract_rule]["output_file"]), exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(rules_dic[extract_rule]["url"], wait_until="domcontentloaded")
        time.sleep(2)

        base_url = rules_dic[extract_rule]["url"].split("#")[0]
        base_dir = base_url.rsplit("/", 1)[0]
        section_paths = _collect_section_paths(page)
        
        if not section_paths:
            try:
                resp = requests.get(base_url, timeout=20)
                resp.raise_for_status()
                section_paths = _collect_section_paths_from_html(resp.text)
            except Exception:
                section_paths = []

        seen_paths = set()
        queue = deque(section_paths)
        total_discovered = len(queue)
        processed = 0

        print(f"📚 初始发现 {total_discovered} 个章节链接，开始抓取与清洗...")

        while queue:
            section_path = queue.popleft()
            if section_path in seen_paths:
                continue
            seen_paths.add(section_path)
            processed += 1

            content_url = f"{base_dir}/{section_path}"
            content_html = None

            try:
                resp = requests.get(content_url, timeout=20)
                resp.raise_for_status()
                content_html = resp.text
            except Exception:
                pass

            if not content_html:
                page.goto(f"{base_url}#{section_path}", wait_until="domcontentloaded")
                time.sleep(1.5)
                for frame in page.frames:
                    if frame.url and "Sections/" in frame.url:
                        content_html = frame.content()
                        break
                if not content_html:
                    content_html = page.content()

            if content_html:
                for new_path in _collect_section_paths_from_html(content_html):
                    if new_path not in seen_paths:
                        queue.append(new_path)
                        total_discovered += 1

            # 提取原文本
            title, raw_body = extract_title_and_body(content_html or "")
            
            # 🔥 新增：调用 LLM 进行清洗排版
            cleaned_body = clean_text_with_llm(raw_body)
            
            sections.append((content_url, title, cleaned_body))

            print(f"✅ {processed}/{total_discovered} 已抓取并清洗: {title or section_path} (队列剩余 {len(queue)})")

        browser.close()

    with _workspace.open_file(rules_dic[extract_rule]["output_file"], "w", encoding="utf-8") as f:
        f.write(f"# {rules_dic[extract_rule]['name']} - All Sections\n\n")
        for href, title, body in sections:
            if not body.strip():
                continue
            f.write(f"## {title}\n\n")
            f.write(f"> 来源: {href}\n\n")
            f.write(body + "\n\n---\n\n")

    print(f"✅ 完成：共抓取并清洗 {len(sections)} 个章节，已保存至 {rules_dic[extract_rule]['output_file']}")

if __name__ == "__main__":
    # for k in rules_dic.keys():
    main("pjm_m15")