"""
交互式命令行逻辑
"""

import sys
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.traceback import install

from .converter import convert_markdown_to_html
from .themes import THEMES

# 初始化 Rich 控制台
console = Console()
install(show_locals=True)

def batch_convert(
    input_dir: str,
    recursive: bool = False,
    theme_key: str = "default",
    no_css: bool = False,
    inline_images: bool = True,
):
    """批量转换目录下的所有 Markdown 文件"""
    input_path = Path(input_dir).resolve()
    if not input_path.exists() or not input_path.is_dir():
        console.print(f"[red]路径错误: {input_dir}[/red]")
        return

    pattern = "**/*.md" if recursive else "*.md"
    md_files = list(input_path.glob(pattern))

    if not md_files:
        console.print(f"[yellow]在 {input_dir} 中没有找到 Markdown 文件[/yellow]")
        return

    out_dir = input_path / "out"
    out_dir.mkdir(exist_ok=True)

    console.print(
        Panel(
            f"找到 [bold cyan]{len(md_files)}[/bold cyan] 个 Markdown 文件\n"
            f"输出目录: [bold magenta]{out_dir}[/bold magenta]\n"
            f"当前主题: [bold green]{THEMES[theme_key]['name']}[/bold green]",
            title="[bold blue]开始批量转换[/bold blue]",
            border_style="blue",
            expand=False,
        )
    )

    success_count = 0
    failed_count = 0

    results_table = Table(title="转换结果", show_header=True, header_style="bold magenta")
    results_table.add_column("文件名", style="cyan")
    results_table.add_column("状态", style="dim", width=12)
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
                    theme_key=theme_key,
                    no_css=no_css,
                    inline_images=inline_images,
                )
                results_table.add_row(
                    md_file.name,
                    "[bold green]OK[/bold green]",
                    str(output_file.relative_to(out_dir)),
                )
                success_count += 1
            except Exception as e:
                results_table.add_row(
                    md_file.name,
                    "[bold red]FAIL[/bold red]",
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

def interactive_mode():
    """交互式模式：提示用户输入路径和选项"""
    console.print(
        Panel(
            "[bold cyan]Markdown 转 HTML 批量转换工具 (MK2HTML Mk2)[/bold cyan]\n"
            "[dim]支持语法高亮、元数据解析与多主题切换[/dim]",
            border_style="bright_blue",
            expand=False,
        )
    )

    # 1. 获取目录
    input_dir = None
    while True:
        input_dir = Prompt.ask("请输入要处理的目录路径 (输入[bold red]q[/bold red]退出)").strip()
        if input_dir.lower() == "q":
            console.print("[yellow]已退出[/yellow]")
            return
        if not input_dir:
            continue
        input_path = Path(input_dir).resolve()
        if input_path.exists() and input_path.is_dir():
            break
        console.print(f"[red]目录不存在: {input_dir}[/red]")

    # 2. 选择主题
    theme_options = {str(i+1): k for i, k in enumerate(THEMES.keys())}
    theme_menu = "\n".join([f"[{i}] {THEMES[k]['name']}" for i, k in theme_options.items()])
    console.print(f"\n[bold]请选择主题:[/bold]\n{theme_menu}")
    
    theme_idx = Prompt.ask("选择主题序号", choices=list(theme_options.keys()), default="1")
    theme_key = theme_options[theme_idx]

    # 3. 其他选项
    recursive = Confirm.ask("是否递归处理子目录?", default=False)
    inline_images = Confirm.ask("是否将本地图片内联到 HTML 中 (实现单文件携带)?", default=True)
    no_css = False  # 始终开启样式与高亮

    console.print("\n[bold green]设置完成，开始处理...[/bold green]\n")

    batch_convert(
        input_dir=input_dir, 
        recursive=recursive, 
        theme_key=theme_key, 
        no_css=no_css,
        inline_images=inline_images
    )

def main():
    """程序总入口"""
    # 设置 Windows 终端编码为 UTF-8
    if sys.platform == "win32":
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

    try:
        interactive_mode()
    except KeyboardInterrupt:
        console.print("\n[yellow]操作已取消[/yellow]")
        sys.exit(0)
    except Exception as e:
        console.print(f"\n[red]程序发生错误: {e}[/red]")
        # 若需要更详细的错误可以用 rprint 或 console.print_exception()
        sys.exit(1)
