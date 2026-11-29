---
title: "mac环境sublime配置php编译环境"
date: 2016-06-28T14:35:34+08:00
slug: "sublime-php-build-system-on-mac"
categories: ["Software"]
tags: ["Sublime", "PHP"]
summary: "有时候在写php代码的时候，需要写一些短小的脚本测试，比如empty(),is_null()函数碰到null、false、0等变量时的结果 这些脚本可能就两三句话，想要运行的话，比较麻烦,幸好sublime自带的编译环境"
---

> 有时候在写`php`代码的时候，需要写一些短小的脚本测试，比如`empty()`,`is_null()`函数碰到`null`、`false`、`0`等变量时的结果

> 这些脚本可能就两三句话，想要运行的话，比较麻烦,幸好`sublime`自带的编译环境也支持php,不过需要我们进行一些配置




先确认你的`php`已经加入了环境变量

<!--more-->

选择`Tools`>`Build System`>`New Build System`

![](sublime-php-build-system-on-mac/1468218966073.png)

在弹出的文件中添加如下内容：

``` sublime-build ~/Library/Application Support/Sublime Text 3/Packages/User/php.sublime-build
{
    "cmd": ["php", "$file"],
    "file_regex": "php$",
    "selector": "source.php"
}
```

保存并命名为`php.sublime-build`

新建一个测试的`php`文件,输入以下内容，按`Command`+`B`即可编译

![](sublime-php-build-system-on-mac/1468219622854.png)

## 补充：Build System 里的 `cmd` 路径必须调整

Sublime 的 Build System 是一个 JSON（后缀 `.sublime-build`），核心是 `cmd` 数组。原文把 PHP 路径写成了 `/usr/local/bin/php`，这在三种情况下会失效：

1. **Apple Silicon**：Homebrew 的路径是 `/opt/homebrew/bin/php`。
2. **PHP 多版本**：用 brew 装了 8.x 和 7.4 两个版本，`/usr/local/bin/php` 只是个软链，切版本后会跟着变。
3. **用 Herd 或 MAMP**：PHP 根本不在 PATH 里。

更稳的写法是用 `shell_cmd` 并依赖 PATH：

```json
{
  "shell_cmd": "php \"$file\"",
  "file_regex": "^PHP (Parse|Fatal) error: (.*) in (.*) on line ([0-9]+)",
  "selector": "source.php"
}
```

`file_regex` 一定要写对，否则报错信息里的行号点了不会跳转——这是 Build System 最容易被忽略、却最影响体验的一行。

*本文整理于 2017 年，2026 年 11 月补写。*

## 补充：这个 build system 今天依然可用

### 1. 原文配置是正确的

```json
{
    "cmd": ["php", "$file"],
    "file_regex": "php$",
    "selector": "source.php"
}
```

这里**用 `php` 而不是绝对路径**是聪明的做法——它会走你 shell 的 PATH。但要注意：

- **Sublime 的 PATH 不一定等于终端里 `~/.zshrc` 的 PATH**。用 Homebrew 装的 PHP 不在 `/usr/bin`，如果 Sublime 在 GUI 里启动，可能根本找不到 `php`。
- 解决办法：首选项里加 `"env": {"PATH": "/opt/homebrew/bin:/usr/bin:/bin"}` 到**这个 build system** 里，比改全局设置精准。

### 2. `file_regex` 这行其实写错了

原文的 `"file_regex": "php$"` 是无效的正则。正确的 `file_regex` 需要**捕获组**来提取文件名和行号，让错误可以点击跳转：

```json
"file_regex": "^(.*?):(\\d+):(\\d+):\\s*(.*)$"
```

对应 PHP 的错误格式 `file.php:12:5: message`。

### 3. 今天更省事的替代

如果只是想**跑几行 PHP 验证一下**，根本不需要编辑器：

```shell
php -r 'var_dump(empty(null), empty(0), is_null(false));'
```

或者用 **Tinker**（Laravel）、**`php artisan tinker`** 做交互式验证，比「写临时文件 → Cmd+B → 看输出」快得多。

### 4. 一条习惯建议

原文的场景是「测试 `empty()` 碰到 `null/false/0` 的结果」——这类**语言语义问题**其实用单元测试记下来更值得：

```php
$this->assertFalse(empty(0));
```

写进测试，下次忘了直接跑一遍，不用再开编辑器临时试。

*本文整理于 2016 年，2026 年 11 月补充。*
