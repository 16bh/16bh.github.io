---
title: "mac下安装redis"
date: 2016-06-20T18:12:38+08:00
slug: "install-redis-on-mac"
categories: ["环境与服务"]
tags: ["Redis", "macOS", "Homebrew"]
ShowToc: true
summary: "在mac上安装redis服务。 安装了homebrew 安装了php、nginx（或apache）或集成环境 1. 通过homebrew安装 2. 直接下载安装 本人是用这种方法安装的，安装完后才发现可以用homebre"
---

在mac上安装redis服务。

<!--more-->

## 一 准备工作

安装了homebrew
安装了php、nginx（或apache）或集成环境

## 二 安装redis服务器
1. 通过homebrew安装

  ```shell
  brew install redis
  ```



2. 直接下载安装
本人是用这种方法安装的，安装完后才发现可以用homebrew安装

```shell
curl -O http://redis.googlecode.com/files/redis-2.8.7.tar.gz
sudo tar -zxf redis-2.8.7.tar.gz
mv redis-2.8.7 /usr/local/redis
cd redis
sudo make
sudo make test
sudo make install
mv redis.conf /etc/reds.conf
```
安装成功
## 三 redis服务器的启动、使用和退出
*** 1 启动redis服务***
执行以下命令
```
/usr/local/bin/redis-server /etc/redis.conf
```
出现下面的界面说明redis服务器安装成功
![](install-redis-on-mac/1469498761643.png)


进入`/usr/local/bin`目录可以看到以下文件
> dump.rdb  用于将缓存以文件的形式存储在硬盘中，需要设置权限，见文末
> redis-cli    用于启动redis客户端

***2 查看redis服务是否启动***
```shell
➜  16bh.github.io git:(gh-pages) ✗ ps aux |grep redis
your-user          3196  96.9  0.0  4321720   1500   ??  Rs   11:02PM   0:02.34 redis-server 127.0.0.1:6379
your-user          3207   0.0  0.0  4258736    192 s000  R+   11:02PM   0:00.00 grep --color=auto --exclude-dir=.bzr --exclude-dir=CVS --exclude-dir=.git --exclude-dir=.hg --exclude-dir=.svn redis
```
***3 使用redis服务***
>注：启动redis服务器后终端所在的窗口就不能输入别的命令了(如下图所示)，需要在终端打开新的窗口才能使用客户端功能
>
![](install-redis-on-mac/1469498796319.png)

2018-10-15：补充，可以设置redis后台，这样就不影响终端窗口的使用

配置文件redis.conf

```conf
daemonize yes
```





通过redis-cli命令可以启动redis客户端

```
redis-cli
```
常用命令
> keys * 查看所有键值
> set (key) (value) 设置键key的值为value
> append (key) (value2) 在键key的值后面加上value2
> get (key) 查看键key的值

redis客户端使用举例：
![](install-redis-on-mac/1469498811208.png)


6.23补充：如何设置和查看缓存时间
>set a 123;//设置缓存：a=>123
>EXPIRE a 3600;//设置缓存时间（秒）
>TTL a；//查看缓存剩余时间

6.24补充：如何清空所有缓存
>flushall  //执行该命令后会清空redis服务器的所有缓存，一般用于应急处理，不应该作为常用命令

***4 退出redis服务***
（1）客户端退出
执行
```
redis-cli shutdown
```
（2）关闭pid
先运行
```
ps -u jim(替换成你的用户名) -o pid,rss,command | grep redis-server
```
查看所有redis服务的pid号

![](install-redis-on-mac/1469498829072.png)

16.6.24日补充：还可以通过mac自带的活动监视器查看pid
如下图所示
通过Spotlight或alfred搜索`activity monitor`打开活动监视器
在活动监视器中搜索`redis-server`，即可得到pid号
![](install-redis-on-mac/1469498837473.png)


补充：如果你的电脑安装了oh my zsh
那么只需要在终端输入
```
kill redis
```
按tab，会自动替换成对应的pid（喜大普奔啊，各位）

