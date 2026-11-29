---
title: "通过package安装包安装mysql"
date: 2017-04-13T18:46:08+08:00
slug: "install-mysql-via-package"
categories: ["环境与服务"]
tags: ["MySQL", "macOS"]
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

## 补充：这篇文章的结论今天还成立吗

### 1. 核心现象依然存在，但原因不同

原文说「brew 装 mysql 经常报 `The server quit without updating PID file`，所以改用官方安装包」。这个**现象今天依然存在**，但根因比「brew 不好」更具体：

- 机器上曾经装过另一个 MySQL（旧 brew 版本、MAMP、官方包）→ **数据目录冲突**，新实例找不到自己的 `mysql` 库。
- 老版本的 `my.cnf` 残留（`/etc/my.cnf`、`/usr/local/etc/my.cnf`）指向了不存在的路径。
- 权限问题：数据目录属主不对，mysqld 无法写入。

**也就是说，换用官方安装包并没有解决根因，只是绕开了冲突。** 如果继续用 brew，正确做法是先彻底清干净：

```shell
brew services stop mysql
rm -rf /opt/homebrew/var/mysql      # 确认这里没有你要的数据！
brew install mysql
brew services start mysql
```

### 2. `PASSWORD()` 函数已被移除

原文的改密码语句：

```sql
set PASSWORD = PASSWORD('new_password');
```

`PASSWORD()` 函数在 **MySQL 5.7.6 被废弃，8.0 彻底移除**。今天的写法：

```sql
ALTER USER 'root'@'localhost' IDENTIFIED BY 'new_password';
```

### 3. 官方安装包的现状

- MySQL 官网仍提供 macOS 的 `.dmg`（内含 `.pkg`），安装后会出现在「系统设置」底部。
- **Apple Silicon 需要选 arm64 包**，选错会出现「无法打开，因为无法验证开发者」或以 Rosetta 运行。
- 官方包不会自动加 PATH，需要在 `~/.zshrc` 里加 `/usr/local/mysql/bin`。

### 4. 更推荐的第三条路

无论 brew 还是官方包，都会污染系统环境。今天更干净的选择是：

- **Docker**：`docker run -d -p 3306:3306 -e MYSQL_ROOT_PASSWORD=xxx mysql:8`，用完即删，不碰宿主机。
- **`dbngin` / `OrbStack`**：macOS 上图形化管理多个数据库版本。

如果这篇文章让你「每次重装都要折腾一遍」，那容器才是真正的解法。

*本文整理于 2017 年，2026 年 11 月补充。*
