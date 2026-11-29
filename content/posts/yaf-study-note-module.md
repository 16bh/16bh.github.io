---
title: "yaf学习笔记 - 模块"
date: 2017-06-13T10:12:59+08:00
slug: "yaf-study-note-module"
categories: ["PHP"]
tags: ["PHP"]
comments: true
summary: "设计模式的一条准则是“高内聚，低耦合”。 模块是高内聚的一种实现手段 当我们访问application/controllers/IndexController的时候，相当于访问了默认的Index模块，这是由配置决定的 我"
ShowToc: true
---

## 模块是什么？

设计模式的一条准则是“高内聚，低耦合”。
模块是高内聚的一种实现手段


## 建立模块

当我们访问application/controllers/IndexController的时候，相当于访问了默认的Index模块，这是由配置决定的

``` ini application.ini
application.dispatcher.defaultModule = Index
```

我们要实现一个博客网站，文章可以作为一个模块
在application目录下新建modules目录，建立Post文件夹，在Post下面依次建立models,views,controllers,在Post/controllers下建立List.php文件，内容如下：

``` php
<?php
    class ListController extends Yaf_Controller_Abstract
    {
        public function viewAction()
        {

        }
    }
```

<!--more-->

Post/views下面建立list文件夹，新建view.phtml文件

```php
<?php
echo 2333;
```
Post模块的结构如下所示：
![20170613149732391375464.png](yaf-study-note-module/20170613149732391375464.png)

## 模块的配置

这时候我们访问

```
yaf.com/post/list/view
```
看到下面的报错信息：
![20170613149732400095678.png](yaf-study-note-module/20170613149732400095678.png)

报错的原因是因为我们没有将新建的模块加到配置文件中
编辑conf/application.ini文件，将下面两句代码加入common分组下面

```
application.modules = "Index,Post"	//模块
application.dispatcher.defaultModule = Index	//默认模块
```

再次访问，就可以了
![20170613149732414586476.png](yaf-study-note-module/20170613149732414586476.png)

## 补充：模块路由与常见 404

### 路由顺序是 模块 / 控制器 / 方法

原文演示了 `/post/list/view` 这样的三段路径，但没把这套约定写死。Yaf 默认路由规则是：

```
http://example.com/{module}/{controller}/{action}/{key}/{value}/...
```

也就是说 `/post/list/view` 拆成 **模块 post、控制器 List、方法 view**。三段都省略时补默认值（`Index/Index/Index`）；只给一段时它被当成**控制器名**，不是模块名——这是最容易记反的地方：

| URL | 模块 | 控制器 | 方法 |
|---|---|---|---|
| `/` | Index | Index | index |
| `/user` | Index | User | index |
| `/user/info` | Index | User | info |
| `/admin/user/info` | admin | User | info |

只有当模块目录真实存在（`application/modules/admin/`）时，四段中的第一段才会被识别为模块，否则整条路径按控制器名解析。

### “Could not find module” 的根因

模块建好了但访问报 `Could not find module: admin`，基本只有两个原因：

1. **`application.modules` 配置里没登记这个模块名**（Yaf 2.x 需要显式列出来）
2. **模块目录名大小写和 URL 对不上**——Yaf 会把 URL 里的模块名首字母大写再找目录（`admin` → `Admin`），而 Linux 服务器上 `admin/` 和 `Admin/` 是两个目录，本地 macOS 默认大小写不敏感所以看不出来

第 2 条是典型的“本地正常、上线 404”，排查时先 `ls -l application/modules/` 看真实大小写。

### 模块的 MVC 目录不要手动抄

每个模块下都要有 `controllers/`、`models/`、`views/` 三套目录，且命名要符合 `XxxController.php` + `XxxController` 类的约定。手抄容易漏 `views/` 下的子目录（比如 `views/user/index.phtml` 少建一层就不会报错、只渲染空白）。用 `yaf_cg` 生成比手写稳。

*本文整理于 2017 年，示例基于 Yaf 2.x。上述补充按 Yaf 3.x 的默认路由规则书写。*
