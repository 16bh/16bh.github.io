---
title: "安装xdebug后var_dump显示问题"
date: 2017-07-24T17:08:19+08:00
slug: "xdebug-var-dump-display-error"
categories: ["Software"]
tags: ["Xdebug", "PhpStorm"]
ShowToc: true
comments: true
summary: "安装了xdebug之后，使用var_dump打印输出时显示错误 错误如下： 在网上查询了一下，有人说先检查一下php的配置中html_errors这项是否是开启的，如果是Off的就把它设置为On php手册中关于html"
---

 安装了xdebug之后，使用var_dump打印输出时显示错误

<!--more-->

 错误如下：

 <img src="xdebug-var-dump-display-error/20170724150088734626603.jpg"/>



在网上查询了一下，有人说先检查一下php的配置中`html_errors`这项是否是开启的，如果是Off的就把它设置为On

php手册中关于html_errors的介绍：
>html_errors boolean
在错误信息中关闭HTML标签。这种新的HTML格式的错误信息是可以点击，它引导用户前往描述该错误或者导致该错误发生的函数的参考信息页面。 这些参考与 docref_root 和 docref_ext 的设置有关。

检查的方法是在终端输入以下命令

```shell
php -i | grep html_errors
```

好了，先检查一下

<img src="xdebug-var-dump-display-error/20170724150088750041484.jpg"/>

果然是关闭的，去`php.ini`里开启它吧

<img src="xdebug-var-dump-display-error/20170724150088738770125.jpg"/>

若还未生效
查看php设置的`xdebug.overload_var_dump`这一项，将其设置为0

<img src="xdebug-var-dump-display-error/20170725150097075965208.png"/>

改好了重启php-fpm服务




## 参考

> http://www.cnblogs.com/huangye-dream/p/4182803.html



## 补充：Xdebug 3 之后这两个开关改了名

原文的两个配置项在 Xdebug 3（2020 年底发布）里都被重构了，照抄会得到 “Unknown setting” 的 warning：

| 旧 | 新 | 说明 |
|---|---|---|
| `xdebug.overload_var_dump=0` | **已删除** | Xdebug 3 不再接管 `var_dump`，`html_errors` 直接生效 |
| `xdebug.remote_enable=1` 等 | `xdebug.mode=debug` | 调试功能统一由 `mode` 控制 |

所以现在遇到“`var_dump` 输出全是 HTML 标签/折叠箭头”时，只需要：

```shell
php -i | grep html_errors
# 若为 Off，在 conf.d 里单独加一个 ini
echo 'html_errors=On' > "$(brew --prefix)/etc/php/8.3/conf.d/zz-html-errors.ini"
```

要点：

- 这两个参数都有 **`GLOBAL` 和 `SESSION` 两个值**，`php --ini` 看到的 ini 改的是默认值，PHP-FPM 里实际生效的还要看 `phpinfo()` 页面，两者不一致时以 phpinfo 为准；
- 改完 **必须重启 php-fpm**，CLI 下每次都是新进程所以立刻生效，容易误以为“改了没用”；
- 如果是在 PhpStorm 的终端里跑，注意 IDE 使用的解释器可能是另一套 PHP（`Preferences > PHP > CLI Interpreter`），和终端里的 `php` 不是同一个。

---

*本文整理于 2017 年，Xdebug 2.x 时代的配置项在 Xdebug 3 中已重构。*