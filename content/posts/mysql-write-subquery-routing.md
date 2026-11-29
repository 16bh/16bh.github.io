---
title: "带子查询的 UPDATE 到底在哪台数据库执行"
date: 2026-08-28T10:00:00+08:00
slug: "mysql-write-subquery-routing"
categories: ["写作"]
tags: ["MySQL", "Database", "Read Replica", "Consistency"]
summary: "为什么写语句内部的 SELECT 不会自动路由到从库，以及拆分查询后的性能和一致性代价。"
ShowToc: true
comments: false
---

> 本文原始记录日期：2026-08-28（原始代码与数据库路由分析日期）；公开版整理于 2026-11-29。

下面这条 SQL 同时包含 `UPDATE` 和 `SELECT`。里面的查询会不会走从库？

```sql
UPDATE tenant_content
SET valid = 0
WHERE content_id IN (
    SELECT content_id
    FROM content
    WHERE collection_id = ?
      AND is_deleted = 0
);
```

答案取决于整条 SQL 使用的连接。应用把它作为写语句发送到主库后，内部子查询也会在同一个数据库实例上执行。主从路由库不会把一条 SQL 拆成“主库更新、从库查询”。

```mermaid
flowchart LR
    A[应用调用 Exec] --> R[客户端路由层]
    R --> P[主库连接]
    P --> S[主库执行子查询]
    S --> U[主库完成更新]
    X[从库] -. 不参与这条 SQL .-> S
```

## 路由发生在连接选择阶段

常见数据库封装会为读写操作选择不同连接：

- `Exec` 通常使用写连接。
- `Query` 和 `QueryRow` 通常优先使用读连接。
- 某些库在读连接不可用时会回退到写连接。

路由层看到的是一次方法调用和一条完整 SQL。外层 `UPDATE` 已经决定使用写连接，MySQL 会在这个连接对应的实例内维护快照、锁和执行语义。

把 `IN (SELECT ...)` 改成 `UPDATE ... JOIN ...` 可能改善执行计划，却不会改变路由结果。它仍然是一条写语句。

## 真正把读取移到从库的方法

需要显式拆成两个阶段：

1. 通过读连接查询目标 ID。
2. 关闭结果集并校验数据。
3. 使用参数化占位符，按固定批次更新主库。
4. ID 为空时跳过更新，查询失败时不开始写入。

伪代码如下：

```go
ids, err := queryIDsFromReplica(ctx, collectionID)
if err != nil {
    return err
}
if len(ids) == 0 {
    return nil
}
return updateInBatchesOnPrimary(ctx, ids)
```

这种拆分降低了主库的查询压力，也引入了新的问题。

## 从库延迟会改变业务语义

如果目标数据刚刚创建、迁移或恢复，从库可能还没同步到。查询结果缺少这些 ID，后续更新就会漏掉它们。

对于下架、权限收回一类不能容忍漏更新的操作，可以选择：

- 保持主库查询，优先保证强一致性。
- 使用从库查询，但增加延迟重试和周期对账。
- 写后按业务维度重新验证目标数据。
- 在目标表冗余筛选字段，用空间和同步成本换取直接更新能力。

还有一个常被忽略的边界：有些客户端库在从库不可用时会自动回退主库。“拆成 Query”只能说明正常路径优先读从库，不能证明绝不读取主库。如果这是硬性要求，需要独立的只读数据源，并确认它的故障回退仍指向只读实例。

数据库优化不能只看单条 SQL 的形状。连接路由、复制延迟和失败回退共同决定了它的真实行为。
