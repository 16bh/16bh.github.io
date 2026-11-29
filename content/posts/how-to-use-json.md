---
title: "在php中使用json"
date: 2016-06-23T18:14:55+08:00
slug: "how-to-use-json"
categories: ["It"]
tags: ["PHP", "JSON"]
ShowToc: true
summary: "1. 为什么要使用json json字符串容易存储，尤其是要将一个数组存入数据库或缓存或记录日志的时候 2. json_encode 3. json_decode 在Dash中的函数格式如下 注意第二个参数，当json_"
---

# 关于json
1. 为什么要使用json
json字符串容易存储，尤其是要将一个数组存入数据库或缓存或记录日志的时候

2. json_encode

``` php
$str = json_encode($arr);
```

3. json_decode
在`Dash`中的函数格式如下

```
mixed json_decode ( string $json [, bool $assoc = false [, int $depth = 512 [, int $options = 0 ]]] )
```

注意第二个参数，当`json_decode()`的第二个参数不填的时候，json解析的到的结果是个object对象，只有当第二个参数是true的时候，json解析的结果才是list数组
即

``` php
$object = json_decode($str);
$array = json_decode($str,true);
```

***如果是做API接口开发，经常和客户端联调的筒子们肯定就知道，object类型和list类型对于安卓来说相差甚远，直接关系到接口是否能够解析***


# 关于json工具

1. 在线json解析
（1）Json Parser Online:http://json.parser.online.fr/
  优势：界面简洁美观,json解析框够大，适用于解析很长的json字符串

  ![](how-to-use-json/1240-20181016234745433.png)

  （2） Be Json

  ![](how-to-use-json/1240-20181016234749326.png)
  优势：***json解析出错时会给出错误提示***

2. Chrome的json解析扩展 - `JSONVIEW`
安装完成后调用接口直接在页面上显示json解析后的内容

下载链接：
https://chrome.google.com/webstore/detail/jsonview/chklaanhfefbnpoihckbnefhakgolnmc

效果图：
![](how-to-use-json/1240-20181016234752107.png)

## 补充：`json_encode` 的几个默认行为会坑人

原文只讲了 `json_decode` 的第二个参数，但 PHP 里真正导致 bug 的是 **`json_encode` 的默认值**。`json_decode` 不传参数返回 `stdClass`、传 `true` 返回关联数组，这条原文写对了，但还有三件事必须知道。

### 空数组会变成 `[]` 还是 `{}`

```php
json_encode([]);                      // "[]"
json_encode([1, 2]);                  // "[1,2]"
json_encode(['a' => 1]);              // "{"a":1}"

// 关键陷阱：数组为空时，无论本意是不是“对象”，都输出 []
json_encode(['list' => []]);          // "{"list":[]}"
```

前端拿到 `list: []` 会按数组处理，但接口文档里可能写的是对象。要强制输出 `{}`，得用 `JSON_FORCE_OBJECT` 或 `(object)[]`。

### 数字精度与浮点

```php
json_encode(0.1 + 0.2);               // "0.30000000000000004"
json_encode(1.0);                     // "1"  ← 整数样式的浮点被输出成整数
```

第二行在接口里是灾难：PHP 内部 `float(1)` 序列化后变成 `1`，前端 `typeof` 拿到 `number` 看不出区别，但后端按“是不是浮点”做判断时会错。默认 `serialize_precision = -1` 已经会保留足够精度，**不要为了“看起来干净”手动把 `serialize_precision` 调小**。

金额一律用字符串或整数分传输，别指望 JSON 的 float。

### 中文和斜杠默认被转义

```php
json_encode("测试");                  // "\u6d4b\u8bd5"
json_encode("http://a.com/b");        // "http:\/\/a.com\/b"
```

不是 bug，是合法的 JSON，但体积变大且人能读。加 `JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES` 解决：

```php
json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
```

### 失败时返回 `false`，不是抛异常

```php
$s = json_encode($data);
if ($s === false) {
    error_log('json_encode failed: ' . json_last_error_msg());
}
```

必须显式检查 `=== false`。`json_last_error_msg()` 给出人类可读的原因——最常见的是“Malformed UTF-8 characters”，表示数据里有非 UTF-8 字节（常见于从 GBK 数据库读出来的内容）。这种情况应该先转码，而不是加 `JSON_INVALID_UTF8_IGNORE` 把坏数据悄悄丢掉。

### 大数据量用 `json_decode` 的 depth

第四个参数 `depth` 默认 512，超深嵌套会返回 null。把 `json_last_error()` 打出来才能看到 `JSON_ERROR_DEPTH`。

*本文整理于 2016-06，另有一篇补充于 2018-10 拼进来。上述补充按当前 PHP 8.x 书写。*
