---
title: "phpstorm可编辑的Rest客户端"
date: 2018-05-07T17:51:59+08:00
categories: ["Software"]
tags: ["PhpStorm", "API"]
ShowToc: true
comments: true
summary: "看了一篇文章快速测试 API 接口的新技能,说的是IDEA自带了Rest客户端，可以模拟接口请求 我就看看phpstorm能不能用的上 结果当然用的上啦n(*≧▽≦*)n 基本上，postman能实现的功能这里都可以搞定"
slug: "phpstorm-editor-based-rest-client"
---

看了一篇文章[快速测试 API 接口的新技能](https://toutiao.io/k/6tokkp),说的是IDEA自带了Rest客户端，可以模拟接口请求
我就看看phpstorm能不能用的上

结果当然用的上啦n(*≧▽≦*)n

基本上，postman能实现的功能这里都可以搞定

<!--more-->

## 版本支持

新建了个.http文件，发现根本识别不了

丫的，原来我的正版phpstorm还是2017.3的版本，速度升级到最新版，然后就支持了，bingo!

## 建一个api试试

在新建的http文件中编辑如下一个api，注意起始一行一定要用`###`打头

```http
###
GET localhost/api/test/index
Accept : application/json
Content-Type: application/json;charset=UTF-8
Authorization:
Cookie:
```

![image-20181016221550175](phpstorm-editor-based-Rest-Client/image-20181016221550175.png)

点击api左边的绿色三角，就可以模拟这个api了

## post请求

```http
###
POST localhost/api/test/index
Accept : application/json
Content-Type: application/json;charset=UTF-8
Authorization:
Cookie:

{
"a":1,
"b":2,
"c":"hello world"
}
```




## 能不能支持xdebug呢？

google的app版本的Postman刚开始也支持不了xdebug，后来在同事的指点下，发现在cookie里加入以下内容就可以了

> XDEBUG_SESSION=PHPSTORM;


在这里应该也可以，编辑以下请求：

```http
### test
GET localhost/api/test/index
Accept : application/json
Content-Type: application/json;charset=UTF-8
Authorization:
Cookie: XDEBUG_SESSION=PHPSTORM
```
开启phpstorm的xdebug功能，果然成功了！



## 支持多环境

新建一个rest-client.env.json

```json
{
  "dev": {
      "host":"",
      "Accept":"application/json",
      "Content-Type":"application/json;charset=UTF-8",
      "Cookie":"XDEBUG_SESSION=PHPSTORM"
  },
  "test":{
      "host":"",
      "Accept":"",
      "Content-Type":"",
      "Cookie":""
  },
  "prod":{
      "host":"",
      "Accept":"",
      "Content-Type":"",
      "Cookie":""
  }
}
```

上面的api可以改写成：

```http
### test
{{< raw >}}GET {{host}}/api/test/index{{< /raw >}}
{{< raw >}}Accept : {{Accept}}{{< /raw >}}
{{< raw >}}Content-Type: {{Content_Type}}{{< /raw >}}
Authorization:
{{< raw >}}Cookie: {{Cookie}}{{< /raw >}}
```

此时，点运行的时候，就会让你选择环境来运行了。




## 补充：.http 文件的几个关键约定

原文演示了 GET 和 POST，但漏了最容易卡住的几条规则。补上之后，这套东西可以把 Postman 完全替掉。

### 请求之间必须用 `###` 分隔

一个 `.http` 文件里可以放任意多个请求，每个请求以 `###` 开头（`###` 后面可以跟名字，方便在列表里选）：

```http
### 获取列表
GET localhost/api/test/index
Accept: application/json

### 创建
POST localhost/api/test/index
Content-Type: application/json

{"a": 1}
```

**`###` 和第一行请求行之间不能有空行**，否则这个请求会被当成上一个请求的延续，点了也没反应——原文说“起始一行一定要用 ### 打头”，其实更准确的说法是“每个请求块以 ### 开头”。

### 空行是请求头和 body 的分界

这是 HTTP 协议本身的规则，也是原文没点明的地方：**请求头与 body 之间必须有一个空行**。原文的 POST 示例里 `Cookie:` 后面正好有一个空行，如果漏掉，JSON 会被当成一个畸形的请求头，服务端收到空 body。这也是“Postman 里好好的，粘到 .http 里参数就没了”的第一原因。

### 路径不写协议时默认是 http

`GET localhost/api/test/index` 会自动补成 `http://`，而不是 `https://`。访问线上接口必须显式写全：

```http
GET https://example.com/api/test/index
```

本地是 `http`、线上是 `https` 的场景，可以用环境变量在两个文件间切换。

### 变量与环境

PhpStorm 支持 `http-client.env.json` 声明多环境变量，文件放在项目根：

```json
{
  "dev": { "host": "http://localhost:8080" },
  "prod": { "host": "https://example.com" }
}
```

请求里用双花括号引用 `{{host}}/api/test/index`，然后在编辑器右上角下拉里切换环境。**这个文件通常要加进 `.gitignore`**，因为里面往往带测试账号和 token；提交给同事可以用 `http-client.private.env.json` 的分工方式，公开变量放前者、私密值放后者。

### 响应结果可以保存

点请求左侧绿三角运行后，响应会显示在下方面板。可以把响应另存为文件，也能直接在 `.http` 里写断言式检查（`> {% ... %}` 脚本块），适合做冒烟测试。这一点确实覆盖了 Postman 的测试能力，且文件可以随仓库走。

*本文整理于 2018-05，基于当时的 PhpStorm 2017.3。上述补充按当前 PhpStorm 的 HTTP Client 功能书写。*
