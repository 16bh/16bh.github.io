---
title: "使用mtr工具检测网络"
date: 2017-07-12T17:21:07+08:00
slug: "use-mtr-detect-network-status"
categories: ["Software"]
tags: ["mtr"]
ShowToc: true
comments: true
summary: "mtr集成了traceroute、ping、nslookup功能 >mtr -h #提供帮助命令 >mtr -v #显示mtr的版本信息 >mtr -r #已报告模式显示 >mtr -s #用来指定ping数据包的大小 "
---

mtr集成了traceroute、ping、nslookup功能


<!--more-->


# 安装mtr

```shell
brew install mtr
```

# 使用mtr

```shel
mtr ip/host_name
```

 >mtr -h  #提供帮助命令
 >mtr -v  #显示mtr的版本信息
 >mtr -r  #已报告模式显示
 >mtr -s  #用来指定ping数据包的大小
 >mtr --no-dns  #不对IP地址做域名解析
 >mtr -a  #来设置发送数据包的IP地址 这个对一个主机由多个IP地址是有用的
 >mtr -i  #使用这个参数来设置ICMP返回之间的要求默认是1秒
 >mtr -4  #IPv4
 >mtr -6  #IPv6


# 使用mtr检测域名
 jimxu.me这个域名通过DNSPod分别解析到了16bh.github.io(国外)和jimxu.coding.me(国内)

 对比下托管在国内外的两个Pages服务的网络状态
 ![20170712149986203271598.png](use-mtr-detect-network-status/20170712149986203271598.png)

可见国内网络时托管在coding.net的网站比托管在github的网站有了大幅的提速

## 补充：mtr 的正确用法与常见误读

### 1. macOS 上的 mtr 需要 root

原文只写了 `brew install mtr`，但 macOS 上**不加 sudo 直接 run 会失败**（需要创建 raw socket）：

```shell
sudo mtr -r -c 100 16bh.github.io
```

Homebrew 装的 mtr 二进制在 `$(brew --prefix)/sbin/mtr`，**这个目录默认不在 PATH 里**，所以你会遇到「装完了却 command not found」。加一下：

```shell
echo 'export PATH="$(brew --prefix)/sbin:$PATH"' >> ~/.zshrc
```

### 2. 参数含义补充

原文的 `-s` 写的是「指定 ping 数据包的大小」，准确说是**指定数据包字节数**；`-i` 写的是「ICMP 返回之间的要求默认是 1 秒」，实际是**发包间隔（秒）**，普通用户只能设为 ≥1，root 才能设更小。

对排查真正有用的是这几个：

```shell
mtr -rwc 100 host    # -r 报告模式，-w 宽输出不截断，-c 100 发 100 个包
mtr -n host          # -n 不做 DNS 反解，快很多
mtr -T -P 443 host   # 用 TCP 443 探测，绕过 ICMP 被丢的情况
```

### 3. 怎么读结果

原文用两张截图对比国内外托管速度，但没说怎么读。关键指标：

- **Loss%**：某一跳开始**持续**丢包才说明问题；只在中间某一跳丢、后面恢复正常，通常是路由器限速 ICMP，不代表用户链路有问题。
- **StDev**：波动大说明线路不稳定，比单纯的高延迟更影响体验。
- **从第几跳开始变红**：定位是本地、上游 ISP，还是目标机房。

**一个常见的误读**：最后一跳 100% 丢包但页面能打开，通常是目标服务器只禁 ping 不放行 ICMP——不能据此判断网站挂了。

### 4. 补充一点现状

原文对比的「国内 coding.net vs GitHub Pages」在今天已经不适用：Coding 的 Pages 业务几经变更，而 GitHub Pages 在国内的访问情况也随时间波动较大。这个对比结论**不必作为今天选托管方案的依据**。

*本文整理于 2017 年，2026 年 11 月补充。*
