---
title: "MarkDown基础介绍"
date: 2017-04-07T11:38:38+08:00
slug: "how-to-use-markdown"
categories: ["Software"]
tags: ["Markdown"]
comments: true
summary: "一篇关于markdown的简单介绍。 - ~~Mou~~ - MacDown（Mac推荐） - Typora (Mac推荐，所见即所得，跟Macdown是两种不同风格的编辑器) - Haroopad (Windows推荐"
ShowToc: true
---

一篇关于markdown的简单介绍。

<!--more-->

## 编辑器
- ~~Mou~~
- MacDown（Mac推荐）
- Typora (Mac推荐，所见即所得，跟Macdown是两种不同风格的编辑器)
- Haroopad (Windows推荐)
- Sublime\Atom\VSC

## 标题

```
# 一级标题
## 二级标题
### 三级标题
```

效果：

# 一级标题
## 二级标题
### 三级标题

## 字体效果

```
**粗体**
*斜体*
++下划线++
==高亮==
word^上标^
word~下标~
```
效果：

*斜体*
++下划线++
==高亮==
word^上标^
word~下标~

## 代码

使用 三个`符号各两行表示代码块，如下所示

在第一行后面可以备注代码的语言，大部分网站可以根据语言不通显示不同的配色效果

![20171101150952580941132.png](how-to-use-markdown/20171101150952580941132.png)

效果

``` php
<?php
echo 'Hello World';
```


## 插入图片和网址

```
[一个普通的网址](http://www.baidu.com)
![一张平凡的图片](![20170408149163204466917.png](how-to-use-markdown/20170408149163204466917.png)
```


效果：

[一个普通的网址](http://www.baidu.com)

![一张平凡的图片](![20170408149163204466917.png](how-to-use-markdown/20170408149163204466917.png)

## 列表
### 有序列表

```
1. 第一件事
2. 第二件事
3. 第三件事
```

效果：

1. 第一件事
2. 第二件事
3. 第三件事

### 无序列表
```
- 无序列表
- 无序列表
- 无序列表
```
效果：
- 无序列表
- 无序列表
- 无序列表

### 任务列表
```
- [x] 今天干了啥
- [x] 今天干了啥
- [ ] 今天有啥没干
```

效果：
- [x] 今天干了啥
- [x] 今天干了啥
- [ ] 今天有啥没干




## 目录
不一定支持

```
[TOC]
```

[TOC]


如果你要用markdown写博客，推荐看[此文](/2018/10/15/a-cool-way-to-blog-by-hexo-and-typora/)


## 补充：标准 Markdown 与各家方言

原文介绍的语法（标题、列表、代码块、任务列表、表格）都是最常用的一批，今天依然通用。但有几处如果不说明清楚，会让刚上手的人在一些场景下困惑。

### `[TOC]` 不是标准 Markdown

原文写“`[TOC]` 不一定支持”，这个提醒是对的，而且原因值得说清楚：**`[TOC]` 是排版工具自己定义的扩展语法，不属于 Markdown 规范**。它在 Typora、Obsidian、部分 wiki 里生效，在 GitHub、Hugo 默认配置里会被原样渲染成文字 `[TOC]`。

正确的做法是按目标平台选工具：

| 场景 | 生成目录的方式 |
|---|---|
| GitHub README | 依赖页面侧边栏自带的大纲，不需要手写 |
| Hugo / Jekyll 博客 | 用主题插件自动生成（如 PaperMod 的 `ShowToc`） |
| 一般静态站点 | 用 `markdown-toc` 之类的工具预生成 |
| 单文件发给别人 | 用 `pandoc` 转换时加 `--toc` |

### 任务列表同样不是标准语法

`- [x]` 这种写法来自 GitHub Flavored Markdown（GFM），在 CommonMark 标准里不存在。Obsidian、GitHub、Typora 支持，而一些老的解析库会把 `[x]` 当成普通文字、甚至当成链接语法处理。写给别人阅读的文档没问题，写进程序读取的文件时要确认解析器支持。

### CommonMark 之后，标准才有了明确定义

2014 年 Markdown 发布时只有一份描述性文档，很多边界行为没定义（比如两个下划线包住单词算不算斜体、列表里嵌套代码块怎么缩进）。**2014 年 CommonMark 规范正式出来，把这些歧义全部定死了**，今天的多数实现（GitHub、Hugo 的 Goldmark、VS Code 预览）都朝它对齐。

这也是“同样的文本在不同网站显示效果不同”的根本原因——各家在 CommonMark 之上做自己的扩展（表格、脚注、数学公式），扩展部分没有共识。

### 编辑器建议

原文推荐的 Mou 已停止维护（作者 2016 年后不再更新），MacDown 也多年未更新。今天的选择大致是：

- **Typora**：所见即所得，仍在积极维护，但要付费
- **Obsidian**：本地库 + 双链，Markdown 只是载体
- **VS Code**：`Cmd+Shift+V` 预览，配置成本最低
- **Zed / Cursor**：新兴编辑器，内置 Markdown 预览

不推荐为“写 Markdown”专门装一个编辑器，用已有的编辑器加插件就行。

*本文整理于 2017-04。上述补充按 CommonMark 与当前编辑器生态书写。*
