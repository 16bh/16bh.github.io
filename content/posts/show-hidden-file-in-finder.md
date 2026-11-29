---
title: "在Finder中查看隐藏文件"
date: 2016-07-05T22:48:16+08:00
slug: "show-hidden-file-in-finder"
categories: ["Software"]
tags: ["Finder"]
summary: "在终端中执行： 再按住Option键，单击Finder的图标不放，选择重新开启,即可看到隐藏文件 要取消的话，执行： 再重启Finder即可 (推荐)使用快捷键： command+shif+."
ShowToc: true
---

##方法1：
在终端中执行：

``` shell
defaults write com.apple.Finder AppleShowAllFiles YES
```

再按住`Option`键，单击`Finder`的图标不放，选择`重新开启`,即可看到隐藏文件



要取消的话，执行：

``` shell
defaults write com.apple.Finder AppleShowAllFiles NO
```

再重启`Finder`即可

## 方法2



(推荐)使用快捷键：
`command+shif+.`

## 补充：三种方式各有适用场景

原文给的是 Finder 里按 `Command + Shift + .` 显示隐藏文件。补两个场景：

**1. 需要"永久"显示。** 快捷键是切换式的，重启 Finder 后会恢复。要默认显示：

```bash
defaults write com.apple.finder AppleShowAllFiles -bool true
killall Finder
```

**2. 只想用一次、还要能管道处理。** 在终端里用 `ls -la` 或者更现代的：

```bash
ls -A            # 不显示 . 和 ..，但显示其他隐藏文件
```

`ls -lA` 比 `ls -la` 好用的地方在于不会混进 `.` 和 `..` 两行。

顺带一句：**隐藏文件不是"不存在"**，用 Finder 的搜索（Spotlight）经常搜不到 `node_modules`、`.env` 这类目录，不是因为它们被排除，而是 Spotlight 默认不索引。找它们用命令行更快。

*本文整理于 2017 年，2026 年 11 月补写。*
