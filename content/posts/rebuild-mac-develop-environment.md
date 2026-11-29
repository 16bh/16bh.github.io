---
title: "从零搭建mac开发环境"
date: 2017-05-10T21:48:02+08:00
slug: "rebuild-mac-develop-environment"
categories: ["环境与服务"]
tags: ["macOS", "Homebrew"]
comments: true
summary: "从零安装开发环境 - 登录apple账号 - 将不常用的app折叠到文件夹中 - 设置快捷键 - 设置触摸板（三指拖拽功能在辅助功能中设置） - 设置触发角 - 下载已购项目 - 设置dock 置于左侧 将窗口最小化为应"
ShowToc: true
---

从零安装开发环境


<!--more-->

# 系统设置
- 登录apple账号
- 将不常用的app折叠到文件夹中
  ![20170628149862006734533.png](rebuild-mac-develop-environment/20170628149862006734533.png)
- 设置快捷键
- 设置触摸板（三指拖拽功能在`辅助功能`中设置）
- 设置触发角
  ![20170624149830172871625.png](rebuild-mac-develop-environment/20170624149830172871625.png)
- 下载已购项目
- 设置dock

![201706261498466531224.png](rebuild-mac-develop-environment/201706261498466531224.png)
置于左侧
将窗口最小化为应用程序图标

# 环境搭建
## 安装homebrew

```shell
ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"
```
## 通过homebrew安装homebrew-cask

```shell
brew tap caskroom/cask
```
> 正常的软件通过appstore多dmg安装文件安装，正常渠道无法安装的采用brew cask

## shadowsocksx和chrome

```shell
brew cask install shadowsocksx
```

- 开启shadowsocksx,登录chrome浏览器，同步书签和插件
- 安装alfred并安装chrome书签的workflow

## git
- 安装xcode
- 安装git
> 安装了xcode后，在终端输入git命令即可安装git

[怎样在一台电脑上同时使用公司 GitLab 和 Github 的服务](https://github.com/xirong/my-git/blob/master/use-gitlab-github-together.md)


## iterm2和oh my zsh

 下载安装iterm2

[https://www.iterm2.com/downloads.html](https://www.iterm2.com/downloads.html)


- 安装oh my zsh

```shell
sh -c "$(curl -fsSL https://raw.github.com/robbyrussell/oh-my-zsh/master/tools/install.sh)"
```

- 安装wd和zsh-wakatime插件
- 下载powerline主题

```shell
git clone git://github.com/jeremyFreeAgent/oh-my-zsh-powerline-theme ~/.ohmyzsh-powerline
cd ~/.ohmyzsh-powerline
cp powerline.zsh-theme ~/.oh-my-zsh/themes/powerline.zsh-theme
rm -rf ~/.ohmyzsh-powerline
```

- 设置主题

- 安装powerline等宽字体

```shell
git clone https://github.com/powerline/fonts.git
cd fonts
./install.sh
cd .. && rm -rf fonts
```

- 设置等宽字体
Profiles - Text - Font

- iterm2也可以使用`robbyrussell`主题和`Arthur`配色方案
（Laravel作者推荐）

- 使用zsh

```shell
chsh -s /bin/zsh
```

## 编译安装vim

## 安装nginx

	```brew install nginx```

- 配置servers文件
- 设置pid和log路径

## 安装php

	```brew install php70```

 - 设置环境变量
 - 设置pid和log路径
 - 安装扩展

	编译安装

## 安装phpstorm
- 下载安装
- 导入配置（安装前导出备份）
- 安装必要的插件

## 安装redis

 ```brew install redis```

- 查看启动命令

  ```brew info redis```

- 设置pid和log路径

- 关闭持久化

## 建议pid和log目录

pid: /usr/local/var/run
log: /usr/local/var/log


## 安装mysql
- 下载

[下载安装：http://www.cnblogs.com/macro-cheng/archive/2011/10/25/mysql-001.html](http://www.cnblogs.com/macro-cheng/archive/2011/10/25/mysql-001.html)

> 注意：安装的某一步中会给出mysql的密码，要记录一下，用户后面登录cli并修改密码

- 安装
[配置：http://www.jianshu.com/p/fd3aae701db9
](http://www.jianshu.com/p/fd3aae701db9
)

- 修改mysql密码

## tree
- 安装tree

`brew install tree`

## node
- 安装node

`brew install node`

- 用淘宝的源
`npm install -g cnpm --registry=https://registry.npm.taobao.org`
然后就可以用cnpm代替npm安装包了


# 重要软件
- 安装reeder，登录inoreader账号
- 安装quiver、paste、yonik、bartender、moom、dash等常用软件
![20170626149846649474604.png](rebuild-mac-develop-environment/20170626149846649474604.png)

# 设置开启启动app

系统偏好设置-用户和群组-登录项

![20170626149846660040418.png](rebuild-mac-develop-environment/20170626149846660040418.png)


# 其他
- 安装hexo
> 前提是安装了node

[迁移hexo](https://www.zhihu.com/question/21193762)

## 补充：这篇流程今天还值得照着走吗

这是一篇「换新 Mac 时的清单」，流程本身的价值还在——**先配环境再用机器，比边用边补要快得多**。但其中过半命令已经失效。

### 已经失效的步骤

| 原文 | 现状 |
|---|---|
| `ruby -e "$(curl -fsSL .../Homebrew/install/master/install)"` | **Ruby 一次性安装脚本已下线**（Homebrew 官方宣布 Ruby 版安装方式停止支持）。现在用 `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"` |
| `brew tap caskroom/cask`、`brew cask install xxx` | **cask 早已并入 Homebrew 主仓库**，不再需要 tap；`brew cask` 子命令改成了 `brew install --cask xxx` |
| `brew install php70` | php 各版本 formula 陆续移除，今天装 PHP 走 `brew install php`（当前主版本）或 `shivammathur/php` tap |
| `npm install -g cnpm --registry=https://registry.npm.taobao.org` | **taobao 域名已停用**，改为 `https://registry.npmmirror.com`。而且今天大多数场景不需要 cnpm，配个镜像源即可 |
| `git clone git://github.com/...` | **`git://` 协议在 2022 年被 GitHub 关闭**，必须换成 `https://` |
| `brew tap homebrew/php`、`brew tap homebrew/dupes` | 这些 tap 均已在 2018 年前后废弃 |

### 需要换位置的系统设置

- 「三指拖拽」在 **系统设置 → 辅助功能 → 指针控制 → 触控板选项** 里，和原文的「辅助功能」路径一致，但面板名字从「系统偏好设置」改成了「系统设置」（macOS 13 起）。
- 「登录项」在 **系统设置 → 通用 → 登录项**，不再是「用户与群组」下的标签页。
- 「触发角」在 **系统设置 → 桌面与程序坞 → 触发角**。

### 今天我会怎么排这个清单

1. **先装 Homebrew，再装其它一切**。brew 是后续所有安装的基础。
2. **跳过「编译安装 vim」**。用 Neovim 或 `brew install vim` 即可，源码编译在 Apple Silicon 上还要额外处理架构。
3. **PHP 扩展不要一个个 `brew install phpXX-xxx`**，用 `pecl install` 或 `brew install php` 自带的扩展，避免版本对不上。
4. **软件用 `Brewfile` 统一管理**，比手敲几十条命令靠谱：

```shell
brew bundle dump --file=~/Brewfile    # 旧机器导出
brew bundle install --file=~/Brewfile  # 新机器还原
```

这一条是原文明明可以做到、但当时还没普及的做法：**机器配置也应该进版本库**。

*本文整理于 2017 年，2026 年 11 月补充。*
