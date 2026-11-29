---
title: "mac下phpstorm配置xdebug"
date: 2016-07-08T14:28:10+08:00
slug: "xdebug-in-phpstorm-on-mac"
categories: ["PHP"]
tags: ["PHP", "PhpStorm", "Debugging"]
ShowToc: true
summary: "安装扩展(前提是你的php也是用brew安装的) 进入下面的目录打开xdebug配置文件： 编辑如下： 配置完成后要重启php-fpm:"
---

# 给php安装xdebug扩展
安装扩展(前提是你的`php`也是用`brew`安装的)

``` shell
brew install php55-xdebug --build-from-source
```

进入下面的目录打开`xdebug`配置文件：
``` shell
cd /usr/local/etc/php/5.5/conf.d
vim ext-xdebug.ini
```

编辑如下：


``` ini
[xdebug]
zend_extension="/usr/local/opt/php55-xdebug/xdebug.so"

xdebug.remote_enable=on
xdebug.remote_handler=dbgp
xdebug.remote_host=localhost
xdebug.remote_port=9010
xdebug.remote_log=/tmp/xdebug.log
xdebug.profiler_enable=0
xdebug.profiler_output_name=xdebug.cachegrind-out.%s.%p
xdebug.idekey="PHPSTORM"
```

配置完成后要重启`php-fpm`:

<!--more-->

``` shell
sudo php55-fpm restart
```
在`index.php`中加入`phpinfo();die;`并执行
若能在php的配置页面中看到`xdebug`的模块说明配置成功

![](xdebug-in-phpstorm-on-mac/1467959560969.png)


# chrome或firefox浏览器安装扩展
![](xdebug-in-phpstorm-on-mac/1467962586560.png)

安装[xdebug-helper](https://chrome.google.com/webstore/detail/xdebug-helper/eadndfjplgieldjbigjakmdgkmoaaaoc?hl=zh-CN)扩展并开启，直到在浏览器工具栏可以看到激活状态的图标
![](xdebug-in-phpstorm-on-mac/1467962624678.png)

# phpstorm设置
进入`phpstorm`的偏好设置:

（1）`Languages & Frameworks` > `PHP` > `Servers`
![](xdebug-in-phpstorm-on-mac/1467962809444.png)

（2）`Languages & Frameworks` > `PHP` > `Debug` > `DBGp Proxy`

![](xdebug-in-phpstorm-on-mac/1467962870171.png)

 (3) `Languages & Frameworks` > `PHP` > `Debug`
 ![](xdebug-in-phpstorm-on-mac/1467962941842.png)


# xdebug使用

1. 在`chrome`上启用`xdebug-helper`扩展，输入网址或请求的接口地址
2. 在`phpstorm`上开启`xdeubg`监听![](xdebug-in-phpstorm-on-mac/1467963645152.png)

3. 刷新`chrome`,在`phpstorm`中弹出xdebug窗口

4. 单步调试
![20170621149801911655649.png](xdebug-in-phpstorm-on-mac/20170621149801911655649.png)

5. 跳入，进入调用的方法体
![20170621149801924516403.png](xdebug-in-phpstorm-on-mac/20170621149801924516403.png)

6. 跳出，离开方法体，返回原来执行的代码
![20170621149801925964706.png](xdebug-in-phpstorm-on-mac/20170621149801925964706.png)


# 报错
如果报下面的错误，说明端口号错误，确保设置的端口号与之前在`ext-xdebug.ini`中配置的是一致的。如果一致的还出现这种错误，那么换一个端口号试试

![](xdebug-in-phpstorm-on-mac/1467960299385.png)

## 补充：Xdebug 3 之后，这篇的配置全要重写

原文基于 **Xdebug 2.x + PHP 5.5**，而 Xdebug 3（2020 年发布）**重命名了一批配置项**，直接套用原文的 `ini` 会导致断点打不上，且不报错。

### 1. 配置项改名对照

| 原文（Xdebug 2） | 今天（Xdebug 3） |
|---|---|
| `xdebug.remote_enable=on` | `xdebug.mode=debug` |
| `xdebug.remote_host` / `remote_port` | `xdebug.client_host` / `client_port` |
| `xdebug.remote_log` | `xdebug.log` |
| `xdebug.remote_handler` | 已移除（只有 dbgp 一种） |
| `xdebug.profiler_enable` | `xdebug.mode=profile` |
| `xdebug.profiler_output_name` | `xdebug.output_dir` + `xdebug.profiler_output_name` |

**最关键的一条**：Xdebug 3 默认 `xdebug.mode=develop`，**debug 是关着的**。所以「按原文配完却死活不触发断点」，九成是漏了 `xdebug.mode=debug`。

### 2. 端口默认值也变了

Xdebug 2 默认 9000，Xdebug 3 默认 **9003**。而 9000 恰好是 PHP-FPM 监听的端口，这也是原文说「报错就换个端口」的历史原因之一。今天的 ini：

```ini
[xdebug]
zend_extension=xdebug
xdebug.mode=debug,develop
xdebug.client_host=127.0.0.1
xdebug.client_port=9003
xdebug.start_with_request=trigger
xdebug.idekey=PHPSTORM
xdebug.log=/tmp/xdebug.log
```

### 3. 不用再装浏览器插件了

原文装的 **Xdebug Helper** 已在 Chrome 应用商店下架。今天的主流做法：

- **PhpStorm 自带的调试启动**：点 `Start Listening`，然后直接用 IDE 里配置好的 Run Configuration 发起请求。
- **浏览器扩展替换品**：`Xdebug helper` 的多个 fork 仍在（如 JetBrains 官方推荐的 `Xdebug Helper` 新版），但**更稳妥的是命令行注入**：

```shell
# 用 curl 触发调试，不依赖任何插件
curl -b "XDEBUG_SESSION=PHPSTORM" http://localhost/test.php
```

或用 `xdebug.start_with_request=yes` 让所有请求都带上调试（**仅限本地**，线上绝不能开）。

### 4. 安装方式

```shell
pecl install xdebug
```

`brew install php55-xdebug` 这条路早已不存在（php55 已从 Homebrew 移除）。

### 5. 端口冲突的现代排查

原文截图里那个「Waiting for incoming connection with ide key」弹窗，今天依然常见。最有效的一步是**先看日志**：

```shell
tail -f /tmp/xdebug.log
```

如果日志里根本没有连接记录，说明是 ini 没生效或 `mode` 没开 debug；如果有记录但 IDE 没反应，才是端口/防火墙问题。**先看日志再盲改端口**，能省很多时间。

*本文整理于 2016 年，2026 年 11 月补充。*
