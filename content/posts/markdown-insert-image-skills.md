---
title: "MarkDown插入图片技巧"
date: 2017-04-07T11:39:01+08:00
slug: "markdown-insert-image-skills"
categories: ["Software"]
tags: ["Markdown"]
comments: true
summary: "将图片上传到七牛云，获取图片的链接，粘贴到md文件中： - 通过Alfred的Workflow实现 - 通过U图床或iPic工具实现 - AutoHotkey"
ShowToc: true
---

将图片上传到七牛云，获取图片的链接，粘贴到md文件中：
- 通过Alfred的Workflow实现
- 通过U图床或iPic工具实现
- AutoHotkey

<!--more-->
## Alfred
使用方法：截图或复制图片到剪切板后，按workflow的快捷键，workflow自动上传图片并将图片链接保存在剪贴板中
![20170408149162737051667.png](markdown-insert-image-skills/20170408149162737051667.png)

workflow开发者下载页面：[https://github.com/tiann/markdown-img-upload](https://github.com/tiann/markdown-img-upload)

## U图床/iPic（推荐）
优点：

- 剪切板自动上传
- 拖拽上传，支持gif文件

![20170407149157029132684.gif](markdown-insert-image-skills/20170407149157029132684.gif)




## AutoHotkey
参考下面的文章

- [AutoHotkey&qshell 实现图片自动上传七牛并返回markdown引用](http://jverson.com/2016/08/30/autohotkey-markdown-uploadImage/)



## typora

## 补充：图床这件事今天该怎么做

原文的核心思路是把图片上传到七牛云拿到链接再粘进 Markdown，这个流程依然成立，但**工具的现状变了不少**。

### 七牛免费额度的变化

原文默认“传到七牛再引用”，前提是当年七牛的免费额度足够个人博客用。这个额度历经多次调整，且绑定域名需要备案（中国大陆），新用户再按原文操作会遇到：

- 测试域名只有 30 天有效期，到期图片全部失效（这是最常见的“博客图片全挂”原因）
- 绑定自定义域名需要 ICP 备案，个人博客很难满足

所以在今天的国内环境里，七牛已经不适合作为个人博客的图床起点。

### 更省事的三条路

| 方案 | 适合 | 代价 |
|---|---|---|
| 图片跟文章一起提交到仓库 | 个人博客、Hugo/Jekyll | 仓库体积变大，但链接永远有效 |
| GitHub + jsDelivr CDN | 纯静态站 | 国内访问 jsDelivr 偶有波动 |
| 对象存储（OSS/R2 等）+ 自定义域名 | 流量大 | 要备案或走海外域名 |

**第一条其实是这台博客现在的做法**：Hugo 的页面 bundle 会把 `post-name/图片.png` 和文章 md 放在同一目录，用相对路径引用，推送到 GitHub 后由 Pages 一起托管。不需要任何图床服务，也不会因为图床关停而丢图。代价只是仓库大一些——对纯文本+截图的博客来说完全可接受。

### iPic 与 Alfred workflow 的现状

原文推荐的 iPic 仍在维护，但它绑定的图床服务需要逐个配置密钥，且部分国内图床已停止对新用户开放。Alfred workflow（`tiann/markdown-img-upload`）依赖七牛 SDK，七牛那边不配好就不能用。

两个替代品：

- **PicGo**：跨平台开源，插件式支持各种图床，是最主流的替代
- **命令行 + 对象存储 CLI**：适合写脚本批量处理，比如 `rclone copy` 后拼链接

### 上传前一定要做的一件事

无论用哪个工具，**上传前确认图片里没有敏感信息**：终端截图常带用户名和主机名、数据库客户端截图常带内网 IP、浏览记录截图常带内部系统地址。这类图片一旦传到公开图床，撤回也来不及。发布前逐张看一眼，比事后排查省事得多。

*本文整理于 2017-04。上述补充按当前图床生态与 Hugo 页面 bundle 方式书写。*
