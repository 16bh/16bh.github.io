---
title: "重新排序Launchpad图标"
date: 2016-06-16T22:51:31+08:00
slug: "reset-launchpad-icon"
categories: ["software"]
tags: ["launchpad"]
---

在终端执行：

``` shell
defaults write com.apple.dock ResetLaunchPad -bool true; killall Dock
```

复原：

```shell
defaults write com.apple.dock ResetLaunchPad -bool false; killall Dock
```

