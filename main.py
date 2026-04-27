#!/usr/bin/env python3
"""
Markdown to HTML Converter
将 Markdown 文档转换为 HTML 文件，支持单文件和批量处理
"""

import sys
import argparse
from pathlib import Path

import markdown
from markdown.extensions.extra import ExtraExtension
from markdown.extensions.toc import TocExtension
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich import print as rprint
from rich.traceback import install

# 设置 Windows 终端编码为 UTF-8
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# 初始化 Rich 控制台
console = Console()
# 安装美化异常跟踪
install(show_locals=True)


# ============================================================
# 模块级常量
# ============================================================

CSS_STYLE = """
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

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    {css}
</head>
<body>
    <div class="container">
        {body}
    </div>
</body>
</html>"""

MARKDOWN_EXTENSIONS = [
    ExtraExtension(),
    TocExtension(),
    "markdown.extensions.nl2br",
    "markdown.extensions.sane_lists",
    "markdown.extensions.meta",
]


# ============================================================
# 核心功能
# ============================================================

def convert_markdown_to_html(
    input_file: str,
    output_file: str = None,
    title: str = None,
    no_css: bool = False,
) -> str:
    """
    将单个 Markdown 文件转换为 HTML

    Args:
        input_file: 输入的 Markdown 文件路径
        output_file: 输出的 HTML 文件路径（可选，默认与输入同名的 .html）
        title: HTML 页面标题（可选，默认使用文件名）
        no_css: 不嵌入 CSS 样式（默认会嵌入）

    Returns:
        生成的 HTML 内容
    """
    input_path = Path(input_file)

    if not input_path.exists():
        raise FileNotFoundError(f"输入文件不存在: {input_file}")

    with open(input_path, "r", encoding="utf-8") as f:
        markdown_content = f.read()

    # 转换 Markdown 为 HTML
    html_body = markdown.markdown(markdown_content, extensions=MARKDOWN_EXTENSIONS)

    # 组装 HTML
    html = HTML_TEMPLATE.format(
        title=title or input_path.stem,
        css=CSS_STYLE if not no_css else "",
        body=html_body,
    )

    # 写入文件
    output_path = Path(output_file) if output_file else input_path.with_suffix(".html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    # console.print(f"[green]转换成功:[/green] {input_path.name} -> {output_path.name}")
    return html


def batch_convert(
    input_dir: str,
    recursive: bool = False,
    no_css: bool = False,
):
    """
    批量转换目录下的所有 Markdown 文件

    Args:
        input_dir: 输入目录路径
        recursive: 是否递归处理子目录
        no_css: 不嵌入 CSS 样式
    """
    input_path = Path(input_dir).resolve()

    if not input_path.exists():
        raise FileNotFoundError(f"输入目录不存在: {input_dir}")
    if not input_path.is_dir():
        raise NotADirectoryError(f"不是一个有效的目录: {input_dir}")

    # 查找所有 Markdown 文件
    pattern = "**/*.md" if recursive else "*.md"
    md_files = list(input_path.glob(pattern))

    if not md_files:
        console.print(f"[yellow]在 {input_dir} 中没有找到 Markdown 文件[/yellow]")
        return

    # 统一的输出目录
    out_dir = input_path / "out"
    out_dir.mkdir(exist_ok=True)

    console.print(
        Panel(
            f"找到 [bold cyan]{len(md_files)}[/bold cyan] 个 Markdown 文件\n"
            f"输出目录: [bold magenta]{out_dir}[/bold magenta]",
            title="[bold blue]开始批量转换[/bold blue]",
            border_style="blue",
            expand=False,
        )
    )

    success_count = 0
    failed_count = 0

    results_table = Table(title="转换结果", show_header=True, header_style="bold magenta")
    results_table.add_column("状态", style="dim", width=12)
    results_table.add_column("文件名", style="cyan")
    results_table.add_column("输出路径", style="green")

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TaskProgressColumn(),
        console=console,
    ) as progress:
        task = progress.add_task("[cyan]正在转换文档...", total=len(md_files))

        for md_file in md_files:
            try:
                relative_path = md_file.relative_to(input_path)
                output_file = out_dir / relative_path.with_suffix(".html")
                output_file.parent.mkdir(parents=True, exist_ok=True)

                convert_markdown_to_html(
                    input_file=str(md_file),
                    output_file=str(output_file),
                    no_css=no_css,
                )
                results_table.add_row(
                    "[bold green]OK[/bold green]",
                    md_file.name,
                    str(output_file.relative_to(out_dir)),
                )
                success_count += 1
            except Exception as e:
                results_table.add_row(
                    "[bold red]FAIL[/bold red]",
                    md_file.name,
                    f"[red]{str(e)}[/red]",
                )
                failed_count += 1
            finally:
                progress.update(task, advance=1)

    console.print(results_table)

    summary_panel = Panel(
        f"批量转换完成!\n"
        f"成功: [bold green]{success_count}[/bold green]\n"
        f"失败: [bold red]{failed_count}[/bold red]\n"
        f"输出目录: [bold blue]{out_dir}[/bold blue]",
        title="[bold green]转换摘要[/bold green]",
        border_style="green" if failed_count == 0 else "yellow",
        expand=False,
    )
    console.print(summary_panel)


