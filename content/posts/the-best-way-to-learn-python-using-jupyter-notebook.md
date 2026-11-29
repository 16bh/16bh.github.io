---
title: "使用jupyter来学习python"
date: 2018-10-16T14:51:07+08:00
slug: "the-best-way-to-learn-python-using-jupyter-notebook"
categories: ["Software"]
tags: ["Python", "Jupyter"]
ShowToc: true
comments: true
summary: "之前一直是通过brew安装python的，后面发现有一种更简便的方法，如下: 通过miniconda安装python和jupyter 然后通过jupyter notebook学习python知识"
---

之前一直是通过brew安装python的，后面发现有一种更简便的方法，如下:

通过miniconda安装python和jupyter

然后通过jupyter notebook学习python知识

<!--more-->

## 安装conda、python和jupyter

[点击进入miniconda下载页面](https://conda.io/miniconda.html)

下载miniconda之后，通过`conda`命令来安装python和jupyter

```shel
conda install python
conda install jupyter
```

查看是否安装成功

```shell
➜  ~ conda list|grep python
condaipython                   6.5.0                    py36_0
ipython_genutils          0.2.0            py36h241746c_0
python                    3.6.5                hc167b69_1
python-dateutil           2.7.3                    py36_0
python.app                2                        py36_8
➜  ~ conda list | grep jupyter
jupyter                   1.0.0                    py36_4
jupyter_client            5.2.3                    py36_0
jupyter_console           5.2.0                    py36_1
jupyter_core
```

安装成功了



## 使用jupyter

在终端输入以下命令启动

```
jupyter notebook
```

启动过程：

```shell
➜  ~ jupyter notebook
[W 22:27:59.899 NotebookApp] WARNING: The notebook server is listening on all IP addresses and not using encryption. This is not recommended.
[I 22:27:59.919 NotebookApp] Serving notebooks from local directory: ~/jupyter
[I 22:27:59.919 NotebookApp] 0 active kernels
[I 22:27:59.919 NotebookApp] The Jupyter Notebook is running at:
[I 22:27:59.919 NotebookApp] http://<本机内网IP>:8888/
[I 22:27:59.919 NotebookApp] Use Control-C to stop this server and shut down all kernels (twice to skip confirmation).
```



会直接通过默认浏览器打开本地jupyter服务器页面

![image-20181016222851648](the-best-way-to-learn-python-using-jupyter-notebook/image-20181016222851648.png)

`jupyter notebook`中默认的文件格式是`ipynb`

刚进入的时候应该只有一个类似helloworld.ipynb的文件,上图中的文件都是我自己新建的

## 认识ipynb文件

打开一个ipynb文件，如下图所示

![image-20181016223011413](the-best-way-to-learn-python-using-jupyter-notebook/image-20181016223011413.png)

文档内容以cell的格式展示，你可以选择cell的样式，jupyter提供以下样式

- Markdown
- Code
- Raw NBConvert
- Heading
- ...

其中，以Markdown和Code的cell最常用

如果只是这样的话，jupyter只能算是个高级的markdown笔记本了

最神奇的是，**你可以直接在文档中运行cell里的python代码**

![image-20181016223411601](the-best-way-to-learn-python-using-jupyter-notebook/image-20181016223411601.png)

## jupyter的配置



jupyter的配置文件是`~/.jupyter/jupyter_notebook_config.py`

## 补充：Jupyter 生态的变化

### 1. 安装路径

原文用 **Miniconda + conda**。这条依然可用，但今天更推荐：

```shell
# 方案一：uv（快，适合只想跑 notebook）
uv venv && source .venv/bin/activate
uv pip install jupyterlab

# 方案二：直接 brew
brew install jupyterlab

# 方案三：conda 仍可用，尤其需要科学计算栈时
brew install --cask miniconda
```

**Miniconda 的下载页已经从 `conda.io/miniconda.html` 换到了 `docs.conda.io` 或 Anaconda 官网**，原文链接已失效。

### 2. `jupyter notebook` 还是 `jupyter lab`

原文用的是经典的 Notebook 界面。今天更推荐 **`jupyter lab`**：

- 支持多标签页、拖拽窗口
- 内置终端、调试器
- **Notebook 界面仍保留**，只是不再作为主推

两者都用 `.ipynb` 格式，可以混用。

### 3. 原文那段启动日志里的安全提醒

原文贴的启动日志中有这一行：

```
WARNING: The notebook server is listening on all IP addresses and not using encryption.
```

这句话的意思是**服务监听在 `0.0.0.0`，同局域网内任何人都能访问你的 notebook**（而 notebook 可以执行任意代码）。安全的默认配置：

```shell
jupyter lab --ip 127.0.0.1 --no-browser
```

生成配置后可写入 `~/.jupyter/jupyter_server_config.py` 永久生效。

### 4. `.ipynb` 还是 `.py`

`.ipynb` 是 **JSON 格式**，进 Git 会产生巨大且难以 review 的 diff。两个改善办法：

- **`nbstripout`**：git filter，提交前自动清掉输出（否则每跑一次 cell diff 就全变）。
- **`jupytext`**：把 `.ipynb` 与 `.py`/`.md` 双向同步，可以把 `.py` 作为主文件进版本库。

**注意**：.ipynb 里**会保留输出内容**，如果输出里打印了密码、token、内网地址，提交到公开仓库就会泄露。这也是本站做全站脱敏时发现过的问题类型。

*本文整理于 2018 年，2026 年 11 月补充。*
