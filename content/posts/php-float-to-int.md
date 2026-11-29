---
title: "php浮点数取整"
date: 2016-07-20T18:15:09+08:00
slug: "php-float-to-int"
categories: ["It"]
tags: ["php"]
summary: "php 里浮点数取整的几种方式：ceil 向上、floor 向下、round 四舍五入，文中附了各函数的实际运行结果"
---

- ceil()     向上取整
- floor()    向下取整
- round()    四舍五入取整



<!--more-->


``` php test.php
<?php
echo 'ceil(1.2):'.ceil(1.2)."\n";
echo 'ceil(1.6):'.ceil(1.6)."\n";
echo 'floor(1.2):'.floor(1.2)."\n";
echo 'floor(1.6):'.floor(1.6)."\n";
echo 'round(1.2):'.round(1.2)."\n";
echo 'round(1.6):'.round(1.6)."\n";die;
```

运行结果如下：

![](php-float-to-int/1469009820175.png)


