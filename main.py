#!/usr/bin/env python3
"""
Markdown to HTML Converter
将 Markdown 文档转换为 HTML 文件
"""

import argparse
import sys
from pathlib import Path

import markdown
from markdown.extensions import Extension
from markdown.extensions.extra import ExtraExtension
from markdown.extensions.codehilite import CodeHiliteExtension
from markdown.extensions.toc import TocExtension
from markdown.extensions.tables import TableExtension
from markdown.extensions.fenced_code import FencedCodeExtension


def convert_markdown_to_html(
    input_file: str,
    output_file: str = None,
    title: str = None,
    embed_css: bool = False,
) -> str:
    """
    将 Markdown 文件转换为 HTML

    Args:
        input_file: 输入的 Markdown 文件路径
        output_file: 输出的 HTML 文件路径（可选，默认为输入文件名.html）
        title: HTML 页面标题（可选，默认使用文件名）
        embed_css: 是否嵌入 CSS 样式

    Returns:
        生成的 HTML 内容
    """
    input_path = Path(input_file)

    # 检查输入文件是否存在
    if not input_path.exists():
        raise FileNotFoundError(f"输入文件不存在: {input_file}")

    # 读取 Markdown 内容
    with open(input_path, "r", encoding="utf-8") as f:
        markdown_content = f.read()

    # 配置 Markdown 扩展
    extensions = [
        ExtraExtension(),  # 包含 abbreviations, attributes, definition-lists, footnotes, tables, md_in_html
        FencedCodeExtension(),  # 围栏代码块
        TableExtension(),  # 表格支持
        TocExtension(permalink=True),  # 目录和锚点
        "markdown.extensions.nl2br",  # 换行转 <br>
        "markdown.extensions.sane_lists",  # 更合理的列表处理
        "markdown.extensions.meta",  # 元数据支持
    ]

    # 转换 Markdown 为 HTML
    html_body = markdown.markdown(markdown_content, extensions=extensions)

    # 获取页面标题
    if title is None:
        title = input_path.stem

    # CSS 样式
    css_style = """
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            background-color: #f5f5f5;
            padding: 20px;
        }
        .container {
            max-width: 900px;
            margin: 0 auto;
            background-color: white;
            padding: 40px;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        h1, h2, h3, h4, h5, h6 {
            margin-top: 1.5em;
            margin-bottom: 0.5em;
            color: #2c3e50;
        }
        h1 {
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
        }
        p {
            margin-bottom: 1em;
        }
        a {
            color: #3498db;
            text-decoration: none;
        }
        a:hover {
            text-decoration: underline;
        }
        code {
            background-color: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: "Courier New", Courier, monospace;
            font-size: 0.9em;
        }
        pre {
            background-color: #f4f4f4;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
            margin-bottom: 1em;
        }
        pre code {
            background-color: transparent;
            padding: 0;
        }
        table {
            border-collapse: collapse;
            width: 100%;
            margin-bottom: 1em;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }
        th {
            background-color: #3498db;
            color: white;
        }
        tr:nth-child(even) {
            background-color: #f9f9f9;
        }
        blockquote {
            border-left: 4px solid #3498db;
            padding-left: 20px;
            margin: 1em 0;
            color: #666;
            font-style: italic;
        }
        ul, ol {
            margin-left: 2em;
            margin-bottom: 1em;
        }
        img {
            max-width: 100%;
            height: auto;
        }
        hr {
            border: none;
            border-top: 2px solid #eee;
            margin: 2em 0;
        }
    </style>
    """

    # 构建完整的 HTML
    html_template = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    {css_style if embed_css else ""}
</head>
<body>
    <div class="container">
        {html_body}
    </div>
</body>
</html>"""

    # 确定输出文件路径
    if output_file is None:
        output_path = input_path.with_suffix(".html")
    else:
        output_path = Path(output_file)

    # 写入 HTML 文件
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_template)

    print(f"转换成功: {input_path} -> {output_path}")
    return html_template


def main():
    """命令行入口"""
    parser = argparse.ArgumentParser(
        description="将 Markdown 文件转换为 HTML",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s input.md                     # 输出为 input.html
  %(prog)s input.md -o output.html      # 指定输出文件
  %(prog)s input.md --title "我的文档"   # 指定页面标题
  %(prog)s input.md --embed-css         # 嵌入 CSS 样式
        """,
    )

    parser.add_argument("input", help="输入的 Markdown 文件路径")
    parser.add_argument(
        "-o", "--output", help="输出的 HTML 文件路径（默认为输入文件名.html）"
    )
    parser.add_argument("--title", help="HTML 页面标题（默认使用文件名）")
    parser.add_argument(
        "--embed-css", action="store_true", help="将 CSS 样式嵌入 HTML 文件"
    )

    args = parser.parse_args()

    try:
        convert_markdown_to_html(
            input_file=args.input,
            output_file=args.output,
            title=args.title,
            embed_css=args.embed_css,
        )
    except FileNotFoundError as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"转换失败: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
