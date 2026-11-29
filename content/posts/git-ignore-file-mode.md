---
title: "git设置忽略对文件权限进行版本控制"
date: 2016-07-11T14:08:58+08:00
slug: "git-ignore-file-mode"
categories: ["工具"]
tags: ["Git"]
summary: "git有哦时候会记录文件权限的改变，使得权限改变的文件出现在未暂存文件中 这里，只需要修改git的配置文件就可以了. 进入项目根目录，有个.git隐藏文件夹，里面有个config文件，即是你这个项目的git的配置 打开c"
---

`git`有哦时候会记录文件权限的改变，使得权限改变的文件出现在未暂存文件中
这里，只需要修改`git`的配置文件就可以了.

进入项目根目录，有个`.git`隐藏文件夹，里面有个`config`文件，即是你这个项目的`git`的配置

``` shell
vim project_root/.git/config
```
打开config文件，编辑如下：

``` config project_root/.git/config
	repositoryformatversion = 0
	filemode = false         //filemode设置为false就不会记录文件权限的变化了
	bare = false
	logallrefupdates = true
	ignorecase = false
	precomposeunicode = true

```


> 注：git的配置文件共有三处：1)/etc/gitconfig全局配置    2)~/.gitconfig当前用户配置    3）project_root/.git/config当前项目配置


## 补充：`filemode` 的影响范围与正确改法

### 这个配置是仓库级的，不是全局的

原文让你改 `project_root/.git/config`，这一条是对的。但要区分清楚三件事：

| 配置文件 | 作用范围 |
|---|---|
| `/etc/gitconfig` | 本机所有用户 |
| `~/.gitconfig` | 当前用户的所有仓库 |
| `<项目>/.git/config` | **只影响这一个仓库，且不随仓库共享** |

所以**改 `.git/config` 对队友无效**——他们克隆下来仍然是 `filemode = true`。如果你的目的是“全团队都别把权限变更提交上去”，得让他们各自改，或者用下面的索引方案。

### 更推荐的做法：直接修索引

`filemode = false` 只是**不再记录新的权限变化**，已经进入索引的 `100755` 记录仍然存在。如果仓库里已经混进了一堆“权限变更”的脏记录，光改配置不解决问题，得从索引里重新提取：

```bash
# 让 git 忽略文件权限差异
git config core.fileMode false

# 关键一步：把所有文件的索引记录重置为 644（不含可执行位）
git add --chmod=644 .
git commit -m "统一文件权限"
```

改完之后 `git status` 才真正干净。只做第一步，那批已跟踪文件的权限差异还会一直显示为 modified。

### 什么时候该保留 `filemode = true`

不是所有仓库都该关掉它。**含 shell 脚本、可执行二进制的仓库必须保留**，因为可执行位是文件语义的一部分——关掉后，别人克隆下来 `./deploy.sh` 会因为缺少执行权限而报 `Permission denied`。

判断标准：仓库里有需要 `chmod +x` 才能用的文件吗？有就保留，没有（纯 PHP/Java/前端项目）就可以关。

### 这个问题的真正来源

权限变更大部分来自两种情况：

1. **跨文件系统复制**：从 exFAT/NTFS 的 U 盘或 Windows 共享盘复制过来，权限位丢失后变成 644；
2. **同事用不同系统提交**：Windows 上 Git 默认没有可执行位概念。

如果是第 2 种，更根本的解决办法是在 `.gitattributes` 里声明，而不是关掉整个仓库的 filemode——但 Git 目前没有按路径忽略 mode 的能力，所以实际中还是以“统一 `chmod` + 关 filemode”为主。

*本文整理于 2016-07，原文的 `filemode` 写法沿用至今未变。上述补充指出其影响范围与索引层的补漏方法。*