再运行
```
kill -9 27355
```
关闭redis服务对应的pid号，即可关闭redis服务
## 四 配置php使用redis服务
1. 安装php的redis扩展
```
  brew install php55-redis --build-from-source
```
`php55`是本机安装的php的版本（5.5）,`--build-from-source`是让安装的扩展与php的版本保持一致

  查看phpinfo()，出现redis选项说明redis配置成功
![](install-redis-on-mac/1469498850108.png)

2. 在php代码中使用redis服务

```php
$redis = new Redis();
$redis->connect('127.0.0.1','host');//redis服务器ip及端口号
$redis->set($key,$value,$timeout);//设置缓存:键-值-缓存时间
$redis->get($key);//查找缓存
$redis->del($key);//删除缓存
$redis->delete($key);//删除缓存
```

##五 常见问题
（1）Redis: Failed opening .rdb for saving: Permission denied
redis服务器会生成`dump.rdb`文件存储缓存，如果文件权限不够则无法读写该文件
```
cd /usr/loal/bin
```
在`/usr/local/bin/`（默认文件目录）下执行命令
```
chmod 777 dump.rdb
```

## 补充：十年后再装 Redis，原文这几步都要改

本文写于 2016 年，装的是 Redis 2.8.7。今天再按原文操作，第一条下载命令就会失败。

### 哪些变了

| 原文 | 今天 |
|---|---|
| `curl http://redis.googlecode.com/files/redis-2.8.7.tar.gz` | **googlecode 已于 2016 年关闭**，域名解析失败。源码改为 `https://download.redis.io/releases/redis-x.y.z.tar.gz` |
| `sudo make install` 装到 `/usr/local/bin` | 用 Homebrew 即可，Apple Silicon 上路径是 `/opt/homebrew`，不是 `/usr/local` |
| `brew install php55-redis --build-from-source` | **php55 已于 2018 年从 Homebrew 移除**，`--build-from-source` 这条命令对任何新版本都不可用。改用 `pecl install redis`，或在 `php.ini` 里启用随 PHP 分发的 `redis.so` |
| `mv redis.conf /etc/reds.conf`（原文第 26 行） | 这是笔误，应为 `/etc/redis.conf`。后文启动命令里的 `/etc/redis.conf` 才是对的 |
| `/usr/local/bin/redis-server /etc/redis.conf` | Homebrew 装完用 `brew services start redis` 即可，配置文件在 `$(brew --prefix)/etc/redis.conf` |
| `kill redis` + Tab 补全 pid | 这是 oh-my-zsh 的 `kill` 插件按进程名找 pid，和「杀 redis 服务」不是一回事，容易误杀别的进程。用 `brew services stop redis` 更稳 |

### 原文仍然成立的部分

- `daemonize yes` 让服务后台运行，这条至今有效，Homebrew 安装的默认配置已经开启了。
- `flushall` 会清空所有库，线上慎用，这条提醒今天更需要强调：**很多线上事故就是有人把测试环境的 `flushall` 敲到了线上终端**。
- `dump.rdb` 权限问题，本质是启动用户和文件属主不一致，今天的表现依然一样。

### 今天的建议装法

```shell
brew install redis
brew services start redis   # 开机自启，等价于原文的 launchctl 那套
redis-cli ping              # 返回 PONG 即可用
```

如果只是本机调试，**不要设置密码，也不要把 6379 端口暴露到局域网**——Redis 默认无鉴权，公网暴露是被挖矿的重灾区。

### 踩过的一个坑

原文里 `chmod 777 dump.rdb` 能解决问题，但副作用是文件权限被放宽到所有人可写。更稳妥的做法是把 Redis 的工作目录和启动用户对齐：

```shell
sudo chown -R $(whoami) $(brew --prefix)/var/db/redis
```

*本文整理于 2016 年，2026 年 11 月补充。*
