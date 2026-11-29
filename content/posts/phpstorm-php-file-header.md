---
title: "phpstorm修改php文件头模板"
date: 2017-06-21T16:32:39+08:00
slug: "phpstorm-php-file-header"
categories: ["Software"]
tags: ["PhpStorm"]
comments: true
summary: "phpstorm设置新建php文件时的头文件，一个帅气的头文件是不是让你码字的心情都更好了呢 Editor/ File and Code Templates / includes / PHP File Header 可以"
---

phpstorm设置新建php文件时的头文件，一个帅气的头文件是不是让你码字的心情都更好了呢

![20170712149985488177380.png](phpstorm-php-file-header/20170712149985488177380.png)


<!--more-->

`Editor/ File and Code Templates / includes / PHP File Header`

![20170621149803412611540.png](phpstorm-php-file-header/20170621149803412611540.png)

可以在模板中使用一下变量：

* ${FILE_NAME}:current file name
* ${USER}:current user system login name
* ${DATE}:current system date
* ${TIME}:current system time
* ${YEAR}:current year
* ${MONTH}:current month
* ${DAY}:current day of the month
* ${HOUR}:current hour
* ${MINUTE}:current minute
* ${PRODUCT_NAME}:current IDE name
* ${PROJECT_NAME}:current project name

你也可以自定义变量

```
#set( $MAIL = "xxx@test.com" )
```
然后就可以在模板中使用${MAIL}变量了

## 补充：文件头的正确配置方式

原文讲的是在 PhpStorm 里给新建文件加注释头（作者、日期一类）。补充两点：

**1. 模板变量需要正确的写法。** 在 `Settings → Editor → File and Code Templates` 里，变量用 `${NAME}`、`${DATE}`、`${USER}` 这种形式。原文如果有写成 `$NAME$` 的，那是旧版本语法，新版不再识别。

**2. 现实里应该关掉它。** 现代 PHP 项目的文件头注释基本已经不用了：
- 版本控制已经记了作者与日期，文件里再写一遍会和实际修改记录冲突（"作者"是建文件的人，不是改文件的人，容易误读）。
- PSR-12 没有要求文件头。
- 如果真要写，**只写一行简短说明**，不要写模板化的作者/日期块。

如果团队确实需要（比如 Magento 项目有版权声明要求），那就只保留版权行，去掉日期。

*本文整理于 2017 年，2026 年 11 月补写。补充的是"为什么不建议用"这个当年没考虑到的角度。*
