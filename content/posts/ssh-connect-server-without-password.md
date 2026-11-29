---
title: "ssh连接服务器更简单一点"
date: 2017-07-07T15:50:02+08:00
slug: "ssh-connect-server-without-password"
categories: ["工具"]
tags: ["Git", "Network"]
comments: true
summary: "用ssh连接服务器，通常是下面这样的 然后按提示输入密码就连上了 其实，可以更简单一点，我们不需要输入用户名，不需要输入服务器ip地址，甚至不需要输入密码！"
ShowToc: true
---

用ssh连接服务器，通常是下面这样的

```
ssh user@127.0.0.1
```
然后按提示输入密码就连上了

其实，可以更简单一点，我们不需要输入用户名，不需要输入服务器ip地址，甚至不需要输入密码！

<!--more-->

## 简化1：不需要输入用户名和host
那么多的服务器，每个服务器登录的用户名和host还不一样 谁记的住呀

直接修改你本地的`.ssh/config`文件（没有就新建一个）

编辑如下：

```config
 Host test
      HostName 172.0.0.1
      User user
```
然后就可以用

```shell
ssh test
```
来连接服务器了，但是还是要输入密码的


## 简化2： 不需要输入密码

先生成秘钥

```shell
ssh-keygen -t rsa
```

过程中会提示你输入密语，密语可以为空，按确认就好（安全性降低了，但可以避免以后一直询问你密语）

这样在你的`.ssh`目录下就应该生成了下面两个文件

```shell
id_rsa  私有秘钥(私钥)
id_rsa.pub  公有秘钥(公钥)
```

用`scp`命令将生成的公钥copy到服务器，为了防止文件名重复改个名字

```shell
scp ~/.ssh/id_rsa.pub user@172.0.0.1:~/.ssh/unique_id_rsa.pub
```
按提示输入密码（以后就不用输了）

最后，登录服务器,进入`~/.ssh`目录

应该能看到下面两个文件

```shell
authorized_keys 存储了很多公钥的文件
unique_id_rsa.pub 我们刚才copy过来的
```

执行下面的操作

```shell
//将我们的公钥加入到文件的末尾
cat unique_id_rsa.pub >> authorized_keys
//然后删除无用的公钥
rm unique_id_rsa.pub
```

退出服务器

执行
```shell
ssh test
```
就可以直连服务器啦

注意一点:

- 生成的一定要是默认的秘钥名（id_rsa），如果生成秘钥的时候你指定了其他的名字如 `id_rsa.different`,那么连接服务器的时候就要用下面的命令

```shell
ssh -i id_rsa.different test
```

enjoy it

## 补充：免密登录的现代写法

原文的原理完全正确：**用公钥换掉密码**。但它用的是 `rsa` 算法，且缺少几个关键细节。

### 1. 算法建议换掉

```shell
ssh-keygen -t ed25519 -C "your-comment"
```

ed25519 比 RSA 更短更安全，OpenSSH 8.8 之后**默认已禁用 sha-1 的 RSA 签名**，老 RSA 密钥在部分新服务器上会被拒。如果是老机器的兼容考虑，用 `-t rsa -b 4096`。

### 2. 不用 scp + cat 拼对接

原文的做法是 `scp` 公钥过去，再 `cat >> authorized_keys`，多了一步。用官方的一行命令即可：

```shell
ssh-copy-id -i ~/.ssh/id_ed25519.pub test
```

它做的事和原文一样：把公钥追加到服务器 `~/.ssh/authorized_keys`。注意是**追加（`>>`）不是覆盖（`>`）**——原文这里写对了，覆盖会把已有的其它公钥全冲掉。

### 3. 权限不对等于没配

这是免密登录最常见的失败原因，而且报错信息很误导（一直提示输密码）：

```shell
# 服务器端必须满足
chmod 700 ~/.ssh
chmod 600 ~/.ssh/authorized_keys
```

`~` 目录本身也不能对组和其他人有写权限，否则 sshd 会拒绝使用 `authorized_keys`。

### 4. `~/.ssh/config` 可以写得更省事

```sshconfig
Host *
    ServerAliveInterval 60   # 防止长时间无操作被断
    AddKeysToAgent yes
    UseKeychain yes          # macOS 专用：密钥存 Keychain，重启不用再 ssh-add

Host test
    HostName 172.0.0.1
    User user
    IdentityFile ~/.ssh/id_ed25519
```

配了 `IdentityFile` 之后，即使密钥不叫 `id_rsa`，也不用每次都加 `-i`。

### 5. 一个安全提醒

原文建议「密语可以为空」，这在**个人开发机**上问题不大，但如果私钥可能被拷走（备份、同步盘、代码仓库误提交），空密语等于把服务器直接交出去。折中方案是**设置密语 + `UseKeychain yes`**，登录时由系统钥匙串自动解锁，日常几乎无感。

*本文整理于 2017 年，2026 年 11 月补充。*
