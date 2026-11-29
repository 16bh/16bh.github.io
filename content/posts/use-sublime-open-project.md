---
title: "设置使用sublime打开项目文件夹"
date: 2017-06-22T11:42:45+08:00
slug: "use-sublime-open-project"
categories: ["Software"]
tags: ["Sublime"]
comments: true
summary: "Mac下想要快速查看一个project内容的时候，右击发现菜单里根本没有满足条件的选项。 可以用自带的automator工具实现右击项目时可以选择用sublime打开"
---

Mac下想要快速查看一个project内容的时候，右击发现菜单里根本没有满足条件的选项。

可以用自带的automator工具实现右击项目时可以选择用sublime打开

<!--more-->
# finder中右键选择用sublime打开

设置：
![20170622149810302430123.png](use-sublime-open-project/20170622149810302430123.png)

效果：
![20170622149810299868570.png](use-sublime-open-project/20170622149810299868570.png)


# 终端使用sublime命令打开项目

```shell
alias sublime="/Applications/Sublime\ Text.app/Contents/SharedSupport/bin/subl"
```

然后就可以执行 `sublime dir`打开一个目录

## 补充：Automator 方案的现代替代

### 1. 原文方案仍然可行，但有前提

原文用 Automator 做「Finder 右键 → 用 Sublime 打开」，本质是创建一个 **Quick Action（macOS 10.15+ 的名字，以前叫 Service）**。要注意：

- 保存时类型必须选 **`Quick Action`（流程接收 `folders`）**，选成 `Application` 的话只会在 Dock 里出现，不会出现在右键菜单。
- 如果右键菜单里看不到，去 **系统设置 → 键盘 → 键盘快捷键 → 服务 → 文件和文件夹** 里勾选启用。

### 2. 今天更推荐的两个方式

**方式一：直接命令**

```shell
# 加入 ~/.zshrc 后，终端里 `code .` 式的体验
alias subl="/Applications/Sublime Text.app/Contents/SharedSupport/bin/subl"
```

原文这里是对的，但路径里 `Sublime\ Text.app` 的反斜杠在 zsh 中**只在某些上下文需要转义**，写成引号更稳：

```shell
alias subl='open -a "Sublime Text"'
```

`open -a "Sublime Text" .` 打开当前目录，比 subl 的路径更短，也不用管 App 装在哪。

**方式二：VS Code 的 `code` 命令**

如果已经在 Sublime 和 VS Code 之间摇摆，VS Code 的 `code .` 是**开箱即用**的（在 VS Code 里执行 `Shell Command: Install 'code' command in PATH`），不需要自己写 alias。

### 3. 一条建议

**别名只用 `subl`，不要改 `s`。** 首字母单键别名（`s`、`d`、`o`）和日常命令冲突的概率很高，打错一次可能执行完全不同的命令。

*本文整理于 2017 年，2026 年 11 月补充。*
