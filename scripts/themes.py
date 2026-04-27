"""
HTML 模板与 CSS 主题定义
"""

# 支持侧边栏的通用模板
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
    {css}
    {pygments_css}
    </style>
</head>
<body>
    <div class="app-wrapper {has_toc_class}">
        {toc_html}
        <main class="main-content">
            <div class="container">
                {body}
            </div>
        </main>
    </div>
</body>
</html>"""

# ============================================================
# 基础 CSS 片段
# ============================================================

TOC_LAYOUT_CSS = """
    .app-wrapper.has-toc { display: flex; flex-direction: row-reverse; justify-content: flex-end; }
    .sidebar { width: 260px; height: 100vh; position: sticky; top: 0; padding: 20px; border-right: 1px solid #eee; overflow-y: auto; background: inherit; font-size: 0.9em; }
    .sidebar h2 { font-size: 1.1em; margin-bottom: 15px; border: none; }
    .sidebar ul { list-style: none; margin-left: 10px; padding-left: 0; }
    .sidebar li { margin-bottom: 8px; }
    .sidebar a { color: inherit; text-decoration: none; opacity: 0.8; }
    .sidebar a:hover { opacity: 1; color: #3498db; }
    .main-content { flex: 1; min-width: 0; }
    @media (max-width: 1000px) {
        .app-wrapper.has-toc { flex-direction: column; }
        .sidebar { width: 100%; height: auto; position: relative; border-right: none; border-bottom: 1px solid #eee; }
    }
"""

# ============================================================
# 主题定义
# ============================================================

THEMES = {
    "minimal": {
        "name": "极简风格 (体积最小)",
        "has_toc": False,
        "css": """
            body { font-family: sans-serif; line-height: 1.5; max-width: 800px; margin: auto; padding: 2em; color: #1a1a1a; }
            h1, h2, h3 { border-bottom: 1px solid #ccc; padding-bottom: 5px; }
            pre { background: #f0f0f0; padding: 10px; border-radius: 3px; overflow: auto; }
            code { background: #f0f0f0; padding: 2px 4px; border-radius: 3px; font-size: 0.9em; }
            blockquote { border-left: 5px solid #ccc; padding-left: 15px; color: #666; margin: 1em 0; }
            table { border-collapse: collapse; width: 100%; }
            th, td { border: 1px solid #ccc; padding: 8px; text-align: left; }
            img { max-width: 100%; }
        """,
        "pygments_style": None
    },
    "github": {
        "name": "GitHub 风格",
        "has_toc": True,
        "css": TOC_LAYOUT_CSS + """
            body { font-family: -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif; line-height: 1.5; background-color: #fff; color: #24292e; margin: 0; }
            .sidebar { border-right-color: #eaecef; background-color: #fafbfc; }
            .main-content { padding: 45px; }
            .container { max-width: 900px; margin: 0 auto; }
            h1, h2, h3 { margin-top: 24px; margin-bottom: 16px; font-weight: 600; line-height: 1.25; border-bottom: 1px solid #eaecef; padding-bottom: .3em; }
            a { color: #0366d6; text-decoration: none; }
            a:hover { text-decoration: underline; }
            blockquote { padding: 0 1em; color: #6a737d; border-left: .25em solid #dfe2e1; margin: 1em 0; }
            pre { padding: 16px; overflow: auto; font-size: 85%; line-height: 1.45; background-color: #f6f8fa; border-radius: 3px; margin-bottom: 16px; }
            code { padding: .2em .4em; margin: 0; font-size: 85%; background-color: rgba(27,31,35,.05); border-radius: 3px; font-family: SFMono-Regular,Consolas,Liberation Mono,Menlo,monospace; }
            pre code { background-color: transparent; padding: 0; }
            table { border-spacing: 0; border-collapse: collapse; width: 100%; margin-bottom: 16px; }
            table th, table td { padding: 6px 13px; border: 1px solid #dfe2e1; }
            table tr { background-color: #fff; border-top: 1px solid #c6cbd1; }
            table tr:nth-child(2n) { background-color: #f6f8fa; }
        """,
        "pygments_style": "friendly"
    },
    "default": {
        "name": "极简蓝模式",
        "has_toc": True,
        "css": TOC_LAYOUT_CSS + """
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; line-height: 1.6; color: #333; background-color: #f5f5f5; }
            .sidebar { background-color: #fff; border-right: 1px solid #ddd; }
            .main-content { padding: 40px 20px; }
            .container { max-width: 880px; margin: 0 auto; background-color: white; padding: 40px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.05); }
            h1, h2, h3, h4, h5, h6 { margin-top: 1.5em; margin-bottom: 0.5em; color: #2c3e50; }
            h1 { border-bottom: 2px solid #3498db; padding-bottom: 10px; }
            p { margin-bottom: 1em; }
            a { color: #3498db; text-decoration: none; }
            a:hover { text-decoration: underline; }
            code { background-color: #f4f4f4; padding: 2px 6px; border-radius: 3px; font-family: "Courier New", Courier, monospace; font-size: 0.9em; }
            pre { background-color: #f4f4f4; padding: 15px; border-radius: 5px; overflow-x: auto; margin-bottom: 1em; border: 1px solid #eee; }
            pre code { background-color: transparent; padding: 0; border: none; }
            table { border-collapse: collapse; width: 100%; margin-bottom: 1em; }
            th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
            th { background-color: #3498db; color: white; }
            tr:nth-child(even) { background-color: #f9f9f9; }
            blockquote { border-left: 4px solid #3498db; padding-left: 20px; margin: 1em 0; color: #666; font-style: italic; }
            ul, ol { margin-left: 2em; margin-bottom: 1em; }
            img { max-width: 100%; height: auto; }
            hr { border: none; border-top: 2px solid #eee; margin: 2em 0; }
        """,
        "pygments_style": "friendly"
    },
    "dark": {
        "name": "深色模式 (One Dark)",
        "has_toc": True,
        "css": TOC_LAYOUT_CSS + """
            body { font-family: 'Inter', sans-serif; line-height: 1.6; color: #abb2bf; background-color: #282c34; margin: 0; }
            .sidebar { background-color: #21252b; border-right: 1px solid #3e4451; color: #e5c07b; }
            .sidebar a:hover { color: #e06c75; }
            .main-content { padding: 40px 20px; }
            .container { max-width: 850px; margin: 0 auto; }
            h1, h2, h3, h4 { color: #e06c75; margin-top: 1.5em; border-bottom: 1px solid #3e4451; padding-bottom: 5px; }
            a { color: #61afef; text-decoration: none; }
            a:hover { border-bottom: 1px solid #61afef; }
            code { background-color: #3e4451; color: #d19a66; padding: 2px 5px; border-radius: 3px; font-size: 0.9em; }
            pre { background-color: #21252b; padding: 15px; border-radius: 8px; border: 1px solid #3e4451; overflow-x: auto; margin: 1.5em 0; }
            pre code { background-color: transparent; color: inherit; padding: 0; }
            blockquote { border-left: 4px solid #c678dd; background: #2c313a; padding: 10px 20px; margin: 1.5em 0; color: #98c379; }
            table { width: 100%; border-collapse: collapse; margin: 1.5em 0; }
            th, td { border: 1px solid #3e4451; padding: 10px; }
            th { background-color: #3e4451; color: #e5c07b; }
            tr:nth-child(even) { background-color: #2c313a; }
            hr { border: 0; border-top: 1px solid #3e4451; margin: 2em 0; }
        """,
        "pygments_style": "one-dark"
    }
}
