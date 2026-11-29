---
title: "yaf学习笔记 - request类和respose类"
date: 2017-07-26T16:48:53+08:00
slug: "yaf-study-note-request-and-respose"
categories: ["PHP"]
tags: ["PHP"]
ShowToc: true
comments: true
summary: "- [Yaf-Response-Abstract](http://php.net/manual/en/class.yaf-response-abstract.php) - [Yaf-Request-Abstract](h"
---

<!--more-->

## Yaf-Request-Abstract

```php
/* Methods */
public void getActionName ( void )
public void getBaseUri ( void )
public void getControllerName ( void )
public void getEnv ( string $name [, string $default ] )
public void getException ( void )
public void getLanguage ( void )
public void getMethod ( void )
public void getModuleName ( void )
public void getParam ( string $name [, string $default ] )
public void getParams ( void )
public void getRequestUri ( void )
public void getServer ( string $name [, string $default ] )
public void isCli ( void )
public void isDispatched ( void )
public void isGet ( void )
public void isHead ( void )
public void isOptions ( void )
public void isPost ( void )
public void isPut ( void )
public void isRouted ( void )
public void isXmlHttpRequest ( void )
public void setActionName ( string $action )
public bool setBaseUri ( string $uir )
public void setControllerName ( string $controller )
public void setDispatched ( void )
public void setModuleName ( string $module )
public void setParam ( string $name [, string $value ] )
public void setRequestUri ( string $uir )
public void setRouted ([ string $flag ] )
```

## Yaf-Response-Abstract

```php
/* Methods */
public bool appendBody ( string $content [, string $key ] )
public bool clearBody ([ string $key ] )
public void clearHeaders ( void )
private void __clone ( void )
public __construct ( void )
public void __destruct ( void )
public mixed getBody ([ string $key ] )
public void phpgetHeader ( void )
public bool prependBody ( string $content [, string $key ] )
public void response ( void )
protected void setAllHeaders ( void )
public bool setBody ( string $content [, string $key ] )
public void setHeader ( void )
public void setRedirect ( void )
private void __toString ( void )
```

## 引用

 - [Yaf-Response-Abstract](http://php.net/manual/en/class.yaf-response-abstract.php)

 - [Yaf-Request-Abstract](http://php.net/manual/en/class.yaf-request-abstract.php)

## 补充：这两个类的实际用法

原文完整抄了两份方法列表（从 PHP 手册搬过来的），但没给调用示例。补几个真正会天天用到的。

### 判断请求类型的推荐写法

`isGet()` / `isPost()` 这一对只能判断是否**恰好**是 GET / POST。PUT、DELETE、PATCH 虽然也有 `isPut()` 等方法，但更通用的做法是直接读方法名：

```php
$method = strtoupper($this->getRequest()->getMethod());
if ($method === 'PUT') { /* ... */ }
```

比一长串 `if ($req->isPut()) {} elseif ($req->isDelete()) {}` 更好维护，也不会因为漏了某个方法而静默走到 else。

### `isXmlHttpRequest()` 只看一个头

它判断的是请求头里有没有 `X-Requested-With: XMLHttpRequest`。**用 `fetch()` 或 axios 默认配置发的请求不带这个头**，所以现代前端项目里它几乎总是返回 false。要判断“是不是 AJAX”，应该约定自定义头（如 `Accept: application/json`）或直接看请求路径，不要依赖这个方法。

### Response 的三种输出方式

```php
$res = $this->getResponse();

// 1. 追加到模板渲染结果（默认键是默认 body）
$res->appendBody('extra content');

// 2. 追加到命名区块，模板里用 <?= $this->body['footer'] ?> 取
$res->appendBody('<p>footer</p>', 'footer');

// 3. 完全替换输出，配合 header 做 JSON 接口
$res->setHeader('Content-Type', 'application/json; charset=utf-8', true);
$res->setBody(json_encode($data));
return false;   // 关键：阻止自动渲染
```

`setBody` 的第三个参数（原文没写的 `$replace`）默认 `true`，表示覆盖同名键。想追加就用 `appendBody`。

### 重定向的两种语义

`setRedirect($url)` 只是**标记**要跳转，真正发跳转头是在 `response()` 执行时。如果中途自己 `echo` 了内容，就会因为 `headers already sent` 而跳转失败。所以重定向后应立刻 `return false`，不要再有输出。

需要 301 永久重定向时，`setRedirect` 默认发 302，必须额外 `setHeader('HTTP/1.1 301 Moved Permanently')`。

### `getParams()` 和 `getQuery()` 的区别要看清楚

原文两个都列了，但含义差别很大：`getQuery()` 只返回 URL 查询串，`getParams()` 返回**路由参数 + 查询串**的合并结果（路由参数优先）。调试时用 `var_dump($req->getParams())` 一次性看全，比逐个猜来源快。

*本文整理于 2017 年，示例基于 Yaf 2.x。上述补充按 Yaf 3.x 书写。*
