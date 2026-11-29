---
title: "yaf学习笔记 - MVC模式"
date: 2017-06-12T18:59:00+08:00
slug: "yaf-study-note-mvc"
categories: ["It"]
tags: ["Yaf"]
comments: true
summary: "当我们访问demo项目的时候，在页面上展示了Hello World! I am Stranger，其实是通过MVC模式实现的 运行流程如下图所示（摘自鸟哥文档）： Yaf运行流程(摘自鸟哥文档)"
---

当我们访问demo项目的时候，在页面上展示了`Hello World! I am Stranger`，其实是通过MVC模式实现的


运行流程如下图所示（摘自鸟哥文档）：

<img src="yaf-study-note-mvc/20170613149732111245337.png" width="492" height="297"/>
Yaf运行流程(摘自鸟哥文档)

<!--more-->


当我们访问`yaf.com`网站的时候，先走到入口文件`index.php`，然后经过`bootstrap`初始化，`router`路由，因为没有指定controller，会使用默认控制器IndexController的默认方法IndexAction，即下面的几种访问方式都是可以的：

```
yaf.com
yaf.com/index
yaf.com/index/index
yaf.com/index/index/index
```
最后一种访问方式里：第一个index是Module模块名，第二个index是Controller控制器名，第三个index是Action方法名

访问结果如下：

![20170613149732160779459.png](yaf-study-note-mvc/20170613149732160779459.png)

IndexController的indexAction的代码如下：

``` php ~/test/application/controllers/Index.php
	public function indexAction($name = "Stranger") {
		//1. fetch query
		$get = $this->getRequest()->getQuery("get", "default value");

		//2. fetch model
		$model = new SampleModel();

		//3. assign
		$this->getView()->assign("content", $model->selectSample());
		$this->getView()->assign("name", $name);

		//4. render by Yaf, 如果这里返回FALSE, Yaf将不会调用自动视图引擎Render模板
    return TRUE;
	}
```

注意：

* $name默认值是Stranger，我们可以通过下面的方式指定$name的值

```
yaf.com/index/index/index/name/your-name
```

![2017061314973219814429.png](yaf-study-note-mvc/2017061314973219814429.png)

* 申明SampleModel类的一个对象，通过selectSample方法获取$content的值

``` php ~/test/application/models/Sample.php
 public function selectSample() {
        return 'Hello World!';
    }
```

* 将`$name`和`$content`传到view

```php
$this->getView()->assign("content", $model->selectSample());
$this->getView()->assign("name", $name);
```

* 在view对应的phtml中可以使用`$name`和`$content`变量的值

``` php ~/test/application/views/index/index.phtml
echo $content, " I am ", $name;
```


* 通过MVC设计模式，以控制器为中介，在模型文件中进行复杂的业务逻辑处理，在视图文件中渲染效果，实现了模型和视图的低耦合

## 补充：渲染控制与几个高频问题

### 返回 `false` 才是不渲染，不是 `true`

原文注释里写着“如果这里返回 FALSE，Yaf 将不会调用自动视图引擎 Render 模板”，这段说明本身是对的，但**极易读反**，因为它和绝大多数框架（Symfony/Laravel 里返回 Response 对象）的直觉相反。三种写法要分清：

```php
public function indexAction()
{
    // 1. 不写 return：Yaf 自动寻找 views/index/index.phtml 渲染
    $this->getView()->assign('name', 'world');

    // 2. return false：完全不渲染，自己输出（JSON 接口、文件下载都用这个）
    // $this->getResponse()->setHeader('Content-Type', 'application/json');
    // echo json_encode(['ok' => true]);
    // return false;

    // 3. 指定别的模板：显式 render 后再 return false
    // $this->getView()->display('index/other.phtml');
    // return false;
}
```

**JSON 接口忘了 `return false`** 是最常见的 bug：先 `echo` 了 JSON，Yaf 又照常渲染 phtml，输出里 JSON 后面跟一整段 HTML，前端 `JSON.parse` 直接失败。

### `$name` 从 URL 传进来，注意默认值语义

原文的 `indexAction($name = "Stranger")` 依赖 Yaf 的“按参数名注入 action 方法形参”特性。这里有两个坑：

- URL 写成 `/index/index/index/name/` （值留空）时，传入的是空字符串 `""`，**默认值不生效**，因为参数存在只是值为空；
- 参数名大小写敏感，`/Name/xxx` 传不进 `$name`。

要区分“没传”和“传了空值”，用 `$this->getRequest()->getParam('name', null)` 再自己判断。

### 控制器里拿不到 POST 数据？

原文只演示了 `getQuery`（读 GET）。Yaf 的取参方法按来源分得很细，混用会拿不到值：

| 方法 | 读取来源 |
|---|---|
| `getQuery($k)` | URL 里的 `?a=b` |
| `getPost($k)` | POST body（表单） |
| `getParam($k)` | 合并后的参数，**含路由参数**（`/name/xxx` 这种） |
| `getRequest()->getBody()` | 原始请求体，读 JSON payload 必须用这个 |

RESTful 接口发 `Content-Type: application/json` 时，PHP 的 `$_POST` 是空的，`getPost()` 自然也是空的——必须 `json_decode($this->getRequest()->getBody(), true)`。这个坑在“明明发了请求，参数却是 null”的排查里出现频率极高。

### 模型不是必须继承什么

原文的 `SampleModel` 直接 `new` 就能用，因为 Yaf 对 model 没有接口约束，它只是“放在 `application/models/` 下、能被自动加载的普通类”。所以：

- 想用 PDO、想接 Composer 的 ORM（如 Doctrine），都可以，Yaf 不干预；
- 但 `new SampleModel()` 要求自动加载能找到它，文件名必须是 `Sample.php` 而不是 `SampleModel.php`（Yaf 会自动补 `Model` 后缀）。

*本文整理于 2017 年，示例基于 Yaf 2.x。上述补充按 Yaf 3.x 书写。*
