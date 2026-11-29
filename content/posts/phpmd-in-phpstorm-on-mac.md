---
title: "mac下phpStorm配置使用phpmd"
date: 2017-04-01T17:02:33+08:00
slug: "phpmd-in-phpstorm-on-mac"
categories: ["Software"]
tags: ["PHPMD", "PhpStorm"]
comments: true
summary: "如果说phpcs规范了php代码的规范，那么phpmd就是aa检测php代码错误的利器 >phpmd,short of PHP Mess Detector,is a tool that checks if you are"
ShowToc: true
---

如果说phpcs规范了php代码的规范，那么phpmd就是aa检测php代码错误的利器


<!--more-->

## 什么是phpmd

>phpmd,short of PHP Mess Detector,is a tool that checks if you aren’t making a mess of your code. Think of methods of hundreds of lines, classes that extend class after class after class, lack of documentation, nested loops, etc. PHP Mess Detector points out these culprits and aids into writing more manageable code.


## 安装phpmd
```shell
brew install phpmd
```
安装之后查看phpmd的路径
![20170401149103931820920.png](phpmd-in-phpstorm-on-mac/20170401149103931820920.png)
路径就是`/usr/local/bin/phpmd`

## 配置phpmd
``Preferences/Languages & Frameworks/PHP/Mess Detector``
![20170401149103941390595.png](phpmd-in-phpstorm-on-mac/20170401149103941390595.png)
点开`Local`后的`...`,输入phpmd的路径`/usr/local/bin/phpmd`,点击`Validate`进行验证
![20170401149103954380798.png](phpmd-in-phpstorm-on-mac/20170401149103954380798.png)


`Preferences/Editor/Inspections/PHP/PHP Mess Detector validation`

![20170401149103936778520.png](phpmd-in-phpstorm-on-mac/20170401149103936778520.png)
勾选中`PHP Mess Detector validation`,并选择右侧建议的`Options`规则，规则的说明参考：[https://phpmd.org/rules/index.html](https://phpmd.org/rules/index.html)：
![20170401149103968164148.png](phpmd-in-phpstorm-on-mac/20170401149103968164148.png)

## 使用phpmd
![20170401149103926528991.png](phpmd-in-phpstorm-on-mac/20170401149103926528991.png)

## 补充：规则集的选择和常见误报

### 默认规则集对老项目过于严厉

原文让你在 `Options` 里勾选建议的规则。PHPMD 默认自带六套：`cleancode`、`codesize`、`controversial`、`design`、`naming`、`unusedcode`。**全选会让一个正常的 Magento 项目瞬间出现几千条警告**——因为 `codesize` 会抱怨超长方法，而 Magento 1 的核心类动辄几百行。

务实的三步走：

1. 先只开 `unusedcode`（未使用的变量、私有方法、参数），误报率最低；
2. 再开 `naming`，统一方法名/变量名风格；
3. `codesize` 和 `design` 永远别在存量项目上开，它们适合新项目从第一行代码开始约束。

自定义规则用 XML 描述，比在 IDE 里一个个勾更可复现：

```xml
<?xml version="1.0"?>
<ruleset name="project">
    <rule ref="rulesets/unusedcode.xml"/>
    <rule ref="rulesets/naming.xml"/>
</ruleset>
```

然后在 PhpStorm 的 `Mess Detector` 配置里指向这个文件，同时提交进仓库。

### 路径同样写死在 `/usr/local/bin`

原文的 `/usr/local/bin/phpmd` 在 Apple Silicon 上应该是 `/opt/homebrew/bin/phpmd`。用 `which phpmd` 查实际路径，别照抄。

另外 brew 装的 `phpmd` 是**固定版本**的 PHP 脚本，如果它依赖的 PHP 版本和你项目的不一致，会报语法或扩展缺失的错误。项目里用 Composer 装一份更稳：

```bash
composer require --dev phpmd/phpmd
./vendor/bin/phpmd src/ text cleancode,codesize
```

### 它和 phpcs 的分工

原文那句话写得挺准：“phpcs 规范代码格式，phpmd 检测代码问题”。具体边界：

| 工具 | 关注 | 典型报错 |
|---|---|---|
| phpcs | 格式与风格（缩进、空格、命名约定） | “Expected 1 space after comma” |
| phpmd | 结构与坏味道（复杂度、未使用、重复） | “Avoid unused local variables” |

两者不重叠，可以同时开，也可以统一由 `grumphp` 之类的钩子工具在提交前一起跑。

*本文整理于 2017-04，配置基于当时的 PhpStorm 与 brew 版 phpmd。上述补充按 Apple Silicon + Composer 方案书写。*
