---
title: "yaf学习笔记 - 配置"
date: 2017-06-09T18:59:00+08:00
slug: "yaf-study-note-config"
categories: ["PHP"]
tags: ["PHP"]
comments: true
summary: "yaf的配置有两种， - 一是Yaf自身的配置 - 二是生成的项目自己的配置，如项目所用的数据库、缓存配置等 在路径/usr/local/etc/php/7.0/conf.d下存放了各个扩展的配置文件"
ShowToc: true
---

yaf的配置有两种，

- 一是Yaf自身的配置
- 二是生成的项目自己的配置，如项目所用的数据库、缓存配置等

## 修改yaf设置
在路径`/usr/local/etc/php/7.0/conf.d`下存放了各个扩展的配置文件
![20170612149726524849464.png](yaf-study-note-config/20170612149726524849464.png)

<!--more-->

`ex-yaf.ini`文件即为yaf模块的配置文件，用vim命令打开该文件，内容如下所示

```ini
[yaf]
extension="/usr/local/opt/php70-yaf/yaf.so"  //扩展位置
```
我们直接在后面添加配置内容，修改后如下

```ini
[yaf]
extension="/usr/local/opt/php70-yaf/yaf.so"	//扩展位置
yaf.use_namespace = 1	//启用名字空间
yaf.environ = "dev"	   //设置环境为本地开发环境
```

修改后重启php-fpm

打印phpinfo(),`yaf.use_namespace`的值已经变成ON了，说明修改成功
![20170612149726543885457.png](yaf-study-note-config/20170612149726543885457.png)

## yaf的配置项一览
![20170612149726554799450.png](yaf-study-note-config/20170612149726554799450.png)


## 项目配置
项目的配置文件为`./conf/application.ini`
默认配置如下：

```ini
[common]
application.directory = APPLICATION_PATH  "/application"
application.dispatcher.catchException = TRUE

[dev : common]
database.type = mysql
database.read_host = 127.0.0.1
database.read_port =  3306
database.read_user = root
database.read_pwd = root
database.name = yaf
database.db_prefix = tbl_

[test : common]

[product : common]

```

注意，配置是分组的，common为通用配置，dev表示本地环境，test表示测试环境，product表示生产环境，后面的`：common`表示继承了common分组。我们之前已经修改了`yaf.environ`的值为dev，表示使用`[dev : common]`分组下的设置

我们在dev分组下对mysql数据库进行了配置

## 获取配置文件中的值

如要获取上述配置文件中`application.directory`的值，可以通过下面的方式获取

```php
$config = Yaf_Application::app()->getConfig()
echo $config->application->directory;
```



## 补充：几个配置项在今天的行为

### `yaf.environ` 决定读哪一份配置

原文提到配置文件按环境分组（`application.ini` 里的 `[product]`、`[develop]` 段），但没强调这个开关的作用：`yaf.environ` 的值就是 Yaf 去 ini 文件里找的那个 section 名。

```ini
; application.ini
[product : common]
; 生产环境覆盖项

[develop : common]
yaf.debug = 1
```

`yaf.environ=develop` 时会先读 `common` 再读到 `develop`，同名键后者覆盖前者。**这个开关的值写错不会报错**，Yaf 会静默用空配置启动，表现是“所有自定义配置都拿不到”——排查这类问题时先 `php -i | grep yaf.environ` 确认值。

### `yaf.use_namespace` 在 3.x 已废弃

2.x 时代靠 `yaf.use_namespace=1` 切到命名空间风格的类名（`Yaf\Application`）。3.x 默认就是命名空间风格，这个配置项被移除，**如果 ini 里还留着它会输出“Unknown configuration directive”警告**。升级时把这一行删掉即可，代码不用改。

### 两个容易配错的值

| 配置 | 容易错在哪 |
|---|---|
| `application.directory` | 必须是**绝对路径**，写相对路径 Yaf 在 CLI 下能跑、在 PHP-FPM 下会因工作目录不同而失败 |
| `application.dispatcher.throwException` | 原文若设成 `false`，控制器不存在时页面直接白屏；开发阶段应设 `true`，错误会变成带堆栈的异常 |

*本文整理于 2017 年，配置项基于 Yaf 2.x + PHP 7.0。上述补充按 Yaf 3.x 书写。*
