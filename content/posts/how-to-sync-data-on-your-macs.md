---
title: "多台mac之间的数据同步问题"
date: 2018-02-28T15:28:11+08:00
slug: "how-to-sync-data-on-your-macs"
categories: ["Software"]
tags: ["备份"]
ShowToc: true
comments: true
summary: "ps:这是我本人比较喜欢的一篇文章,非常实用 当你在办公室和家里有多台mac时，数据如何保持同步 可以做到无缝切换电脑的效果 同步的基本思想是：将常用的配置或文件保存在坚果云中，实现跨设备的同步"
---

> ps:这是我本人比较喜欢的一篇文章,非常实用



当你在办公室和家里有多台mac时，数据如何保持同步
可以做到无缝切换电脑的效果

**同步的基本思想是：将常用的配置或文件保存在坚果云中，实现跨设备的同步**

<!--more-->

- 笔记同步
- 文件同步
- 书签同步
- postman同步
- 密码同步
- hosts同步
- 代码同步
- Atom配置同步
- 粘贴板同步

<!--more-->


# 笔记同步


1. 【推荐】使用mac自带的`备忘录`记笔记，会自动通过`iCloud`同步，免费.缺点是不支持markdown和分类
2. 使用`Bear`订阅功能，通过`iCloud`同步所有的笔记，收费10元/月
3. 印象笔记，免费版只支持两台设备,目前也支持markdown了

# 文件同步

使用云盘

1. 【推荐】`坚果云`，免费版一周可以用1G流量
2. `Dropbox`（可能存在网络问题）
3. `百度云盘`，无法自动同步，免费版下载速度慢
4. `金山快盘`，已关闭

# 书签同步

☆☆☆☆☆

1. 【推荐】safari

2. chrome（须登录，可能存在网络问题）

3. 【推荐】基于chrome的homely扩展，结合坚果云的同步功能实现
效果预览：
![image-20181015224104672](how-to-sync-data-on-your-macs/image-20181015224104672.png)

实现方式：

* 下载homely扩展并安装

* 配置你的书签页面
* 将配置文件导出到坚果云，默认只能导出到Download目录，需要自己拷贝到坚果云文件夹中
* 同步完成后，在另一台设备中导入配置文件

导入导出的入口在:

![](how-to-sync-data-on-your-macs/2018100815389833365849.png)


# postman同步

postman是模拟api接口请求的工具
用相同的账号登录了postman之后，你请求的历史记录和收藏的api都可以自动同步

# 密码同步

1. 【推荐】LastPass，支持软件版和主流的浏览器的插件版

2. 1Password

3. 钥匙串

	> 2018-10-15：最新的ios12系统钥匙串功能得到了极大的提升

# Hosts同步

☆☆☆☆☆

SwitchHosts，须手动备份

使用`文件/导出`功能将hosts文件导出到坚果云

![20180301151990353149728.png](how-to-sync-data-on-your-macs/20180301151990353149728.png)

注意：只有显示了Dock图标才能看到`文件/导出`功能
![](how-to-sync-data-on-your-macs/20181008153898160195878.png)
另一台电脑直接从坚果云中导入，即可

# 代码同步
git或svn


# Atom同步
如果你用的是Atom编辑器,可以下载`Sync setting`插件对你的插件、设置等进行备份

![20180302151996127822958.png](how-to-sync-data-on-your-macs/20180302151996127822958.png)

只需要在设置里填写你的Personal Access Token和Gist Id就可以了
这两个都在github上申请，获取方式如下：

Personal Access Token：[https://github.com/settings/tokens](https://github.com/settings/tokens
)

Gist Id：[https://gist.github.com/](https://gist.github.com/)

# 粘贴板同步

需求不大

1.mac的通用剪切板功能可以实现

2. Paste

![20180302151996169747597.png](how-to-sync-data-on-your-macs/20180302151996169747597.png)

## 补充：这篇的选型到今天变了多少

原文的核心理念——**「把配置和文件放进同步盘，实现跨机无缝切换」**——今天依然成立，而且比当年更重要（现在人人都有两三台设备）。但各个细分项的答案基本都换了。

### 1. 逐项现状

| 类别 | 原文推荐 | 今天更推荐 |
|---|---|---|
| 笔记 | 备忘录 / Bear / 印象笔记 | **Obsidian**（纯 Markdown、可进 Git）、Logseq；`Bear` 仍在但已是订阅制 |
| 文件 | 坚果云 / Dropbox / 百度云 | 坚果云仍可用；**对程序员更推荐 Git + 私有仓库**（可追溯、有 diff） |
| 书签 | Safari / Chrome / homely | Chrome/Firefox 自带账号同步；homely 已基本停更 |
| Postman | 账号同步 | **Postman 已转向云端强制登录**，很多人转到 **Bruno**、`Hoppscotch`（本地集合可进 Git） |
| 密码 | LastPass / 1Password | **1Password / Bitwarden** 仍是主流；LastPass 因 2022 年泄露事件口碑大幅下滑 |
| hosts | SwitchHosts 手动导出 | SwitchHosts 仍在维护，且**支持同步到 iCloud/Git**，不必手动导入导出 |
| 代码 | git / svn | git（**svn 早已不在考虑范围**） |
| 编辑器 | Atom + Sync Settings | **Atom 已于 2022 年归档**；VS Code 用内置的 **Settings Sync**（GitHub 账号一键同步），Sublime 用 Git 管理 `Packages/User` |
| 剪贴板 | Paste | **Universal Clipboard（系统通用剪贴板）已非常成熟**，同 Apple ID 自动可用；跨平台可用 Raycast / Maccy |

### 2. 一个更根本的转变

原文的思路是**「每个应用各用各的同步方案」**，这在今天会造成很多问题（Atom 的 Gist 同步方式、SwitchHosts 的导出、Dropbox 与坚果云冲突等）。更稳的做法是**按数据性质分流**：

- **配置类**（编辑器配置、hosts、shell 配置）→ **Git 私有仓库**，可回滚、可审阅。
- **文档类**（笔记、素材）→ **带文件锁的同步**（Obsidian Sync / iCloud / 坚果云）。**注意：多个客户端同时改同一文件会产生冲突副本**，本站维护者就踩过坚果云出 `.NSConflict` 的问题，习惯是「一个文件只在一个地方改」。
- **凭据类**（密码、密钥）→ **密码管理器**，绝不进同步盘，更不进 Git。

*本文整理于 2018 年，2026 年 11 月补充。*
