---
title: "mac电脑上同时使用多个git平台"
date: 2017-07-07T16:05:48+08:00
slug: "how-to-use-github-and-gitlab-same-time"
categories: ["Software"]
tags: ["Git"]
ShowToc: true
comments: true
summary: "用ssh的方式使用git平台的时候，需要先预先生成秘钥，在git平台设置了公钥，才可以使用 我们可以同时使用了多个git平台，如github和gitlab 只需要为他们生成不同的秘钥就可以了"
---

用ssh的方式使用git平台的时候，需要先预先生成秘钥，在git平台设置了公钥，才可以使用

我们可以同时使用了多个git平台，如github和gitlab

只需要为他们生成不同的秘钥就可以了


<!--more-->

## 生成秘钥，指定秘钥的名称

```
//生成gitlab的秘钥
ssh-keygen -t rsa -f ~/.ssh/id_rsa.gitlab -C "test_aaa@126.com"


//生成github的秘钥
ssh-keygen -t rsa -f ~/.ssh/id_rsa.github -C "test_bbb@126.com"
```

执行完上述的操作的时候，在`~/.ssh`目录就可以看到如下的4个文件

```
id_rsa.gitlab        gitlab的私钥
id_rsa.gitlab.pub    gitlab的公钥
id_rsa.github        github的私钥
id_rsa.github.pub    github的公钥
```


## 将私钥添加到 ssh-agent 中
```
ssh-add id_rsa.gitlab
ssh-add id_rsa.github
```
这种添加是临时性的，重启之后需要再次添加，解决方法见[解决重启后私钥失效的问题](/2017/07/07/fix-invalid-private-key-after-reboot/)

## 将公钥添加到git平台中

以github为例，在`Personal settings/SSH and GPG keys`中就可以添加`ssh key`了，如下图所示

![20170707149941538098409.png](how-to-use-github-and-gitlab-same-time/20170707149941538098409.png)


## 测试ssh

执行下面的命令测试ssh

```
ssh -T git@github.com
```

若出现类似下面的提示，说明ssh可用

![201707071499415537639.png](how-to-use-github-and-gitlab-same-time/201707071499415537639.png)

然后就可以使用ssh的方式使用git平台了

## 补充：`Include` 配置已经换了位置

原文的做法是修改 `~/.ssh/config`，加上：

```
Host github.com
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_rsa_github
```

这套写法现在依然有效，是主流做法。补充三点：

**1. 生成密钥时建议直接用有意义的名字并加注释。**

```bash
ssh-keygen -t ed25519 -C "github-16bh" -f ~/.ssh/id_ed25519_github
ssh-keygen -t ed25519 -C "gitlab-work" -f ~/.ssh/id_ed25519_gitlab
```

`ed25519` 比原文用的 `rsa` 更短更快，OpenSSH 从 6.5 起支持，现在没有兼容性顾虑。

**2. 两个平台加 `Host` 别名更稳。** 如果公司 GitLab 的域名和公网不同，可以直接：

```
Host github.com
  IdentityFile ~/.ssh/id_ed25519_github
  IdentitiesOnly yes

Host gitlab.example.com
  IdentityFile ~/.ssh/id_ed25519_gitlab
  IdentitiesOnly yes
```

`IdentitiesOnly yes` 是关键：不加的话 SSH 会把所有密钥依次递交给服务器，`MaxAuthTries` 超限就会报 `Too many authentication failures`。

**3. 验证密钥有没有被正确选中**，用 `-v` 看握手过程：

```bash
ssh -Tv git@github.com 2>&1 | grep -E "Offering|Server accepts"
```

*本文整理于 2018 年，2026 年 11 月补写。多密钥共存的核心机制没变，补充了 `IdentitiesOnly` 这个容易漏的开关。*
