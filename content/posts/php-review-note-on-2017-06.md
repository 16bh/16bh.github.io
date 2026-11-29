---
title: "2017年4月php面试"
date: 2017-05-26T17:39:25+08:00
slug: "php-review-note-on-2017-06"
categories: ["PHP"]
tags: ["PHP"]
comments: true
summary: "已面试5家公司，记录一些有代表性的面试题 - 美吉生物 - cookie对称加密 - (跨域)单点登录 - 扫一扫登录的原理 - 如何判断添加索引是否生效 explain sql - sql如何优化 - 趣头条 - ph"
---

已面试5家公司，记录一些有代表性的面试题



<!--more-->

- **美吉生物**
	- cookie对称加密
	- (跨域)单点登录
	- 扫一扫登录的原理
	- 如何判断添加索引是否生效
	explain sql
	- sql如何优化

- **趣头条**
	- php7
	- 什么原因导致服务器负载过高
	- 各个框架的特点，为什么要用Yii和Laravel
	- 如何解决高并发
	- 分红包100元，10人分，每人6-12
    ​    迭代 递归

* **钱生乾**
       * get post delete put option 跨域
       * linux
       * http 301 302 重定向
       * laravel为什么优雅
       * yii的ORM
       * php7
       * Mysql引擎
       * mysql基于唯一索引加锁
       * php -m -i
       * 內聚耦合
       * explain sql
       * 服务器负载过高
       * fpm和fastCGi
       * Restful
       * 联合索引a.b.c生效的场景
       * 通过headers里的字段判断返回的数据类型

- **闪电降价**

  - 如何导出数据库中几十万条数据
  - 前端拖拽功能
  - 算法

- **东方福利**
	- 通过ip防刷的不足
	- 同一家公司ip一致的原理
	- Headers里有哪些内容
	- 策略模式  算法
	- session原理
	不用cookie怎么设计session
	* redis数据类型
	* Php和nginx交互原理
	* 输入网址到页面展示的详细过程
	* Laravel的依赖注入

## 补充：一年后的这份笔记多了什么

对比 2016 年 4 月那份，这份笔记的变化在于**开始出现实践层面的问题**，而不只是名词解释。这说明当年的准备方式从"背概念"转向了"想场景"。

仍然要更正的两处：

- **`==` 与 `===`**：原文有把"`===` 比较更慢"当作优化理由的说法，这在现代 PHP（7/8）上不成立，性能差异可以忽略。用严格比较的理由是**正确性**：`0 == 'abc'` 在 PHP 7 及以前为真，PHP 8 起才修正为假。
- **`isset` 与 `array_key_exists`**：原文说两者等价，实际差别在于**键存在但值为 null 时**，`isset` 返回 false，`array_key_exists` 返回 true。判断"键是否存在"应该用后者。

*本文整理于 2017 年 6 月，2026 年 11 月补写。*
