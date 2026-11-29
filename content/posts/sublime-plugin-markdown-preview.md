---
title: "sublime插件 - markdown编辑和预览"
date: 2016-07-11T18:49:38+08:00
slug: "sublime-plugin-markdown-preview"
categories: ["Software"]
tags: ["Sublime", "Markdown"]
ShowToc: true
summary: "sublime支持markdwon的编辑和预览 通过分别安装Markdown Preview和MarkdownEditing插件来实现 跟其他markdown编辑器比较，sublime编写环境更加美观"
---

>sublime支持markdwon的编辑和预览
>通过分别安装Markdown Preview和MarkdownEditing插件来实现
>跟其他markdown编辑器比较，sublime编写环境更加美观

<!--more-->

# MarkDownEditing

如本文的编辑效果如图所示：
![](sublime-plugin-markdown-preview/1468241270431.png)


# MarkDown Preview

安装插件完成后，设置快捷键：

打开`Sublime Text`>`Perferences`>`Key Bindings - User`,添加如下：

```
{"keys": ["alt+m"], "command": "markdown_preview", "args": { "target": "browser"}}
```

然后，就可以用`Option`+`M`快捷键通过默认浏览器查看`markdown`文件的预览

## 补充：Sublime 的 Markdown 工具链现状

### Sublime Text 4 之后的插件机制没变

好消息是原文的两条核心操作**今天依然有效**：通过 Package Control 装 `MarkdownEditing` 和 `MarkdownPreview`，以及在 `Key Bindings - User` 里加 `alt+m` 绑定。

Sublime Text 4（2021 年发布）保持了 Package Control 的生态兼容，原插件不用换。但要注意：**Sublime Text 4 之后的 license 是买断+三年更新，Package Control 本身完全免费**，两者不冲突。

### `MarkdownPreview` 的三个 target

原文只写了 `"target": "browser"`，实际支持：

```json
{"keys": ["alt+m"], "command": "markdown_preview", "args": {"target": "browser"}}
{"keys": ["alt+l"], "command": "markdown_preview", "args": {"target": "browser", "parser": "markdown"}}
{"keys": ["alt+h"], "command": "markdown_preview", "args": {"target": "save", "parser": "github"}}
```

- `target: browser`：临时文件，关浏览器就没了
- `target: save`：保存成 `.html` 文件，适合发给他人的静态文档
- `parser` 可选 `markdown`（纯标准）或 `github`（GFM，支持表格和任务列表），**默认是纯 markdown，表格会不渲染**——这是“预览里表格乱掉”的常见原因

### 预览环境通常是“裸浏览器”

`MarkdownPreview` 生成的 HTML 依赖一份 CSS，它自带的样式比较朴素，代码块也没有语法高亮。如果在意观感，需要：

1. 在设置里指定 `css` 路径，换成 GitHub 的样式；
2. 装 `sublime-highlight` 之类插件给代码块上色。

不过要提醒一句：**为 Markdown 预览专门折腾 Sublime，投入产出比很低**。今天的做法一般是写的时候用 Sublime/Obsidian，看效果时用 `Cmd+Shift+V`（VS Code）或直接交给博客的本地预览（Hugo 的 `hugo server`）——后者才代表最终发布效果。

### 一个更省事的替代

如果你的唯一目的是“写完看看长什么样”，`mdopen`、`glow` 这类命令行工具可以一行预览：

```bash
brew install glow
glow README.md
```

不需要装任何编辑器插件，终端里就能看清 Markdown 结构（含表格和代码块）。对以写文档为主、编辑为辅的人来说，这条路比配置 Sublime 插件快得多。

*本文整理于 2016-07，操作基于当时的 Sublime Text 2/3。上述补充按 Sublime Text 4 与当前生态书写。*
