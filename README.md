# MK2HTML (Markdown to HTML Converter)

> 一个基于 Python 和 `uv` 的极简、美观且功能强大的 Markdown 转 HTML 批量转换工具。

## ✨ 功能特性

- **🚀 纯交互式操作**：全自动化命令行界面，指引式完成转换，无需记忆繁琐命令。
- **🎨 多主题切换**：内置多种精美主题：
  - **极简蓝 (Default)**：专业且清晰。
  - **GitHub 风格**：百分百还原 GitHub 渲染效果。
  - **深色模式 (One Dark)**：低温舒适，程序员最爱。
- **💎 语法高亮**：深度集成 `Pygments`，支持几乎所有流行编程语言的代码高亮。
- **🏷️ 元数据解析**：支持 YAML Frontmatter，可通过 Markdown 顶部的 `title: XXX` 直接定义网页标题。
- **📊 实时反馈**：基于 `Rich` 构建的 UI，拥有精美的进度条、转换结果表格和异常跟踪。
- **📦 极速部署**：使用 `uv` 管理依赖，环境搭建只需数秒。

## 🛠️ 环境要求

- Python 3.13+
- [uv](https://github.com/astral-sh/uv) 包管理器

## 🚀 快速开始

项目使用 `uv` 自动管理依赖，您无需手动安装库：

```bash
# 运行主脚本（uv 会自动处理所有依赖）
uv run main.py
```

## 📖 使用指南

1. **启动程序**：运行 `uv run main.py`。
2. **输入路径**：输入包含 `.md` 文件的目录路径。
3. **选择主题**：从提供的菜单（1-3）中选择您喜欢的主题样式。
4. **个性化选项**：
   - 选择是否递归处理子目录。
   - 选择是否启用 CSS 样式与语法高亮。
5. **获取结果**：转换后的 HTML 文件将统一存放在目标目录下的 `out/` 文件夹中。

### 关于元数据

您可以在 Markdown 文件开头添加如下内容来自定义生成的 HTML 标题：

```markdown
---
title: 我的专业报告
---
# 正文内容...
```

## 📂 项目结构

```text
mk2html/
├── main.py              # 交互入口脚本
├── scripts/             # 核心逻辑包
│   ├── cli.py           # Rich 交互界面实现
│   ├── converter.py     # Markdown 核心渲染导出
│   └── themes.py        # CSS 主题与 HTML 模板
├── pyproject.toml       # 项目依赖与配置
└── README.md            # 项目说明文档
```

## 📚 技术选型

- **Markdown**：强大的解析引擎。
- **Rich**：现代化的终端 UI 框架。
- **Pygments**：工业级代码语法高亮工具。
- **uv**：极致快速的 Python 项目管理工具。

## 📄 许可证

MIT License
