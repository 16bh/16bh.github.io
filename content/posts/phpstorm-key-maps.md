---
title: "phpStorm快捷键个人设置"
date: 2017-04-12T15:12:11+08:00
slug: "phpstorm-key-maps"
categories: ["Software"]
tags: ["PhpStorm"]
comments: true
summary: "自定义phpstorm快捷键，类sublime风格 从以下编辑器切换到phpstorm的可以直接使用原先的快捷键： 直接搜索快捷键的关键字修改 - 打开项目Project >command+\\ - 在项目中定位当前文件S"
ShowToc: true
---

自定义phpstorm快捷键，类sublime风格

<!--more-->
# 将phpstorm快捷键设置为其它编辑器的
从以下编辑器切换到phpstorm的可以直接使用原先的快捷键：

![20170412149198586170323.png](phpstorm-key-maps/20170412149198586170323.png)

# 自定义快捷键
直接搜索快捷键的关键字修改

## atom风格快捷键：

- 打开项目`Project`

>command+\

- 在项目中定位当前文件`Scroll From Source`(需要先安装Scorll From Source插件)

>command+shift+\


## sublime风格快捷键:

- 查找文件`Navigate-File`

>command+p

- 复制行 `Duplicate Line or Slection`

>command+shift+d

- 查找下一重复项 `Add Selection for Next Occurrence`

>command+d

- 查找所有重复项 `Select All Occurrences`

>command+ctrl+g

## vim风格快捷键
- 代码片段展开 `Expand Live Template / Emmet Abbreviation`

>ctrl+j

- 格式化代码 `Refomat Code`

> ctrl+alt+l

# phpstorm其它常用快捷键

- 查找并替换 `Edit - Find - Replace`

>command+r `Edit - Find - Find in Path`

- 全局搜索代码

>command+shift+f

- search everywhere

> shift+shift

- 查找用例

> alt+F7

- 重命名

> shift+F6 修改为F2

- 打开终端

> command + -

- 在Dash中查找

> alt+d

## 补充：keymap 设置的几个现状

### 预设 keymap 换完别急着改单个键

原文说“从以下编辑器切换到 phpstorm 的可以直接使用原先的快捷键”。这个功能在今天的设置里叫 `Keymap`，下拉里可选 VS Code、Sublime Text、Atom、Eclipse、NetBeans、Visual Studio 等预设。

但有个容易被忽略的行为：**换预设后，你之前单独改过的键位不会丢**，它们会覆盖在预设之上。所以“我明明选了 VS Code keymap，为什么 `Cmd+P` 不生效”的常见原因是——历史上手动改过这个键，覆盖了预设。排查时在 Keymap 面板搜索动作名，看右边显示的是不是 `(custom)`。

想干净地重来，先复制一份预设（`Duplicate`），再在副本上改。直接改预设本身，PhpStorm 升级时会提示冲突并且不容易还原。

### `Scroll From Source` 插件不需要了

原文写“在项目中定位当前文件 Scroll From Source（需要先安装 Scroll From Source 插件）”。从 PhpStorm 2021 起，`Scroll from Source` 是**内置动作**，不需要装任何插件。因为它依赖的 `Set active tab in project view` 早已完成。

如果你的版本里搜不到这个动作，检查是不是在 `Main menu > Project` 分组下（新版把它放在了 Project 视图的右键菜单和编辑器的右键菜单里）。

### 三条容易记混的默认键位

原文列了一堆自定义键，对没改过 keymap 的人反而容易误导。macOS 默认 keymap 下，这几条是**本来就有的**：

| 动作 | 默认键位 |
|---|---|
| 查找文件 | `Shift + Cmd + O`（Search Everywhere 是双击 `Shift`） |
| 复制当前行 | `Cmd + D` |
| 格式化代码 | `Option + Cmd + L`（原文写 `Ctrl + Alt + L`，那是 Windows/Linux 的默认） |

`Ctrl + Alt + L` 在 macOS 上之所以能用，是因为你套用了非 macOS 的 keymap 预设，或者手动改过。**在 macOS 上照抄 Windows 教程的快捷键，是最常见的“按了没反应”来源。**

### `Cmd + Ctrl + G` 这类冲突要留意

原文的“查找所有重复项”设成 `Cmd + Ctrl + G`。macOS 系统级也有不少 `Cmd + Ctrl` 组合（如 `Ctrl + Cmd + F` 是全屏切换），和系统快捷键撞车时，谁先响应取决于前台应用。改完记得在真实项目里试一遍，别只在设置面板里看到“已绑定”就算完。

*本文整理于 2017-04，键位基于当时的自定义配置。上述补充按 macOS 默认 keymap 书写。*
