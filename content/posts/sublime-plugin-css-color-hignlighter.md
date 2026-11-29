---
title: "sublime插件 - css颜色高亮与取色器"
date: 2016-07-06T21:12:17+08:00
slug: "sublime-plugin-css-color-hignlighter"
categories: ["Software"]
tags: ["Sublime"]
summary: "安装过程略，在package control里直接搜索插件名称就可以了 如图所示，将鼠标放在css颜色的值上时，会自动显示对应的颜色,如下图所示"
---

>安装过程略，在`package control`里直接搜索插件名称就可以了

# css颜色高亮插件 - Color Highlighter

如图所示，将鼠标放在css颜色的值上时，会自动显示对应的颜色,如下图所示

![](sublime-plugin-css-color-hignlighter/1240-20181016235855960.png)

<!--more-->

![](sublime-plugin-css-color-hignlighter/1240-20181016235902690.png)


# css取色器 - ColorPicker

将光标置于想要输入颜色的位置，打开`sublime`的控制台，输入`color picker`召唤出取色器，选择你想要的颜色，点击`pick`（也可以设置快捷键）

![](sublime-plugin-css-color-hignlighter/1240-20181016235907106.png)

## 补充：这两个插件今天的状态

### 1. Color Highlighter

- 仍可通过 Package Control 安装，**功能依旧有效**：它会扫描 CSS/SCSS/LESS 里的颜色值并渲染色块。
- **注意**：安装后需要在命令面板执行 `Color Highlight: Enable` 才会生效，原文没说这一步——很多人装完以为没装上。
- **性能提示**：它在打开大文件时会变慢，可以在设置里限制最大文件尺寸（`max_size` 默认就有限制，可调小）。

### 2. ColorPicker

- 请求器（取色器）功能仍在。调用方式是命令面板输入 `ColorPicker`（原文写的是 `color picker`，大小写不敏感，但**必须在命令面板里输入，不是在控制台**）。
- 原文说「打开 sublime 的控制台」有歧义：**控制台（Console）是看日志的**，命令面板（Command Palette，`Cmd+Shift+P`）才是执行命令的地方。

### 3. 今天的替代品

| 场景 | 方案 |
|---|---|
| 只需要看颜色 | VS Code 默认就能渲染色块，不需要插件 |
| 需要在设计稿取色 | `Pika`、`Sip`（macOS 原生取色器，`Cmd+Shift+2` 全局取色） |
| 需要生成调色板 | `Coolors` 这类在线工具 |

**macOS 自带的取色器（`Cmd+Shift+2` 呼出或任何取色输入框）是最被低估的工具**，它不依赖任何编辑器插件。

*本文整理于 2016 年，2026 年 11 月补充。*
