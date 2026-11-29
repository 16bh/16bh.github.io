---
title: "使用php对接prometheus监控系统"
date: 2017-07-25T15:55:13+08:00
slug: "prometheus-on-php"
categories: ["It"]
tags: ["PHP", "prometheus"]
ShowToc: true
comments: true
summary: "- 监控系统 - 报警机制 - 时间序列数据 - 支持Java,Go，PHP等 A prometheus client library written in PHP 第一步 将监控数据写入适配器，如redis、apc 第"
---


<div class="github-widget" data-repo="Jimdo/prometheus_client_php">

</div>


<!--more-->

## 什么是prometheus

- 监控系统
- 报警机制
- 时间序列数据
- 支持Java,Go，PHP等

## prometheus_client_php

A prometheus client library written in PHP


<div class="github-widget" data-repo="Jimdo/ prometheus_client_php">

</div>


## 对接prometheus系统

第一步 将监控数据写入适配器，如redis、apc
第二步 提供接口供prometheus系统调用


## 四种数据类型

- counter 计时器

只能增加value值，适合记录持续增长的，如接接口调用次数、请求总数、页面访问次数等

- gauge 尺度盘

可以任意修改value值,适合记录瞬时数据，如CPU使用率、内存使用情况、磁盘空间等

- histogram 直方图

用来度量数据中值的分布情况，如程序执行时间：0-100ms、100-200ms、200-300ms、>300ms 的分布情况

- summary

## adapter 存储介质

三种adapter

- apc
- redis
- in-memory

``` php
if ($adapter === 'redis') {
    Redis::setDefaultOptions(array('host' => isset($_SERVER['REDIS_HOST']) ? $_SERVER['REDIS_HOST'] : '127.0.0.1'));
    $adapter = new Prometheus\Storage\Redis();
} elseif ($adapter === 'apc') {
    $adapter = new Prometheus\Storage\APC();
} elseif ($adapter === 'in-memory') {
    $adapter = new Prometheus\Storage\InMemory();
}
```


## register 注册器

方法列表：

- registerCounter
- getCounter
- getOrRegisterCounter
- registerGauge
- getGauge
- getOrRegisterGauge
- registerHistogram
- getHistogram
- getOrRegisterHistogram

```php
$registry = new CollectorRegistry($adapter);

//或者，获取默认的registry
$registry = \Prometheus\CollectorRegistry::getDefault();
```

## 供prometheus调用的接口

```php
$registry = new CollectorRegistry($adapter);
$renderer = new RenderTextFormat();
$result = $renderer->render($registry->getMetricFamilySamples());

header('Content-type: ' . RenderTextFormat::MIME_TYPE);
echo $result;
```

## 清除测试数据

测试的时候想要清除在apc中存储的prometheus数据，可以调用下面的方法

```php
$adapter = new Prometheus\Storage\APC();
$adapter->flushAPC();
```



同理，清除redis和memory

```php
$adapter = new Prometheus\Storage\Redis();
$adapter->flushRedis();

$adapter = new Prometheus\Storage\InMemory();
$adapter->flushMemory();
```

## counter用法



```php
 $counter = $registry->getOrRegisterCounter('aaa', 'bbb', 'ccc', ['color']);
 $counter->incBy(1, ['red']);
```

 结果为：

```
# HELP aaa_bbb ccc
# TYPE aaa_bbb counter
aaa_bbb{color="red"} 1
```


当然也可以同时设置两个label


```php
 $counter = $registry->getOrRegisterCounter('aaa', 'bbb', 'ccc', ['color', 'size']);
 $counter->incBy(1, ['red', 10]);
```

 结果为：

```
# HELP aaa_bbb ccc
# TYPE aaa_bbb counter
aaa_bbb{color="red",size=10} 1
```

## gauge

```php
$gauge = $registry->getOrRegisterGauge('test', 'some_gauge', 'it sets', ['type']);
$gauge->set(2.5, ['blue']);
```

## histogram

```php
$histogram = $registry->getOrRegisterHistogram('test', 'some_histogram', 'it observes', ['type'], [0.1, 1, 2, 3.5, 4, 5, 6, 7, 8, 9]);
$histogram->observe(3.5, ['blue']);
```

## 补充：Prometheus 拉取模型的那几个坑

原文讲的是给 PHP 应用接 Prometheus。PHP-FPM 这种请求模型的特殊性，决定了几个必须知道的前提：

**1. 用 Pull 模型就必须有个常驻的 endpoint。** PHP-FPM 每次请求独立，指标无法在进程内累积，所以业内的做法是：

- 写进 **Redis**，暴露 endpoint 时从 Redis 汇总（`prometheus/client_php` 官方库支持 Redis 存储适配器）。
- 或者用 **pushgateway** 反向推送，但 pushgateway 只适合批处理，不适合高频 Web 请求。

**2. 拉取间隔短于请求量时，指标会"抖"。** 如果拉取时刚好没有请求，counter 不会减少（counter 是累计值），但直方图的桶分布会出现毛刺。

**3. 别把高基数标签写进去。** 把 `user_id`、`url`（带参数的那种）当 label，会导致 Prometheus 内存爆炸。这是 Prometheus 最常见的生产事故，叫 **cardinality explosion**。

判断标准：**任何 label 的取值集合超过几十个，就该警惕**。路径类标签要先归一化（把 `/order/12345` 变成 `/order/{id}`）。

*本文整理于 2018 年，2026 年 11 月补写。*
