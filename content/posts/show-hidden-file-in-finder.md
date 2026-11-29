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

## 补充：方法一已经不推荐了

### 1. 为什么 `defaults write` 这个方案过时了

原文的方法一通过改 Finder 的偏好设置来显示隐藏文件，问题在于：

- 它改的是 **Finder 的持久配置**，忘了关掉就一直处于「全部显示」状态，日常用起来很乱。
- 改完需要**手动重启 Finder**（原文的 Option+右键、或 `killall Finder`），比快捷键麻烦。

方法二的 **`Command + Shift + .`**（原文拼成了 `command+shif+.`，少了一个 t）是 macOS 10.12 起的原生快捷键，**全局生效、按一下切换、不写任何配置**，今天依然是唯一推荐的方式。

### 2. 快捷方式之外的两个细节

- **`Command + Shift + .` 在「打开/保存」对话框里同样有效**，选文件时找 `.env`、`.gitignore` 很方便。
- 想临时看某个文件是否是隐藏文件，用终端 `ls -la` 更直接。

### 3. 如果确实需要「永久显示」

有些场景（比如经常要改 `.env`）确实希望默认可见，可以在 Finder 里勾选：

**设置 → 高级 → 显示所有文件扩展名**（这是扩展名，不是隐藏文件）

显示隐藏文件本身没有官方常驻开关，只能靠上面的快捷键。

*本文整理于 2016 年，2026 年 11 月补充。*
