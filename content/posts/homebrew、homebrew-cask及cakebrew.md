---
title: "homebrew、homebrew-cask及cakebrew"
date: 2016-06-16T12:00:00+08:00
slug: "homebrew-homebrew-cask-cakebrew"
categories: ["It"]
tags: ["Homebrew"]
ShowToc: true
summary: "在终端运行brew命令可得到常用命令 Example usage: 查询包是否存在：brew search [TEXT|/REGEX/] 查询包信息及可用安装命令：brew (info|home|options) [FO"
---

## 一 用homebrew安装常用包

``` shell
/usr/bin/ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"
```

在终端运行`brew`命令可得到常用命令

>Example usage:
  查询包是否存在：brew search [TEXT|/REGEX/]
  查询包信息及可用安装命令：brew (info|home|options) [FORMULA...]
  安装包：brew install FORMULA...
  更新homebrew：brew update
  更新包：brew upgrade [FORMULA...]
  卸载包：brew uninstall FORMULA...
  查看已安装包：brew list [FORMULA...]

>Troubleshooting:
  brew config
  检查homebrew状况：brew doctor
  brew install -vd FORMULA

>Brewing:
  brew create [URL [--no-fetch]]
  brew edit [FORMULA...]
  https://github.com/Homebrew/brew/blob/master/share/doc/homebrew/Formula-Cookbook.md

>Further help:
  man brew
  brew help [COMMAND]
  brew home

如：
​
```shell
  brew search brew-cask
  brew install nginx
  brew search php
  brew uninstall mysql
```


​

## 二 用homebrew-cask安装常用软件
比在网上下载安装文件安装的优势在于：
（1）节省下载安装包的过程，一行命令即可安装
（2）一些在网上搜不到安装文件的软件也可以通过这种方法安装

``` shell
brew tap phinze/homebrew-cask
brew install brew-cask
```

使用方法：将上面的brew换成brew-cask即可，如

```shell
   brew-cask install qq
```

## 三 用cakebrew可视化你的homebrew
如果你不熟悉终端命令，可以下载cakebrew，它是homebrew的客户端，可以实现常用的搜索、安装、卸载操作
官网下载安装

> https://www.cakebrew.com

或执行以下命令

``` shell
brew cask install cakebrew
```
效果图：
![](homebrew、homebrew-cask及cakebrew/app-bg.png)

## 补充：这几条命令今天还成立吗

这篇是 2016 年的 Homebrew 入门，基本概念没变（Formula、Tap、Cask 三层），但命令和路径有不少出入。逐条对照：

| 原文写法 | 现在的情况 |
|---|---|
| `brew cask install xxx` | **`brew cask` 子命令 2020 年被合并**，改为 `brew install --cask xxx`（老写法仍能跑，但会提示弃用） |
| `brew install --with-xxx` | `--with-*` 选项 2020 年从所有 Formula 里移除，现在要装带选项的版本只能自己写 Formula 或用 `brew services` 配合 |
| `brew linkapps` | 已删除，Cask 装的 App 直接进 `/Applications`，不再需要软链 |
| `/usr/local/bin` | **Apple Silicon 上 Homebrew 装在 `/opt/homebrew`**，`/usr/local` 只留给 Intel 或 Rosetta |

另外两条现在必备、当年没有的：

```bash
brew bundle dump --file=~/Brewfile   # 把当前装机清单导出成 Brewfile
brew bundle --file=~/Brewfile       # 换机器时一条命令复原
```

`brew bundle` 是 Homebrew 最重要的功能之一——**它把"我这台机器装了什么"变成了可版本控制的文本**，比照着一篇博客手动 `brew install` 靠谱得多。换 Mac 时先备份 Brewfile，两分钟就能把环境搬过去。

最后提一句 Cakebrew：这款 GUI 已经很久没更新了，在 Apple Silicon 上偶尔会崩。想用图形界面的话，`brew bundle` + 终端已经够用。

*本文整理于 2016-06，2026-11 补写。原文保留，命令以补充部分为准。*
