---
title: "如何清除magento缓存"
date: 2016-06-24T18:28:34+08:00
slug: "flush-magento-cache"
categories: ["Magento"]
tags: ["Magento"]
ShowToc: true
summary: "直接删除文件夹：项目根目录/var/cache(需要先暂停nginx服务) 在终端删除的命令行： 可以建立别名，后面快捷删除 注意：如果没有安装过oh my zsh，那么需要将上面命令中的 .zshrc 换成 .bash"
---

## 手动删除
直接删除文件夹：`项目根目录/var/cache`(需要先暂停`nginx`服务)
## 终端删除缓存
在终端删除的命令行：

``` shell
rm -rf 项目根目录/var/cache
```

可以建立别名，后面快捷删除

``` shell
vim ~/.zshrc
alias cache.clear="rm -rf 项目根目录/var/cache"
source ~/.zshrc
```

注意：如果没有安装过`oh my zsh`，那么需要将上面命令中的` .zshrc `换成 `.bash_profile`
建立别名后，直接在终端输入

``` shell
cache.clear
```

即可清缓存

## 后台删除缓存
进入后台，选择`System` > `Cache Management`

其中`Configuration`表示配置文件，如`local.xml`、`config.xml`的缓存

![](flush-magento-cache/1473771056463.png)


## 清除redis缓存

当magento接入redis之后，清除redis的缓存会清除magento的所有缓存，清除方法

``` shell
>redis-cli
FLUSHALL
```

>注：最好不要这样做，会清除产品、列表、fpc以及其它所有缓存


## 补充：三种清法清的不是同一个东西

Magento 1 的缓存是分层的，不同做法影响面差别很大：

| 做法 | 清掉什么 | 代价 |
|---|---|---|
| 删 `var/cache` 目录 | 基于文件的缓存 | 小，最常用 |
| 后台 `Flush Magento Cache` | 所有标签以 Magento 开头的缓存 | 小 |
| 后台 `Flush Cache Storage` | **全部**缓存，含第三方标签 | 大，会重建，页面明显变慢 |
| `redis-cli FLUSHALL` | **整个 Redis 实例** | 危险，会清掉同一实例上其它业务的 key |

原文提到的“删 `var/cache` 后配置不生效”，根因不是目录没删干净，而是**缓存后端已经换成了 Redis**：此时 `var/cache` 是空的，内容全在 Redis 里。正确做法是只删 Magento 前缀的 key，而不是 `FLUSHALL`：

```shell
# 只删 Magento 自己的 key（前提是 local.xml 里配了 <cache_prefix>）
redis-cli --scan --pattern 'zc:*' | head -20   # 先看一眼，确认前缀
redis-cli --scan --pattern 'zc:*' | xargs -r redis-cli del
```

`FLUSHALL` 会连同一个 Redis 上其它项目的缓存一起清掉，只有在**确认这个 Redis 实例专供本项目**时才可以用。

---

*本文整理于 2016 年，代码基于 Magento 1.x。*