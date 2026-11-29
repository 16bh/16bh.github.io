---
title: "如何证明一个开源 App 不依赖私有包"
date: 2026-09-04T10:00:00+08:00
slug: "public-build-without-private-dependencies"
categories: ["写作"]
tags: ["Open Source", "SwiftPM", "Reproducible Build", "Supply Chain"]
summary: "从干净环境、依赖图和产物验证三个层面，证明公开仓库能够在没有私有权限时完成构建。"
ShowToc: true
comments: false
---

> 本文原始记录日期：2026-09-04（首次公开构建边界验证日期）；公开版整理于 2026-11-29。

一个仓库公开在 GitHub 上，不代表陌生开发者能够构建它。`Package.swift` 可能引用私有仓库，本机缓存可能掩盖鉴权，CI 也可能通过 deploy key 注入未公开依赖。

我在检查一个 Swift macOS App 时遇到过这种情况。仓库源码公开，默认依赖图却曾经包含一个私有 Package。已有权限的维护者可以正常构建，外部用户在全新环境中会停在依赖解析阶段。

## “本机能编译”不是公开可构建证据

开发机通常保存了 Git 凭据、SwiftPM 缓存和本地 Package checkout。一次成功构建只能证明当前电脑具备所需资源，无法证明公开仓库自包含。

公开构建验证需要主动移除这些隐含条件：

1. 从公开远端创建独立临时 worktree 或全新 clone。
2. 清空项目级私有 Package 路径环境变量。
3. 禁止 Git 交互式索取凭据。
4. 清理或隔离依赖缓存。
5. 解析依赖图，再执行正式构建脚本。

```mermaid
flowchart LR
    A[公开仓库] --> B[无凭据的干净环境]
    B --> C[解析依赖图]
    C --> D{是否访问私有源}
    D -->|是| E[公开构建失败]
    D -->|否| F[构建 App]
    F --> G[校验产物与签名]
```

## 私有能力应成为显式可选项

一个可行的 SwiftPM 结构是：默认 target 只依赖公开 Package，并提供仓库内的兼容实现；维护者显式设置本地 Package 路径时，再启用私有能力。

```text
默认公开构建
  App target
    -> PublicCompatibility target
    -> Public third-party packages

内部完整构建
  App target
    -> Private feature package from explicit local path
```

这种设计让缺少私有权限成为受支持的构建模式，而不是依赖解析错误。公开兼容层应该明确说明哪些能力不可用，不能悄悄提供行为不同的空实现。

## 验证依赖图和构建日志

SwiftPM 可以直接显示最终依赖图：

```bash
swift package show-dependencies --disable-keychain
```

输出中应该只出现公开源。构建日志也要检查，确认编译的是仓库内兼容 target，没有从本机其他目录解析私有包。

`Package.resolved` 同样需要审查。它不能保留私有 Git URL，也不能依赖只有维护者能访问的固定提交。

## 产物验证是另一层结论

依赖解析成功后，还要验证 App bundle：

- 二进制架构和最低系统版本是否符合声明。
- `codesign --verify --deep --strict` 是否通过。
- Bundle 版本和功能开关是否与公开构建模式一致。
- App 是否能够启动到最小可用状态。

“可以编译”和“完整功能可用”应该分别说明。公开兼容构建可能不包含手机、手表或远程连接能力，构建报告需要保留这些边界。

## 还要检查 CI 的隐含依赖

仓库本地构建脚本已经改为公开依赖，不代表发布流程也完成迁移。CI 可能继续使用 deploy key 检出私有仓库，旧发布分支也可能停留在迁移前版本。

因此需要分别检查默认分支、发布分支和 Release 对应提交。只有当前公开提交在无凭据环境中完成依赖解析、构建和产物校验，才能把“公开可构建”写进 README。

开源构建边界是一份可重复的验证结果，不是对仓库可见性的推断。干净环境中的失败，往往比维护者电脑上的成功更接近外部用户的真实体验。
