---
title: "回收饮料瓶问题"
date: 2017-06-08T14:43:54+08:00
slug: "recycle-bottle-algorithm"
categories: ["PHP"]
tags: ["PHP", "Algorithm"]
comments: true
summary: "x瓶饮料，喝完了每y个空瓶可以兑换一瓶新的饮料（y<x）,求总共可以喝多少瓶饮料？ 如x=10,y=2时， - 第一次喝10瓶，得到10个空瓶，换5瓶 - 第二次喝5瓶，得到5个空瓶，换2瓶，剩1个空瓶 - 第三次喝2瓶"
---

x瓶饮料，喝完了每y个空瓶可以兑换一瓶新的饮料（y<x）,求总共可以喝多少瓶饮料？

<!--more-->

如x=10,y=2时，

- 第一次喝10瓶，得到10个空瓶，换5瓶
- 第二次喝5瓶，得到5个空瓶，换2瓶，剩1个空瓶
- 第三次喝2瓶，得到2个空瓶，加上之前剩的共3个空瓶，换1瓶，剩1个空瓶
- 第四次喝1瓶，得到1个空瓶，加上之前剩的共2个空瓶，换1瓶
- 第五次喝1瓶，得到1个空瓶，没的换


``` php
<?php

function getTotalNum($num,$step)
{
    $total = $num;
    $left = 0;
    while ($num >= $step) {
        $left = $num % $step;  //记录没有兑换的空瓶
        $num = floor($num/$step);
        $total += $num;
        $num += $left;  //将没有兑换的空瓶放到喝剩下的空瓶一起
    }
    return $total;
}

echo getTotalNum(10,2);//19
echo getTotalNum(20,3);//29
```

## 补充：先确认题意

原文的题目是"空瓶换酒"：`getTotalNum(10, 2)` 返回 19，即拿 10 个空瓶，两个空瓶换一瓶，能喝到 19 瓶。

计算过程是：10 换 5，喝完 5 个空瓶；5 换 2 余 1，喝完 3 个空瓶；3 换 1 余 1，喝完 2 个空瓶；2 换 1，喝完 1 个空瓶；最后剩 1 个空瓶，凑不够 2 个，结束。总计 5+2+1+1 = 9 瓶，加上原来的 10 瓶，是 19 瓶。

**有一个隐含前提需要说清楚**：原文的算法默认"不能借空瓶"。如果能借一个，最后剩下 1 个空瓶时可以借 1 个再换，喝完之后把空瓶还回去，答案是 20。这个约定不同，结果就不同，写这类题时一定要先跟面试官确认。

循环写法：

```php
function bottles(int $n, int $exchange): int {
    $total = $n;
    while ($n >= $exchange) {
        $new = intdiv($n, $exchange);
        $total += $new;
        $n = $new + $n % $exchange;
    }
    return $total;
}
```

*原文整理于 2017 年，2026 年 11 月补写。补充了推导过程与"能否借瓶"这个改变答案的前提。*
