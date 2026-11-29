---
title: "crontab入门"
date: 2017-07-12T17:43:43+08:00
slug: "get-started-to-crontab"
categories: ["环境与服务"]
tags: ["Shell"]
ShowToc: true
comments: true
summary: "crontab用来定时执行脚本 为什么要定时执行脚本： - 异步处理，如下单赠品，计算用户会员等 - 自动化，如整点时间让用户可以签到，凌晨五点恢复游戏内体力等。"
---

crontab用来定时执行脚本

为什么要定时执行脚本：

- 异步处理，如下单赠品，计算用户会员等
- 自动化，如整点时间让用户可以签到，凌晨五点恢复游戏内体力等。


<!--more-->

## crontab文件格式

```
分钟 小时 日 月 星期 [command]
```
一条crontab执行的shell脚本分为6部分

1. 分钟,默认*
2. 小时,默认*
3. 日,默认*
4. 月,默认*
5. 星期,默认*
6. 命令

前面五个部分用于指定脚本的执行时间和频率，默认`* * * * *`代表每分钟执行一次



```
//输入精确时间
3 * * * * do_sth	   //每3分钟执行一次
//输入范围
* 5-23 * * * do_sth   //从凌晨5点到晚上11点每分钟执行一次（普通人作息时间）
//输入可选项
* * * * 6,7          //在周六和周日每分钟执行一次

```

## 启用cron

新建一个cron文件 `$HOME/jimcron`
编辑如下：

```
#log time every min
* * * * * /bin/echo date > ~/cron.log
```

然后执行下面的命令启用cron

```
crontab $HOME/jimcron
```

## 查看所有cron
```
crontab -l
```

![20170712149985458536665.png](get-started-to-crontab/20170712149985458536665.png)

## cron备份与恢复

```
crontab -l > $HOME/jimcron  //备份cron
crontab $HOME/jimcron	//恢复cron
```

## 编辑当前用户的cron

```
crontab -e
```

## 删除cron文件

```
crontab -r
```

## ubuntu下cron命令
```
sudo /etc/init.d/cron start	//启动
sudo /etc/init.d/cron stop 	//关闭
sudo /etc/init.d/cron restart		//重启
```

## crontab模拟工具

https://tool.lu/crontab



![image-20181015222003501](get-started-to-crontab/image-20181015222003501.png)

## 补充：crontab 用之前要知道的几件事

原文把格式讲清楚了，但漏掉了几个**实际用起来一定会踩的坑**。

### 1. 星号位置的直觉错误

原文的例子里有这么一行：

```
3 * * * * do_sth   //每3分钟执行一次
```

**这是错的。** 分钟位的 `3` 表示「每小时的第 3 分钟」，也就是每小时只执行一次，不是每 3 分钟。每 3 分钟要写成 `*/3 * * * *`。同理 `5-23` 是范围，`*/5` 才是步长。

### 2. crontab 里的 PATH 和你终端里的不一样

这是最容易踩的坑：你在终端敲 `php` 能用，crontab 里报 `command not found`。原因是 cron 启动时只有 `/usr/bin:/bin` 这类极简 PATH，**不会读你的 `.zshrc`**。

两种解法，选一种：

```shell
# 写法一：命令写绝对路径
*/3 * * * * /opt/homebrew/bin/php /path/to/script.php

# 写法二：在 crontab 顶部声明环境
PATH=/opt/homebrew/bin:/usr/bin:/bin
HOME=/Users/your-name
```

Apple Silicon 上的 brew 在 `/opt/homebrew/bin`，Intel 是 `/usr/local/bin`——这个差异在 crontab 里尤其容易忘。

### 3. 「分钟级」是调度粒度，不是保底频率

cron 是**无状态**的：它只看当前时间对不对得上表达式，不管上一次跑完没有。所以：

- 一个跑 5 分钟的任务配成 `*/1`，会**叠起来并发执行**
- 机器休眠唤醒后，错过的任务**不会补跑**（除非用 `anacron`）

要防重叠，自己加锁：

```shell
* * * * * flock -n /tmp/myjob.lock /path/to/job.sh
```

### 4. macOS 上的 crontab 需要授权

从 macOS Catalina 起，cron 访问「完全磁盘访问」「文件和文件夹」需要手动授权，否则表现为任务执行了但读不到文件、静默失败。授权位置：**系统设置 → 隐私与安全性 → 完全磁盘访问**，把 `/usr/sbin/cron` 加进去。

### 5. 现在的替代方案

| 场景 | 建议 |
|---|---|
| 个人机器上的简单定时 | crontab 依然够用，胜在零依赖 |
| 需要日志、重试、错过补跑 | `launchd`（macOS 原生）或 systemd timer（Linux） |
| 「每隔 N 秒」「任务间有依赖」 | crontab 做不到，用调度框架或自写的循环 |
| 想要可视化 | 原文提到的 tool.lu 可以继续用，用于校验表达式 |

原文给的备份恢复两条命令（`crontab -l > file` / `crontab file`）非常实用，**建议把它加入版本控制**，因为 `crontab -r` 没有回收站，敲错一次就全没了。

*本文整理于 2017 年，2026 年 11 月补充。*
