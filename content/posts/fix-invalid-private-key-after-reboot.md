---
title: "解决重启后私钥失效的问题"
date: 2017-07-07T16:26:09+08:00
slug: "fix-invalid-private-key-after-reboot"
categories: ["It"]
tags: ["Git"]
ShowToc: true
comments: true
summary: "通过ssh-add的方式添加私钥后，重启后会导致私钥无效，需要重新添加 原因是ssh-add的方法是将private key加入到ssh-agent中，而ssh-agent是用来临时存储私钥的session服务 整理了一"
---

通过ssh-add的方式添加私钥后，重启后会导致私钥无效，需要重新添加

原因是ssh-add的方法是将private key加入到ssh-agent中，而ssh-agent是用来临时存储私钥的session服务

整理了一下解决方法



<!--more-->


## 设置脚本自动添加私钥

现在解决之前遇到的重启后私钥失效的问题

使用mac自带的`Automator`工具

新建一个应用程序
![20170707149941570858169.png](fix-invalid-private-key-after-reboot/20170707149941570858169.png)


选择`运行shell脚本`

![20170707149941566797740.png](fix-invalid-private-key-after-reboot/20170707149941566797740.png)

在脚本中添加如下命令

```
ssh-add id_rsa.gitlab
ssh-add id_rsa.github
```

保存，命名为`ssh-add private keys`，会生成一个app，设置开机启动该app即可


## 永久添加私钥

> 原文见 [Mac 上 ssh-add 永久将私钥添加到 Keychain](http://www.icodeyou.com/2016/01/17/ssh-add-mac/)

如果不想使用下面的脚本,可以用下面的命令添加私钥

ssh-agent 是一个用于存储私钥的临时性的 session 服务
将私钥存储在Keychain中就可以永久使用了

```
ssh -add -K id_rsa.github
```


>github关于ssh的说明：https://help.github.com/articles/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent/

## 补充：macOS 上让私钥不再失效的正确姿势

原文的两种办法都能用，但**都有明显的坑**。

### 1. `ssh-add -K` 已经废弃

原文最后的 `ssh -add -K id_rsa.github` 有两个问题：

- **拼写错误**：`ssh-add` 中间是连字符，不是 `ssh -add`。
- **`-K` 在 macOS 12 Monterey 起被移除**，取而代之的是 `--apple-use-keychain`，或者干脆写进 `~/.ssh/config`：

```sshconfig
Host *
    AddKeysToAgent yes
    UseKeychain yes
```

配完之后，第一次 `ssh-add --apple-use-keychain ~/.ssh/id_ed25519` 存进钥匙串，**之后重启自动可用**，不需要任何开机脚本。

### 2. Automator 开机启动这个方案

原文的 Automator 方案能用，但有两个隐患：

- 它**不会等到 Keychain 解锁**，可能在系统还没解锁钥匙串时就执行，导致静默失败。
- 每次开机弹一个 app，体验很干扰。

如果一定要脚本化，用 `launchd` 并设置 `RunAtLoad` + 依赖登录会话，比 Automator app 可靠。

### 3. 一个更根本的排查顺序

「重启后私钥失效」的原因其实有三种，原文只覆盖了第一种：

| 现象 | 原因 |
|---|---|
| 重启后要重新输密码 | 私钥没进 Keychain（原文场景） |
| 重启后仍要输密码，且提示 `Permission denied` | `~/.ssh` 或 `authorized_keys` 权限不对 |
| 只有某个域名失效 | 该域名的 `Host` 段没写 `IdentityFile`，ssh 用了第一把默认密钥 |

先分清是哪一种，再改配置，能少走很多弯路。

*本文整理于 2017 年，2026 年 11 月补充。*
