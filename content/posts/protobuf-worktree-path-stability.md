---
title: "为什么相同的 Proto 会生成大段无意义 Diff"
date: 2026-09-21T10:00:00+08:00
slug: "protobuf-worktree-path-stability"
categories: ["写作"]
tags: ["Protobuf", "Git Worktree", "Code Generation", "Go"]
summary: "Git worktree 中 proto_path 顺序改变 source identity，进而制造描述符和变量名噪声的原因与修复方法。"
ShowToc: true
comments: false
---

> 本文原始记录日期：2026-09-21（Worktree 代码生成问题验证日期）；公开版整理于 2026-11-29。

在一个 Git worktree 中新增了一个 Proto 字段，重新生成 Go 文件后，diff 却显示描述符、变量名和大量引用同时变化。业务协议只改了一行，生成文件看起来像被整体重写。

问题来自 Proto 文件的逻辑 source path。生成器看到的是 `app/service/api.proto`，还是 `repo/app/service/api.proto`，取决于 `proto_path` 的顺序和命令行传入的目标路径。文件内容相同，source identity 不同，生成结果中的描述符与符号名称就可能变化。

```mermaid
flowchart TD
    A[相同 Proto 文件] --> B{首个匹配的 proto_path}
    B -->|仓库根优先| C[repo/app/service/api.proto]
    B -->|源码目录优先| D[app/service/api.proto]
    C --> E[稳定的 source identity]
    D --> F[描述符和变量名变化]
    F --> G[大段无意义 Diff]
```

## `proto_path` 决定逻辑路径

`protoc` 会在多个 include path 中寻找目标文件。它使用哪个根目录匹配成功，会影响生成文件头部记录的 source path。

普通主工作树可能正好位于语言默认源码目录下，项目脚本长期输出稳定。worktree 被创建到另一个父目录后，同一脚本的路径优先级可能变化。生成器仍然成功退出，却产生不同的 source identity。

这类问题容易被误判为生成器版本变化。判断时先看生成文件头部，再检查描述符变量名是否包含不同的路径前缀。

## 显式固定仓库根和目标路径

稳定做法是把 worktree 的父目录放在首个 `proto_path`，并以包含仓库目录名的形式传入目标文件。

```bash
worktree_parent=/path/to/worktrees
repo_name=example-service

protoc \
  --proto_path="$worktree_parent" \
  --proto_path=/path/to/third_party \
  --go_out="$worktree_parent" \
  "$repo_name/app/service/api.proto"
```

具体插件参数应与仓库现有生成方式一致。修复目标是稳定路径，不是顺手迁移生成器或更新全部依赖。

生成后先检查文件头：

```text
// source: example-service/app/service/api.proto
```

再用 `git diff --word-diff` 查看语义变化。理想结果只包含新增字段、序列化代码和正常更新的压缩描述符。

## 不要手工修补生成文件

描述符常以压缩字节存在，手工编辑无法可靠维护字段编号、反射信息和初始化逻辑。正确处理方式是修正生成命令，再完整重新生成。

代码生成还需要固定这些输入：

- `protoc` 与插件版本。
- include path 的顺序。
- 输入文件的逻辑路径。
- 输出目录与插件参数。

CI 可以增加一个再生成检查：在干净工作树运行标准生成命令，若出现 diff 就失败。这样能尽早发现开发机、worktree 和 CI 使用了不同路径语义。

生成文件的大 diff 不一定代表协议发生了大变化。先核对 source identity，可以在审查代码前排除一整类路径噪声。
