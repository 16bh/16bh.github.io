---
title: "python安装requests库"
date: 2016-07-07T20:37:15+08:00
slug: "python-install-requests"
categories: ["It"]
tags: ["Python"]
summary: "墙裂推荐史上最简单的markdown图片使用方法：markdown图片实用工具。通过Alfred的工作流和七牛云存储相结合的方法，复制图片粘贴到编辑器自动生成图片链接 其中，Alfred用到的python脚本依赖requ"
---

> 墙裂推荐史上最简单的`markdown`图片使用方法：[markdown图片实用工具](https://github.com/tiann/markdown-img-upload)。通过`Alfred`的工作流和七牛云存储相结合的方法，复制图片粘贴到编辑器自动生成图片链接
>
>其中，`Alfred`用到的`python`脚本依赖`requests`库,而网上很多人的`pip`安装方法不成功，其实因为你电脑安装了不同版本的`python`
>
>

安装python的requests，网上推荐的大部分是`pip`方法

``` shell
sudo easy_install pip   //安装pip
sudo pip install requests   //安装requests
```

执行后在python控制台查看所有已安装的模块：

``` shell
>>> help('modules')
```

未发现requests

<!--more-->

先执行

``` shell
python
```

查看当前python的版本
<img src="python-install-requests/1467904179678.png" width="292"/>

如图，正运行的版本是2.7

再去`python`的根目录查看当前安装了几个版本

```
cd /Library/python
ll
```

<img src="python-install-requests/1467904516625.png" width="281"/>

不出意外，电脑里有2.6和2.7两个版本，pip默认安装到了2.6版本

``` shell
curl -OL https://github.com/kennethreitz/requests/zipball/master
mv ./master ./master.tar.gz    //下载下来的文件没有后缀，手动加上`.tar`
tar -xf ./master.tar.gz
cd kennethreitz-requests-7700eca
python2.7 setup.py install    //不要运行python命令，加上你的python版本号
```

这样，就为正在运行的`python`安装好`requests`库了

## 补充：这篇的结论今天已经失效

原文的核心问题是「装了 requests 却 `import` 不到」，原因是 **macOS 自带多个 Python 版本，pip 装到了 non-active 的那个**。这个问题今天基本消失了，原因如下。

### 1. 现状

- **macOS 12.3 起移除了系统自带的 Python 2.7**，`/Library/python` 下那堆 2.6/2.7 也没了。
- 现在推荐直接用 **`brew install python`** 或 **`uv` / `pyenv`** 管理版本。
- `easy_install` 和 `setup.py install` 都已废弃，`pip install requests` 一条就够。

### 2. 今天真正会踩的坑

**「外部管理环境」错误**：

```
error: externally-managed-environment
```

这是 Homebrew 的 Python 从 2023 年起加的护栏，防止 pip 把包装进系统目录。正确做法是**永远用虚拟环境**：

```shell
python3 -m venv .venv
source .venv/bin/activate
pip install requests
```

或者干脆用 **`uv`**：

```shell
uv venv && uv pip install requests
```

### 3. 排查「装在哪了」的正确方法

原文用 `help('modules')` 找，这个输出又慢又乱。今天：

```shell
which python3          # 当前解释器
python3 -c "import sys; print(sys.executable)"
python3 -m pip show requests      # 包装在哪个环境
python3 -m pip install requests   # 用 -m pip 保证装进同一个解释器
```

**永远用 `python3 -m pip` 而不是裸 `pip`**，这是避免「装错版本」最有效的一条。

*本文整理于 2016 年，2026 年 11 月补充。*
