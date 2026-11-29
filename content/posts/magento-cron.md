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
