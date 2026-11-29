---
title: "开启开发者模式"
date: 2016-06-30T18:26:22+08:00
slug: "enable-magento-develop-model"
categories: ["Magento"]
tags: ["Magento"]
summary: "开启了开发者模式后，可以直接在页面上显示错误信息。 1. 项目根目录/errors下的local.xml.sample 修改为local.xml 2. 修改index.php 改为"
---

> 开启了开发者模式后，可以直接在页面上显示错误信息。

1. `项目根目录/errors`下的`local.xml.sample` 修改为`local.xml`

2. 修改index.php

``` php

if (isset($_SERVER['MAGE_IS_DEVELOPER_MODE'])) {
    Mage::setIsDeveloperMode(true);
}

#ini_set('display_errors', 1);
```

改为

``` php
Mage::setIsDeveloperMode(true);
ini_set('display_errors', 1);
```

## 补充：这段改动到底做了什么

`Mage::setIsDeveloperMode(true)` 只是**打开对开发者的提示**，真正让 PHP 错误显示在浏览器上的，是紧随其后的 `ini_set('display_errors', 1)`。

- 项目根目录的 `index.php` 里，原生的写法是用 `$_SERVER['MAGE_IS_DEVELOPER_MODE']` 判断——只有 Web 服务器环境变量里设置了这个标记，才会进入开发者模式。把它改成无条件调用，等于**任何人访问这个站点都是开发者模式**。
- 因此这条改动**只能出现在本地或测试环境**。线上开着开发者模式，异常堆栈、文件绝对路径、SQL 片段会直接吐给访客，属于信息泄露。

更稳妥的本地写法是保留环境变量判断，只在本地 Nginx/Apache 的 vhost 里加上 `MAGE_IS_DEVELOPER_MODE`，而不是改 `index.php`。

---

*本文整理于 2016 年，代码基于 Magento 1.x。Magento 1 已于 2020 年 6 月停止官方支持；如今在本地跑这套环境，PHP 版本需停留在 5.6，或改用社区维护的分支。*