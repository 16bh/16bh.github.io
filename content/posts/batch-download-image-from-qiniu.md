---
title: "七牛测试域名过期后批量下载图片到本地"
date: 2018-10-15T15:24:04+08:00
slug: "batch-download-image-from-qiniu"
categories: ["Software"]
tags: ["Hexo", "七牛"]
ShowToc: true
comments: true
summary: "收到邮件，七牛云的测试域名过期了，之前都是免费试用的，看来七牛是发现太多人在白嫖了 博客的图片都是上传到七牛云的域名的 需要迁移出来"
---

收到邮件，七牛云的测试域名过期了，之前都是免费试用的，看来七牛是发现太多人在白嫖了

博客的图片都是上传到七牛云的域名的

需要迁移出来

<!--more-->

![image-20181015153427041](batch-download-image-from-qiniu/image-20181015153427041.png)



在网上查询了一下，七牛云的网站上是不支持直接下载所有的图片的，需要借助他们的`qshel`l工具来批量下载图片

文档在此：

> https://developer.qiniu.com/kodo/tools/1302/qshell

![image-20181015181253444](batch-download-image-from-qiniu/image-20181015181253444.png)

下载后解压，包含以下文件

```shell
 user@localhost  ~/Downloads/qshell-v2.1.8   ll                                                                                                                                                             18:13:40
total 99824
drwxr-xr-x@   8 jim  staff      256 Oct 15 18:13 .
drwx------+ 102 jim  staff     3264 Oct 15 17:45 ..
-rwxr-xr-x@   1 jim  staff  9119260 Feb  2  2018 qshell-darwin-x64
-rwxr-xr-x@   1 jim  staff  8021196 Feb  4  2018 qshell-linux-arm
-rwxr-xr-x@   1 jim  staff  9215268 Feb  2  2018 qshell-linux-x64
-rwxr-xr-x@   1 jim  staff  7893862 Feb  2  2018 qshell-linux-x86
-rwxr-xr-x@   1 jim  staff  9057792 Feb  2  2018 qshell-windows-x64.exe
-rwxr-xr-x@   1 jim  staff  7790592 Feb  2  2018 qshell-windows-x86.exe
```

我们的系统是mac，所以用其中`qshell-darwin-x64`命令行就可以了，如果是windows系统可以参考上面的文档页面，有详细的操作

1.根据要求将命令行工具需改名称为qshell，并修改权限

```shell
cp qshell-darwin-x64 qshell
chmod +x qshell
```



2. 登录七牛账号，其中AccessKey和SecretKey可以在你的七牛云网站中查到，不赘述

   ```shell
   ./qshell {AccessKey} {SecretKey}
   ```


3. 可以用`buckets`和`domins`命令查看bucket和domin

   ```shell
    user@localhost  ~/Downloads/qshell-v2.1.8   ./qshell buckets                                                                                                                                               17:39:51
   2018/10/15 17:39:53 [I] Load account from ~/.qshell/account.json
   j***u

    user@localhost  ~/Downloads/qshell-v2.1.8   ./qshell domains j***u                                                                                                                                        17:40:09
   2018/10/15 17:40:13 [I] Load account from ~/.qshell/account.json
   ***.bkt.clouddn.com
   ```

   其中，bucket对应的就是我们的存储空间，也即我们需要下载图片的地方

4. 创建爱你下载配置并下载

   我们通过`qdownload`命令来下载，[该命令的详细用法](https://github.com/qiniu/qshell/blob/master/docs/qdownload.md)

   大概的思路就是创建一个下载配置文件`qdisk_down.conf`，然后指定qdownload命令通过这个配置下载就ok了

随便找个地方创建这个文件，编辑如下：



```conf
{
	"dest_dir"	:	"/Users/***/qiniu",
	"bucket"	:	"j***u",
	"cdn_domain"    :      "***.bkt.clouddn.com"
}
```

这里的bucket和cdn_domain就是我们上面查询得到的玩意儿了

dset_dir是你指定下载的目录，其它的用默认配置就ojbk了

最后运行

```shell
qshell qdownload 10 qdisk_down.conf
```



搞定了

![](batch-download-image-from-qiniu/wanmei.jpg)



---

ps，如果用的blog是hexo框架的

那么，把下载的图片文件夹重命名为assets，copy到`16bh.github.io/source/_posts`目录，然后找个编辑器批量替换_posts中所有的图片地址，将七牛的前缀修改为assets就ok啦

## 补充：这篇的结论是"别再把图片放在图床上"

原文解决的是一个非常具体的问题：七牛测试域名过期，博客里的图片全部变成裂图，需要用 qshell 把图片批量拉回本地。

**这件事后来反复发生在很多人身上**，所以更值得写下来的不是 qshell 的命令，而是它暴露出的结构性风险：

**图床 = 一个不受你控制的单点。** 域名、额度、计费策略、服务是否续存，任何一项变化都会让十年前的文章集体失效。这不是操作失误，是把内容资产寄存在别人的规则里。

**今天的做法：图片跟文章放一起。** 本文所在博客已经改成这个模式：

```
content/posts/my-post.md
content/posts/my-post/fig1.png
```

正文写 `![](fig1.png)`，Hugo 会处理成正确的相对地址。GitHub 仓库本身就是图床，**只要仓库在，图片就在**，而且跟着 git 一起有历史、可回滚。

**qshell 那套命令现在仍有参考价值**，但适用场景变成了"一次性把历史图片从图床搬家出来"。搬完之后就不需要它了。

*本文整理于 2018-10，2026-11 补写。原文的搬家过程保留；补充的是"如何不再需要搬家"。*
