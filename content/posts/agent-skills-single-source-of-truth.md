---
title: "跨多个 Agent 宿主维护 Skills 与规则的单一事实源"
date: 2026-11-27T10:00:00+08:00
slug: "agent-skills-single-source-of-truth"
categories: ["写作"]
tags: ["AI Agent", "Skill", "AGENTS.md", "Single Source of Truth"]
summary: "用一个 Git 仓库和软链接，让 Claude Code、Codex 与其他 Agent 宿主共享同一套 Skills 和全局规则。"
ShowToc: true
comments: false
---

> 本文原始记录日期：2026-11-27（统一维护方案首次成文日期）；公开版整理于 2026-11-29。

当 Claude Code、Codex 和其他 Agent 宿主都积累了自定义 Skill 后，复制目录很快会失控。同名 Skill 在三个位置出现不同版本；新建或删除 Skill 后，有的宿主能看到，有的宿主仍然指向旧文件；全局规则也会因为文件名不同而漂移。

我最后采用的方案很朴素：所有 Skill 实体只保留一份，放进一个 Git 仓库；各宿主目录只保存软链接。全局协作规则也只有一份实体，再链接到各宿主实际读取的文件名。

```mermaid
flowchart TD
    S[Skills Git 仓库<br/>唯一实体] --> C[Codex skills 目录]
    S --> L[Claude Code skills 目录]
    S --> O[其他 Agent skills 目录]
    R[全局规则唯一实体] --> CA[Codex AGENTS.md]
    R --> CL[Claude Code CLAUDE.md]
    R --> OA[其他宿主规则文件]
```

## 为什么要把实体放进独立仓库

把某个宿主目录直接当作主目录，会让其他宿主变成附属品，也容易覆盖该宿主自带的系统 Skill。独立仓库有几个好处：

- Skill 的修改、评审和回滚都有 Git 历史。
- 新机器只需要克隆一次，再重建消费端链接。
- 宿主自带的系统目录可以原地保留，不进入共享仓库。
- 全局工作规则和 Skill 编写规范可以分开维护。

仓库根目录的 `AGENTS.md` 只约束“怎样开发这个 Skill 仓库”。用户级的全局协作规则放在单独目录中。两者职责不同，混在一起会让项目开发规则和个人工作偏好互相覆盖。

## 文件名不同，语义可以相同

各个宿主读取全局规则的文件名并不一致。Codex 使用 `AGENTS.md`，Claude Code 使用 `CLAUDE.md`。统一治理不能强迫所有工具读取同一个名字，只需要让这些入口链接到同一个实体。

示意命令如下：

```bash
`ln -sfn ~/.agent-skills/_host/AGENTS.md ~/.codex/AGENTS.md`
`ln -sfn ~/.agent-skills/_host/AGENTS.md ~/.claude/CLAUDE.md`
```

Skill 目录也是同样的思路：

```bash
for skill_dir in ~/.agent-skills/*/; do
  skill_name="$(basename "$skill_dir")"
  [ "$skill_name" = "_host" ] && continue
  `ln -sfn "${skill_dir%/}" "$HOME/.codex/skills/$skill_name"`
  `ln -sfn "${skill_dir%/}" "$HOME/.claude/skills/$skill_name"`
done
```

实际使用时还要排除仓库私有目录和宿主不支持的配置目录，不能直接照抄循环。

## 不要用固定数量验收

“现在有 139 个链接”只能描述某个时间点。新增一个 Skill 后，数字立刻失效。更可靠的验收方式是不变量：

1. 共享仓库中可链接目录数，等于每个已安装宿主的链接数，已知例外单独列出。
2. 各宿主全局规则入口解析到同一个实体。
3. 消费目录中的悬空链接为零。

```bash
find ~/.codex/skills -maxdepth 1 -type l ! -exec test -e {} \;
find ~/.claude/skills -maxdepth 1 -type l ! -exec test -e {} \;
readlink ~/.codex/AGENTS.md
readlink ~/.claude/CLAUDE.md
```

删除 Skill 时，`ln -sfn` 不会自动清掉旧链接。悬空链接必须作为独立检查项，否则宿主可能继续展示一个已经不存在的能力。

## 安装器和系统 Skill 是两个边界

有些安装器会重写托管目录或全局规则中的特定区块。手工修改托管区块，下次升级就会丢失。正确做法是把自定义规则写在托管边界之外，并在升级后重新执行链接验收。

Codex 一类宿主还会附带系统 Skill。它们不属于个人仓库，迁移时应该保留在消费端，避免共享目录覆盖系统资产。

另一个容易忽略的问题是 `.gitignore`。一个目录可能位于单一事实源中，却没有被 Git 跟踪。它在当前机器上可用，换机后不会出现。验收时既要看软链接，也要确认链接目标确实进入版本控制。

## 从旧状态迁移

如果消费端已经有真实目录，不能直接在上面创建同名软链接。安全迁移顺序是：

1. 盘点所有宿主中的实体目录和链接。
2. 比较同名 Skill 的内容，确定权威版本。
3. 把实体移动到共享仓库并提交。
4. 保留宿主系统目录，删除已迁移的重复实体。
5. 重建软链接并检查断链。
6. 在每个宿主中实际触发一个 Skill，确认发现与加载正常。

这个方案没有解决所有兼容问题，但它把状态压缩到了一个可理解的模型：实体归 Git 仓库，宿主只负责消费。后续排查“为什么这个 Agent 看不到 Skill”时，可以沿着仓库、软链接、宿主扫描规则三层定位，不需要比较三份独立副本。
