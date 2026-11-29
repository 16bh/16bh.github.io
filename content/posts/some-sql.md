---
title: "常用sql操作"
date: 2016-10-28T12:08:42+08:00
slug: "some-sql"
categories: ["环境与服务"]
tags: ["MySQL"]
summary: "几个sql操作 1. 统计查询结果的数量 2. 查询时间时加8小时 3. 修改字段属性 4. 联合查询join 5. 分组group by"
---

几个sql操作


<!--more-->

1. 统计查询结果的数量

    ```sql
    select count(*) from  table
    ```
2. 查询时间时加8小时
    ```sql
    select * from table where date_add(time,interval 8 hour)> '2016-10-01 10:00:00'
    ```
3. 修改字段属性
    ```sql
    alter table `{$installer->getTable('example_module/device')}`
           modify `device_id` varchar(256);
    ```

4. 联合查询join

	```sql
	select * from A left join B on A.id=B.id where A.ctime>'2016-01-01' and B.status=0
	```

5. 分组group by

	``` sql
	select status,count(*) from order group by status
	```

## 补充：这几条在今天的写法与坑

这篇是操作备忘，语句本身都还能用，但有几条在现代 MySQL（8.0+）下会踩新坑，补上说明。

### `left join` 加 `where` 条件会变回内连接

原文第 4 条 `left join ... where A.ctime > ... and B.status = 0` 是 2016 年最常见的写法，但它有一个隐蔽语义问题：**`where` 里对右表字段加条件，会让外连接退化成内连接**。

```sql
-- B.status = 0 写在 where：B 表没匹配到（B.* 全是 NULL）时这个条件为 NULL，整行被过滤掉
select * from A left join B on A.id = B.id where B.status = 0;

-- 正确：把右表条件放进 on，左边没匹配的行仍然保留
select * from A left join B on A.id = B.id and B.status = 0;
```

如果本意就是“只要匹配上的”，写成 `inner join` 更直白。这类语句在生产里表现为“明明有 A 行没出来”，排查时极易忽略。

### `group by` 的严格模式

原文第 5 条 `select status, count(*) from order group by status` 是标准写法，没问题。但要注意 `ONLY_FULL_GROUP_BY` 从 **MySQL 5.7 起默认开启**，如果哪天想多查一列：

```sql
-- 5.6 能跑，5.7+ 报错：Expression #2 of SELECT list is not in GROUP BY clause
select status, id, count(*) from order group by status;
```

这时要么把 `id` 加进 `group by`（会改变分组粒度），要么改用聚合函数（`MAX(id)`），不能靠关掉 `ONLY_FULL_GROUP_BY` 蒙混——它是防止结果不确定的保护。

### `alter table ... modify` 会丢属性

原文第 3 条改字段属性：

```sql
alter table `xxx` modify `device_id` varchar(256);
```

**`MODIFY` 是整体替换列定义，没写的属性会回到默认值**：原来的 `NOT NULL`、`DEFAULT`、`COMMENT`、字符集全部丢失。正确做法是先 `show create table` 看完整定义，再一并在 `modify` 里写全：

```sql
alter table `xxx`
    modify `device_id` varchar(256) NOT NULL DEFAULT '' COMMENT '设备ID';
```

只想改一部分属性时，`CHANGE` 和 `MODIFY` 的语义一样，都是整列重定义。**这个坑在 Magento 项目里尤其危险**，因为字段上常有注释和默认值，丢了之后模型层行为会变。

### `order` 是保留字

原文表名写成 `order`，没加反引号。MySQL 8.0 对保留字更严格，某些语境下会直接报语法错误。表名一律加反引号，或者干脆避免用 `order`、`group`、`key` 这类词做表名。

### `count(*)` 与 `count(字段)` 不是一回事

原文第 1 条 `select count(*) from table` 正确。提醒一下：`count(字段)` 会**跳过该字段为 NULL 的行**，两者结果不同。统计总数永远用 `count(*)`，InnoDB 会选最优索引，不是真的逐行数。

*本文整理于 2016-10，语句基于当时的 MySQL 5.6/5.7。上述补充按 MySQL 8.0 书写。*

原文里的 `left join` 那一条前面已经专门补过（`where` 里过滤右表会退化成内连接），这里再补两条同样常见但更隐蔽的：

### `count(*)` 和 `count(字段)` 不是一回事

```sql
select count(*) from orders;          -- 行数
select count(status) from orders;     -- status 非 null 的行数
```

差在 null 上。统计"有状态字段的记录数"时，`count(status)` 会漏掉所有 null 行，这类错误通常表现为"统计口径经常和报表对不上"。

### `order by` 里用列序号是危险的

```sql
select id, name, created_at from users order by 3 desc;  -- 按 created_at 排
```

序号指的是 select 列表里的位置。**只要中间插一列、或者 `select *` 的字段顺序变了，排序就静默错掉**——不报错，只是结果不对。永远写列名。

*本文整理于 2017 年，2026 年 11 月补写。*
