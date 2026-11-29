---
title: "XML报错:XML declaration allowed only at the start of the document"
date: 2016-07-20T11:01:15+08:00
categories: ["环境与服务"]
tags: ["Debugging"]
summary: "错误信息: Warning: simplexml_load_string(): Entity: line 1: parser error : XML declaration allowed only at the sta"
slug: "xml-error-xml-declaration-allowed-only-at-the-start-of-the-document"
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

## 补充：为什么一个空格就会炸，以及怎么批量查

XML 规范要求 `<?xml ...?>` 声明必须是文件的**第一个字节**。`simplexml_load_string()` 报 “XML declaration allowed only at the start of the document” 时，说明声明前面已经存在别的内容，而空白字符（空格、Tab、换行）在解析器眼里同样是内容。

三种比“肉眼翻文件”更可靠的方式：

```php
// 1. 精确定位前几个字节
$raw = file_get_contents($file);
echo bin2hex(substr($raw, 0, 8));   // XML 文件应以 3c3f 78 6d 6c（<?xml）开头，
                                    // 若以 20/09/0a/0d 开头就是空白；EFBBBF 是 UTF-8 BOM
```

```shell
# 2. 批量找出所有以空白或 BOM 开头的 xml（忽略大小写扩展名）
find . -iname '*.xml' -exec sh -c 'head -c 4 "$1" | grep -qP "^\s|^\xEF\xBB\xBF" && echo "$1"' _ {} \;

# 3. 编辑器里看不到的 BOM 用十六进制确认
file --mime "$file"
```

除了头部的空格，第二常见的元凶是 **UTF-8 BOM**——很多 Windows 编辑器（记事本、旧版 Excel 导出）会默认写入 BOM。用 `sed -i '1s/^\xEF\xBB\xBF//' file.xml` 去掉即可。

如果是拼接出来的 XML 字符串，注意 `<?php` 闭合标签 `?>` **之后的换行也会被输出**，这会在拼接内容前多出一个 `\n`，同样触发这个报错。**PHP 文件末尾不要写 `?>`** 是规避这类问题最省事的习惯。

---

*本文整理于 2016 年。*