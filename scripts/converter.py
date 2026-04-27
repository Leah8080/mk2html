"""
核心 Markdown 转换逻辑
"""

import markdown
from pathlib import Path
from pygments.formatters import HtmlFormatter
from markdown.extensions.extra import ExtraExtension
from markdown.extensions.toc import TocExtension
from markdown.extensions.codehilite import CodeHiliteExtension
from markdown.extensions.meta import MetaExtension

from .themes import HTML_TEMPLATE, THEMES

def convert_markdown_to_html(
    input_file: str,
    output_file: str = None,
    theme_key: str = "default",
    no_css: bool = False,
) -> str:
    """
    将单个 Markdown 文件转换为 HTML
    """
    input_path = Path(input_file).resolve()
    if not input_path.exists():
        raise FileNotFoundError(f"输入文件不存在: {input_file}")

    with open(input_path, "r", encoding="utf-8") as f:
        text = f.read()

    # Markdown 扩展配置
    extensions = [
        ExtraExtension(),
        TocExtension(),
        MetaExtension(),
        CodeHiliteExtension(guess_lang=True, use_pygments=True, noclasses=False),
        "markdown.extensions.nl2br",
        "markdown.extensions.sane_lists",
    ]

    # 执行转换
    md = markdown.Markdown(extensions=extensions)
    html_body = md.convert(text)
    
    # 获取元数据
    meta = getattr(md, 'Meta', {})
    title = meta.get('title', [input_path.stem])[0]
    
    # 主题处理
    theme = THEMES.get(theme_key, THEMES["default"])
    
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
    )

    # 写入文件
    output_path = Path(output_file) if output_file else input_path.with_suffix(".html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    return html
