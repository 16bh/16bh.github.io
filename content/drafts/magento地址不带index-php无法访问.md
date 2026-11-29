---
title: "magento地址不带index.php无法访问？"
date: 2016-07-12T18:37:06+08:00
categories: ["magento开发"]
tags: ["magento"]
---

有时候，如果`url`不带`index.php`会报403nginx错误
如果你的`nginx`或`apache`的配置无误
则需要修改`magento`的后台配置


<!--more-->

`System`>`Configuration`>`Web`>`Search Engines Optimization`>`Use Web Server Rewrites`修改为`Yes`
![](magento地址不带index-php无法访问？/1468319924766.png)
