---
title: "Playwright 临时 Chrome 为什么看不到书签和扩展"
date: 2026-09-01T10:00:00+08:00
slug: "playwright-chrome-profile"
categories: ["写作"]
tags: ["Playwright", "Chrome", "macOS", "Debugging"]
summary: "自动化 Chrome 与日常 Chrome 共用 Bundle ID 时，macOS 如何把外部链接交给临时浏览器实例。"
ShowToc: true
comments: false
---

> 本文原始记录日期：2026-09-01（故障发生与验证日期）；公开版整理于 2026-11-29。

macOS 上曾出现过一个很吓人的现象：Chrome 的书签、扩展和登录状态突然全部消失，Dock 上还出现了两个 Chrome 图标。

用户数据并没有丢失。真正打开的是 Playwright 启动的自动化 Chrome。它使用独立的临时资料目录，并带有禁用同步和扩展的参数。因为这个实例与日常 Chrome 使用相同的 Bundle ID，macOS 可能把外部网页链接交给先启动的自动化实例。

## 典型特征

自动化实例通常包含这些启动参数：

```text
--user-data-dir=/var/.../playwright_chromiumdev_profile-*
--disable-sync
--disable-extensions
--remote-debugging-pipe
```

正常从“应用程序”打开的 Chrome 主进程一般只有应用可执行文件路径，不应该带临时 profile 或禁用同步参数。

可以先检查相关进程：

```bash
ps -axo pid=,ppid=,command= \
  | rg 'Google Chrome|playwright_chromiumdev_profile|cliDaemon\.js'
```

如果 Chrome 主进程的父进程来自 Playwright 守护进程，并且命令行带有临时 `user-data-dir`，基本可以确认当前窗口不是日常实例。

## 恢复步骤

先确认自动化任务已经结束，再根据进程列表核对精确 PID，停止 Playwright 守护进程：

```bash
kill -INT <playwright-daemon-pid>
```

重新查询进程，确认临时 Chrome 已经退出，然后正常启动系统 Chrome：

```bash
open -a 'Google Chrome'
```

新进程不应再包含 `--disable-sync`、`--disable-extensions` 和临时 `--user-data-dir`。此时再打开同步设置检查账号状态。

不要因为 Dock 图标变化就删除 Chrome 用户目录。把图标从 Dock 移除只会删除快捷方式，而删除用户目录可能真正破坏书签、扩展和本地会话。

## 如何避免复发

- 自动化测试优先使用 Playwright 自带的 Chromium。
- 必须使用系统 Chrome 时，显式指定独立 profile，并避免把它设为默认浏览器实例。
- 测试结束后退出浏览器和 Playwright 守护进程。
- 日常 Chrome 与自动化 Chrome 使用不同的可见名称或启动入口。

这类问题的判断关键是进程命令行。界面上看见“Chrome”只能说明应用外壳相同，`user-data-dir` 才决定它读取哪套用户数据。
