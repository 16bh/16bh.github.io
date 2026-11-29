---
title: "magento日志"
date: 2016-06-22T18:29:37+08:00
slug: "magento-log"
categories: ["Magento"]
tags: ["Magento", "Debugging"]
ShowToc: true
summary: "使用magento的过程中经常出现图示的错误页面 红框中的部分是错误日志的编号，以下是查看对应的错误日志的方法： 1. 在*项目根目录/var/report/错误日志编号*文件中即可查看对应的错误信息 2. 在页面上直接"
---

# 一 关于错误日志
使用magento的过程中经常出现图示的错误页面
![magento错误页面](magento-log/1240-20181016235031944.png)
红框中的部分是错误日志的编号，以下是查看对应的错误日志的方法：

1. 在***`项目根目录/var/report/错误日志编号`***文件中即可查看对应的错误信息
2. 在页面上直接显示错误信息的方法：将`项目根目录/errors/local.xml.sample`修改为`local.xml`即可(最好保留原文件)
附：通过终端命令行复制文件
```shell
cd 你的项目根目录路径/errors
cp local.xml.sample local.xml
```

<!--more-->

# 二 关于日志
1. 为什么要记日志
（1）使用`var_dump()`,`print()`等方法无法输出想要输出的内容时；
（2）监控线上接口的使用情况；
（3）调试线上错误；
（4）其它情况；
2. 怎么记日志
在magento代码中通过如下方法记录日志

``` php
Mage::log($tmp);      //$tmp是你想要记录的内容，string类型
```

记录的日志可以在***`项目根目录/var/log/system.log`***中查看

3. 在日志中记录数组

``` php
Mage::log(print_r($array,true));  //print_r()的第二个参数为true时，则不打印$array，而是将$array作为函数的返回值
```

6.29日更正：
在日志中记录数组，直接记录就可以了

``` php
Mage::log($array);
```

4. `system.log`是系统日志，如果想要将自己的日志与系统的日志区分开，那么可以这样记日志

``` php
Mage::log($log_content,null,'jim.log');
```
jim.log 即是自定义的log文件名称，可以自定义
日志记录的位置在`项目根目录/var/log/jim.log`

## 补充：几个容易踩的细节

**1. 页面上的错误编号对应 `var/report/<编号>`**

前台出现 “There has been an error processing your request” 时，页面中间那串数字（如 `1234567890`）就是文件名，直接 `cat var/report/1234567890` 看完整堆栈。

**2. `Mage::log()` 默认可能**什么都不写****

`Mage::log()` 受后台 `System > Configuration > Developer > Log Settings` 的 `Enabled` 开关控制，关着时日志静默丢弃，代码里看不出任何报错。想强制写入：

```php
Mage::log($content, Zend_Log::DEBUG, 'debug.log', true);  // 第 4 个参数 true = 强制写
```

**3. 日志级别**

`Mage::log()` 第二个参数是级别（`null` 表示 `DEBUG`），受 `var/log` 的写入级别限制；`Zend_Log::ERR` 及以上默认总会写入 `exception.log`。

**4. 日志文件会撑爆磁盘**

`system.log` / `exception.log` 只增不删。长期运行的站点要配 logrotate，或者定期清理：

```shell
find var/log -name '*.log' -mtime +14 -delete
```

**5. `jim.log` 这个名字**

原文里用 `jim.log` 作示例文件名，建议按模块或功能命名（如 `payment.log`、`order.log`），多个人协作时更容易分辨是谁加的日志。

---

*本文整理于 2016 年，代码基于 Magento 1.x。*