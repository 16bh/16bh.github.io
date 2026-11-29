---
title: "安装redis后清除magento缓存失效解决方案"
date: 2016-06-30T18:30:57+08:00
slug: "flush-magento-cache-after-use-redis"
categories: ["Magento"]
tags: ["Magento", "Redis"]
summary: "在《如何清除magento缓存》一文中介绍了清除magento缓存的三种方法 2016.6.27 --- 前几天给mac安装了redis服务器之后，今天在开发的过程中，先修改了一些配置文件，然后像往常一样用删除var下的"
---

>在[《如何清除magento缓存》](/2016/06/24/flush-magento-cache/)一文中介绍了清除magento缓存的三种方法

2016.6.27

---
前几天给mac安装了redis服务器之后，今天在开发的过程中，先修改了一些配置文件，然后像往常一样用删除var下的cache目录的方法清除缓存后，发现配置文件未生效

---

原因：magento缓存和redis缓存
解决方法：清除所有redis的缓存

``` shell
redis-cli  //打开redis服务器的客户端
flushall  //清除所有redis服务内容
```

## 补充：不要用 FLUSHALL

原文的结论是对的——缓存后端换成 Redis 之后，删 `var/cache` 不会生效，因为文件缓存已经没人写了。但解决手段值得改一改：

`FLUSHALL` 清空的是**整个 Redis 实例的所有库**。如果这台 Redis 上还挂着别的项目、队列或者会话，一并被清掉，事后很难查。

更安全的做法是先确认前缀再按前缀删：

```shell
# Magento 1 的 Redis 缓存后端由 Cm_RedisSession / Cm_Cache_Backend_Redis 提供
# 前缀在 local.xml 的 <cache_prefix> 里配，没配时通常默认是 'zc:'
redis-cli --scan --pattern 'zc:*' | wc -l        # 先数有多少个
redis-cli --scan --pattern 'zc:*' | xargs -r redis-cli del
```

如果不确定前缀，去 `app/etc/local.xml` 里搜 `<cache_prefix>`；后台 `System > Cache Management` 点 `Flush Cache Storage` 走的也是同一条删除路径，比手工 `FLUSHALL` 安全得多。

---

*本文整理于 2016 年，代码基于 Magento 1.x。*