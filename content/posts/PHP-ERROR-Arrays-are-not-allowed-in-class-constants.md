---
title: "[PHP ERROR]:Arrays are not allowed in class constants "
date: 2017-03-27T18:38:37+08:00
categories: ["PHP"]
tags: ["PHP"]
summary: "FastCGI sent in stderr: \"PHP message: PHP Fatal error: Arrays are not allowed in class constants in xxxxx on l"
slug: "php-error-arrays-are-not-allowed-in-class-constants"
---

>FastCGI sent in stderr: "PHP message: PHP Fatal error:  Arrays are not allowed in class constants in xxxxx on line xx" while reading response header from upstream


<!--more-->

错误原因：PHP5.6以下的版本不支持在常量中定义数组（当时我们线上的php版本是5.4）
解决方案：
- 升级php版本
- 不在常量中定义数组



php5.6引入的新功能有：
- 可以使用表达式定义常量
- 使用 ... 运算符定义变长参数函数
- 使用 ** 进行幂运算
- use function 以及 use const
- 加入 hash_equals() 函数，以恒定的时间消耗来进行字符串比较，以避免时序攻击
- 加入 __debugInfo()

## 补充：版本边界与兼容写法

这个错误的完整形式：

```text
PHP Fatal error:  Arrays are not allowed in class constants in /path/to/File.php on line 12
```

**PHP 5.6 开始支持常量数组**，5.6 之前全部不行。所以只要线上出现过这个报错，说明当时跑的确实是 5.4 或更早。判断当前环境时不要只信 `php -v`，Web 环境的 PHP 版本可能和终端不是同一个：

```shell
# 命令行看到的
php -v
# 真正跑网站的那个（php-fpm 常出现在 9000 端口）
curl -s https://your-site/phpinfo.php | grep -i 'PHP Version'
# 或者看 fpm master 进程用的二进制
ps aux | grep php-fpm
```

如果暂时不能升级版本，可以把常量数组改成静态方法：

```php
// 5.6+ 合法
class Status
{
    const MAP = ['ok' => 1, 'fail' => 0];
}

// 5.4 下的等价写法
class Status
{
    public static function map()
    {
        static $map = ['ok' => 1, 'fail' => 0];
        return $map;
    }
}
```

还有一个隐蔽的情况：**常量里用了 `self::` 引用另一个常量**。5.6 支持常量表达式，5.6 之前连这个也不支持，报错信息同样指向这一行，但实际根因是常量表达式而非数组。看报错行里有没有 `self::` 就能区分。

---

*本文整理于 2017 年，当时线上 PHP 为 5.4；PHP 5.6 起常量数组已是标准特性。*