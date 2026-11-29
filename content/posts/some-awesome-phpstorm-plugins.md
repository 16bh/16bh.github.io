---
title: "phpStorm有哪些值得安装的插件"
date: 2017-03-31T15:07:01+08:00
slug: "some-awesome-phpstorm-plugins"
categories: ["Software"]
tags: ["PhpStorm"]
comments: true
summary: "phpStorm已经是集成度很高的php开发的IDE了，但是个别插件可以起到如虎添翼的作用 让phpstorm支持sublime的minimap功能 值得一提的是，你在页面内搜索内容时，在minimap上的对应位置也会高"
ShowToc: true
---

phpStorm已经是集成度很高的php开发的IDE了，但是个别插件可以起到如虎添翼的作用

<!--more-->

![20170331149094406830941.png](some-awesome-phpstorm-plugins/20170331149094406830941.png)

## CodeGlance(叫minimap更恰当)

让phpstorm支持sublime的minimap功能
值得一提的是，你在页面内搜索内容时，在minimap上的对应位置也会高亮显示，如下图所示：
![20170331149094411238366.png](some-awesome-phpstorm-plugins/20170331149094411238366.png)

## IdeaVim
vim插件

比sublime的的vim插件好用，没Atom的vim插件好用

better than none

## Power Mode II

羡慕Atom的爆炸炫酷效果？phpStorm也可以
![](some-awesome-phpstorm-plugins/QQ20170331-152717.gif)
比较消耗性能，可能造成电脑卡顿

## Scorll From Source
![20170331149094465529394.png](some-awesome-phpstorm-plugins/20170331149094465529394.png)
`Scorll From Source`指的是在左侧的Project目录中快速显示当前编辑区的文件所在的位置

看插件介绍，本来phpStorm是不支持给`Scorll From Source`功能设置快捷键的，安装了这个插件就可以了
![](some-awesome-phpstorm-plugins/QQ20170331-154904-HD.gif)

## Dash
程序员必备

## WakaTime

最好用的码农记录插件

需要配置防止记录文件名和项目名

## 补充：这份插件清单的现状

原文推荐的插件列表里，有几个今天已经不需要了：

| 插件 | 现状 |
|---|---|
| 主题类（Material Theme 等） | 仍可用，但 PhpStorm 2023 之后内置了新的 UI 主题，装不装看个人 |
| .env 支持 | 已内置 |
| PHP Annotations | 已内置（2018 起） |
| CodeGlance（右侧代码缩略图） | 已内置为 "Minimap" |
| String Manipulation | 仍常用 |
| Ideolog（日志高亮） | 维护缓慢，用的人少了 |
| Key Promoter X | 仍好用，用来发现"这个操作有没有快捷键" |

**2026 年更值得装的反而是一类不显眼的插件**：

- **PHP Inspections (EA Extended)**：静态检查，能揪出很多 PSR 之外的逻辑问题（多余判断、可以简化的表达式）。
- **Magento PhpStorm** 或项目自带的 Magento 插件模板：对 Magento 2 项目，官方提供的 `magento2-phpstorm-plugin` 能补上大量的魔术方法解析。

一个原则：**插件能少则少**。IDE 启动慢、索引卡住，最常见的元凶就是插件装太多。

*本文整理于 2018 年，2026 年 11 月补写。*
