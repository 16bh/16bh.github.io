---
title: "sublime报错There are no packages available for installation"
date: 2017-04-11T14:20:42+08:00
categories: ["Software"]
tags: ["Sublime"]
comments: true
summary: "There are no packages available for installation报错可能只是你自己网络有问题"
slug: "sublime-error-there-are-no-packages-available-for-installation"
---

`There are no packages available for installation`报错可能只是你自己网络有问题


<!--more-->

![20170411149189167643657.png](sublime-error-There-are-no-packages-available-for-installation/20170411149189167643657.png)

>Package Control

There are no packages available for installation

Please see https://packagecontrol.io/docs/troubleshooting for help
>


网上的解决方案：
- IPV6,修改hosts
- json
- 重装

后来发现只是网络问题，只要使用科学上网法就可以解决了
![20170411149189200069709.png](sublime-error-There-are-no-packages-available-for-installation/20170411149189200069709.png)

如上图，开始使用的是自动代理模式，可能没有应用到sublime，设置成全局代理就ok了

## 补充：这个报错的根因和排查顺序

原文的结论「就是网络问题，全局代理就好」**方向是对的，但不完整**。这个报错有多个成因，直接开代理不一定解决。

### 1. 常见成因排序

| 成因 | 表现 | 处理 |
|---|---|---|
| **Package Control 的通道地址被墙/超时** | 列表加载几秒后报错 | 设置代理，或换镜像通道 |
| **Package Control 自身版本过老** | 通道文件格式已换代，老版本解析失败 | 升级 Package Control |
| **Sublime 版本过老** | 仍在用 Sublime Text 2 的插件通道 | 升到 Sublime Text 4 |
| **本机 DNS 污染** | 域名解析到不可达的 IP | 换 DNS 或 hosts（原文提到过，但这不是首选） |

**关键区别**：如果报错前有明显卡顿（比如等十几秒），大概率是网络；如果**秒报错**，通常是 Package Control 或 Sublime 版本过旧，越加代理越绕。

### 2. 设置代理的正确位置

原文说「全局代理就 ok」，但 Package Control 有**自己的**代理配置，不跟随系统：

```
Preferences → Package Settings → Package Control → Settings - User
```

```json
{
  "http_proxy": "http://127.0.0.1:7890",
  "https_proxy": "http://127.0.0.1:7890"
}
```

端口按你自己的代理工具填（Clash 系常是 7890，Surge 是 6152）。**这一步比开全局代理更精准**，也避免了「开了全局但 Sublime 走的是别的网络栈」。

### 3. 今天的一个变化

Sublime Text 4 起，Package Control 已内置在安装包里，**不再需要原文那一大段 `urllib` 安装代码**（那段代码里的 `sublime.wbond.net` 域名也早已废弃）。

*本文整理于 2017 年，2026 年 11 月补充。*
