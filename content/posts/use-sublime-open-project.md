---
title: "设置使用sublime打开项目文件夹"
date: 2017-06-22T11:42:45+08:00
slug: "use-sublime-open-project"
categories: ["Software"]
tags: ["Sublime"]
comments: true
summary: "Mac下想要快速查看一个project内容的时候，右击发现菜单里根本没有满足条件的选项。 可以用自带的automator工具实现右击项目时可以选择用sublime打开"
---

Mac下想要快速查看一个project内容的时候，右击发现菜单里根本没有满足条件的选项。

可以用自带的automator工具实现右击项目时可以选择用sublime打开

<!--more-->
# finder中右键选择用sublime打开

设置：
![20170622149810302430123.png](use-sublime-open-project/20170622149810302430123.png)

效果：
![20170622149810299868570.png](use-sublime-open-project/20170622149810299868570.png)


# 终端使用sublime命令打开项目

```shell
alias sublime="/Applications/Sublime\ Text.app/Contents/SharedSupport/bin/subl"
```

然后就可以执行 `sublime dir`打开一个目录
