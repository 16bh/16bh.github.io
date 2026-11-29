---
title: "初识magento框架代码结构"
date: 2016-06-30T18:24:32+08:00
slug: "magento-code-structure"
categories: ["Magento"]
tags: ["Magento"]
summary: "安装好magento之后，用IDE打开所在文件夹，会看到如下所在的代码结构： 说明： 1. app/code目录下分为三部分：core、community、local - core里的是核心模块，修改了这部分的话mage"
---

安装好magento之后，用IDE打开所在文件夹，会看到如下所在的代码结构：

```
/app     –程序根目录
/app/etc –全局配置文件目录
/app/code –所有模块安装其模型和控制器的目录
/app/code/core –核心代码或经过认证得模块，如果要升级不要这里的代码
/app/code/community –社区版的模块目录
/app/code/local –定制代码目录
/app/code/core/Mage –magento默认命名空间
/app/code/core/Mage/{Module} –模块根目录
/app/code/core/Mage/{Module}/etc –模块的配置文件目录
/app/code/core/Mage/{Module}/controllers –模块的控制器
/app/code/core/Mage/{Module}/Block –显示块的逻辑类
/app/code/core/Mage/{Module}/Model –模块的对象模型
/app/code/core/Mage/{Module}/Model/Mysql4 –模块的资源模型
/app/code/core/Mage/{Module}/sql –模块各个版本的安装和升级用sql
/app/code/core/Mage/{Module}/sql/{resource}/ - 升级是需要的资源模型
/app/code/core/Mage/{Module}/sql/{resource}/{type}-{action}-{versions}.(sql|php) –资源升级文件例如: mysql4-upgrade-0.6.23-0.6.25.sql
/app/design –设计包目录(layouts, templates, translations)
/app/design/frontend –前端的设计
/app/design/adminhtml –后台管理设计
/app/design/{area}/{package}/{theme} –定制的主题
/app/design/{area}/{package}/{theme}/layout –定义显示块的 .xml 文件
/app/design/{area}/{package}/{theme}/template – .phtml (html with php tags)模版
/app/design/{area}/{package}/{theme}/locale –Zend_Translate 兼容的主题用的文字翻译
/app/locale –本地化文件
/app/locale/{locale (en_US)} –Zend_Translate 兼容的模块用的文字翻译
/skin/{area}/{package}/{theme}/- css和图像
/lib –公用库
/js – javascripts
/media –上传文件存放目录
/tests –测试目录
/var –临时文件目录
```


说明：
1. `app/code`目录下分为三部分：`core`、`community`、`local`

 - `core`里的是核心模块，修改了这部分的话magento就没法升级了
 - `commutiy`里的是社区模块，就是别人开发的，有免费的也有收费的
 - ***`local`***里的是我们自己开发的模块，在新建模块之前先建立一个名字空间，一般是公司的名称，如tecent，然后就可以在`app/code/local/tecent/`目录下新建模块了，如何新建模块，参考[]()

2. `media`和`var`文件需要有写入的权限，在安装`magento`的时候如果这两个文件权限不够的话会报错，需要`chmod 777 `修改文件夹的权限

2018-10-16 用tree命令展示整个目录会更清晰，当时还不知道这个命令。

## 补充：M2 的代码结构分层

原文讲的是 M1 的代码结构。M2 的分层更明确，理解这个分层对读源码帮助最大：

| 层 | 位置 | 职责 |
|---|---|---|
| Presentation | `view/`、`Block/` | 渲染，**不允许写业务逻辑** |
| Service Contract | `Api/` | 对外接口定义，**跨模块调用的唯一合法入口** |
| Domain | `Model/` | 业务逻辑、实体 |
| Persistence | `Model/ResourceModel/` | 数据访问 |

M2 最重要的约定是：**跨模块调用必须走 `Api/` 接口，不能直接依赖别的模块的 `Model`**。如果发现代码里 `use` 了别的模块的 Model 类，那基本就是坏味道。

另外两个 M1 没有的概念：

- **`di.xml`**：依赖注入配置，整个框架的扩展点几乎都在这里。
- **`Plugin`（拦截器）**：在方法前后插入逻辑，是首选的自定义方式，比 M1 的 rewrite 干净得多。原文那套"重写核心类"的做法在 M2 里已经基本被插件取代。

*本文整理于 2016 年，2026 年 11 月补写。*
