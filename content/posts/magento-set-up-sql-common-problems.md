---
title: "Magento升级脚本常见问题"
date: 2017-04-07T11:02:02+08:00
slug: "magento-set-up-sql-common-problems"
categories: ["Magento"]
tags: ["Magento", "MySQL"]
comments: true
summary: "magento通过自带的升级脚本操作数据库，常见问题的解决方法如下 - sql目录下是否有升级脚 - 升级脚本是否正确（看Exception日志） - config.xml中有没有升级版本号 - 有没有清magento的"
ShowToc: true
---

magento通过自带的升级脚本操作数据库，常见问题的解决方法如下



<!--more-->

## 对表的修改（增删改等）没有生效？
 - sql目录下是否有升级脚
 - 升级脚本是否正确（看Exception日志）
 - `config.xml`中有没有升级版本号
 - 有没有清magento的configration缓存
 - 如果安装了redis，有没有清redis缓存


## 升级脚本升级成功了怎么修改？
可能是想在升级脚本中对表插入一个叫`customer_name`的字段,不小心输入错误成了`customer_wrong_name`，然后提交了代码，脚本成功升级了,错误的字段也加上了，怎么修改呢？

两种解决方法：

 1. 再写一个升级脚本，修改表字段名称
 2. 直接修改升级脚本，`在core_resource`表中将模块的版本号修改为升级前的版本号，清除congfigration缓存后重新升级

 第一种方法适用于已经发布到线上的脚本
 第二种方法适用于本地开发，保证自己的代码都是正确的，没有修修补补的内容


## 表中新增字段成功了，但是对应的字段无法插入正确的值？
如果你是通过`$object->setData('a',123)->save();`这样的对象方法进行的数据库操作没有成功，试试下面的方法：

`System/Cache Management/Flush Cache Storage`

![20170407149153414619038.png](magento-set-up-sql-common-problems/20170407149153414619038.png)

原理：Magento采用的是ORM模型，表的数据结构保存在DDL缓存里，对表的结构进行修改后要更新DDL缓存才能正确地进行值的插入

## 补充：升级脚本的几个硬约束

原文列的排查项都对，再补几条当时没写到、但踩一次就会记一辈子的：

**1. 升级脚本的文件名格式是 `<版本号>-<版本号>.php`**

```text
app/code/local/Nano/App/sql/nano_app_setup/mysql4-upgrade-0.1.0-0.1.1.php
```

**新版本号必须比 `core_resource` 表里记录的版本号大**，否则这个脚本永远不会被执行，而且不会有任何报错。

**2. 查看当前版本号**

```sql
SELECT code, version FROM core_resource WHERE code = 'nano_app_setup';
```

想让脚本重跑，就是原文第二种做法：把 `version` 改回升级前的值，然后清 Configuration 缓存。注意**必须清缓存**，版本号是在配置合并阶段读进来的。

**3. `mysql4-install-*` 只在首次安装执行**

模块第一次安装时执行 `install`，之后所有变更都走 `upgrade`。如果 `install` 脚本写错了但已经跑过，改文件是没用的，只能改 `core_resource` 里的记录重来。

**4. 用 `$installer` 而不是裸 SQL**

```php
$installer = $this;
$installer->startSetup();
$installer->getConnection()->addColumn(
    $installer->getTable('nano_app/record'), 'customer_name',
    'varchar(255) NULL'
);
$installer->endSetup();
```

`getTable()` 会自动带上表前缀；直接写 `ALTER TABLE nano_record` 在改了前缀的环境里会失败。

**5. 字段类型改了但报 “Duplicate column”**

说明这个脚本之前已经成功执行过一次、只是版本号没推进（比如中途抛了异常）。先查 `core_resource` 再决定是回退版本还是补一个新脚本。

---

*本文整理于 2017 年，代码基于 Magento 1.x。*