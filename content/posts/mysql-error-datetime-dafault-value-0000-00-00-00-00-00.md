---
title: "mysql datetime默认值设置为0000-00-00 00:00:00时报错"
date: 2017-07-13T18:46:44+08:00
slug: "mysql-error-datetime-dafault-value-0000-00-00-00-00-00"
categories: ["环境与服务"]
tags: ["MySQL", "Debugging"]
ShowToc: true
comments: true
summary: "出错原因：mysql5.7之后的版本默认设置不允许日期为空 解决方法: - 修改mysql的sql mode - 默认值设置为非空值"
---

出错原因：mysql5.7之后的版本默认设置不允许日期为空

解决方法:

- 修改mysql的sql mode
- 默认值设置为非空值


<!--more-->

## 查看sql mode

```
SELECT @@GLOBAL.sql_mode;
SELECT @@SESSION.sql_mode;
```


## sql_mode常用值
- ONLY_FULL_GROUP_BY：
对于GROUP BY聚合操作，如果在SELECT中的列，没有在GROUP BY中出现，那么这个SQL是不合法的，因为列不在GROUP BY从句中

- NO_AUTO_VALUE_ON_ZERO：
该值影响自增长列的插入。默认设置下，插入0或NULL代表生成下一个自增长值。如果用户 希望插入的值为0，而该列又是自增长的，那么这个选项就有用了。

- STRICT_TRANS_TABLES：
在该模式下，如果一个值不能插入到一个事务表中，则中断当前的操作，对非事务表不做限制

- NO_ZERO_IN_DATE：
在严格模式下，不允许日期和月份为零

- NO_ZERO_DATE：
设置该值，mysql数据库不允许插入零日期，插入零日期会抛出错误而不是警告。

- ERROR_FOR_DIVISION_BY_ZERO：
在INSERT或UPDATE过程中，如果数据被零除，则产生错误而非警告。如 果未给出该模式，那么数据被零除时MySQL返回NULL

- NO_AUTO_CREATE_USER：
禁止GRANT创建密码为空的用户

- NO_ENGINE_SUBSTITUTION：
如果需要的存储引擎被禁用或未编译，那么抛出错误。不设置此值时，用默认的存储引擎替代，并抛出一个异常

- PIPES_AS_CONCAT：
将"||"视为字符串的连接操作符而非或运算符，这和Oracle数据库是一样的，也和字符串的拼接函数Concat相类似

- ANSI_QUOTES：启用ANSI_QUOTES后，不能用双引号来引用字符串，因为它被解释为识别符


## 设置sql mode

```
SET GLOBAL sql_mode = 'modes...';
SET SESSION sql_mode = 'modes...';
```

## 补充：完整错误长什么样，怎么改才对

这个错误在后端日志里通常是这样一串：

```text
ERROR 1067 (42000): Invalid default value for 'created_at'
```

或者在建表时：

```sql
CREATE TABLE t (
  id INT PRIMARY KEY AUTO_INCREMENT,
  created_at DATETIME NOT NULL DEFAULT '0000-00-00 00:00:00'
);
```

MySQL 5.7 起默认开启了 `NO_ZERO_DATE` 与 `STRICT_TRANS_TABLES`，零日期不再被接受。三种改法，推荐程度从高到低：

**① 用 `NULL` 表达“未设置”（推荐）**

```sql
ALTER TABLE t MODIFY created_at DATETIME NULL DEFAULT NULL;
```

语义最清楚，也和大多数 ORM 的行为一致。统计时要 `IS NULL`，不要拿 `= 0` 去比。

**② 用 `CURRENT_TIMESTAMP` 做默认值**

```sql
ALTER TABLE t
  MODIFY created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  MODIFY updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP;
```

**③ 仅当兼容老代码时才临时放宽 sql_mode**

```sql
SET SESSION sql_mode = REPLACE(@@SESSION.sql_mode, 'NO_ZERO_DATE', '');
```

注意 `SET SESSION` 只对当前连接有效、`SET GLOBAL` 只对新连接有效且重启后失效。永久生效要改 `my.cnf` 的 `[mysqld] sql_mode=`，**而且会影响这个实例上的所有库**——如果线上不止一个业务，这一步要评估。

原文列的那张 sql_mode 取值表值得留着当字典，但要提醒一点：`NO_AUTO_CREATE_USER` 在 MySQL 8.0 已被移除，写进 `sql_mode` 会让 8.0 起不来。

---

*本文整理于 2017 年，MySQL 5.7 时代；`NO_AUTO_CREATE_USER` 在 8.0 已移除。*