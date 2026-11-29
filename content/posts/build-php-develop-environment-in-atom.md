---
title: "使用atom进行php开发"
date: 2016-08-03T15:30:21+08:00
slug: "build-php-develop-environment-in-atom"
categories: ["Software"]
tags: ["PHP", "Atom"]
ShowToc: true
summary: "1. atom一个字形容：酷，搭配active-power-mode的爆炸效果码字效果爽的不行； 2. github打造，完美支持git 3. 插件支持及其丰富，但最好别装太多 --- 截止16.7.12还存在以下问题："
---

# 特点

1. `atom`一个字形容：酷，搭配`active-power-mode`的爆炸效果码字效果爽的不行；
2. `github`打造，完美支持`git`
3. 插件支持及其丰富，但最好别装太多

---
截止16.7.12还存在以下问题：

1. ~~目前`atom`运行`php`项目时方法跳转不方便，没有sublime好用~~
2. 安装太多的插件后会卡，且无法在插件列表页加载出所有的插件

---
更新：2017年7月21日

又重装了一次，整理了下文章

<!--more-->

# 安装插件
1. 在atom设置界面安装插件

2. 在终端通过apm命令安装插件(推荐)

``` shell
apm    //显示所有命令
apm search package_name    //查找插件
apm install package_name    //安装包
apm uninstall package_name    //卸载包
apm disable package_name    //暂停使用包
apm enable package_name    //激活包
apm list    //查看所有已安装包
```

# apm换用国内源
编辑`~/.atom/.apmrc`文件如下：

```
egistry=https://registry.npm.taobao.org/
strict-ssl=false
```

# 推荐插件方案一

这个方案的插件都是散装的

### 爆炸效果
 activate-power-mode    爆炸效果

### 自动补全
- autocomplete-php    自动补全代码
- autocomplete-paths    自动补全文件路径

### VIM `vim-mode`
 vim-mode && ex-mode    vim插件，ex-mode支持使用命令行

###  函数列表 `symboles-tree-view`
>显示函数列表，点击函数名跳转到代码中对应的位置
![20170328149068391168710.png](build-php-develop-environment-in-atom/20170328149068391168710.png)

如果不设置的话默认会显示类、变量、函数等混在一起的列表，在下面的设置中隐藏掉变量和类
![20170328149068397978835.png](build-php-develop-environment-in-atom/20170328149068397978835.png)


- symboles-view 默认安装，弹窗显示索引列表，无法屏蔽变量名、类名等

###  终端
- terminal-plus
- tokamak-terminal    在atom中使用终端，可设置使用iterm2

### 记录代码习惯  `wakatime`
![20170328149068416318820.png](build-php-develop-environment-in-atom/20170328149068416318820.png)

### 代码错误提示
- `linter`
- `linter-php`

### 代码对齐
- aligner
- aligner-php

### sublimie风格小地图  `minimap`
- minimap    在编辑区域右侧展示sublime风格的小地图
- minimap-find-and-replace 小地图上显示查询结果所在的位置
- minimap-git-diff 小地图上显示git更改

### 美化
- color-picker    颜色拾取
- file-icons    文件标识




# 推荐插件方案二
根据一个老外的博客介绍，可以基于PHP Integrator来安装插件
原文见：[PHP IDE like features for Atom setup](https://medium.com/oneshoe/php-ide-like-features-for-atom-setup-faa0ec2264d6)




 自定义快捷键：

```
'atom-text-editor':
    'cmd-left': 'symbols-view:return-from-declaration'
    'cmd-right': 'symbols-view:go-to-declaration'
```

# 注意事项
1. atom单击临时打开文件，双击固定打开文件；

# 注释
用代码片段（Snippets）注释文件
Atom - Snippets



## 补充：Atom 已经停止维护了

**Atom 在 2022 年 6 月被 GitHub 官方归档，仓库转入只读，不再有任何更新。** 2022 年底 atom.io 站点与 `apm` 包仓库下线，也就是说原文里的每一个 `apm install` 命令今天都会失败——这不是网络问题，是服务端没了。

### 原文里的国内源配置已经双重失效

```
egistry=https://registry.npm.taobao.org/
strict-ssl=false
```

三个问题叠在一起：

1. **`egistry` 少了个 `r`**（应为 `registry`），这行本来就从来没生效过；
2. `registry.npm.taobao.org` 这个域名已切换为 `registry.npmmirror.com`，旧域名只做跳转；
3. `strict-ssl=false` 关掉了证书校验，在今天的网络环境下是实打实的安全风险——中间人可以直接下发恶意包。任何情况下都不要为了“装包快”关掉 TLS 校验。

### 那个“爆炸效果”插件

`activate-power-mode` 属于纯娱乐向插件，代价是明显增加输入延迟。原文自己也写了“安装太多插件后会卡”，这其实就是 Atom 最大的问题——**基于 Electron 的编辑器性能随插件数量下降**，也是它被放弃的主要原因之一。

### 现在该用什么

| 原文场景 | 今天的对应方案 |
|---|---|
| Atom 的 PHP 语法高亮 + 自动补全 | VS Code + `PHP Intelephense`（PHP 项目里事实上的标准） |
| `apm` 管理插件 | VS Code 内置扩展市场，或 `code --install-extension` |
| Atom 的 Git 集成 | VS Code 内置源代码管理面板，无需插件 |
| 想要 Atom 的手感 | `Pulsar`（社区接手的 Atom 分支）或 `Zed` |

VS Code 命令行安装扩展，适合写进脚本批量配置新机器：

```bash
code --install-extension bmewburn.vscode-intelephense-client
code --install-extension xdebug.php-debug
```

### 值得留下的一条

原文说“方法跳转不方便，没有 sublime 好用”，这在 2016 年是对的。今天 PHP 的方法跳转依赖语言服务器（LSP）提供索引，Atom 从来没有完整的 LSP 实现，所以它在这件事上一直没追上来。这也是判断一个编辑器是否还值得投入的实用标准：**有活跃的 LSP 客户端，才谈得上现代开发体验**。

*本文整理于 2016-08，更新于 2017-07。上述补充写于 Atom 归档之后，原文记录的是当年的使用体验，已不可复现。*
