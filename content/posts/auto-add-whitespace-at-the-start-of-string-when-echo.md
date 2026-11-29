---
title: "echo字符串时字符串头部出现空格bug"
date: 2018-02-06T18:51:50+08:00
slug: "auto-add-whitespace-at-the-start-of-string-when-echo"
categories: ["PHP"]
tags: ["PHP", "Debugging"]
ShowToc: true
comments: true
summary: "echo字符串时字符串头部出现了未知的空格 如果是单纯的展示问题不大 但是如果作为接口的返回值，调用方判断字符串时多出的空格就会报错"
---

echo字符串时字符串头部出现了未知的空格
如果是单纯的展示问题不大
但是如果作为接口的返回值，调用方判断字符串时多出的空格就会报错



<!--more-->

以下面的代码为例，

```
 <?php

echo 2233;
```

输出结果为：

> 2233


注意2233前面多了个空格，其实是把php文件的头部`<?php`之前的空格打印出来了

上面只是个简单的示例，实际情况可能更加复杂：比如use了别的文件或者使用了别的类的方法，那么别的文件头部的字符也会被打印出来


可以通过下面的命令检查项目中所有文件的头部是否有多余的空格

```
cd /project_root
find . *|xargs grep "^ <?php"
```

## 补充：排查这类“凭空多出的字符”，靠的是看输出字节

PHP 文件里 `<?php` 之前的任何字符（空格、空行、BOM）都会被**原样输出**。在 HTML 页面里肉眼看不出来，但作为 JSON 接口返回值时，头部多一个 `\xEF\xBB\xBF` 或空格，调用方 `json_decode()` 会直接失败。

原文的 `find . *|xargs grep "^ <?php"` 有几个问题：只匹配了“空格 + `<?php`”，漏掉 Tab、BOM、多行空行；`find . *` 的写法会把通配结果当路径混进参数里，文件一多还会触发 “argument list too long”。

更可靠的查法：

```shell
# 找出所有开头不是 < 的 php 文件（含 BOM 与非空格空白）
grep -rlPz '^\xEF\xBB\xBF' --include='*.php' .          # BOM
find . -name '*.php' -exec sh -c 'head -c 1 "$1" | od -An -c | grep -qv "<" && echo "$1"' _ {} \;

# 直接在运行时定位：谁在输出之前就吐了内容？
# 在入口文件最前面加一行，输出为空就说明之前没有任何输出
```

线上已经出问题时，最快的定位办法是在框架入口（`index.php` 第一行）加：

```php
if (headers_sent($file, $line)) {
    error_log("Output started at {$file}:{$line}");
}
```

一旦内容在框架启动**之前**就已经输出，`headers_sent()` 会告诉你具体是哪个文件哪一行抢跑的，比自己猜快得多。

---

*本文整理于 2018 年。*