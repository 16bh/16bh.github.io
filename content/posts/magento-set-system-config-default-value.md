---
title: "magento设置后台配置的默认值"
date: 2016-07-20T14:19:02+08:00
slug: "magento-set-system-config-default-value"
categories: ["Magento"]
tags: ["Magento"]
summary: "在《magento新建模块的后台配置》 中设置了系统的后台配置选项后，可以在config.xml中设置后台配置的默认值 其中，app_options、app_setting、user_name、pass_word均为你在"
---

在[《magento新建模块的后台配置》](/2016/07/10/magento-new-module-add-system-config/)
中设置了系统的后台配置选项后，可以在`config.xml`中设置后台配置的默认值

<!--more-->


# 设置配置项的默认值

``` xml magento-practise.local/app/code/local/Nano/App/etc/config.xml
    <default>
        <app_options>
            <app_setting>
                <user_name>老王</user_name>
                
<pass_word>
laowang
</pass_word>

            </app_setting>
        </app_options>
    </default>
```

其中，`app_options`、`app_setting`、`user_name`、`pass_word`均为你在同一目录下的`system.xml`中配置的唯一标识符

打开后台，结果如下：
![](magento-set-system-config-default-value/1468984141679.png)

# 默认值不生效解决方法
>**配置默认值的优先级：数据库 > `xml`配置文件**

设置后台配置文件的默认值，需要将`config.xml`与`systeml.xml`同时提交后才会生效

---


若先提交了`system.xml`，并在后台查看配置已经生效了，此时系统会将配置存入`core_config_data`表中，存入的默认值为`NULL`,如下图所示，再提交`config.xml`的时候，由于数据库中已经存入默认值且为空，导致设置的默认值不生效

![](magento-set-system-config-default-value/1468996708948.png)

如果要让`config.xml`中设置的默认值生效，可以将数据库中配置的值对应的记录删除，清除`magento`缓存后重新进入后台查看，默认值生效
此时查看表`core_config_data`中配置项的值，跟设置的默认值一样了

![](magento-set-system-config-default-value/1468996558123.png)

## 补充：M2 里默认值写在 config.xml

原文讲的是给系统配置项设置默认值。M2 的做法是模块下的 `etc/config.xml`：

```xml
<config xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
        xsi:noNamespaceSchemaLocation="urn:magento:module:Magento_Store:etc/config.xsd">
    <default>
        <vendor>
            <general>
                <api_key>default-value</api_key>
            </general>
        </vendor>
    </default>
</config>
```

**优先级顺序（从高到低）**：

1. `app/etc/env.php` 里的覆盖值（最高，适合本地覆盖）
2. 数据库存的值（后台保存过的）
3. `etc/config.xml` 的默认值

这个顺序解释了一个常见现象：**改了 `config.xml` 里的默认值但后台没变化**——因为后台存过一次，数据库的值优先级更高。

另外，不同 scope 的默认值可以分开写：

```xml
<websites><base>...</base></websites>
<stores><default><base>...</base></stores>
```

*本文整理于 2018 年，2026 年 11 月补写。*
