---
title: "Docker BuildKit 缓存如何写满根盘，并让 Nginx 返回 500"
date: 2026-07-28T10:00:00+08:00
slug: "docker-buildkit-root-disk"
categories: ["写作"]
tags: ["Docker", "BuildKit", "Nginx", "SRE"]
summary: "一次请求没有进入后端的 500 故障，以及 BuildKit 缓存、磁盘容量和代理临时文件之间的因果链。"
ShowToc: true
comments: false
mermaid: true
---

一个自托管应用突然无法保存较大的配置，请求返回空的 HTTP 500。后端健康检查正常，业务日志里也找不到对应请求。

真正返回 500 的是反向代理。宿主机根盘已经写满，Nginx 无法把请求体写入临时文件，请求因此没有转发到后端。占用根盘的大头不是业务数据，而是长期没有回收的 Docker BuildKit 缓存。

{{< mermaid >}}
flowchart TD
    A[反复执行源码构建] --> B[BuildKit 缓存持续累积]
    B --> C[根盘空间耗尽]
    C --> D[Nginx 无法写请求体临时文件]
    D --> E[代理层直接返回 500]
    E --> F[后端没有请求日志]
{{< /mermaid >}}

## 证据链怎么建立

这次故障有四个关键证据。

第一，Nginx error log 明确出现 `No space left on device`，失败点是请求体临时文件的 `pwrite()`。随后 access log 自身也因为磁盘无空间而写入失败。

第二，`df -h` 显示根盘没有可用空间，而挂载在其他位置的数据盘仍然很空。Docker 的默认 data root 位于根盘，因此空闲数据盘不会自动缓解问题。

第三，后端在同一时间段没有对应的请求和 5xx。结合空错误体，可以判断响应产生在代理层。

第四，`docker system df` 显示 BuildKit 缓存占据了根盘中的主要增量，而且大部分可回收。清理未使用缓存后，磁盘空间立即恢复，请求也重新可用。

## 为什么停止容器没有用

BuildKit 缓存和容器不是同一类资源。停止一个旧服务，只会改变容器状态，不会自动删除它曾经产生的构建缓存。

多个项目如果共用同一个 builder，缓存也未必带有清晰的项目标签。归因需要结合构建历史、时间和缓存条目判断，不能仅凭 Compose project name 得出结论。

多阶段构建会留下依赖下载、编译产物和文件系统快照。成功构建会产生缓存，失败构建同样会。自动化如果在确定性错误上持续重试，缓存增长会更快。

## 应急恢复和长期治理要分开

事故现场可以先清理未使用的构建缓存：

```bash
docker builder prune -f
```

这个动作会让后续首次构建变慢，但不会删除运行中的容器和业务卷。执行前仍应确认当前没有依赖相关缓存的活跃构建。

应急清理只解决当前空间不足。长期方案需要给缓存设置边界，并把空间检查放进构建流程。较新的 Buildx 版本支持按最大缓存、最小空闲空间和保留空间执行回收。下面使用占位值，实际阈值应根据磁盘容量、构建频率和冷构建成本计算：

```bash
docker buildx prune --force \
  --max-used-space <cache-limit> \
  --min-free-space <minimum-free-space> \
  --reserved-space <reserved-cache>
```

执行前还要通过 `docker buildx prune --help` 确认当前版本支持这些参数。

一个更可靠的更新流程包含三道保护：

1. 构建前检查根盘空闲空间，低于预警线时先执行 GC。
2. GC 后再次检查，仍低于硬门槛就停止构建。
3. 使用退出清理逻辑，让成功和失败构建都执行一次受限 GC。

GC 失败不能掩盖原始构建错误。空间低于硬门槛时则必须失败关闭，避免在磁盘接近耗尽时继续写入。

## 还要监控什么

磁盘使用率只是一个结果指标。至少还应观察：

- 根盘可用字节和 inode。
- Docker data root 总占用。
- Build cache 总量与可回收量。
- Nginx 的 `pwrite()`、`write()` 和 errno 28。
- 容器 JSON 日志大小及轮转状态。

出现 `No space left on device` 时，同时执行 `df -h` 和 `df -ih`。块空间和 inode 耗尽都会产生相似错误。

这次故障也说明，HTTP 500 不一定来自应用。后端没有请求日志时，应该沿着客户端、CDN、代理、应用和存储逐层寻找最早出现异常的地方，而不是立即修改业务代码。
