---
title: "用phpStorm进行magento开发的几个Tips"
date: 2017-04-01T16:41:58+08:00
slug: "phpstorm-develop-magento-skills"
categories: ["Software"]
tags: ["Magento", "PhpStorm"]
comments: true
summary: "- 安装phpcs - 安装phpmd - 安装magicento插件 - 只索引有用的文件夹 - 常用magento代码片段"
---

- 安装phpcs
- 安装phpmd
- 安装magicento插件
- 只索引有用的文件夹
- 常用magento代码片段


<!--more-->

> 参考：
> https://mirasvit.com/blog/guide-for-setting-up-phpstorm-for-magento-2-developments.html

# 安装phpcs

phpcs可以统一编码的规范，常用的是psr2

[mac下phpStorm配置使用phpcs](/2017/04/01/phpcs-in-phpstorm-on-mac/)



# 安装phpmd

php代码纠错

[mac下phpStorm配置使用phpmd](/2017/04/01/phpmd-in-phpstorm-on-mac/)

# 安装[magicento](http://magicento.com/ )插件
![20170401149103633058337.png](phpstorm-develop-magento-skills/20170401149103633058337.png)

# 只对用的到的文件夹进行索引
```
/bin/
/dev/
/pub/
/setup/
/var/cache/
/var/log/
/var/page_cache
/var/view_processed
```
建议将以上的文件夹标记为`Excluded`，这样就不会浪费phpStorm的性能对它们进行索引了

![20170401149103630080427.png](phpstorm-develop-magento-skills/20170401149103630080427.png)

# 设置常用代码片段

https://16bh.github.io/2017/04/01/phpstorm-live-template/

## 补充：这份清单放到今天还剩下什么

原文写在 2017 年，面向 Magento 1.x。逐条看哪些仍然值得做：

| 条目 | 现在还有效吗 |
|---|---|
| 装 phpcs / phpmd | **有效**，PSR-2 已经升级到 PSR-12，配置里把标准换成 `PSR12` 即可 |
| Magicento 插件 | **已停更**，最后一版面向 PhpStorm 2019；PhpStorm 现在自带的 “Magento” 支持基本覆盖了原来的跳转需求 |
| 排除无关目录 | **有效**，而且对任何大型 PHP 项目都适用，不只是 Magento |
| Live Template 代码片段 | **有效**，见下一篇 |

目录排除这份列表本身也值得补两行：Magento 1 的 `media/`、`var/` 会随上传和缓存不断膨胀，只排除 `var/cache` 往往不够，`/var/` 整目录排除更省索引时间；另外 `.git/` 和 `node_modules/`（如果有前端构建）也应该排除。

排除操作：`Preferences > Directories`，选中目录后点 `Excluded`。修改后 PhpStorm 会重建索引，第一次较慢。

---

*本文整理于 2017 年，代码基于 Magento 1.x。文中提到的第三方插件现已停止维护。*