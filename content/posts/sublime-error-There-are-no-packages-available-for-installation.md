---
title: "sublime报错There are no packages available for installation"
date: 2017-04-11T14:20:42+08:00
categories: ["Software"]
tags: ["Sublime"]
comments: true
summary: "There are no packages available for installation报错可能只是你自己网络有问题"
slug: "sublime-error-there-are-no-packages-available-for-installation"
---

`There are no packages available for installation`报错可能只是你自己网络有问题


<!--more-->

![20170411149189167643657.png](sublime-error-There-are-no-packages-available-for-installation/20170411149189167643657.png)

>Package Control

There are no packages available for installation

Please see https://packagecontrol.io/docs/troubleshooting for help
>


网上的解决方案：
- IPV6,修改hosts
- json
- 重装

后来发现只是网络问题，只要使用科学上网法就可以解决了
![20170411149189200069709.png](sublime-error-There-are-no-packages-available-for-installation/20170411149189200069709.png)

如上图，开始使用的是自动代理模式，可能没有应用到sublime，设置成全局代理就ok了
