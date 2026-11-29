---
title: "微信领红包问题"
date: 2017-06-08T14:54:33+08:00
slug: "wechat-raffle-algorithm"
categories: ["PHP"]
tags: ["PHP", "Algorithm"]
comments: true
summary: "参考：https://www.zhihu.com/question/22625187 需求：每个人领到的红包大小相近，每次点击领取红包时计算 微信红包原理是每次领取红包在（0.01，剩下的钱/剩下的人*2）之间随机"
---

> 参考：https://www.zhihu.com/question/22625187

需求：每个人领到的红包大小相近，每次点击领取红包时计算

微信红包原理是每次领取红包在（0.01，剩下的钱/剩下的人*2）之间随机


<!--more-->

``` php
<?php
//随机小数
function randomFloat($min = 0, $max = 1) {
    return $min + mt_rand() / mt_getrandmax() * ($max - $min);
}


function raffle()
{
    $total = 100;
    $num = 10;
    $leftTotal = 100;
    $leftNum = 10;
    $minLimit = 0.01;

    for($i=0;$i<$num;$i++)
    {
        if (1 == $leftNum) {
            $money = $leftTotal;
            echo $money."\n";
            break;
        }
        $money = randomFloat($minLimit,$leftTotal/$leftNum*2);
        echo $money."\n";
        $leftTotal -= $money;
        $leftNum --;
    }

}

raffle();


```

## 补充：红包的随机区间为什么是"剩余均值的两倍"

原文实现的是微信红包的"二倍均值法"：每个人领取的金额在 `(0.01, 剩余金额 / 剩余人数 × 2)` 之间均匀随机。这个区间设计的用意是**保证期望值等于剩余均值**，同时让前面的人不至于拿得太极端。

两个细节原文没提，但实测中会踩到：

**1. 单位是分，不是元。** 全程用整数运算，最后再除以 100，否则浮点误差会让最后一个人收到 `0.0000000001` 这样的值。

**2. 每个人要预留最小金额。** 如果第 `i` 个人把剩下的都拿走了，后面的人就没得发了。正确的区间上限是：

```
remaining - minAmount * remainingCount
```

其中 `minAmount` 是每人最低 1 分。原文的 `剩余 / 剩余人数 * 2` 恰好不会越界，但一旦加上"每个人最低 N 分"的约束，就必须显式预留。

*原文整理于 2017 年，2026 年 11 月补写。核心算法没问题，补充了整数单位与最小额预留这两个工程细节。*
