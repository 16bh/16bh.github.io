---
title: "Maximum function nesting level of 256 reached"
date: 2017-07-26T17:50:04+08:00
categories: ["It"]
tags: ["PHP", "Xdebug"]
ShowToc: true
comments: true
summary: "Maximum function nesting level of '256' reached, aborting!函数递归深度超过256"
slug: "maximum-function-nesting-level-of-256-reached"
---

Maximum function nesting level of '256' reached, aborting!函数递归深度超过256

<!--more-->
php本身并没有限制函数递归深度，其实是xdebug扩展报的错

检查php的xdebug配置

<img src="Maximum-function-nesting-level-of-256-reached/20170726150106262652534.png"/>

修改xdebug配置`
/usr/local/etc/php/7.0/conf.d/ext-xdebug.ini`

```
xdebug.max_nesting_level=512
```


重启 php-fpm,生效


## 补充：它到底是不是递归问题

`Maximum function nesting level of '256' reached, aborting!` 有**两种性质完全不同的触发原因**，先分清再改配置：

1. **真的有无限递归**——某处 `A()` 调 `B()`，`B()` 又调回 `A()`，或者 getter 里调用了自己的 setter。这种改 `max_nesting_level` 只是把崩溃点推后，最终还是会爆，必须修代码。
2. **框架的合法深调用链**——比如 Magento 1 的事件派发，一个事件被几十个观察者串起来，再加模板渲染，正常业务就能到 200 层以上。这种才需要调大。

判断方法：把值临时调大一点点（比如 512），让程序跑完，然后看**调用栈里是否有重复的类名/方法名成对出现**。有重复就是递归，没有就是长调用链。

```shell
# 只看这一项，别 grep 整个 php -i
php -i | grep max_nesting_level
# 确认这个 ini 真的被加载了（Xdebug 3 之后 conf.d 位置也变了）
php --ini
```

另外，**Xdebug 3.0 之后 `xdebug.max_nesting_level` 的默认值从 256 提到了 512**，并且开始使用更准确的“函数嵌套”定义，老文章里 256 这个数字在今天的机器上默认不会出现。

如果不是在调试，最简单有效的办法是**关掉 Xdebug**：只在需要时用 `xdebug.mode=off`，本地性能也能立刻恢复——Xdebug 开着时 PHP 的执行速度会掉一个数量级。

---

*本文整理于 2017 年，Xdebug 3 起该配置的默认值与语义已有调整。*