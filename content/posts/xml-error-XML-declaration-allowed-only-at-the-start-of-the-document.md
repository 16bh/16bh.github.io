---
title: "XML报错:XML declaration allowed only at the start of the document"
date: 2016-07-20T11:01:15+08:00
slug: "xml-error-XML-declaration-allowed-only-at-the-start-of-the-document"
categories: ["It"]
tags: ["xml", "error"]
summary: "错误信息: Warning: simplexml_load_string(): Entity: line 1: parser error : XML declaration allowed only at the sta"
---

>错误信息:
>Warning: simplexml_load_string(): Entity: line 1: parser error : XML declaration allowed only at the start of the document


<!--more-->

检查后发现，`xml`文件的头文件开头处出现了多余的空格

```xml
    <?xml version="1.0"?>
```

修改为：

``` xml
<?xml version="1.0"?>
```

问题解决
