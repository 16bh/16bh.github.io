---
title: "新增magento模块"
date: 2016-06-30T18:26:54+08:00
slug: "how-to-add-module-in-magento"
categories: ["It"]
tags: ["Magento"]
ShowToc: true
summary: "模块是magento的基本功能单位 因为业务的需求而新增一个模块是常见的需求，网上也有很多的教程，推荐《深入理解magento第二章》 一切的开始 首先，成立一个公司，就叫Nano吧（- - 说到底不过是为了存放模块用的"
---

>模块是magento的基本功能单位
因为业务的需求而新增一个模块是常见的需求，网上也有很多的教程，推荐《深入理解magento第二章》



一切的开始

首先，成立一个公司，就叫`Nano`吧（- - 说到底不过是为了存放模块用的吧）
然后，就建立一个`app`的模块好了，一个好的公司怎么能没有`app`应用呢



模块的结构

按如下路径建立文件夹和文件：
<img src="how-to-add-module-in-magento/1467908621346.png"/>



其中，
 - local是本地模块的路径
 - Nano是模块的名字空间，一般是公司名
 - App是建立的模块名称，一般以它的功能进行命名
 - App目录下的是一个模块

# 修改模块配置文件
编辑模块的配置文件`Nano/App/etc/config.xml`

``` xml
<?xml version="1.0"?>
<config>
    <modules>
        <Nano_App><!--模块的名字空间与模块名称用下划线分隔开-->
            <version>0.0.1</version><!--配置文件的版本号是0.0.1，后面进行数据库操作的时候，修改数据库就要将版本号递增一次-->
        </Nano_App>
    </modules>
</config>
```

#激活模块
在`app/etc/modules`中新增`Nano_App.xml`并编辑:

``` xml
<?xml version="1.0"?>
<config>
    <modules>
        <Nano_App><!--模块的名字空间与模块名称用下划线分隔开-->
            <active>true</active><!--模块的激活状态，若为false，则模块未启用-->
            <codePool>local</codePool><!--模块的位置属性，分为核心core、社区community、本地local-->
        </Nano_App>
    </modules>
</config>
```

# 查看模块是否新增成功
先清除`magento`的缓存，使得上述配置文件生效

然后访问`magento`后台`localhost/magento/admin`，如果已经登录后台了，那么可能需要退出登录重新登录后台
选择`System/Configuration`
然后在左边的菜单栏选择`Advanced`
<img src="how-to-add-module-in-magento/1467908925897.png"/>

在右侧展示的是所有模块

<img src="how-to-add-module-in-magento/1467908876033.png"/>

如果能在列表中找到刚建立的模块 `Tecent_App`,那么就说明模块新建成功了

## 补充：M2 的模块结构对照

原文是 Magento 1 的模块创建流程。Magento 2 的目录结构和声明方式都变了，对照如下：

| 用途 | M1 | M2 |
|---|---|---|
| 模块声明 | `app/etc/modules/Vendor_Module.xml` | `app/code/Vendor/Module/registration.php` + `etc/module.xml` |
| 依赖声明 | `etc/modules/Vendor_Module.xml` | `etc/module.xml` 里的 `<sequence>` |
| 路由 | `etc/config.xml` 的 `<routers>` | `etc/frontend/routes.xml` |
| 布局 | `app/design/.../layout/*.xml` | `view/frontend/layout/*.xml` |
| 控制器 | `controllers/XxxController.php` | `Controller/Xxx/Index.php` |

M2 的最小骨架：

```php
// registration.php
\Magento\Framework\Component\ComponentRegistrar::register(
    \Magento\Framework\Component\ComponentRegistrar::MODULE,
    'Vendor_Module',
    __DIR__
);
```

```xml
<!-- etc/module.xml -->
<config xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
        xsi:noNamespaceSchemaLocation="urn:magento:framework:Module/etc/module.xsd">
    <module name="Vendor_Module">
        <sequence>
            <module name="Magento_Catalog"/>
        </sequence>
    </module>
</config>
```

M2 用 `Vendor_Module` 下划线命名，但目录是 `Vendor/Module`，**这个下划线与斜杠的对应关系是新手最常犯的错**。另外改完一定要 `bin/magento setup:upgrade` 才会生效。

*本文整理于 2017 年，2026 年 11 月补写。*
