---
title: "mac下快速输入长命令行的两种方法"
date: 2016-06-24T18:18:52+08:00
slug: "fast-type-long-shell-command"
categories: ["工具"]
tags: ["Shell", "macOS"]
ShowToc: true
summary: "本文介绍两种在mac下快捷输入长命令行的方法 以启动redis服务的命令/usr/local/bin/redis-server /etc/redis.conf为例 这样，别名就设置好了 直接在终端使用redis.star"
---

本文介绍两种在mac下快捷输入长命令行的方法
以启动redis服务的命令`/usr/local/bin/redis-server /etc/redis.conf`为例


# 方法一： alias
```shell
cd ~  //进入用户目录
vim .zshrc  //如果安装了zsh的话，打开这个配置，否则使用 vim .bash_profile
//编辑配置文件
alias redis.start="/usr/local/bin/redis-server /etc/redis.conf"//注意，等号左右不能有空格
//完成编辑
source .zshrc  //保存配置，同理，未安装zsh的使用 source .bash_profile
```
这样，别名就设置好了
直接在终端使用`redis.start`就可以启动你的`redis`服务了
*甚至，你还可以将多个alias结合起来使用（见文末）*

# 方法二：atext
>注：也可以使用其他类似的软件，如`TextExpander`

***1.下载并安装`atext`***
  略

***2.atext设置 ***
先在偏好设置里设置触发片段的热键，如ctrl+\
然后打开atext，新建一个片段组`New Group`，并如下图所示设置组的属性
  ![atext设置](fast-type-long-shell-command/1240-20181017001939521.png)
这样设置之后，我们输入片段+热键就能触发命令，展开片段对应的内容

***3.编辑常用命令***
如图所示，在组下面新建常用的片段
![atext使用示意图](fast-type-long-shell-command/1240-20181017001635860.png)
***4.使用***
这时候，在终端输入设置好的片段名称，如`redis.start`，再按设置好的热键，如 ctrl+\ ,就会自动展开成`/usr/local/bin/redis-server /etc/redis.conf`
，按`return`即可使用该命令了

# 两种方法的比较
第一种alias的方法比较快捷，不用再输入热键，可以可以将多个alias组合起来使用，如：
```shell
alias fpm.start="sudo php55-fpm start"
alias fpm.stop="sudo php55-fpm stop"
alias fpm.restart='fpm.stop && fpm.start'

```
局限性：只能在自己的终端上使用，不能在别的地方用，只能给命令行设置别名

第二种`atext`的使用范围很广，不但可以在自己的终端上使用，还可以在远程服务的终端上使用，还可以记录常用的代码片段，在coding的时候使用（***话说最后才是`atext`最常用的功能吧：）- 来自本人的吐槽***）

## 补充：更省事的替代方案

### 1. alias 的两个硬伤

原文的方法一（alias）今天依然是首选，但要清楚它的局限：

- **只在交互式 shell 生效**，脚本里、cron 里、`ssh host command` 里都不会展开 alias。
- `alias` 定义的命令**不能接收参数**。想带参数要用函数：

```shell
# 想在 ~/.zshrc 里写带参数的快捷命令
fpm.start() { sudo php-fpm -D "$@"; }
```

- 原文的 `fpm.restart='fpm.stop && fpm.start'` 能工作，是因为 zsh 在**交互模式**下会展开嵌套的 alias。写进脚本就会失效，这时应该用函数。

### 2. 原文提到的 aText

aText 仍在售（macOS 上少数还在更新的文本扩展工具之一），但**它已经属于「小众付费工具」**。免费/系统自带的替代：

- **系统自带「文本替换」**：系统设置 → 键盘 → 文本替换。够用，且全系统生效（含终端）。
- **Raycast 的 Snippets**：如果已经在用 Raycast，这一项是免费的。
- **Espanso**：开源、跨平台，配置文件可进版本库，适合需要多机同步的人。

### 3. 一个更根本的思路：让命令变短

比起「用工具把长命令展开」，更常见的做法是**把长命令缩短**：

- `~/.zshrc` 里给常用路径设变量：`export WWW=~/project`
- 用 **`zoxide` / `z`** 跳目录（见本站另一篇）
- 用 **`fzf` 的 `Ctrl+R`** 翻历史命令，比重打快
- **写一个脚本放进 `~/bin`**（确保在 PATH 里），比 alias 更可读、可加注释、可传参

### 4. 一句话总结

| 需求 | 首选 |
|---|---|
| 固定命令的简写 | alias |
| 需要参数的简写 | shell 函数 |
| 跨应用、跨终端的片段 | 系统文本替换 或 Espanso |
| 同一件事在别的机器也要用 | 脚本 + 版本库 |

*本文整理于 2016 年，2026 年 11 月补充。*
