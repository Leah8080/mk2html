"""
核心 Markdown 转换逻辑
"""

import markdown
import base64
import re
import mimetypes
from pathlib import Path
from pygments.formatters import HtmlFormatter
from markdown.extensions.extra import ExtraExtension
from markdown.extensions.toc import TocExtension
from markdown.extensions.codehilite import CodeHiliteExtension
from markdown.extensions.meta import MetaExtension

from .themes import HTML_TEMPLATE, THEMES

def _inline_images(html_content: str, base_path: Path) -> str:
    """
    将 HTML 中的本地图片转换为 Base64 编码
    """
    def replace_src(match):
        src = match.group(2)
        # 忽略远程链接和 Base64
        if src.startswith(('http://', 'https://', 'data:')):
            return match.group(0)
        
        img_path = (base_path / src).resolve()
        if img_path.exists() and img_path.is_file():
            mime_type, _ = mimetypes.guess_type(str(img_path))
            if not mime_type:
                mime_type = "image/png"
            
            try:
                with open(img_path, "rb") as img_f:
                    encoded_str = base64.b64encode(img_f.read()).decode('utf-8')
                return f'{match.group(1)}="data:{mime_type};base64,{encoded_str}"'
            except Exception:
                return match.group(0)
        return match.group(0)

    # 匹配 src="..." 或 src='...'
    img_pattern = re.compile(r'(src)=["\'](.+?)["\']', re.IGNORECASE)
    return img_pattern.sub(replace_src, html_content)


def convert_markdown_to_html(
    input_file: str,
    output_file: str = None,
    theme_key: str = "default",
    no_css: bool = False,
    inline_images: bool = True,
) -> str:
    """
    将单个 Markdown 文件转换为 HTML
    """
    input_path = Path(input_file).resolve()
    if not input_path.exists():
        raise FileNotFoundError(f"输入文件不存在: {input_file}")

    with open(input_path, "r", encoding="utf-8") as f:
        text = f.read()

    # 主题配置
    theme = THEMES.get(theme_key, THEMES["default"])
    use_toc = theme.get("has_toc", False)

    # Markdown 扩展配置
    extensions = [
        ExtraExtension(),
        TocExtension(title="目录", baselevel=1) if use_toc else TocExtension(marker=""),
        MetaExtension(),
        CodeHiliteExtension(guess_lang=True, use_pygments=True, noclasses=False),
        "markdown.extensions.nl2br",
        "markdown.extensions.sane_lists",
    ]

    # 执行转换
    md = markdown.Markdown(extensions=extensions)
    html_body = md.convert(text)
    
    # 提取目录 (如果启用)
    toc_html = ""
    if use_toc and hasattr(md, 'toc'):
        # 包装一层 sidebar
        toc_html = f'<nav class="sidebar">{md.toc}</nav>'
    
    # 图片内联处理
    if inline_images:
        html_body = _inline_images(html_body, input_path.parent)
    
    # 获取元数据
    meta = getattr(md, 'Meta', {})
    title = meta.get('title', [input_path.stem])[0]
    
    # 生成 Pygments CSS
    pygments_css = ""
    if not no_css:
        pygments_style = theme.get("pygments_style")
        if pygments_style:
            pygments_css = HtmlFormatter(style=pygments_style).get_style_defs('.codehilite')

    # 组装 HTML
    html = HTML_TEMPLATE.format(
        title=title,
        css=theme["css"] if not no_css else "",
        pygments_css=pygments_css if not no_css else "",
        body=html_body,
        toc_html=toc_html,
        has_toc_class="has-toc" if use_toc else ""
    )

    # 写入文件
    output_path = Path(output_file) if output_file else input_path.with_suffix(".html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    return html
