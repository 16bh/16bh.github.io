---
title: "magento后台汉化"
date: 2016-07-11T15:28:42+08:00
slug: "magento-locale"
categories: ["Magento"]
tags: ["Magento"]
summary: "通过安装中文语言包扩展的方法进行后台汉化 System>Magento Connect>Magento Connect Manager进入扩展安装界面 填写中文语言包key：http://connect20.magent"
---

通过安装中文语言包扩展的方法进行后台汉化

<!--more-->

`System`>`Magento Connect`>`Magento Connect Manager`进入扩展安装界面

填写中文语言包key：`http://connect20.magentocommerce.com/community/Mage_Locale_zh_CN`,依次点击`install`>`Proceed`

![](magento-locale/1468222130207.png)

安装完成后，返回`magento`后台，左下角`Interface Locale`选择`中文（中国）`

![](magento-locale/1468222693785.png)

最终效果：

![](magento-locale/1468222311724.png)

## 补充：Magento Connect 已经关停

`connect20.magentocommerce.com` 是 Magento 官方的扩展市场地址，**2020 年前后已随 Magento 1 一起停止服务**，原文里的安装路径今天走不通了。

如果还要在本地跑这套环境，中文语言包的替代办法：

1. 找社区留存的语言包仓库（GitHub 上仍有 `Mage_Locale_zh_CN` 的镜像），把 `app/locale/zh_CN` 目录放到项目里；
2. 或者手工改 `app/locale/zh_CN/Mage_Adminhtml.csv`——每行形如 `"Account","账户"`，改完清一次缓存即可。

切换语言的入口在后台左下角的 `Interface Locale` 下拉框，这个入口到今天仍然存在。

---

*本文整理于 2016 年，代码基于 Magento 1.x；文中引用的扩展市场地址已失效。*