---
title: "重新排序Launchpad图标"
date: 2016-06-16T22:51:31+08:00
slug: "reset-launchpad-icon"
categories: ["Software"]
tags: ["Launchpad"]
summary: "在终端执行两行 defaults 命令即可重置 Launchpad 的图标排列，文末附了恢复默认行为的反向命令"
---

在终端执行：

``` shell
defaults write com.apple.dock ResetLaunchPad -bool true; killall Dock
```

复原：

```shell
defaults write com.apple.dock ResetLaunchPad -bool false; killall Dock
```

## 补充：这条命令的两个前提

### 1. `killall Dock` 是必要的

`defaults write` 只改配置文件，**Launchpad 的排列是 Dock 进程在读内存里的副本**，不重启 Dock 不会立即生效。原文这一步是对的。

### 2. `ResetLaunchPad` 这个键的现状

从 **macOS 10.15 Catalina** 起，Launchpad 的排列不再只存于 Dock 的 plist，而是有独立的数据库（`~/Library/Application Support/Dock/*.db`）。这带来两个变化：

- 部分系统版本上，`ResetLaunchPad -bool true` **可能不生效**，或者只重置一部分。
- 真正彻底的做法是删掉这个 db 文件再重启 Dock（**会让 Launchpad 完全恢复出厂排列**）：

```shell
defaults write com.apple.dock ResetLaunchPad -bool true
killall Dock
```

如果上面不管用，再考虑删除 `~/Library/Application Support/Dock/` 下的 db 文件。

### 3. 排图标的小建议

如果只是**想把常用的放前面**，不必重置：把图标**拖到第一屏第一页**即可，Launchpad 会记住。重置是「全乱套了」时的重来手段，不是日常整理手段。

*本文整理于 2016 年，2026 年 11 月补充。*
