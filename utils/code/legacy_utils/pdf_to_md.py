#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的PDF转Markdown工具
使用SiliconFlow DeepSeek-OCR API进行转换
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


import os
import sys
import base64
import io
import json
import threading
import time
import re
Path = _workspace.WorkspacePath
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

# 设置stdout编码
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# 导入必要的库
try:
    import requests
except ImportError:
    print("❌ requests未安装，请运行: pip install requests")
    sys.exit(1)

# PDF 渲染后端（可选）：pdf2image(poppler) 或 PyMuPDF(不依赖 poppler)
try:
    from pdf2image import convert_from_bytes
except ImportError:
    convert_from_bytes = None

try:
    import fitz  # PyMuPDF
    from PIL import Image
except ImportError:
    fitz = None
    Image = None


def load_config(config_path: str = None) -> dict:
    """
    从config.json加载配置

    Args:
        config_path: 配置文件路径（如果不指定，则自动查找）

    Returns:
        配置字典
    """
    config = {}

    # 查找配置文件
    if config_path:
        config_files = [Path(config_path)]
    else:
        # 自动查找配置文件（按优先级）
        script_dir = Path(__file__).parent
        config_files = [
            script_dir / 'config.json',
            Path.cwd() / 'config.json'
        ]

    for config_file in config_files:
        if config_file.exists():
            try:
                with _workspace.open_file(config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                print(f"✓ 已加载配置文件: {config_file}")
                return config
            except Exception as e:
                print(f"⚠️  读取配置文件失败 {config_file}: {e}")

    return config


class SimplePDFConverter:
    """简单的PDF转Markdown转换器"""

    def __init__(self, api_key: str, api_base_url: str = "https://api.siliconflow.cn/v1"):
        """
        初始化转换器

        Args:
            api_key: SiliconFlow API密钥
            api_base_url: API基础URL
        """
        self.api_base_url = api_base_url
        self.api_key = api_key
        self.ocr_model = "deepseek-ai/DeepSeek-OCR"
        self.chat_model = "Pro/deepseek-ai/DeepSeek-V3.2"

        if not self.api_key:
            print("❌ 未提供API密钥")
            print("\n💡 获取API密钥: https://cloud.siliconflow.cn")
            sys.exit(1)

    def _image_to_base64(self, image) -> str:
        """将PIL Image转换为base64编码"""
        buffered = io.BytesIO()
        image.save(buffered, format="PNG")
        return base64.b64encode(buffered.getvalue()).decode('utf-8')

    def _pdf_to_images(self, pdf_path: Path, dpi: int = 200):
        """将PDF转换为图片列表"""
        pdf_bytes = None
        errors = []

        # 优先使用 pdf2image（需要 poppler）
        if convert_from_bytes is not None:
            try:
                with _workspace.open_file(pdf_path, 'rb') as f:
                    pdf_bytes = f.read()
                return convert_from_bytes(pdf_bytes, dpi=dpi)
            except Exception as e:
                errors.append(f"pdf2image 失败: {e}")

        # 退回使用 PyMuPDF（不依赖 poppler）
        if fitz is not None and Image is not None:
            try:
                return self._pdf_to_images_pymupdf(pdf_path, dpi=dpi)
            except Exception as e:
                errors.append(f"PyMuPDF 失败: {e}")

        # 两个后端都不可用
        hint = (
            "请安装其中一个后端：\n"
            "1) pip install pymupdf pillow  （推荐，无需 poppler）\n"
            "2) pip install pdf2image 并安装系统 poppler"
        )
        if errors:
            raise RuntimeError("无法渲染PDF页:\n" + "\n".join(errors) + "\n\n" + hint)
        raise RuntimeError("缺少PDF渲染后端。\n" + hint)

    def _pdf_to_images_pymupdf(self, pdf_path: Path, dpi: int = 200):
        """使用 PyMuPDF 将PDF转换为图片列表（不依赖 poppler）"""
        if fitz is None or Image is None:
            raise RuntimeError("PyMuPDF 或 Pillow 未安装")

        images = []
        zoom = dpi / 72.0
        matrix = fitz.Matrix(zoom, zoom)

        doc = fitz.open(pdf_path)
        try:
            for page in doc:
                pix = page.get_pixmap(matrix=matrix)
                mode = "RGBA" if pix.alpha else "RGB"
                img = Image.frombytes(mode, [pix.width, pix.height], pix.samples)
                images.append(img)
        finally:
            doc.close()

        return images

    def _call_ocr_api(self, image_base64: str, max_retries: int = 3, timeout: int = 300) -> str:
        """
        调用DeepSeek-OCR API识别单张图片（带重试机制）

        Args:
            image_base64: base64编码的图片内容
            max_retries: 最大重试次数（默认3次）
            timeout: 超时时间（默认300秒）

        Returns:
            Markdown文本
        """
        url = f"{self.api_base_url}/chat/completions"

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": self.ocr_model,
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/png;base64,{image_base64}"
                            }
                        },
                        {
                            "type": "text",
                            "text": "<image>\n<|grounding|>Convert the document to markdown. "
                        }
                    ]
                }
            ],
            "stream": False
        }

        # 重试机制
        for attempt in range(max_retries):
            try:
                response = requests.post(url, headers=headers, json=payload, timeout=timeout)
                response.raise_for_status()
                result = response.json()

                if 'choices' in result and len(result['choices']) > 0:
                    return result['choices'][0]['message']['content']
                else:
                    raise RuntimeError(f"API响应格式异常: {result}")

            except requests.exceptions.RequestException as e:
                if attempt < max_retries - 1:
                    # 还有重试机会，等待后重试
                    time.sleep(2 ** attempt)  # 指数退避：2秒，4秒，8秒
                else:
                    # 最后一次尝试也失败了
                    raise RuntimeError(f"OCR API请求失败（已重试{max_retries}次）: {e}")

    def _call_chat_api(self, text: str, title: str) -> str:
        """调用Chat API优化Markdown内容"""
        url = f"{self.api_base_url}/chat/completions"

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        prompt = f"""请整理和优化以下Markdown文档。要求：

1. **格式修复**：修复Markdown格式错误，确保标题层级正确
2. **清除分页痕迹**：删除所有分页标记（如"---"、"第X页"等分页符）
3. **内容整理**：
   - 合并被分页打断的段落和表格
   - 统一标题风格和格式
   - 修复OCR识别错误（明显的错别字）
   - 行间公式统一用$$来包裹，行内公式用$来包裹
4. **结构优化**：
   - 保持文档原有结构
   - 确保列表、表格格式正确
   - 移除多余的空行
   - 各级标题格式统一
5. **输出要求**：只输出整理后的Markdown内容，不要添加任何解释或说明

文档标题：{title}

原始内容：
```
{text}
```

请输出整理后的Markdown："""

        payload = {
            "model": self.chat_model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False,
            "temperature": 0.1
        }

        try:
            response = requests.post(url, headers=headers, json=payload, timeout=300)
            response.raise_for_status()
            result = response.json()

            if 'choices' in result and len(result['choices']) > 0:
                return result['choices'][0]['message']['content'].strip()
            else:
                raise RuntimeError(f"API响应格式异常: {result}")

        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"Chat API请求失败: {e}")

    def _split_markdown_into_chunks(self, markdown_text: str, max_chunk_size: int = 6000):
        """
        将Markdown文本智能分块

        Args:
            markdown_text: Markdown文本
            max_chunk_size: 每块最大字符数（默认6000，留余地给prompt）

        Returns:
            分块后的文本列表
        """
        lines = markdown_text.split('\n')
        chunks = []
        current_chunk = []
        current_size = 0

        for line in lines:
            line_size = len(line)

            # 如果当前行本身超过最大块大小，强制分块
            if line_size > max_chunk_size and current_chunk:
                chunks.append('\n'.join(current_chunk))
                current_chunk = []
                current_size = 0
                # 超长行单独成块
                chunks.append(line)
                continue

            # 检查是否需要在标题处分块
            is_major_heading = line.startswith('## ') or line.startswith('### ')

            # 如果添加这一行会超过限制，且当前块不为空
            if current_size + line_size > max_chunk_size and current_chunk:
                # 优先在标题处分块
                if is_major_heading and current_size > 1000:  # 确保当前块有足够内容
                    chunks.append('\n'.join(current_chunk))
                    current_chunk = [line]
                    current_size = line_size
                else:
                    current_chunk.append(line)
                    current_size += line_size
            else:
                current_chunk.append(line)
                current_size += line_size

        # 添加最后一个块
        if current_chunk:
            chunks.append('\n'.join(current_chunk))

        return chunks

    def _add_context_to_chunk(self, chunk: str, prev_chunk: str, next_chunk: str,
                            context_lines: int = 10) -> str:
        """
        为分块添加前后上下文

        Args:
            chunk: 当前块
            prev_chunk: 前一个块
            next_chunk: 后一个块
            context_lines: 上下文行数

        Returns:
            带上下文的完整文本
        """
        lines_before = []
        lines_after = []

        # 获取前一块的后几行作为前缀上下文
        if prev_chunk:
            prev_lines = prev_chunk.split('\n')
            lines_before = prev_lines[-context_lines:] if len(prev_lines) > context_lines else prev_lines

        # 获取后一块的前几行作为后缀上下文
        if next_chunk:
            next_lines = next_chunk.split('\n')
            lines_after = next_lines[:context_lines] if len(next_lines) > context_lines else next_lines

        # 组装带上下文的文本
        result = []

        if lines_before:
            result.append("<!-- 上下文（前文） -->")
            result.extend(lines_before)
            result.append("<!-- 上下文结束 -->\n")

        result.append("<!-- 需要优化的内容 -->")
        result.append(chunk)
        result.append("<!-- 内容结束 -->\n")

        if lines_after:
            result.append("<!-- 上下文（后文） -->")
            result.extend(lines_after)
            result.append("<!-- 上下文结束 -->")

        return '\n'.join(result)

    def _refine_markdown_chunked(self, markdown_text: str, title: str,
                                max_workers: int = 10, print_lock: threading.Lock = None) -> str:
        """
        分块优化Markdown内容（带失败重试机制）

        Args:
            markdown_text: 原始Markdown文本
            title: 文档标题
            max_workers: 最大并行线程数
            print_lock: 线程锁

        Returns:
            优化后的Markdown文本
        """
        text_length = len(markdown_text)
        max_chunk_size = 6000  # 每块最大字符数

        if text_length <= max_chunk_size:
            # 文档较短，直接处理
            return self._call_chat_api(markdown_text, title)

        # 文档较长，分块并行处理
        chunks = self._split_markdown_into_chunks(markdown_text, max_chunk_size)
        total_chunks = len(chunks)

        if print_lock:
            with print_lock:
                print(f"  文档较长（{text_length}字符），分成 {total_chunks} 个块并行优化...")
        else:
            print(f"  文档较长（{text_length}字符），分成 {total_chunks} 个块并行优化...")

        # 为每个块添加上下文
        chunks_with_context = []
        for i, chunk in enumerate(chunks):
            prev_chunk = chunks[i-1] if i > 0 else None
            next_chunk = chunks[i+1] if i < total_chunks - 1 else None
            chunk_with_context = self._add_context_to_chunk(chunk, prev_chunk, next_chunk)
            chunks_with_context.append(chunk_with_context)

        # 并行处理所有块
        results = {}
        failed_chunks = {}  # 记录失败的块及其原因

        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            # 提交所有任务
            future_to_chunk = {
                executor.submit(self._process_chunk_optimization, chunk_ctxt, i+1, total_chunks, title, print_lock): i+1
                for i, chunk_ctxt in enumerate(chunks_with_context)
            }

            # 收集结果
            for future in as_completed(future_to_chunk):
                chunk_index = future_to_chunk[future]
                try:
                    idx, refined_chunk = future.result()
                    # 检查是否是原始内容（失败时会返回原始内容）
                    original_match = re.search(r'<!-- 需要优化的内容 -->(.*?)<!-- 内容结束 -->',
                                            chunks_with_context[chunk_index-1], re.DOTALL)
                    original_content = original_match.group(1).strip() if original_match else chunks[chunk_index-1]

                    if refined_chunk == original_content:
                        # 优化失败，记录为失败
                        failed_chunks[chunk_index] = chunks_with_context[chunk_index-1]
                        results[chunk_index] = refined_chunk
                    else:
                        # 优化成功
                        results[chunk_index] = refined_chunk
                        # 如果之前记录为失败，现在成功了，移除失败记录
                        if chunk_index in failed_chunks:
                            del failed_chunks[chunk_index]
                except Exception as e:
                    # 使用原始块
                    match = re.search(r'<!-- 需要优化的内容 -->(.*?)<!-- 内容结束 -->',
                                    chunks_with_context[chunk_index-1], re.DOTALL)
                    if match:
                        results[chunk_index] = match.group(1).strip()
                    else:
                        results[chunk_index] = chunks[chunk_index-1]
                    failed_chunks[chunk_index] = chunks_with_context[chunk_index-1]

        # 检查是否有失败的块，重新处理
        if failed_chunks:
            if print_lock:
                with print_lock:
                    print(f"\n  检测到 {len(failed_chunks)} 个块优化失败，重新处理...")
            else:
                print(f"\n  检测到 {len(failed_chunks)} 个块优化失败，重新处理...")

            # 降低并发数，逐个重试失败的块
            for chunk_index, chunk_ctxt in sorted(failed_chunks.items()):
                if print_lock:
                    with print_lock:
                        print(f"  → 重新处理第 {chunk_index}/{total_chunks} 块...")
                else:
                    print(f"  → 重新处理第 {chunk_index}/{total_chunks} 块...")

                try:
                    # 使用更长的超时时间和更多重试次数
                    idx, refined_chunk = self._process_chunk_optimization(
                        chunk_ctxt, chunk_index, total_chunks, title, print_lock,
                        max_retries=5, timeout=600
                    )

                    # 检查是否真正成功
                    original_match = re.search(r'<!-- 需要优化的内容 -->(.*?)<!-- 内容结束 -->',
                                            chunk_ctxt, re.DOTALL)
                    original_content = original_match.group(1).strip() if original_match else chunks[chunk_index-1]

                    if refined_chunk != original_content:
                        # 重试成功，更新结果
                        results[chunk_index] = refined_chunk
                        if print_lock:
                            with print_lock:
                                print(f"    ✓ 第 {chunk_index}/{total_chunks} 块重新处理成功")
                        else:
                            print(f"    ✓ 第 {chunk_index}/{total_chunks} 块重新处理成功")
                    else:
                        if print_lock:
                            with print_lock:
                                print(f"    ⚠ 第 {chunk_index}/{total_chunks} 块仍使用原始内容")
                        else:
                            print(f"    ⚠ 第 {chunk_index}/{total_chunks} 块仍使用原始内容")

                except Exception as e:
                    if print_lock:
                        with print_lock:
                            print(f"    ✗ 第 {chunk_index}/{total_chunks} 块重试仍失败: {str(e)[:50]}")
                    else:
                        print(f"    ✗ 第 {chunk_index}/{total_chunks} 块重试仍失败: {str(e)[:50]}")

            if print_lock:
                with print_lock:
                    print(f"  ✓ 重新处理完成")
            else:
                print(f"  ✓ 重新处理完成")

        # 合并结果（按顺序）
        final_markdown = '\n\n'.join([results[i] for i in sorted(results.keys())])
        return final_markdown

    def _process_chunk_optimization(self, chunk_with_context: str, chunk_index: int,
                                   total_chunks: int, title: str, print_lock: threading.Lock,
                                   max_retries: int = 3, timeout: int = 300) -> tuple[int, str]:
        """
        处理单个文档块的优化（线程安全，带重试机制）

        Args:
            chunk_with_context: 带上下文的块内容
            chunk_index: 块索引
            total_chunks: 总块数
            title: 文档标题
            print_lock: 线程锁
            max_retries: 最大重试次数（默认3次）
            timeout: 超时时间（默认300秒）

        Returns:
            (块索引, 优化后的内容)
        """
        url = f"{self.api_base_url}/chat/completions"

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        prompt = f"""请整理和优化以下Markdown文档片段。要求：

1. **格式修复**：修复Markdown格式错误，确保标题层级正确
2. **清除分页痕迹**：删除所有分页标记（如"---"、"第X页"等分页符）
3. **上下文保持**：
   - 利用<!-- 上下文（前文） -->和<!-- 上下文（后文） -->中的信息
   - 确保被分页打断的内容能够正确合并
   - 保持与前文和后文的连贯性
4. **内容整理**：
   - 合并被分页打断的段落和表格
   - 统一标题风格和格式
   - 修复OCR识别错误（明显的错别字）
   - 行间公式统一用$$来包裹，行内公式用$来包裹
5. **结构优化**：
   - 保持文档原有结构
   - 确保列表、表格格式正确
   - 移除多余的空行
   - 各级标题格式统一
6. **输出要求**：
   - 只输出<!-- 需要优化的内容 -->到<!-- 内容结束 -->之间的优化内容
   - 不要输出上下文部分
   - 不要添加任何解释或说明

文档标题：{title}
当前进度：第 {chunk_index}/{total_chunks} 块

待优化内容：
{chunk_with_context}

请输出优化后的Markdown内容（仅输出需要优化的核心部分）："""

        payload = {
            "model": self.chat_model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False,
            "temperature": 0.1
        }

        # 重试机制
        for attempt in range(max_retries):
            try:
                response = requests.post(url, headers=headers, json=payload, timeout=timeout)
                response.raise_for_status()
                result = response.json()

                if 'choices' in result and len(result['choices']) > 0:
                    content = result['choices'][0].get('message', {}).get('content', '')

                    if print_lock:
                        with print_lock:
                            retry_msg = f" (重试 {attempt}/{max_retries-1})" if attempt > 0 else ""
                            print(f"    ✓ 第 {chunk_index}/{total_chunks} 块优化完成{retry_msg}")

                    return (chunk_index, content.strip())
                else:
                    raise RuntimeError(f"API响应格式异常")

            except Exception as e:
                if attempt < max_retries - 1:
                    # 还有重试机会，等待后重试
                    if print_lock:
                        with print_lock:
                            print(f"    ⚠ 第 {chunk_index}/{total_chunks} 块失败，正在重试 ({attempt+1}/{max_retries}): {str(e)[:50]}...")
                    time.sleep(2 ** attempt)  # 指数退避：2秒，4秒，8秒
                else:
                    # 最后一次尝试也失败了
                    if print_lock:
                        with print_lock:
                            print(f"    ✗ 第 {chunk_index}/{total_chunks} 块优化失败（已重试{max_retries}次）: {str(e)[:50]}...")
                    # 返回原始内容（去除上下文标记）
                    match = re.search(r'<!-- 需要优化的内容 -->(.*?)<!-- 内容结束 -->',
                                    chunk_with_context, re.DOTALL)
                    if match:
                        return (chunk_index, match.group(1).strip())
                    else:
                        return (chunk_index, chunk_with_context)

    def _process_single_page(self, page_num: int, total_pages: int, image,
                            print_lock: threading.Lock, verbose: bool = True) -> tuple[int, str]:
        """
        处理单个PDF页面（线程安全）

        Args:
            page_num: 页码（从1开始）
            total_pages: 总页数
            image: PIL Image对象
            print_lock: 线程锁，用于打印同步
            verbose: 是否显示每页的详细信息

        Returns:
            (页码, Markdown内容)
        """
        try:
            # 将图片转换为base64
            image_base64 = self._image_to_base64(image)

            # 调用API进行转换
            page_markdown = self._call_ocr_api(image_base64)

            # 线程安全的打印
            if verbose:
                with print_lock:
                    print(f"    ✓ 第 {page_num:3d}/{total_pages} 页完成")

            return (page_num, page_markdown)

        except Exception as e:
            # 线程安全的打印
            if verbose:
                with print_lock:
                    print(f"    ✗ 第 {page_num:3d}/{total_pages} 页失败: {e}")
            return (page_num, f"\n\n---\n\n**第 {page_num} 页转换失败**: {e}\n\n---\n\n")

    def _format_time(self, seconds: float) -> str:
        """格式化时间显示"""
        if seconds < 60:
            return f"{seconds:.1f}秒"
        elif seconds < 3600:
            minutes = seconds / 60
            return f"{minutes:.1f}分钟"
        else:
            hours = seconds / 3600
            return f"{hours:.1f}小时"

    def _print_progress(self, completed: int, total: int, start_time: float,
                       failed: int = 0, print_lock: threading.Lock = None):
        """
        打印详细进度信息

        Args:
            completed: 已完成页数
            total: 总页数
            start_time: 开始时间戳
            failed: 失败页数
            print_lock: 线程锁
        """
        elapsed = time.time() - start_time
        progress = (completed / total) * 100

        # 计算处理速度
        if elapsed > 0:
            speed = completed / elapsed
            eta = (total - completed) / speed if speed > 0 else 0
        else:
            speed = 0
            eta = 0

        # 构建进度条
        bar_width = 30
        filled = int(bar_width * completed / total)
        bar = '█' * filled + '░' * (bar_width - filled)

        # 格式化输出
        progress_info = (
            f"\r    [{bar}] {progress:5.1f}% | "
            f"{completed}/{total} 页 | "
            f"速度: {speed:.2f} 页/秒 | "
            f"已用: {self._format_time(elapsed)} | "
            f"剩余: {self._format_time(eta)}"
        )

        if failed > 0:
            progress_info += f" | 失败: {failed}"

        if print_lock:
            with print_lock:
                print(progress_info, end='', flush=True)
        else:
            print(progress_info, end='', flush=True)

    def convert(self, pdf_path: str, output_path: str = None,
               skip_refine: bool = False, max_workers: int = 20,
               verbose: bool = True) -> str:
        """
        转换PDF为Markdown（并行处理）

        Args:
            pdf_path: PDF文件路径
            output_path: 输出文件路径（默认为PDF同名.md）
            skip_refine: 是否跳过AI优化步骤
            max_workers: OCR并行处理的最大线程数
            verbose: 是否显示每页详细信息（默认True）

        Returns:
            输出文件路径
        """
        pdf_path = Path(pdf_path)

        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF文件不存在: {pdf_path}")

        # 设置输出路径
        if output_path is None:
            output_path = pdf_path.with_suffix('.md')
        else:
            output_path = Path(output_path)

        print(f"📄 PDF文件: {pdf_path.name}")
        print(f"📝 输出文件: {output_path.name}")
        print()

        try:
            # 步骤1: OCR识别（并行处理）
            print("步骤 1/2: OCR识别")
            images = self._pdf_to_images(pdf_path)
            total_pages = len(images)
            print(f"  共 {total_pages} 页")
            print(f"  并行设置: {max_workers} 线程")
            print()

            # 创建线程锁用于打印同步
            print_lock = threading.Lock()

            # 存储结果
            results = {}
            failed_count = 0

            # 记录开始时间
            start_time = time.time()

            # 使用线程池并行处理
            with ThreadPoolExecutor(max_workers=max_workers) as executor:
                # 提交所有任务
                future_to_page = {
                    executor.submit(self._process_single_page, i, total_pages, img, print_lock, verbose): i
                    for i, img in enumerate(images, 1)
                }

                # 收集结果
                completed = 0
                for future in as_completed(future_to_page):
                    page_num = future_to_page[future]
                    try:
                        page_num, markdown = future.result()
                        results[page_num] = markdown
                        completed += 1

                        # 显示详细进度
                        self._print_progress(completed, total_pages, start_time, failed_count, print_lock)

                    except Exception as e:
                        completed += 1
                        failed_count += 1
                        results[page_num] = f"\n\n---\n\n**第 {page_num} 页处理异常**: {e}\n\n---\n\n"
                        with print_lock:
                            print(f"\n    ✗ 第 {page_num} 页异常: {e}")

            # 完成进度显示
            elapsed_time = time.time() - start_time
            print()  # 换行
            print(f"  ✓ OCR识别完成")
            print(f"  📊 统计: 成功 {total_pages - failed_count}/{total_pages} 页 | 失败 {failed_count} 页")
            print(f"  ⏱️  总耗时: {self._format_time(elapsed_time)}")
            print(f"  🚀 平均速度: {total_pages / elapsed_time:.2f} 页/秒")

            # 按页码顺序合并结果
            all_markdown = [results[i] for i in sorted(results.keys())]
            ocr_markdown = "\n\n---\n\n".join(all_markdown)

            # 步骤2: AI优化（可选）
            if skip_refine:
                print("\n步骤 2/2: 跳过优化（仅OCR模式）")
                final_markdown = ocr_markdown
            else:
                print("\n步骤 2/2: AI优化")
                print("  正在优化Markdown格式...")
                refine_start = time.time()
                try:
                    # 使用分块优化，自动处理长文档
                    final_markdown = self._refine_markdown_chunked(
                        ocr_markdown,
                        pdf_path.stem,
                        max_workers=max_workers,
                        print_lock=print_lock
                    )
                    refine_time = time.time() - refine_start
                    print(f"  ✓ 优化完成 (耗时: {self._format_time(refine_time)})")
                except Exception as e:
                    print(f"  ⚠  优化失败: {e}")
                    print(f"  → 使用OCR原始结果")
                    final_markdown = ocr_markdown

            # 保存结果
            print(f"\n💾 保存文件...")
            save_start = time.time()
            with _workspace.open_file(output_path, 'w', encoding='utf-8') as f:
                f.write(f"# {pdf_path.stem}\n\n")
                f.write(final_markdown)
            save_time = time.time() - save_start

            total_time = time.time() - start_time
            print(f"  ✓ 文件已保存 (耗时: {self._format_time(save_time)})")
            print()
            print(f"{'='*60}")
            print(f"✅ 转换完成!")
            print(f"{'='*60}")
            print(f"📄 输出文件: {output_path}")
            print(f"⏱️  总耗时: {self._format_time(total_time)}")
            print(f"📊 文件大小: {output_path.stat().st_size / 1024:.1f} KB")
            print(f"{'='*60}")

            return str(output_path)

        except Exception as e:
            print(f"\n❌ 转换失败: {e}")
            raise


