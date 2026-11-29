---
title: "homebrew、homebrew-cask及cakebrew"
date: 2016-06-16T12:00:00+08:00
slug: "homebrew-homebrew-cask-cakebrew"
categories: ["工具"]
tags: ["macOS", "Homebrew"]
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

## 补充：Homebrew 这十年最大的三项变化

### 1. 安装脚本换了

```shell
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

原文的 `ruby -e "$(curl ...)"` 方式**已官方停止支持**。另外 Apple Silicon 上装完之后，安装脚本会提示你把下面两行加进 `~/.zprofile`：

```shell
eval "$(/opt/homebrew/bin/brew shellenv)"
```

这是 **Apple Silicon 与 Intel 最大的差异**：Intel 装机路径是 `/usr/local`，M 系列是 `/opt/homebrew`。很多教程里写死的 `/usr/local/bin/php` 在 M 系列机器上根本不存在。

### 2. cask 不再是独立概念

```shell
brew tap phinze/homebrew-cask     # 早已废弃
brew install brew-cask            # 早已废弃
brew-cask install qq              # 早已废弃
```

今天的写法统一为：

```shell
brew install --cask qq            # 安装 GUI 应用
brew install nginx                # 安装命令行工具
brew list --cask                  # 列出已装的 GUI 应用
```

`brew cask` 子命令在 2020 年被移除，但**老的 `brew cask install` 写法仍然会给出兼容提示**，这也是很多人以为它还活着的原因。

### 3. Cakebrew 基本停更

Cakebrew 最后的活跃版本停留在多年前，在 Apple Silicon 上偶有兼容问题。想要图形界面，今天的替代品有：

- **`brew bundle`**：这不是 GUI，但是**最实用的「批量管理」方式**——把几十个包写进 `Brewfile`，新机器一条命令还原。
- **Applite**（较新的开源 GUI 客户端）：界面现代，支持 M 系列。

### 4. 几条今天必须知道的命令

| 命令 | 用途 |
|---|---|
| `brew doctor` | 出问题先跑这个，提示比原文时候准确得多 |
| `brew outdated` | 看哪些包可以升级，**不要习惯性 `brew upgrade`**，可能连带升级依赖导致项目跑不起来 |
| `brew services list` | 管理 mysql/redis/nginx 等的后台服务，原文里那套 `launchctl load` 已不推荐手写 |
| `brew cleanup` | 清理旧版本缓存，长年不清理会占好几 GB |

原文里那批「查询、安装、卸载」的常用命令依然一字不差地有效——**基础命令是这十年变化最小的部分**。

*本文整理于 2016 年，2026 年 11 月补充。*
