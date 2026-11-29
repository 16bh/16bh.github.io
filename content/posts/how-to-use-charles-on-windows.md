---
title: "windows下通过charles和夜神模拟器对安卓app进行抓包"
date: 2015-12-21T22:28:27+08:00
slug: "how-to-use-charles-on-windows"
categories: ["Software"]
tags: ["Charles"]
summary: "通过charles对手机app进行抓包，应该算是客户端、服务端、测试应该掌握的基本技能了。如果你没有一台安卓手机，又想抓取安卓app的请求的话，可以考虑在电脑上安装安卓模拟器，然后通过charles或fiddler进行抓"
---

>通过charles对手机app进行抓包，应该算是客户端、服务端、测试应该掌握的基本技能了。如果你没有一台安卓手机，又想抓取安卓app的请求的话，可以考虑在电脑上安装安卓模拟器，然后通过charles或fiddler进行抓包

介绍在windows系统上通过安卓模拟器和charles进行抓包操作。

<!--more-->

# 准备工作

1. 安装抓包工具charles（或fiddler）

<img src="how-to-use-charles-on-windows/1467901924100.png" width="39"/>

2. 安装安卓模拟器

开始装的是bluestacks，但不支持安装内核低的安卓包，卸载的时候还费了老大的劲，完全卸载可参考http://www.ptbus.com/view/41755/。

后来选择了夜神安卓模拟器，效果很赞，免费软件

<img src="how-to-use-charles-on-windows/1467901958901.png" width="40"/>

# 设置
夜神模拟器安装完成后 点`设置-wlan`
>注意：这里说的设置不是安卓模拟器软件顶端的这个设置

<img src="how-to-use-charles-on-windows/1467902016305.png" width="236"/>
而是在模拟的安卓系统内的设置
<img src="how-to-use-charles-on-windows/1467902040285.png" width="172"/>
选择设置中的wifi
<img src="how-to-use-charles-on-windows/1467902054467.png" width="225"/>
鼠标长按默认的wifi进入修改界面
<img src="how-to-use-charles-on-windows/1467902073787.png" width="204"/>

点修改网络，选择“显示高级选项”，设置网络代理：主机名设置成你电脑的ip，端口填8888，保存
<img src="how-to-use-charles-on-windows/1467902110604.png" width="199"/>
这样，我们就设置好代理了，然后只要启动抓包工具就可以抓包了。

注意：在设置过代理后，只有先打开下面的抓包工具，安卓模拟器才能正常联网。

# 抓包

打开charles，界面如下
<img src="how-to-use-charles-on-windows/1467902137558.png" width="173"/>
A：清空所有请求

B：打开\关闭 获取请求，在不抓包的时候点B关闭获取请求，降低系统负担

C：获取的请求列表



点击选中一个请求后，在右侧可以看到请求的详细数据
<img src="how-to-use-charles-on-windows/1467902151768.png" width="238"/>
overview包含请求的链接

request：请求的入参

response：请求的出参

在respons的最下方可以选择展示的出参的类型：
<img src="how-to-use-charles-on-windows/1467902166891.png" width="148"/>

## 补充：模拟器抓包这件事今天还成立吗

原文的流程（装模拟器 → 系统内设置代理 → 装证书）原理没变，但**每一个环节都出现了新门槛**。

### 1. 安卓模拟器本身

- 夜神模拟器（NoxPlayer）近年在中文区仍可用，但**安装包来源要注意**，官方下载站曾出过被篡改的版本。
- **Android Studio 自带的 AVD 模拟器**是今天更可靠的选择：官方镜像、无捆绑，且可以直接 `adb root`。
- Bluestacks 早已转型做游戏平台，原文提到的「内核低装不上」问题属于历史。

### 2. 系统内设代理这个操作没了

原文是通过「长按 WiFi → 修改网络 → 显示高级选项」设代理。从 Android 9 起，**系统 WiFi 设置不再直接暴露「修改网络」的高级选项**（部分定制 ROM 仍保留）。替代做法：

```shell
# 用 adb 直接设全局代理，比在界面里点更快，且重启后失效（安全）
adb shell settings put global http_proxy 10.0.2.2:8888
# 抓完记得清掉，否则模拟器会完全断网
adb shell settings put global http_proxy :0
```

`10.0.2.2` 是 AVD 里指向宿主机的固定地址，比手抄本机 IP 稳定。

### 3. 证书这关比原文难得多

原文一句「访问 chls.pro/ssl 下载证书到手机上即可」，在 2016 年的 Android 4.x-6.x 上确实够了。今天：

- Android 7+ **App 默认不信任用户证书**，只有浏览器类流量能抓。
- 要抓 App，需要 root 或改包，成本比原文高出很多。
- 原文说的「抓包工具不打开就断网」今天依然成立——这仍然是最常见的「模拟器没网了」原因。

### 4. 一句提醒

抓包时**代理会把明文流量都暴露在 Charles 里**，包括登录态 Cookie。不要在公司网络或公共 WiFi 上长期开着全局代理解密。

*本文整理于 2015 年，2026 年 11 月补充。*
