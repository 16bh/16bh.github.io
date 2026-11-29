---
title: "markdown图片链接生成的Alfred脚本微调整"
date: 2016-07-08T12:04:14+08:00
categories: ["Software"]
tags: ["Markdown", "alfred"]
summary: "注意：这是一篇过时的文章，博客的图片上传有更好的实践方式，见此文 github上有个天才作者，开发了一个方便的图片上传实用工具，可以方便、快速地在截图之后通过脚本把图片上传到七牛云然后得到一个图片链接 作者加入的这样的设"
slug: "fix-alfred-markdown-workflow"
---

> 注意：这是一篇过时的文章，博客的图片上传有更好的实践方式，见[此文](/2018/10/15/a-cool-way-to-blog-by-hexo-and-typora/)

github上有个天才作者，开发了一个方便的[图片上传实用工具](https://github.com/tiann/markdown-img-upload)，可以方便、快速地在截图之后通过脚本把图片上传到七牛云然后得到一个图片链接



作者加入的这样的设定：markdwon里面的图片链接不是标准的markdown格式，而是html的img标签；这是因为在retina屏幕下截图的话，如果不做任何处理，在非retina屏幕下面，这个图片会直接扩大两倍，非常粗糙难看；因此，需要保存图片显示大小的信息，保证截图大小和显示大小一致；这里使用mac系统自带的sips工具拿到截图大小，然后直接把宽度放在img标签里面。这样在显示的时候，可以保证是和截图时大小一致。

然而我在使用的时候发现截图带上了尺寸，生成的如下所示的链接之后

```
<img src="/images/images/1467908925897.png" width="120"/>
```

在网页上显示的效果不是很好，图片不点开的话经常看不清楚




<!--more-->

看了一下作者写的`python`脚本，做了一些微小的调整：
1. 去掉了图片的尺寸
2. 将图片的链接改为标准的markdown格式

再次截图并粘贴之后得到的链接就是这样的了：

```
![](/images/images/1467950738418.png)
```

修改之后的脚本代码如下：

``` python
# coding: utf-8
from clipboard import get_paste_img_file
from upload import upload_qiniu
import util
import os
import subprocess
import sys
import time

if not os.path.exists(util.CONFIG_FILE):
    util.generate_config_file()

config = util.read_config()
if not config:
    util.notice('请先设置你的七牛图床信息')
    util.open_with_editor(util.CONFIG_FILE)
    sys.exit(0)

url = '%s/%s' % (config['url'], config['prefix'])

img_file, need_format, format = get_paste_img_file()
if img_file:
    # has image

    # use time to generate a unique upload_file name, we can not use the tmp file name
    upload_name = "%s.%s" % (int(time.time() * 1000), format)
    if need_format:
        #size_str = subprocess.check_output('sips -g pixelWidth %s | tail -n1 | cut -d" " -f4' % img_file.name, shell=True)
        #size = int(size_str.strip()) / 2
         #markdown_url = '<img src="%s/%s"/>' % (url, upload_name)
         markdown_url = '![](%s/%s)' % (url, upload_name)
    else:
        markdown_url = '%s/%s' % (url, upload_name)

    # make it to clipboard
    os.system("echo '%s' | pbcopy" % markdown_url)
    os.system('osascript -e \'tell application "System Events" to keystroke "v" using command down\'')
    upload_file = util.try_compress_png(img_file, format!='gif')
    if not upload_qiniu(upload_file.name, upload_name): util.notice("上传图片到图床失败，请检查网络后重试")
else:
    util.notice("剪切版里没有图片！")
```

## 补充：这篇的思路今天还值得看

原文已经自带了"过时"的提示（文首指向了后来更好的方案），这里补充判断依据，免得以后还要再翻一遍：

**为什么过时。** 它的核心是把截图上传到七牛，脚本拿到外链再拼成 Markdown。七牛的免费额度和测试域名策略几经变化，**"上传即得外链"这条路对个人博客基本不再划算**——图床的稳定性直接决定文章能不能看，一旦域名过期，十年前的文章会集体变成裂图。

**今天更好的做法。** 把文章和图片放在一起，图片跟着博客仓库走：

```
content/posts/my-post.md
content/posts/my-post/fig1.png      # 与文章同名目录
```

Markdown 里写 `![](fig1.png)` 这种相对路径即可，Hugo 会自动处理成页面相对地址。这样**图片和文章的生死绑在一起**，仓库在图片就在。

**Alfred 这个工具本身还是好用的。** 脚本的逻辑（截图 → 上传 → 返回链接 → 粘贴）换个后端仍然成立。如果确实需要一个"截图即得链接"的流程，可以换成自家图床或者 GitHub 仓库 + jsDelivr 这种方案，脚本改一行上传地址就行。

*本文整理于 2016-07，2026-11 补写。原文所说的"过时"是准确的，补充的是为什么过时以及替代方案。*

## 补充：这篇讲的问题，今天已经不用解决了

原文的前提是「用七牛做图床，Alfred 工作流截图上传」。这个组合在今天基本消失了，但**原文里那个判断依然非常准确**：Retina 屏截图插入非 Retina 显示器会被放大两倍，必须带上显示尺寸。

### 1. 七牛图床这条路断了

- 免费额度早已收紧，且**测试域名 30 天后失效**是博客图片集体挂掉的头号原因。
- 域名还要备案，个人博客用七牛已经很不划算。

### 2. 今天的三种图片方案

| 方案 | 适合 | 说明 |
|---|---|---|
| **放在博客仓库里**（本站现在的方式） | 图片不多、不想依赖第三方 | 每个文章一个同名目录，Markdown 里写相对路径。缺点：仓库体积大，clone 慢 |
| **对象存储 + CDN**（OSS/COS/R2） | 图片多、需要加速 | 稳定但要维护密钥，注意别把 AccessKey 提交进仓库 |
| **图床服务**（如 SM.MS、PicGo 配合 GitHub） | 临时插图 | 依赖第三方存续，**不要作为长期唯一备份** |

### 3. 尺寸问题的现代解法

原文用 `sips` 取宽度再塞进 `<img width>`。今天有两个更省事的做法：

- **纯 Markdown + 站点侧统一约束**：CSS 里给文章图片加 `max-width: 100%`，一半 Retina 截图就不难看了。
- **处理后再上传**：截图后用 `sips -Z 1600` 把长边压到 1600px，体积和清晰度平衡得最好。

### 4. 一个仍值得保留的习惯

**截图里不要有敏感信息**。命令行窗口的截图中常带用户名、内网地址、token——本站在 2026 年做全站脱敏时，就从旧文章里清理出过一批这类内容。上传前看一眼，比事后补救省事。

*本文整理于 2016 年，2026 年 11 月补充。*
