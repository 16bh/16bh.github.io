---
title: "一些psr2规范示例"
date: 2017-04-01T16:19:26+08:00
slug: "some-psr-error"
categories: ["PHP"]
tags: ["PHP"]
comments: true
summary: "给phpStorm安装phpcs之后，碰到的psr问题都记录下来 - A file SHOULD declare new symbols (classes, functions, constants, etc.) and"
---

给phpStorm安装phpcs之后，碰到的psr问题都记录下来

<!--more-->

- A file SHOULD declare new symbols (classes, functions, constants, etc.) and cause no other side effects, or it SHOULD execute logic with side effects, but SHOULD NOT do both.

PHP代码中应该只定义类、函数、常量等声明，或其他会产生 从属效应 的操作（如：生成文件输出以及修改.ini配置文件等），二者只能选其一；

- The closing brace for the class must go on the next line after the body

 类的开始花括号({)必须写在函数声明后自成一行，结束花括号(})也必须写在函数主体后自成一行


```php
<?php

class Text
{
    public function test()
    {
        test;
    }
}//正确
```

```php
<?php

class Text
{
    public function test()
    {
        test;
    }

}//错误,类的结束花括号应该紧邻body
```

![20170401149103534322168.png](some-psr-error/20170401149103534322168.png)

-  Each class must be in a namespace of at least one level(a top-level vendor name)

根据规范，每个类都独立为一个文件，且命名空间至少有一个层次：顶级的组织名称（vendor name）

```php
//正确写法
<?php
// PHP 5.3及以后版本的写法
namespace Vendor\Model;

class Foo
{
}
```

```php
//错误写法
<?php

class Foo
{
}
```

- Class name "A_B_C_D" is not in camel caps format

类的命名要遵循大写开头的驼峰命名规范

- 参数以分布在多行，随后的行应该缩进一次。如果这么做，第一项应该 在下一行，而且每一个参数独占一行；
![20170405149139889813936.png](some-psr-error/20170405149139889813936.png)

```php
//错误
$className->funcName($param1, $param2, $param3mayhaveaveryverylongnamelongerthen120words);

```


```php
//正确
$className-> funcName(
                        $param1,
                        $param2,
                        $param3mayhaveaveryverylongnamelongerthen120words
                    );
```

## 补充：PSR-2 已经不是当前标准

原文整理的是 PSR-2 的典型报错。这套规则本身没错，但 2019 年 PHP-FIG 发布了 **PSR-12**，取代了 PSR-2，主要变化有：

| 项目 | PSR-2 | PSR-12 |
|---|---|---|
| 类的左花括号 | 下一行 | 下一行（不变） |
| 方法的左花括号 | 下一行 | 下一行（不变） |
| `elseif` / `else` | 新行 | `} elseif (` 同一行开头，**不允许拆成两行** |
| 多行方法签名 | 未规定 | 左括号后必须换行，每参数一行，右括号与 `)` 独占一行 |
| `null` / `true` / `false` | 未规定 | 必须小写 |
| `use` 语句 | 未规定 | 按字母序，每组之间空行 |

实际操作上，与其背规则，不如直接跑工具：

```bash
composer require --dev squizlabs/php_codesniffer
./vendor/bin/phpcs --standard=PSR12 app/
./vendor/bin/phpcbf --standard=PSR12 app/   # 自动修可修的部分
```

Magento 2 项目用的是自己的标准（`Magento2`），比 PSR-12 更严格，不要直接套 PSR-12 去跑。

*本文整理于 2017 年，2026 年 11 月补写。原文的 PSR-2 条目依然有效，但新项目应直接对齐 PSR-12。*
