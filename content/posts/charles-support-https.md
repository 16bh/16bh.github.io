---
title: "charles支持https"
date: 2018-03-02T18:19:52+08:00
slug: "charles-support-https"
categories: ["工具"]
tags: ["Debugging", "Network"]
ShowToc: true
comments: true
summary: "安装好charles之后，设置以支持https抓包。 Proxy/SSL Proxying Settings 将Host和Port都设置为*，就可以抓取所有的https请求 Help/SSL Proxying/Insta"
---

安装好charles之后，设置以支持https抓包。



<!--more-->

## 第一步  设置ssl proxying

`Proxy/SSL Proxying Settings`

![20180302151998614257750.png](charles-support-https/20180302151998614257750.png)

将Host和Port都设置为*，就可以抓取所有的https请求

![20180306152030640030250.png](charles-support-https/20180306152030640030250.png)

## 第二步 安装证书

`Help/SSL Proxying/Install Charles Root Certificate`

点击后，会安装到钥匙串中

![20180302151998634953062.png](charles-support-https/20180302151998634953062.png)

在所有项目中搜索`charles`，选中证书，双击打开，将信任设置为“始终信任”



如果不安装证书，访问https网站时会报错“您的连不是私密连接”

![20180302151998591661934.png](charles-support-https/20180302151998591661934.png)

## 手机抓包

设置wifi的代理并访问[chls.pro/ssl](chls.pro/ssl)下载证书到手机上即可

> tips:在安卓模拟器上也可以抓包

## 补充：抓 HTTPS 在今天的几个新门槛

原文的两步（开 SSL Proxying、装根证书）原理完全正确，且今天依然有效。真正变的是**「装了证书也不一定抓得到」**。

### 1. 把 Host 和 Port 都设成 `*` 的副作用

原文这句是图省事的最佳实践，但要清楚代价：**所有 HTTPS 流量都会被解密并重新签名**，包括你的网银、公司内网系统。因此：

- 抓完立刻关掉 SSL Proxying，不要长期挂着。
- 只想抓某个站点时，Host 填具体域名（如 `api.example.com`）更安全。

### 2. 手机端的证书信任分两层

这是最容易卡住的地方：**下载了证书 ≠ 信任了证书**。

- **iOS**：设置 → 通用 → VPN与设备管理 → 安装描述文件；**之后还要**去 设置 → 通用 → 关于本机 → 证书信任设置，打开「对根证书启用完全信任」。少了第二步，浏览器里的所有 HTTPS 都会报错。
- **Android 7+**：App 默认**只信任系统证书**，用户手动装的证书对大部分 App 无效。要抓 App 流量，需要 root 后把证书装到系统证书分区，或者用带 `networkSecurityConfig` 的 debug 包。

### 3. 证书固定（SSL Pinning）

即便证书信任做对了，越来越多 App 内置了证书固定：**它只认服务端那本证书的指纹**，看到 Charles 的中间人证书就直接断连。表现是「Charles 里这个域名一条记录都没有」，而不是报错——这一点很容易误判为「没抓到」。

### 4. 抓包工具里的替代品

- **Proxyman**：macOS 原生，交互更现代，免费版够日常用。
- **mitmproxy**：命令行 + 脚本化，适合需要批量改写响应体的场景。

Charles 的界面这些年变化不大，本文的菜单路径基本还能对上。

*本文整理于 2018 年，2026 年 11 月补充。*
