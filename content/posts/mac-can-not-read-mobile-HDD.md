---
title: "mac无法读取移动硬盘"
date: 2018-02-28T15:19:56+08:00
categories: ["Software"]
tags: ["Mac", "NTFS"]
ShowToc: true
comments: true
summary: "提示 无法识别{你的硬盘名称}，无法找到原身 原因是无法识别ntfs格式的硬盘 解决方案： 1. [下载Paragon NTFS for Mac](https://www.paragon-software.com/hom"
slug: "mac-can-not-read-mobile-hdd"
---

提示

> 无法识别{你的硬盘名称}，无法找到原身

原因是无法识别ntfs格式的硬盘

<!--more-->

解决方案：

1. [下载`Paragon NTFS for Mac`](https://www.paragon-software.com/home/ntfs-mac/)，该软件是收费的，但是有10天的试用期

2. 打开`Paragon NTFS for Mac`

3. 选中你的硬盘，点击`认证`
![20180228151980268888706.png](mac-can-not-read-mobile-HDD/20180228151980268888706.png)

4. 重启mac后生效



也可以使用其它软件，如`Tuxera`

## 补充：这多半是格式问题，不是硬盘坏了

原文说的是 Mac 读不了移动硬盘。绝大多数情况的原因是**文件系统不支持**：

| 格式 | macOS | Windows | 说明 |
|---|---|---|---|
| APFS | 读/写 | 不可读 | 苹果新格式 |
| HFS+ | 读/写 | 需装工具 | 苹果老格式 |
| exFAT | 读/写 | 读/写 | **跨平台首选** |
| NTFS | 只读 | 读/写 | macOS 默认只能读，写入需要第三方驱动 |
| FAT32 | 读/写 | 读/写 | 单文件上限 4GB |

所以"Mac 上能看见文件但拷不进去"，基本就是 NTFS。想看当前磁盘是什么格式：

```bash
diskutil list
diskutil info /Volumes/你的盘名 | grep "File System Personality"
```

另外两个容易混淆的现象：

- **完全看不到盘**：多半是接口或供电问题（尤其在用转接头时），用 `system_profiler SPUSBDataType` 看设备有没有被识别到。
- **看到盘但提示需要初始化**：可能是分区表损坏，**这时候绝对不要点"初始化"**，那会清空磁盘。先换一台机器或者用恢复工具确认。

*本文整理于 2017 年，2026 年 11 月补写。*
