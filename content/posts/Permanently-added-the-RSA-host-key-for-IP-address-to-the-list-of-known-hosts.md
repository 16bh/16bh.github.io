---
title: "Permanently added the RSA host key for IP address to the list of known hosts"
date: 2017-07-26T18:27:02+08:00
categories: ["It"]
tags: ["Hexo", "Git", "SSH"]
ShowToc: true
comments: true
summary: "将Hexo项目托管到Coding.net后，使用hexo g -d提交代码后报下面的Warning Permanently added the RSA host key for IP address '123.59.85"
slug: "permanently-added-the-rsa-host-key-for-ip-address-to-the-list-of-known-hosts"
---

<img src="Permanently-added-the-RSA-host-key-for-IP-address-to-the-list-of-known-hosts/20170726150106524593664.png" width="492" height="297"/>

将Hexo项目托管到Coding.net后，使用`hexo g -d`提交代码后报下面的Warning

> Permanently added the RSA host key for IP address '123.59.85.105' to the list of known hosts.


<!--more-->

`123.59.85.105`为域名`coding.net`的ip地址

猜测可能的原因是hexo命令deploy时不会检查`~/.ssh/known_hosts`文件

编辑config文件 `~/.ssh/config`:


```config
Host coding.net
      HostName 123.59.85.105
      IdentityFile {path_to_private_key}
      User {user_name}
```

此时提交就没有warning了

## 补充：这条 Warning 到底是什么

原文把 `Permanently added the RSA host key ... to the list of known hosts` 当成错误处理，其实它是**警告，不是错误**——意思是「我第一次见到这台主机，已经把它的指纹记下来了」。`hexo g -d` 的失败另有原因。

### 1. 消息本身的含义

SSH 首次连接一个主机时，会询问你「是否信任」，非交互场景（脚本、Git）无法询问，于是默认信任并把公钥写入 `~/.ssh/known_hosts`，同时打印这行提示。**这是预期行为**，不影响推送。

### 2. 原文的「修复」其实没解决问题

原文在 `~/.ssh/config` 里写死：

```
Host coding.net
      HostName 123.59.85.105
```

把域名绑到**某个具体 IP** 是反模式：

- 服务商一换 IP，配置就失效；
- 更危险的是，它**绕过了 DNS**，等于你放弃了对「连的是不是正确服务器」的校验。

真正的隐式问题是：**为什么 Git 要问你密码 / 为什么推送失败**。常见原因是私钥没被正确指定，而不是 known_hosts。

### 3. 今天的正确做法

```shell
# 看第一次连接到底连到了哪台机器
ssh -T git@github.com -v 2>&1 | grep "Server host key"

# 如果出现 REMOTE HOST IDENTIFICATION HAS CHANGED，说明主机指纹变了
# 先确认是不是自己换服务器/服务商换 IP，不要盲目删 known_hosts
ssh-keygen -R <host>
```

**「主机密钥已改变」是唯一需要认真对待的告警**，它可能是中间人攻击的信号。而「Permanently added」恰恰相反，是新主机的正常记录。

### 4. 顺带一提

原文场景里的 Coding.net 早已退出主流，Hexo 的部署对象今天多半是 GitHub Actions 或对象存储。这条警告在 `git clone`、`rsync`、`rsync over ssh` 里依然会见到——**看到它不用慌**。

*本文整理于 2017 年，2026 年 11 月补充。*
