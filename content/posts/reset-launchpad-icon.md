---
title: "重新排序Launchpad图标"
date: 2016-06-16T22:51:31+08:00
slug: "reset-launchpad-icon"
categories: ["software"]
tags: ["launchpad"]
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

