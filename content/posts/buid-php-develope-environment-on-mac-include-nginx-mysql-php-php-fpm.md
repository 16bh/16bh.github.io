---
title: "mac下php开发环境搭建:nginx+mysql+php+php-fpm"
date: 2016-06-30T18:21:57+08:00
slug: "buid-php-develope-environment-on-mac-include-nginx-mysql-php-php-fpm"
categories: ["环境与服务"]
tags: ["PHP", "MySQL", "Nginx", "macOS"]
ShowToc: true
summary: "如果要使用apache服务器的话，可以考虑windows环境下可以安装集成环境，phpstudy、xampp mac下也有集成环境：MAMP,基础功能不能切换php版本，高级功能收费 另外，mac自带了apache和ph"
---

#关于集成环境

如果要使用apache服务器的话，可以考虑windows环境下可以安装集成环境，phpstudy、xampp
mac下也有集成环境：[MAMP](https://www.mamp.info/en/),基础功能不能切换php版本，高级功能收费

另外，mac自带了apache和php，如果对php版本要求不高，线上服务器使用的是apache的话，只需要启用并进行简单的配置，搭配上mysql数据库就拥有一套开发环境了

至于***到底是安装集成环境还是逐项安装***，我的建议是跟线上服务器保持一致：
线上使用nginx，那我们本地就使用nginx,不然远程服务器上的nginx日志都不知道在哪里
线上使用php5，我们也用php5，就不要图新鲜安装php7了（可以在虚拟机里单独搭建一套测试环境，那想装什么样的都ok）

## 一 准备工作
安装homebrew

## 二 安装配置mysql
1. 在终端通过命令行安装
 ```
brew install mysql
 ```
2. 设置mysql开机启动

  ```
  ln -sfv /usr/local/opt/mysql/*.plist ~/Library/LaunchAgents
  launchctl load ~/Library/LaunchAgents/homebrew.mxcl.mysql.plist
  ```

3.  通过安全方式设置mysql的密码
输入以下命令后
```
 /usr/local/opt/mysql/bin/mysql_secure_installation
```
根据提示输入密码,密码要记住，下面登录的时候要用

4. 登录mysql数据库

  ![数据库登录](buid-php-develope-environment-on-mac-include-nginx-mysql-php-php-fpm/1240-20181015214455236.png)

5. 安装mysql客户端
推荐使用`Sequel`
安装方法：搜索下载安装文件或用命令行下载
```
brew cask install sequel-pro
```

效果图：
![sequel界面](buid-php-develope-environment-on-mac-include-nginx-mysql-php-php-fpm/1240.jpeg)

#三  安装配置php及php-fpm

  系统自带的php版本不一定能满足我们的需要，一般我们会选择重新安装php，安装的版本应当与线上环境的php版本保持一致。***这样就可以避免本地与线上php版本不一致产生的bug***，比如老版本的一些方法在新版本中已经被淘汰了，而新版本增加了许多实用的功能老版本并不支持
举个小例子：
php5.4之后，可以用`[]`表示数组

``` php
$a = [
    'a' => 1,
    'b' => 2,
];
```




1. 安装php(若要使用系统自带的php可跳过这一步)，以php5.5为例
```
  brew install php55 --with-fpm --with-gmp --with-imap --with-tidy --with-debug --with-mysql --with-libmysql
```



2. 安装php扩展，也可以先不急，等后面要用到什么扩展的时候再安装也可以
安装扩展的方法(以xdebug扩展为例)：

```
brew install php55-xdebug --build-from-source;
```

最后的`--build-from-source`是一定要加上的，我看很多教程里都漏了这一句。加上这句可以保证安装的扩展与php版本保持一致

>备注：要卸载通过homebrew安装的php扩展，参考这篇文章：[mac环境下通过homebrew安装的php报错解决](http://www.jianshu.com/p/ef92888fd5f4)

3. 配置环境变量，使我们安装的5.5版本的php覆盖系统自带的php

在文件中写入下面的内容

```
export PATH="$(brew --prefix php55)/bin:$PATH"
export PATH="$(brew --prefix php55)/sbin:$PATH"
export PATH="/usr/local/bin:/usr/local/sbin:$PATH"
```




觉得这样麻烦的，可以直接删除mac自带的老版本的php后再安装

4. php-fpm配置
打开你的php目录，一般在`usr/local/etc/php/5.5`，需要配置`php-fpm.conf`和`php.ini`

5. php-fpm开机启动
```
ln -sfv /usr/local/opt/php55/*.plist ~/Library/LaunchAgents
launchctl load ~/Library/LaunchAgents/homebrew.mxcl.php55.plist
```

## 四 安装配置nginx
1. 安装nginx
```
brew install nginx --with-http_geoip_module
```

2. 启动nginx
```
sudo nginx
```

3. 重新加载配置|重启|停止|退出 nginx
```
nginx -s reload/reopen/stop/quit
```
4. 设置nginx开机启动
```
ln -sfv /usr/local/opt/nginx/*.plist ~/Library/LaunchAgents
launchctl load ~/Library/LaunchAgents/homebrew.mxcl.nginx.plist
```
## 五 配置快捷键
```
alias nginx.start="sudo nginx"
alias fpm.start="sudo php-fpm -D"
alias redis.start="redis-server /usr/local/etc/redis.conf"

alias nginx.stop="sudo nginx -s quit"
alias fpm.stop='sudo pkill php-fpm'
```

## 补充：这套 PHP 5.5 + nginx 的装法今天怎么改

原文的核心判断——**「本地环境要和线上一致」**——至今仍然是最重要的原则。但命令层面几乎全变了。

### 1. 逐条对照

| 原文 | 今天 |
|---|---|
| `brew install php55 --with-fpm ...` | **php 各版本 formula 已移除，且 `--with-xxx` 选项被 Homebrew 全面弃用**（2020 年起只支持默认选项，需要定制要自己写 Formula）。今天用 `brew install php`，扩展用 `pecl` |
| `brew install php55-xdebug --build-from-source` | 同上，改用 `pecl install xdebug` |
| `brew install nginx --with-http_geoip_module` | `--with-*` 也不再支持。需要 geoip 就用 `brew install nginx-full` 或自己编译 |
| `ln -sfv /usr/local/opt/xxx/*.plist ~/Library/LaunchAgents` + `launchctl load` | **推荐统一用 `brew services`**：`brew services start nginx` |
| `sudo nginx` | 不要用 sudo 启动 brew 装的 nginx，否则日志/配置文件的属主会变成 root，后面各种权限问题。用 `brew services start nginx` |
| `/usr/local/opt/...` 路径 | Apple Silicon 是 `/opt/homebrew/opt/...` |

### 2. `--with-*` 的消失值得单独说

很多人照抄老教程时装 PHP 失败，报的是：

```
Error: invalid option: --with-fpm
```

根因不是网络，而是 **Homebrew 从 2020 年起移除了 Formula 的选项机制**。今天要「打开某个扩展」，思路变成：

- 默认公式已经带上常用扩展（`php` 公式默认就有 fpm、opcache 等）
- 额外的用 `pecl install xxx`
- 需要完全定制才写自己的 formula 或用 `shivammathur/php` tap

### 3. 今天的完整流程

```shell
brew install nginx php mysql redis
brew services start nginx php mysql redis

# 验证 fpm 是否在跑
brew services list | grep php
lsof -i :9000

# 扩展
pecl install xdebug redis
```

### 4. 仍然值得保留的两点

- **「装 php-fpm 后要确认 9000 端口在监听」**——原文没明说，但这是 nginx 502 的第一排查项。
- **「PATH 要覆盖系统自带的 php」**——macOS 不再自带 PHP（从 macOS 12 起移除了内置 PHP），所以今天不会有这个冲突，但如果你用 nvm 之类的版本管理工具，仍然要注意 PATH 顺序。

*本文整理于 2016 年，2026 年 11 月补充。*
