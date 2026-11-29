---
title: "使用pecl终端命令安装php扩展"
date: 2018-04-27T14:28:17+08:00
slug: "brew-php-7-0-and-pecl-install-php-extension"
categories: ["环境与服务"]
tags: ["PHP", "Homebrew"]
ShowToc: true
comments: true
summary: "brew不支持php70扩展的安装了，改用pecl 安装完要配置环境变量,加入.zshrc文件 启动关闭的命令也变了 参考一下的教程，安装pear，安装完之后就可以使用pecl命令安装管理php扩展了 [在Mac上安装p"
---

brew不支持php70扩展的安装了，改用pecl

``` shell
➜  conf.d brew search php70
==> Searching local taps...
==> Searching taps on GitHub...
==> Searching blacklisted, migrated and deleted formulae...
It was migrated from josegonzalez/php to homebrew/core.
```


<!--more-->

## 安装PHP@7.0

```shell
brew install php@7.0
```

安装完要配置环境变量,加入`.zshrc`文件

```shell
export PATH="$(brew --prefix php@7.0)/sbin:$PATH"
export PATH="/usr/local/bin:/usr/local/sbin:$PATH"
```
启动关闭的命令也变了

```shell
//启动php-fpm
sudo php-fpm

//关闭php-fpm
sudo pkill php-fpm
```

## 安装pear

参考一下的教程，安装pear，安装完之后就可以使用pecl命令安装管理php扩展了

[在Mac上安装pecl](https://www.jianshu.com/p/598c0fd84719)

## pecl命令

- pecl search xxxx 查找扩展
- pecl install xxxx 安装扩展
- pecl list xxxx  查看已安装扩展列表

## 扩展的配置

以前brew安装php70的扩展都是放在conf.d文件夹下的，而现在php@7.0的扩展安装完之后之前会自动在`php.ini`文件中开启

以protobuf扩展为例，我们通过`pecl install protobuf`安装完成之后,在终端日志最后可以看到以下内容

```shell
Build process completed successfully
Installing '/usr/local/Cellar/php@7.0/7.0.29_1/pecl/20151012/protobuf.so'
install ok: channel://pecl.php.net/protobuf-3.5.1.1
Extension protobuf enabled in php.ini
```
`/usr/local/Cellar/php@7.0/7.0.29_1/pecl/20151012/protobuf.so`是扩展所在的目录

打开`php.ini`文件,
第一行新增了

```ini
extension="protobuf.so"
```
将其注释掉

在conf.d目录下新建文件`ext-protobuf.ini`，编辑如下：

```ini
[protobuf]
extension="/usr/local/Cellar/php@7.0/7.0.29_1/pecl/20151012/protobuf.so"
```

## php的配置

brew安装的php70时，php.ini文件是不生效的
但是brew安装php@7.0，php.ini文件是生效的

### obcache
默认打开了obcache，影响本地测试，需要关闭

修改php.ini

```ini
[opcache]
; Determines if Zend OPCache is enabled
opcache.enable=0
```

## 补充：这套流程在今天的 Mac 上怎么走

原文的坑主要来自当时 Homebrew 的两套机制并存（`php70` 与 `php@7.0`、brew 自带扩展与 pecl 扩展）。现在统一了，整个流程可以缩短成四步：

```shell
# 1. 装 PHP（版本 formula 形式，php@7.0 早已停更，换 8.x）
brew install php@8.3

# 2. 让 shell 用对 PHP（不要手写 /usr/local，Apple Silicon 是 /opt/homebrew）
echo 'export PATH="$(brew --prefix php@8.3)/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
php -v

# 3. 装扩展，优先用 brew，编译依赖少、升级省事
brew install imagemagick
pecl install imagick

# 4. 单独一个 ini，别改主 php.ini
echo 'extension=imagick.so' > "$(brew --prefix)/etc/php/8.3/conf.d/ext-imagick.ini"
php -m | grep imagick
```

几个和原文不同的点：

- **`pecl install` 不会再自动往 `php.ini` 里写 `extension=`**。老版本 pecl 会改主 ini，新版只提示 `You should add "extension=xxx.so" to php.ini`。原文“把它注释掉再建 conf.d”的绕法现在不需要了。
- **路径前缀变了**：Intel Mac 是 `/usr/local`，Apple Silicon 是 `/opt/homebrew`。写死 `/usr/local/Cellar/...` 的配置换机器就失效，用 `brew --prefix` 代替。
- **php-fpm 不要用 `sudo` 起**。用 `brew services start php@8.3` 管理，日志和 pid 都由 brew 负责；`sudo php-fpm` 起出来的进程属主是 root，写入日志和 session 目录时会出现权限错乱。
- **opcache 在 CLI 下默认就是关的**，只有 fpm 会按 ini 里的 `opcache.enable` 生效。本地要彻底关掉，改 `opcache.enable=0` 之外还要确认 `opcache.enable_cli=0`。

---

*本文整理于 2018 年，PHP 7.0 已停止维护，文中路径与命令需按上方补充调整。*