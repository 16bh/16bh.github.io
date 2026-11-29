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

## 补充：NTFS 挂载这件事，今天的选项

### 1. 先分清是「不认盘」还是「不认文件系统」

原文的报错「无法识别 xx，无法找到原身」（原文如此，应为「原身」的误用，系统实际提示是 `The disk you inserted was not readable by this computer`）有两种成因，处理完全不同：

- **分区表有问题**：`磁盘工具 → 急救` 修不了的话，基本是盘坏了，换线换口再试。
- **分区表正常、只是 NTFS**：macOS **只读挂载**，能看见文件但写不进去。这才是原文说的场景。

判断方法：

```shell
diskutil list            # 看盘有没有被识别、文件系统类型
mount | grep ntfs        # 看是否已只读挂载
```

### 2. 写 NTFS 的老方案：不推荐了

原文提到的 **Paragon NTFS / Tuxera** 今天仍在卖，但要注意：

- **macOS 的「安全启动」和系统扩展机制**在近几个大版本多次收紧，这类内核扩展（kext）需要用户到「隐私与安全性」手动放行，升级系统后**可能失效**。
- 商业授权按设备计费，换机要重新处理。

### 3. 更实际的三个选择

| 需求 | 建议 |
|---|---|
| 只是**拷出**文件 | 什么都不装，macOS 原生只读挂载就够用，直接复制 |
| 频繁**双向**读写 | 用 **ExFAT** 重新格式化（macOS/Windows 都原生支持，且无 4GB 单文件限制） |
| 必须保持 NTFS | 用 **`ntfs-3g`（+ macFUSE）**，免费但稳定性一般；或把盘接到 Windows 机器/虚拟机里写 |

### 4. 一条优先级提醒

**「为了让 Mac 能用，就把硬盘重格成 ExFAT」这个操作会清空数据。** 如果盘里是唯一备份，先找台 Windows 把数据拷出来，再格式化。这一步在任何教程里都容易被跳过，代价却最大。

*本文整理于 2018 年，2026 年 11 月补充。*