# ============================================================
# 交互式模式
# ============================================================

def _ask_yes_no(prompt: str, default: bool = False) -> bool:
    """询问用户 yes/no 问题，返回布尔值 (已由 Confirm.ask 替代，此处保留兼容或直接在调用处修改)"""
    return Confirm.ask(prompt, default=default)


def interactive_mode():
    """交互式模式：提示用户输入路径和选项"""
    console.print(
        Panel(
            "[bold cyan]Markdown 转 HTML 批量转换工具[/bold cyan]\n"
            "[dim]简单、快速、美观的文档转换利器[/dim]",
            border_style="bright_blue",
            expand=False,
        )
    )

    # 获取用户输入的路径
    input_dir = None
    while True:
        input_dir = Prompt.ask("请输入要处理的目录路径 (输入 [bold red]q[/bold red] 退出)").strip()
        if input_dir.lower() == "q":
            console.print("[yellow]已退出[/yellow]")
            return
        if not input_dir:
            console.print("[red]路径不能为空，请重新输入[/red]")
            continue

        input_path = Path(input_dir).resolve()
        if not input_path.exists():
            console.print(f"[red]路径不存在: {input_dir}[/red]")
            continue
        if not input_path.is_dir():
            console.print(f"[red]不是一个目录: {input_dir}[/red]")
            continue
        break

    # 询问选项
    recursive = Confirm.ask("是否递归处理子目录?", default=False)
    no_css = not Confirm.ask("是否嵌入 CSS 样式?", default=True)

    console.print("\n[bold green]设置完成，开始处理...[/bold green]\n")

    batch_convert(input_dir=input_dir, recursive=recursive, no_css=no_css)


# ============================================================
# 命令行入口
# ============================================================

def main():
    """命令行入口"""
    parser = argparse.ArgumentParser(
        description="将 Markdown 文件转换为 HTML（支持单文件和批量处理）",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 交互式模式（会提示输入路径）
  %(prog)s

  # 单文件转换（默认嵌入 CSS）
  %(prog)s input.md                     # 输出为 input.html
  %(prog)s input.md -o output.html      # 指定输出文件
  %(prog)s input.md --title "我的文档"   # 指定页面标题
  %(prog)s input.md --no-css            # 不嵌入 CSS 样式

  # 批量转换
  %(prog)s --batch /path/to/docs        # 批量转换指定目录下的所有 .md 文件
  %(prog)s --batch /path/to/docs -r     # 递归处理子目录
  %(prog)s --batch /path/to/docs --no-css  # 不嵌入 CSS 样式
        """,
    )

    # 单文件转换参数
    parser.add_argument("input", nargs="?", help="输入的 Markdown 文件路径")
    parser.add_argument("-o", "--output", help="输出的 HTML 文件路径")
    parser.add_argument("--title", help="HTML 页面标题（默认使用文件名）")
    parser.add_argument(
        "--no-css", action="store_true", help="不嵌入 CSS 样式（默认会嵌入）"
    )

    # 批量转换参数
    parser.add_argument(
        "-b", "--batch", metavar="DIR", help="批量转换指定目录下的所有 Markdown 文件"
    )
    parser.add_argument("-r", "--recursive", action="store_true", help="递归处理子目录")

    # 交互式模式
    parser.add_argument(
        "-i", "--interactive", action="store_true", help="交互式模式（提示输入路径）"
    )

    args = parser.parse_args()

    try:
        # 交互式模式 / 无参数默认进入
        if args.interactive or (args.input is None and args.batch is None):
            interactive_mode()
            return

        # 批量转换模式
        if args.batch:
            batch_convert(
                input_dir=args.batch,
                recursive=args.recursive,
                no_css=args.no_css,
            )
            return

        # 单文件转换模式
        if args.input:
            convert_markdown_to_html(
                input_file=args.input,
                output_file=args.output,
                title=args.title,
                no_css=args.no_css,
            )
            console.print(f"\n[bold green]✓ 成功转换:[/bold green] {args.input}")
            return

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
