---
title: "magento中查看某一段代码生成的sql"
date: 2016-10-27T16:25:49+08:00
slug: "magento-inspect-sql-of-specific-code"
categories: ["Magento"]
tags: ["Magento", "MySQL"]
summary: "查看一段代码运行期间执行的sql语句 便于查看sql性能 使用magento自带的读写适配器操纵数据库的时候，会调用lib/Zend/Db/Adapter/Abstract.php文件中的query方法,在query方法"
---

查看一段代码运行期间执行的sql语句
便于查看sql性能


<!--more-->

使用magento自带的读写适配器操纵数据库的时候，会调用`lib/Zend/Db/Adapter/Abstract.php`文件中的`query`方法,在`query`方法中将sql语句记入日志
​
```php
public function query($sql, $bind = array())
{
Mage::log($sql,null,'jim.log');//记日志

}
```
同时，在待测试的代码前后都加上标记，同样记入日志中

```php
public function test()
{
    Mage::log('----------test sql start--------------',null,'jim.log');
    $a = Mage::helper('test')->testSql(); //待测试代码
    Mage::log('----------test sql end--------------',null,'jim.log');
}
```

最后运行程序后，打开日志文件`jim.log`查看`test sql start`和`test sql end`之间的sql语句，即为测试代码执行的sql语句


## 补充：几种做法，从粗到细

原文的做法是**改 Magento 自己的核心文件**（`lib/Zend/Db/Adapter/Abstract.php` 是 Magento 1 自带的 Zend 副本），改完会污染代码库。实际排查时可以按侵入性从低到高选：

| 做法 | 侵入性 | 能看到什么 |
|---|---|---|
| 打开 SQL 日志（见下） | 无 | 全部查询 |
| 在待测代码前后打时间戳日志 | 低 | 这段代码的**耗时**和区间 |
| 改 `Abstract.php` 的 `query()` | 高 | 每条 SQL 的完整语句与绑定参数 |

打开 Magento 1 的 SQL 日志：

```php
// 在 index.php 里临时加一行，或在任意入口调用
Mage::getConfig()->setNode('global/resources/default_setup/connection/loggerName', 'sql');
```

打开后所有 SQL 会写进 `var/debug/sql.txt`，文件增长很快，**排查完记得关掉**。

另外一个常见误区：光记 SQL 文本还不够，带参数的查询在日志里是 `WHERE id = ?`，绑定值在 `query($sql, $bind)` 的第二个参数里。原文只在 `query()` 里记了 `$sql`，看不到实际参数值，排查时容易误判。要连参数一起记：

```php
Mage::log($sql . ' | ' . json_encode($bind), null, 'sql-trace.log');
```

用观察者（`controller_action_predispatch` 等事件）来做区间标记，比在业务方法里手工加日志更干净，代码改动也更少。

---

*本文整理于 2016 年，代码基于 Magento 1.x。*