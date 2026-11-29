---
title: "php浮点数取整"
date: 2016-07-20T18:15:09+08:00
slug: "php-float-to-int"
categories: ["PHP"]
tags: ["PHP"]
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



## 补充：真正会出错的地方

原文的三个函数只解决了“取整”，而 PHP 浮点数最常坑人的地方不在取整，在**精度**：

```php
var_dump(0.1 + 0.2 == 0.3);        // false
var_dump(intval(0.58 * 100));      // 57，不是 58
var_dump(intval((0.1 + 0.7) * 10));// 7，不是 8
var_dump(round(0.58 * 100));       // 58（round 会先纠正浮点误差）
```

`intval()` / `(int)` 是**直接截断**，不做四舍五入，所以 `(int)1.9` 是 `1`、`(int)-1.9` 是 `-1`（朝零方向截断，不是向下取整）。这就是为什么金额、订单号计算里绝对不能用 `(int)`。

涉及金额时的正确做法：

```php
// 用 bcmath / gmp 做精确运算，避免二进制浮点
echo bcadd('0.1', '0.2', 2);        // 0.30

// 或者全程以“分”为单位用整数运算
$price = 1999;  // 19.99 元
$total = $price * $qty;   // 始终是整数运算
```

还有一个容易漏的边界：`round()` 的第二个参数是精度、第三个参数是“中点模式”，默认 `PHP_ROUND_HALF_UP`。财务场景若要求“四舍六入五成双”，要显式传 `PHP_ROUND_HALF_EVEN`，否则像 `2.5` 会进位成 `3`，与银行惯例不一致。

---

*本文整理于 2016 年，示例在 PHP 7/8 下行为一致。*