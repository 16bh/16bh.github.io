---
title: "为什么阻断式 Stop Hook 会让 Agent 回复两次"
date: 2026-09-01T10:00:00+08:00
slug: "codex-stop-hook-double-reply"
categories: ["写作"]
tags: ["Codex", "Hook", "Agent", "Lifecycle"]
summary: "一次 Codex Desktop Hook 生命周期问题，以及为什么收尾检查应该在模型开始工作前注入。"
ShowToc: true
comments: false
---

> 本文原始记录日期：2026-09-01（原始故障验证日期）；公开版整理于 2026-11-29。

我曾经给 Codex 配置过一个收尾检查：模型完成任务后，Stop Hook 检查是否需要沉淀知识。如果需要，Hook 向标准错误输出提示并以非零状态退出。

结果是用户会看到两次最终回复。第一条是完整交付，随后 Hook 注入新提示，模型再次运行并生成第二条较短回复。客户端把第二条视为当前 turn 的最终结果，第一条完整总结反而被折叠起来。

## 实际事件顺序

当时观察到的生命周期如下：

```mermaid
sequenceDiagram
    participant U as User
    participant M as Model
    participant H as Stop Hook
    participant C as Client

    U->>M: 提交任务
    M->>C: final answer 1
    C->>H: 触发 Stop Hook
    H-->>C: 非零退出并附加提示
    C->>M: 注入 hook prompt
    M->>C: final answer 2
    C->>U: 展示第二条为最终交付
```

Stop Hook 的阻断语义意味着“当前结束条件不成立，请模型继续处理”。因此它不适合追加一个仅用于提醒的收尾任务。

## 把检查移动到任务开始前

解决方法是使用用户提交阶段的非阻断 Hook，把检查要求作为 additional context 注入本轮上下文，然后正常退出。

示意配置：

```json
{
  "hookSpecificOutput": {
    "hookEventName": "UserPromptSubmit",
    "additionalContext": "在首次最终交付前完成知识沉淀检查。"
  },
  "suppressOutput": true
}
```

这样模型在开始任务时就知道交付前还要检查知识沉淀，可以把它纳入同一次执行。事件流只需要一条最终回复。

## 修改配置后要新建任务验证

另一个容易误判的地方是 Hook 注册时机。已经启动的任务可能保存了启动时的 Hook 快照。运行中修改配置，不一定改变当前任务的行为。

验证步骤应该是：

1. 修改 Hook 注册。
2. 新建一个隔离任务。
3. 注入唯一测试标记。
4. 检查事件流中是否只有一次模型消息和一次 turn completed。
5. 确认旧的 Stop Hook 没有继续注册。

长期行为约束仍应放在全局或项目规则文件中。Hook 更适合补充运行时上下文、通知或外部状态同步。需要模型继续工作的阻断 Hook 应只用于真正的未完成条件。

本文结论来自 2026 年 9 月 1 日当时使用的 Codex Desktop 预览版本。Hook 生命周期和客户端渲染可能随版本变化，复用方案前应在当前版本重新跑一次事件流测试。
