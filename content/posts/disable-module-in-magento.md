---
title: "禁用magento模块"
date: 2016-06-30T18:27:32+08:00
slug: "disable-module-in-magento"
categories: ["Magento"]
tags: ["Magento"]
summary: "有时候，我们需要禁用一些不用的模块，如magento核心模块中的Authorizenet模块是国外支付用的一个模块，国内商城是用不上的，可以禁用，让magento更轻便 访问magento后台localhost/mage"
---

> 有时候，我们需要禁用一些不用的模块，如magento核心模块中的Authorizenet模块是国外支付用的一个模块，国内商城是用不上的，可以禁用，让magento更轻便

访问magento后台`localhost/magento/admin`
选择`System/Configuration`
在左侧选择`ADVANED/Advanced`，
![Paste_Image.png](disable-module-in-magento/1240-20181016225740190.png)
在右侧展示的是所有已激活的模块列表

![](disable-module-in-magento/1240-20181016225743643.png)

找到你要禁用的模块，将模块右侧的状态从‘Enable’改成‘Disable’就可以禁用该模块了，如图所示

![](disable-module-in-magento/1240-20181016225747141.png)

## 补充：禁用之后还要做什么

后台把模块状态改成 `Disable` 只是写进了 `core_config_data` 表（`advanced/modules_disable_output/<模块名>`），**磁盘上的代码并没有被卸载**，因此：

- 该模块注册的监听器、事件、后台菜单、数据库表都还在，只是不再输出前端内容；
- 如果模块在 `config.xml` 里定义了 `depends` 依赖，禁用后其它模块可能报 “Module xxx requires module yyy”；
- 想彻底停用，更直接的办法是改 `app/etc/modules/<Vendor>_<Module>.xml` 里的 `<active>false</active>`，或直接删掉这个声明文件。

禁用后务必清一次 Configuration 缓存，否则后台看到的仍然是旧状态。

---

*本文整理于 2016 年，代码基于 Magento 1.x。Magento 1 已于 2020 年 6 月停止官方支持。*