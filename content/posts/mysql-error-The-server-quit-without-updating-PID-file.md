---
title: "[mysql error]The server quit without updating PID file "
date: 2017-04-12T19:06:00+08:00
categories: ["环境与服务"]
tags: ["MySQL", "Debugging"]
comments: true
summary: "mysql是通过homebrew安装的,重启电脑后启动mysql报错 update: 2017年7月11日17:42 终极解决方案： 用brew安装mysql经常会碰到这些问题，直接用安装包安装后，从未复现 debug前"
ShowToc: true
slug: "mysql-error-the-server-quit-without-updating-pid-file"
---

mysql是通过homebrew安装的,重启电脑后启动mysql报错


<!--more-->

update: 2017年7月11日17:42

终极解决方案：
用brew安装mysql经常会碰到这些问题，直接用安装包安装后，从未复现


debug前须知：
mysql配置文件依次读取：
```ini
/etc/my.cnf
/etc/mysql/my.cnf
~/my.cnf
```


![2017041214919952361252.png](mysql-error-The-server-quit-without-updating-PID-file/2017041214919952361252.png)

网上提供的解决方法：

## 查看报错信息，有两处报错
err文件位于`/usr/local/var/mysql/data`
![20170412149199540435226.png](mysql-error-The-server-quit-without-updating-PID-file/20170412149199540435226.png)

    - Can't open the mysql.plugin table. Please run mysql_upgrade to create it.
    按照提示运行`mysql_upgrade`报错
![20170412149199546335602.png](mysql-error-The-server-quit-without-updating-PID-file/20170412149199546335602.png)
​    >mysql_upgrade: Got error: 2002: Can't connect to local MySQL server through socket '/tmp/mysql.sock' (2) while connecting to the MySQL server
Upgrade process encountered error and will not continue.

    - Fatal error: Can't open and lock privilege tables: Table 'mysql.user' doesn't exist

## 检查是否有实例正在运行
```
ps -ef | grep mysql
```
![20170412149199567567857.png](mysql-error-The-server-quit-without-updating-PID-file/20170412149199567567857.png)
结果：没有

## 删除.err文件
![20170412149199529841695.png](mysql-error-The-server-quit-without-updating-PID-file/20170412149199529841695.png)
结果：无效

## 改变权限
```
sudo chown -R _mysql:mysql /usr/local/var/mysql
```
结果：无效

## 重新初始化
```
unset TMPDIR
mysql_install_db --verbose --user=`whoami` --basedir="$(brew --prefix mysql)" --datadir=/usr/local/var/mysql/data --tmpdir=/tmp
```
![20170412149199560432948.png](mysql-error-The-server-quit-without-updating-PID-file/20170412149199560432948.png)

因为/usr/local/var/mysql/data目录不为空，所以没法初始化，那么先清空目录，再初始化

```
unset TMPDIR
cd /usr/local/var/mysql/data
sudo rm *
mysql_install_db
```
再运行`sudo mysql.server start`命令启动，依然报错，查看目录文件权限，原来初始化的时候又改变权限了

```
sudo chown -R _mysql:mysql /usr/local/var/mysql
```
![2017041214919969007399.png](mysql-error-The-server-quit-without-updating-PID-file/2017041214919969007399.png)

DONE！

 brew services start mysql与mysql.server start

2017-04-12T12:00:55.701485Z 1 [Note] A temporary password is generated for root@localhost: ZCBp1r-K0RlE

If you lose this password, please consult the section How to Reset the Root Password in the MySQL reference manual.

## 补充：先看 err 日志，别先清数据目录

原文的排查顺序是“试各种江湖办法 → 最后清空数据目录重新初始化”。这里有个风险：

**`cd /usr/local/var/mysql/data && sudo rm *` 会删掉整个数据库目录。** 原文之所以能这么干，是因为那是本地练习库；如果有真实数据，这一步直接毁库。正确的入口永远只有一个——先读错误日志。

```shell
# 1. 错误日志在哪（brew 装的 MySQL 通常在 datadir 下）
brew --prefix mysql
ls -lt /usr/local/var/mysql/*.err   # Apple Silicon: /opt/homebrew/var/mysql
tail -50 /usr/local/var/mysql/*.err
```

对照日志查根因：

| 日志里的关键字 | 真正原因 | 处理 |
|---|---|---|
| `Can't open and lock privilege tables` | 数据目录被别的东西覆盖过，或 `basedir` 指错 | 检查 `my.cnf` 的 `datadir` |
| `Another process with pid … is using unix socket file` | 上次异常退出，`.pid` / `.sock` 残留 | 删 `*.pid`、`*.sock` 后重启，**不要删数据** |
| `Permission denied` / `Operating system error number 13` | 目录属主不是 `_mysql` | `sudo chown -R _mysql:mysql <datadir>` |
| `Table 'mysql.user' doesn't exist` | 初始化没跑完 | 重新 `mysqld --initialize` **之前先备份现有数据** |
| `Version mismatch` / `unknown variable` | `my.cnf` 里写了新版不认的参数 | 逐条注释掉试 |

原文遇到的 `Can't open the mysql.plugin table` 加 `Table 'mysql.user' doesn't exist` 同时出现，说明**系统表整体缺失**，也就是初始化没做成，改权限、删 err 文件都不会有用——这才是原文“试了都不管用”的原因，不是玄学。

`mysql_upgrade` 是 MySQL 5.x 的工具，**8.0 起已移除**，现在升级表结构是 `mysqld --upgrade=FORCE` 或者干脆重装。原文最后那句“改用安装包安装后再没复现”，本质是把 Homebrew 的权限/初始化问题绕过去了，换个工具而已。

---

*本文整理于 2017 年，MySQL 版本为 5.7 时代，命令与工具在 8.0 后已有变化。*