def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(
        description='简单的PDF转Markdown工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用 SiliconFlow DeepSeek-OCR API 进行 PDF 到 Markdown 的转换。

配置方式（按优先级排序）:
  1. config.json 文件（推荐，自动查找）
  2. 环境变量 SILICONFLOW_API_KEY
  3. 命令行参数 --api-key

示例用法:
  # 基本使用（自动使用config.json中的配置）
  python pdf_to_md.py document.pdf

  # 指定输出文件
  python pdf_to_md.py document.pdf -o output.md

  # 仅OCR模式（跳过AI优化）
  python pdf_to_md.py document.pdf --skip-refine

  # 使用命令行指定API密钥（覆盖config.json）
  python pdf_to_md.py document.pdf --api-key your_api_key

  # 使用自定义配置文件
  python pdf_to_md.py document.pdf --config /path/to/config.json

  # 自定义并行线程数
  python pdf_to_md.py document.pdf --max-workers 10

  # 安静模式（仅显示总体进度，不显示每页详情）
  python pdf_to_md.py document.pdf --quiet

config.json 格式:
  {
    "api_key": "your_api_key",
    "api_base_url": "https://api.siliconflow.cn/v1"
  }

获取API密钥: https://cloud.siliconflow.cn
        """
    )

    parser.add_argument(
        'pdf_file',
        help='要转换的PDF文件路径'
    )

    parser.add_argument(
        '-o', '--output',
        help='输出文件路径（默认为PDF同名.md）'
    )

    parser.add_argument(
        '--api-key',
        help='SiliconFlow API密钥（优先级最高，覆盖配置文件和环境变量）'
    )

    parser.add_argument(
        '--api-base-url',
        help='API基础URL（覆盖配置文件，默认从config.json读取）'
    )

    parser.add_argument(
        '--config',
        help='配置文件路径（默认自动查找config.json）'
    )

    parser.add_argument(
        '--skip-refine',
        action='store_true',
        help='跳过AI优化步骤，仅保留OCR原始结果'
    )

    parser.add_argument(
        '--max-workers',
        type=int,
        default=20,
        help='OCR并行处理的最大线程数（默认: 20）'
    )

    parser.add_argument(
        '--quiet', '-q',
        action='store_true',
        help='安静模式，不显示每页的详细信息，仅显示总体进度'
    )

    args = parser.parse_args()

    # 按优先级获取配置：
    # 1. 命令行参数（最高优先级）
    # 2. 环境变量
    # 3. 配置文件（config.json）
    # 4. 默认值

    # 从配置文件加载
    config = load_config(args.config)

    # 获取API密钥（优先级：命令行 > 环境变量 > 配置文件）
    api_key = args.api_key or os.environ.get('SILICONFLOW_API_KEY') or config.get('api_key')

    # 获取API基础URL（优先级：命令行 > 配置文件 > 默认值）
    api_base_url = args.api_base_url or config.get('api_base_url', 'https://api.siliconflow.cn/v1')

    if not api_key:
        print("❌ 未提供API密钥")
        print("\n💡 请通过以下方式之一提供API密钥：")
        print("   1. 创建 config.json 文件: {\"api_key\": \"your_key\"}")
        print("   2. 命令行参数: --api-key your_key")
        print("   3. 环境变量: export SILICONFLOW_API_KEY=your_key")
        print("\n🔗 获取API密钥: https://cloud.siliconflow.cn")
        sys.exit(1)

    # 创建转换器并执行转换
    converter = SimplePDFConverter(
        api_key=api_key,
        api_base_url=api_base_url
    )

    try:
        converter.convert(
            pdf_path=args.pdf_file,
            output_path=args.output,
            skip_refine=args.skip_refine,
            max_workers=args.max_workers,
            verbose=not args.quiet
        )
    except Exception as e:
        print(f"\n错误: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
