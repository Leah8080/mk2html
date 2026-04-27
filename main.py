#!/usr/bin/env python3
"""
Markdown to HTML Converter
将 Markdown 文档转换为 HTML 文件，支持单文件和批量处理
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

    print(f"转换成功: {input_path.name} -> {output_path.name}")
    return html_template


def batch_convert(
    input_dir: str,
    recursive: bool = False,
    embed_css: bool = False,
):
    """
    批量转换目录下的所有 Markdown 文件

    Args:
        input_dir: 输入目录路径
        recursive: 是否递归处理子目录
        embed_css: 是否嵌入 CSS 样式
    """
    input_path = Path(input_dir).resolve()

    # 检查输入目录是否存在
    if not input_path.exists():
        raise FileNotFoundError(f"输入目录不存在: {input_dir}")

    if not input_path.is_dir():
        raise NotADirectoryError(f"不是一个有效的目录: {input_dir}")

    # 查找所有 Markdown 文件
    pattern = "**/*.md" if recursive else "*.md"
    md_files = list(input_path.glob(pattern))

    if not md_files:
        print(f"在 {input_dir} 中没有找到 Markdown 文件")
        return

    print(f"找到 {len(md_files)} 个 Markdown 文件")
    print("-" * 50)

    # 创建统一的输出目录（在输入目录的根目录下创建 out 文件夹）
    out_dir = input_path / "out"
    out_dir.mkdir(exist_ok=True)
    print(f"输出目录: {out_dir}")
    print()

    success_count = 0
    failed_count = 0

    for md_file in md_files:
        try:
            # 计算相对于输入目录的路径
            relative_path = md_file.relative_to(input_path)

            # 在 out 目录下保持相同的目录结构
            output_file = out_dir / relative_path.with_suffix(".html")
            output_file.parent.mkdir(parents=True, exist_ok=True)

            # 转换文件
            convert_markdown_to_html(
                input_file=str(md_file),
                output_file=str(output_file),
                embed_css=embed_css,
            )
            success_count += 1

        except Exception as e:
            print(f"转换失败 {md_file.name}: {e}")
            failed_count += 1

    print("-" * 50)
    print(f"批量转换完成: 成功 {success_count} 个, 失败 {failed_count} 个")
    print(f"输出目录: {out_dir}")


def interactive_mode():
    """交互式模式：提示用户输入路径"""
    print("=" * 60)
    print("Markdown 转 HTML 批量转换工具")
    print("=" * 60)
    print()

    # 获取用户输入的路径
    while True:
        input_dir = input("请输入要处理的目录路径 (输入 q 退出): ").strip()

        if input_dir.lower() == "q":
            print("已退出")
            return

        if not input_dir:
            print("路径不能为空，请重新输入")
            continue

        input_path = Path(input_dir)

        if not input_path.exists():
            print(f"路径不存在: {input_dir}")
            continue

        if not input_path.is_dir():
            print(f"不是一个目录: {input_dir}")
            continue

        break

    # 询问是否递归处理子目录
    while True:
        recursive_input = input("是否递归处理子目录? (y/n, 默认 n): ").strip().lower()
        if recursive_input in ["", "n", "no"]:
            recursive = False
            break
        elif recursive_input in ["y", "yes"]:
            recursive = True
            break
        else:
            print("请输入 y 或 n")

    # 询问是否嵌入 CSS
    while True:
        css_input = input("是否将 CSS 嵌入 HTML? (y/n, 默认 n): ").strip().lower()
        if css_input in ["", "n", "no"]:
            embed_css = False
            break
        elif css_input in ["y", "yes"]:
            embed_css = True
            break
        else:
            print("请输入 y 或 n")

    print()
    print("开始批量转换...")
    print()

    # 执行批量转换
    batch_convert(
        input_dir=input_dir,
        recursive=recursive,
        embed_css=embed_css,
    )


def main():
    """命令行入口"""
    parser = argparse.ArgumentParser(
        description="将 Markdown 文件转换为 HTML（支持单文件和批量处理）",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 交互式模式（会提示输入路径）
  %(prog)s

  # 单文件转换
  %(prog)s input.md                     # 输出为 input.html
  %(prog)s input.md -o output.html      # 指定输出文件
  %(prog)s input.md --title "我的文档"   # 指定页面标题
  %(prog)s input.md --embed-css         # 嵌入 CSS 样式

  # 批量转换
  %(prog)s --batch /path/to/docs        # 批量转换指定目录下的所有 .md 文件
  %(prog)s --batch /path/to/docs -r     # 递归处理子目录
  %(prog)s --batch /path/to/docs --embed-css  # 嵌入 CSS 样式
        """,
    )

    # 单文件转换参数
    parser.add_argument("input", nargs="?", help="输入的 Markdown 文件路径")
    parser.add_argument(
        "-o", "--output", help="输出的 HTML 文件路径（默认为输入文件名.html）"
    )
    parser.add_argument("--title", help="HTML 页面标题（默认使用文件名）")
    parser.add_argument(
        "--embed-css", action="store_true", help="将 CSS 样式嵌入 HTML 文件"
    )

    # 批量转换参数
    parser.add_argument(
        "-b", "--batch", metavar="DIR", help="批量转换指定目录下的所有 Markdown 文件"
    )
    parser.add_argument(
        "-r", "--recursive", action="store_true", help="递归处理子目录"
    )

    # 交互式模式
    parser.add_argument(
        "-i", "--interactive", action="store_true", help="交互式模式（提示输入路径）"
    )

    args = parser.parse_args()

    try:
        # 交互式模式
        if args.interactive or (args.input is None and args.batch is None):
            interactive_mode()
            return

        # 批量转换模式
        if args.batch:
            batch_convert(
                input_dir=args.batch,
                recursive=args.recursive,
                embed_css=args.embed_css,
            )
            return

        # 单文件转换模式
        if args.input:
            convert_markdown_to_html(
                input_file=args.input,
                output_file=args.output,
                title=args.title,
                embed_css=args.embed_css,
            )
            return

        # 如果没有任何参数，显示帮助
        parser.print_help()

    except FileNotFoundError as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)
    except NotADirectoryError as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n操作已取消")
        sys.exit(0)
    except Exception as e:
        print(f"转换失败: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
