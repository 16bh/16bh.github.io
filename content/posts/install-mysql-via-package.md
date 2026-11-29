---
title: "通过package安装包安装mysql"
date: 2017-04-13T18:46:08+08:00
slug: "install-mysql-via-package"
categories: ["It"]
tags: ["MySQL"]
ShowToc: true
comments: true
summary: "通过brew安装mysql是很简单的，但是在使用的时候经常出现奇怪的错误 ，比如这样的The server quit without updating PID file,或者这样的 改用package安装"
---

通过brew安装mysql是很简单的，但是在使用的时候经常出现奇怪的错误
，比如这样的`The server quit without updating PID file`,或者这样的

改用package安装



<!--more-->


## 下载安装包

  访问MySQL的官网[http://www.mysql.com/downloads/](http://www.mysql.com/downloads/) 然后在页面中会看到“MySQL Community Server”下方有一个“download”点击



## 设置新密码

```
set PASSWORD = PASSWORD('new_password');
```



通过pkg安装的mysql会在mac的偏好设置面板里出现哦

## 补充：装完之后第一件事不是改密码

原文是通过官方 dmg 包安装 MySQL。补充几条装完必做、但原文没提的：

**1. 系统级 MySQL 和 brew 装的会打架。** 官方包安装在 `/usr/local/mysql`，并且会注册一个 `LaunchDaemon` 开机自启。如果之前用 brew 装过，两者会争 3306 端口，表现为"刚装的 MySQL 起不来"。检查：

```bash
lsof -nP -iTCP:3306 -sTCP:LISTEN
sudo launchctl list | grep -i mysql
```

**2. 8.0 的默认认证插件变了。** 老客户端（以及很多 PHP 7.x 编译出来的 mysqlnd）连 MySQL 8 会报 `caching_sha2_password` 相关错误。解决方式要么升级客户端，要么把用户改成 `mysql_native_password`（新版 MySQL 已不推荐）。

**3. 初始化密码在安装界面的弹窗里**，一旦关掉就找不回来了，只能改配置文件重置。装之前先准备好记录的地方。

**4. 数据目录在 `/usr/local/mysql/data`**，卸载不等于删除数据，重装前确认要不要备份。

*本文整理于 2017 年，2026 年 11 月补写。*
