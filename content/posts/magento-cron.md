---
title: "magento计划任务"
date: 2016-07-19T17:56:24+08:00
slug: "magento-cron"
categories: ["It"]
tags: ["Magento", "Crontab"]
summary: "设置计划任务，定时运行脚本。 修改模块的配置文件config.xml： 所有的计划任务存在cron_schedule表中"
---

设置计划任务，定时运行脚本。


<!--more-->

修改模块的配置文件`config.xml`：

``` xml Module_Name/etc/config.xml
 <crontab>
        <jobs>
            <计划任务标识>
                <schedule><cron_expr>0 */1 * * *</cron_expr></schedule>   <!--定时1分钟-->
                <run><model>你想要运行的脚本文件</model></run>
            </计划任务标识>
        </jobs>
  </crontab>
```

所有的计划任务存在`cron_schedule`表中

## 补充：光配置 config.xml 是不够的

这段 `config.xml` 只是**声明**了一个任务，Magento 还需要一个每分钟左右运行的入口，把这些声明搬进 `cron_schedule` 表并执行：

```shell
# 传统做法：系统 cron 每分钟调用一次 cron.sh
* * * * * /bin/sh /path/to/magento/cron.sh
```

`schema` 里的 `cron_expr` 是**五个字段**的标准 cron 表达式（分、时、日、月、周），不是 Magento 2 那套六字段写法。原文注释里的 “定时1分钟” 对应的 `0 */1 * * *` 实际含义是**每小时的第 0 分钟**执行一次，真正的每分钟应该是 `* * * * *`。

三个排查命令：

```sql
-- 看排在队列里还没跑的任务
SELECT job_code, status, scheduled_at, executed_at
FROM cron_schedule
WHERE status = 'pending'
ORDER BY scheduled_at DESC;

-- 状态只有 pending / running / success / miss / error
SELECT status, COUNT(*) FROM cron_schedule GROUP BY status;
```

任务连续出现 `miss`，说明 cron.sh 没被系统 cron 调起来；出现 `error`，去看 `var/log/exception.log`。

---

*本文整理于 2016 年，代码基于 Magento 1.x。*