---
title: "通过Fiddler工具进行接口代理-改变线上网页的显示结果"
date: 2016-01-18T22:16:53+08:00
slug: "use-fiddler-to-change-website-cotent"
categories: ["Software"]
tags: ["Fiddler"]
summary: "Fiddler是抓取请求的工具的一种，类似的还有Charles等，使用Fidder之前应先关闭其他的代理工具 需求如下： 网站前端和服务端配合开发了一个页面，会调取接口A的数据并在页面上呈现，现在由于业务要求需要开发新的"
---

>Fiddler是抓取请求的工具的一种，类似的还有Charles等，使用Fidder之前应先关闭其他的代理工具

>需求如下：

>网站前端和服务端配合开发了一个页面，会调取接口A的数据并在页面上呈现，现在由于业务要求需要开发新的接口B，在原有的前端逻辑下正常展示。那么，在开发的过程中，在没有前端配合的情况下，服务端如何让这个页面调取B的接口并呈现呢？

解决方案是这样：

以去哪儿的某款产品为例：http://szgq1.package.qunar.com/user/id=187688454&abt=a#tf=tejiaqunar

用chrome打开该链接，打开开发者工具，依次选择`Network -XHR`可以看到页面调用的服务端的接口列表

<!--more-->

<img src="use-fiddler-to-change-website-cotent/1467901134036.png" width="513"/>

以`getBottomRecommend`接口为例，

<img src="use-fiddler-to-change-website-cotent/1467901156887.png" width="162"/>

右击该接口地址并在新的页面中打开，会显示该接口的出入参。

接口的请求地址：`http://szgq1.package.qunar.com/user/recommend/getBottomRecommend.json?pId=187688454`

入参是产品id`pId=187688454`

出参是推荐的产品的list数组：
<img src="use-fiddler-to-change-website-cotent/1467901371905.png" width="938"/>

出参的显示结果如下图所示：
<img src="use-fiddler-to-change-website-cotent/1467901384409.png" width="387"/>
假设，我们本地开发了一个新的产品推荐接口，接口地址为`user/recommend/newGetBottomRecommend.json`

在网站前端修改接口地址并上线之前（有时候，情况更加复杂，我们进行的app服务端的开发，为app的某个页面提供接口，在app修改接口地址并打包给我们之前，我们只能通过观察数据的结构来想象展示的效果，而一般情况下pc或M站上是有这样的页面提供给我们测试使用的），我们本地开发的时候需要在原有的界面显示新接口返回的数据



打开`Fiddler`软件，刷新刚才的产品详情页，此时在fiddler窗口中会抓取所有的请求

<img src="use-fiddler-to-change-website-cotent/1467901413278.png" width="510"/>
A区域中显示了页面在刷新后发起的所有的请求，我们在其中找到我们要修改的请求

1、在右侧的区域里选择AutoResponder添加代理

2、勾选这三项

3、Add rule添加代理

4、在4中输入原有的接口地址　　http://szgq1.package.qunar.com/user/recommend/getBottomRecommend.json?pId=187688454

5、在5中输入现在代理的接口地址，我们先选择自带的404_Plain.dat试一试，理论上调用这一接口会报404错误（查找不到文件）

6、保存操作，刷新接口请求发现接口返回值是
<img src="use-fiddler-to-change-website-cotent/1467901456863.png" width="453"/>


此时，页面中产品推荐模块的展示结果为：

<img src="use-fiddler-to-change-website-cotent/1467901448188.png" width="401"/>

可见，此时，该模块对应的线上接口调的是我们代理的404的新接口。

7、我们也可以用json文件来代替接口的请求，比如我们将原有的json文件复制下来，进行修改

``` json
{"ret":true,"data":{"group":[{"min_price":0,"count":1024,"short_arr":"我家+","arr":"日本,大阪,京都","departure":"博客园","takeoff_date":"今天","url":"/search/group-a-a-%E4%B8%8A%E6%B5%B7-----%E6%97%A5%E6%9C%AC-4812----20160127-10758"}]}}
```

保存为`newReturn.json`,并在新接口请求的位置选择这个文件

<img src="use-fiddler-to-change-website-cotent/1467901518516.png" width="329"/>

此时，接口的请求结果为我们输入的内容：
<img src="use-fiddler-to-change-website-cotent/1467901532561.png" width="806"/>
页面的显示结果为：
<img src="use-fiddler-to-change-website-cotent/1467901544378.png" width="385"/>

## 补充：Fiddler 现在只有 Windows 版

原文讲的是用 Fiddler 的 AutoResponder 改页面内容做调试。这条思路今天依然有用，但有两点变化：

**1. Fiddler 从 4.x 之后只出 Windows 版**，Mac 上要用 Fiddler Everywhere（商业授权，个人免费版功能受限）。Mac 上更常见的替代是 **Charles**（本站有单独一篇）或者 **Proxyman**。

**2. 更推荐的做法是用浏览器自带的覆盖功能。** Chrome/Edge 的 DevTools 里有：

- `Sources → Overrides`：把线上文件映射到本地副本，改完刷新即生效，**不用装代理**。
- `Network → 右键请求 → Override content`：单次请求的响应改写。

代理工具改内容的优势是**能覆盖 App 和终端的请求**，浏览器覆盖只能覆盖浏览器自己发的。所以选哪个取决于调试对象，而不是工具强弱。

**3. AutoResponder 的规则要写 `regex:` 前缀**才能用正则匹配，否则是前缀匹配。这个细节原文没写，踩过的人不少。

*本文整理于 2017 年，2026 年 11 月补写。*

## 补充：今天做同一件事，有更轻的办法

原文的核心诉求非常典型：**前端还没换接口，服务端想让页面先读新接口的数据**。Fiddler 的 AutoResponder 是当时的答案，思路是对的，只是工具变了。

### 1. Fiddler 的现状

- Fiddler Classic 的 Windows 版仍在维护，但官方重心已转向 **Fiddler Everywhere**（跨平台，收费）。
- macOS/Linux 上更常用 **Charles** 或 **Proxyman**，AutoResponder 的等价功能在 Charles 里叫 **Map Local / Map Remote**：
  - **Map Remote**：把 A 接口的请求转发到 B 接口（对应原文把旧接口代理到新接口）。
  - **Map Local**：让某个 URL 直接返回本地文件（对应原文用 `newReturn.json` 替换响应）。

### 2. 现在更常见的三种做法

| 做法 | 适用场景 | 说明 |
|---|---|---|
| 浏览器扩展（如 ModHeader、Requestly） | 只改请求头/重定向某个接口 | 只在浏览器内生效，不污染系统代理 |
| Chrome DevTools 的 **Local Overrides** | 改响应体、调静态资源 | 内置，无需装工具，改动可持久化 |
| Mock 平台 / 本地 DNS | 团队协作、需要多人共用同一份假数据 | 数据集中管理，但配置成本高 |

如果是自己一个人调试，**DevTools 的 Local Overrides 通常最快**：Network 面板右键请求 → `Override content`，改完刷新就能看到页面用你改过的数据。

### 3. 原文里仍然值得保留的一点

原文选的是「先代理到 404，确认页面确实走了新接口」，这个**先验证链路再改数据**的顺序非常好，能避免「改半天数据，结果请求根本没被代理」这种白忙。

但要注意：今天很多站点有 **Service Worker 或 HTTP/2 缓存**，改完数据页面不变是常见的，强制刷新（`Cmd+Shift+R`）或禁用缓存再试。

*本文整理于 2016 年，2026 年 11 月补充。*
