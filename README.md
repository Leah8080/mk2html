# Markdown to HTML Converter

一个简单但功能完整的 Markdown 到 HTML 转换工具，使用 Python 和 `uv` 包管理器。

## 功能特性

- ✅ 完整的 Markdown 语法支持
- ✅ 代码高亮（支持多种编程语言）
- ✅ 表格、列表、引用等扩展语法
- ✅ 自动生成目录锚点
- ✅ 精美的默认 CSS 样式
- ✅ 支持自定义页面标题
- ✅ 可选嵌入 CSS 样式

## 环境要求

- Python 3.13+
- [uv](https://github.com/astral-sh/uv) 包管理器

## 安装

项目使用 `uv` 管理依赖，首次使用时会自动安装依赖：

```bash
# 克隆或下载项目后，直接运行即可（uv 会自动安装依赖）
uv run python main.py --help
```

## 使用方法

### 基本用法

```bash
# 转换 Markdown 文件（输出为同名的 .html 文件）
uv run python main.py input.md

# 指定输出文件
uv run python main.py input.md -o output.html

# 指定页面标题
uv run python main.py input.md --title "我的文档"

# 将 CSS 样式嵌入 HTML（生成独立的 HTML 文件）
uv run python main.py input.md --embed-css
```

### 命令行参数

| 参数 | 说明 |
|------|------|
| `input` | 输入的 Markdown 文件路径（必需） |
| `-o, --output` | 输出的 HTML 文件路径（可选，默认为输入文件名.html） |
| `--title` | HTML 页面标题（可选，默认使用文件名） |
| `--embed-css` | 将 CSS 样式嵌入 HTML 文件（可选） |

### 示例

```bash
# 最简单用法
uv run python main.py README.md

# 完整用法
uv run python main.py blog_post.md -o blog.html --title "我的博客" --embed-css
```

## 支持的 Markdown 语法

- **标题**：`# H1` 到 `###### H6`
- **强调**：`**粗体**`、`*斜体*`、`~~删除线~~`
- **列表**：有序列表、无序列表、嵌套列表
- **代码**：行内代码、围栏代码块（支持语法高亮）
- **表格**：标准 Markdown 表格
- **链接和图片**：`[文本](URL)`、`![alt](图片URL)`
- **引用**：`> 引用文本`
- **分隔线**：`---`
- **任务列表**：`- [x] 已完成`、`- [ ] 待完成`

## 项目结构

```
mk2html/
├── main.py           # 主程序
├── pyproject.toml   # 项目配置和依赖
├── uv.lock          # 依赖锁定文件
├── README.md        # 本文件
└── test.md          # 测试用 Markdown 文件
```

## 技术栈

- **Python 3.13+**
- **markdown**：Markdown 解析和转换
- **uv**：快速的 Python 包管理器

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

---

Created with ❤️ by mk2html
