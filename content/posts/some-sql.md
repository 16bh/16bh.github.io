---
title: "常用sql操作"
date: 2016-10-28T12:08:42+08:00
slug: "some-sql"
categories: ["It"]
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
