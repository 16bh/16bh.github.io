---
title: "phpStorm格式化代码设置等号对齐"
date: 2017-04-06T21:41:56+08:00
slug: "phpstorm-code-style-wrapping-and-braces"
aliases:
  - "/2017/04/06/phpstorm-code-style-wrapping=-and-braces/"
categories: ["Software"]
tags: ["PhpStorm"]
comments: true
summary: "- 格式化代码 - 变量按等号=对齐 - 数组键值对按=>对齐 选择Reformat Code后,phpStorm会按照设置好的code style，自动格式化代码 路径：Editor/Code Style/PHP/Wr"
ShowToc: true
---

![20170406149148651479249.png](phpstorm-code-style-wrapping=-and-braces/20170406149148651479249.png)

- 格式化代码
- 变量按等号=对齐
- 数组键值对按=>对齐

<!--more-->

## 格式化代码

选择`Reformat Code`后,phpStorm会按照设置好的code style，自动格式化代码

![2017040614914862099563.png](phpstorm-code-style-wrapping=-and-braces/2017040614914862099563.png)

## 设置code style，实现等号对齐
路径：`Editor/Code Style/PHP/Wrapping and Braces`
勾选前

![20170406149148630999516.png](phpstorm-code-style-wrapping=-and-braces/20170406149148630999516.png)

勾选后

![20170406149148632661565.png](phpstorm-code-style-wrapping=-and-braces/20170406149148632661565.png)


## 设置code style,实现数组内键值对对齐
路径：`Editor/Code Style/PHP/Other`

勾选前
![20170406149148640886799.png](phpstorm-code-style-wrapping=-and-braces/20170406149148640886799.png)

勾选后
![20170406149148644388972.png](phpstorm-code-style-wrapping=-and-braces/20170406149148644388972.png)

## 补充：在今天的 PhpStorm 里怎么找这两个开关

原文的路径 `Editor/Code Style/PHP/Wrapping and Braces` 依然有效，但要先说明一个前提：**这两个对齐是“排版选项”，不是“代码规范”**，开启后会和你选的 PSR 标准打架。

### 等号对齐的副作用

打开“按等号对齐”后，只要有一个变量名变长，整段都会被重新缩排：

```php
// 对齐后
$a      = 1;
$longer = 2;

// 加一个超长变量名后，Reformat Code 会把整块推倒重排
$a                  = 1;
$longer             = 2;
$extremelyLongName  = 3;
```

这在多人协作里会造成**大量纯空白 diff**——改一行代码，提交里显示改了二十行。PSR-12 并没有要求对齐，所以带 PHP-CS-Fixer 或 phpcs 检查的项目里，本地开了对齐会在 CI 上直接报格式错。团队项目建议关掉，只在个人小项目里用。

### 对话框里的位置变了

新版 PhpStorm（2023 及以后）把设置项从 `Editor > Code Style` 挪进了同一个面板但换了分组名，搜索比逐层点更靠谱：

- 等号对齐：搜索框输入 `align`，找 `Align consecutive assignments`
- 数组箭头对齐：搜索 `align`，找 `Align key-value pairs`

搜索框在设置对话框左上角，输入英文关键字比在中文界面里逐层找快得多。

### 关于“数组内键值对对齐”

原文放在 `PHP/Other` 下的是 `Align key-value pairs`，勾选后 `=>` 会对齐。注意它只对**多行数组**生效，写成单行 `['a' => 1, 'b' => 2]` 不会变化。

### 想批量统一格式，别靠 IDE

IDE 的 Reformat 依赖每个人本地的设置，团队里必然不一致。正确做法是把规则写进仓库，用命令跑：

```bash
composer require --dev squizlabs/php_codesniffer
./vendor/bin/phpcbf --standard=PSR12 src/    # 自动修复
./vendor/bin/phpcs --standard=PSR12 src/     # 只检查，CI 里用这个
```

`phpcbf` 是 `phpcs` 的配套修复器，两者规则同源。把设置放进 `phpcs.xml` 提交到仓库，任何人的编辑器都能读到同一份规则。

*本文整理于 2017-04，截图基于当时的 PhpStorm 2016/2017 界面。上述补充按 PhpStorm 2023+ 书写。*
