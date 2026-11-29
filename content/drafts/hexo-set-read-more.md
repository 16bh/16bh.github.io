---
title: "hexo如何让首页的文章只显示一部分并出现查看更多选项"
date: 2016-07-07T11:37:06+08:00
slug: "hexo-set-read-more"
categories: ["Blog"]
tags: ["Hexo"]
summary: "在文章里想要截取的位置插入 more 注释标记，首页就只显示标记之前的部分，并出现 Read More 按钮"
draft: true
---

编辑文章的时候，在想要截取的位置插入`<!--more-->`

比如我在这行后面加了`<!--more-->`，文章就会在这行被截取，并在左下角出现`Read More`按钮

<!--more-->

---
这里的内容就不会出现在首页了

注意：`<!--more-->`中间不要有空格
