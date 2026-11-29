---
title: "yaf学习笔记 - 项目结构"
date: 2017-06-08T18:59:00+08:00
slug: "yaf-study-note-structure"
categories: ["It"]
tags: ["Yaf"]
comments: true
summary: "以刚刚通过gc生成的demo项目为例，我们在终端执行tree命令,可以看到项目的目录结果如下所示： 注：tree命令不是自带的，有需要可以通过brew install tree安装"
ShowToc: true
---

## 框架文件目录
以刚刚通过gc生成的demo项目为例，我们在终端执行`tree`命令,可以看到项目的目录结果如下所示：

> 注：tree命令不是自带的，有需要可以通过`brew install tree`安装

<img src="yaf-study-note-structure/20170609149700575912100.png" width="492" height="297"/>

<!--more-->

./index.php	是项目的入口文件，也可以新建一个public文件夹，将index.php放到public目录下，同时修改nginx配置

./conf	是配置项
./conf/application.ini	项目的配置文件

./application
./application/Bootstrap.php	启动文件，主要用于初始化操作，如初始化设置、注册插件、加载全局基础类库等
./application/controllers	控制器
./application/library	类库
./application/models	模型
./application/plugins	插件
./application/views	   视图

## 补充：目录约定哪些是强制的

### 真正强制的是三层命名匹配

Yaf 靠“目录名 + 文件名 + 类名”三者一致来定位，任何一层对不上都会落到 404 或空白页：

```
application/controllers/User.php       → 类名 UserController
application/views/user/index.phtml     ← 文件夹小写，对应控制器，文件名对应 action
```

注意视图目录是**全小写**的控制器名（`user`），而控制器文件是**首字母大写**（`User.php`）。这个大小写差异在 macOS 本地看不出来（默认文件系统不区分大小写），部署到 Linux 才暴露。

### `application/` 之外的目录等于框架不可见

`application/` 是 Yaf 的根，下面的 `modules/`、`library/`、`plugins/` 都由 `application.directory` 推导。把类文件放到 `application/` 外面，自动加载就找不到——这是“类文件明明存在却报 Class not found”的常见根因。

第三方库要自动加载，两个办法：

1. 放进 `application/library/`（Yaf 默认会扫这里）
2. 用 Composer 的 `vendor/autoload.php`，在 `Bootstrap::_initXxx` 里 `require` 一次

### `conf/application.ini` 里的相对路径

原文目录树里的 `conf/application.ini`，在 `index.php` 里通常这样加载：

```php
$app = new Yaf\Application(APPLICATION_PATH . "/conf/application.ini");
```

如果 ini 里面又写了相对路径（如 `application.directory = "./application/"`），它会相对**当前工作目录**解析，而不是相对 ini 文件——CLI 运行和 FPM 运行的工作目录不同，表现就是“命令行能跑、网页白屏”。一律用绝对路径或 `__DIR__` 拼接。

*本文整理于 2017 年，示例基于 Yaf 2.x。上述补充按 Yaf 3.x 书写。*
