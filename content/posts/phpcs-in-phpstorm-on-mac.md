---
title: "mac下phpStorm配置使用phpcs"
date: 2017-04-01T15:19:22+08:00
slug: "phpcs-in-phpstorm-on-mac"
categories: ["Software"]
tags: ["PHPCS", "PhpStorm"]
comments: true
summary: "phpStorm支持psr的规范 那么安装完成后的路径就是： /usr/local/Cellar/php-code-sniffer/2.8.1/bin/phpcs Preferences/Languages & Fram"
ShowToc: true
---

phpStorm支持psr的规范

<!--more-->

## 安装phpcs
```
brew install php-code-sniffer
```
![20170401149103125567067.png](phpcs-in-phpstorm-on-mac/20170401149103125567067.png)

那么安装完成后的路径就是：
`/usr/local/Cellar/php-code-sniffer/2.8.1/bin/phpcs`

## 在phpstorm设置phpcs
`Preferences/Languages & Frameworks/PHP/Code Sniffer`

![20170401149103018893226.png](phpcs-in-phpstorm-on-mac/20170401149103018893226.png)
选择之前phpcs的路径，填写后可以点击`Validate`按钮验证
![20170401149103016925714.png](phpcs-in-phpstorm-on-mac/20170401149103016925714.png)


## 在phpstorm设置psr提示
`Preferences/Editor/Inspections/PHP/PHP Code Sniffer validation`
![20170401149103222765152.png](phpcs-in-phpstorm-on-mac/20170401149103222765152.png)
修改`Severity`后的错误级别，默认是`Weak Warning`
点击`Coding standard`选项后的刷新按钮刷新列表，在列表中选择`PSR2`




## 补充：路径写死和 PSR2 的现状

### 那个硬编码路径一定会失效

原文的 `/usr/local/Cellar/php-code-sniffer/2.8.1/bin/phpcs` 把**版本号写死**在路径里。brew 一升级，目录名从 `2.8.1` 变成 `3.7.2`，PhpStorm 里的配置就指向一个不存在的文件，且报错信息只是“找不到”，不会提示你版本变了。

正确做法是用 brew 建立的稳定软链：

```bash
which phpcs     # /opt/homebrew/bin/phpcs 或 /usr/local/bin/phpcs
```

注意 Apple Silicon 机器上 brew 的前缀是 `/opt/homebrew`，Intel 机器是 `/usr/local`。原文的 `/usr/local/Cellar` 在 M 系列 Mac 上根本不存在——这是从 Intel 机器迁移配置时最常见的踩空点。

### 也可以完全不用系统级安装

如果不想污染全局环境，装成项目依赖更可控，版本跟着 `composer.json` 走：

```bash
composer require --dev squizlabs/php_codesniffer
./vendor/bin/phpcs --standard=PSR12 src/
```

PhpStorm 里指向 `<项目根>/vendor/bin/phpcs` 即可。

### PSR2 已被 PSR-12 取代

原文的 `Coding standard` 下拉里选的是 `PSR2`。**PSR-12 在 2019 年正式发布，取代 PSR-2**，主要变化：类的左花括号可以另起一行也可同行（PSR-2 强制另起）、`?:` 两侧空格的规则明确化、类常量可见性必须显式声明。

新项目选 `PSR12`。下拉列表里如果没有，点旁边的刷新按钮让它重新扫描标准目录——原文说的“点击 Coding standard 选项后的刷新按钮”就是这个，但**刷新是扫描 phpcs 的安装路径**，路径填错时列表永远空，看起来像“PhpStorm 不支持 PSR12”。

### 检查只在“Inspections”开启时才跑

原文配置了两个地方，容易混淆：`Languages & Frameworks > PHP > Code Sniffer` 只是告诉 IDE **phpcs 在哪**；真正让错误出现在编辑器里的是 `Editor > Inspections > PHP > PHP Code Sniffer validation` 勾选并设 Severity。只配了前者，代码下面不会有任何波浪线。

*本文整理于 2017-04，截图基于当时的 PhpStorm 与 phpcs 2.8.1。上述补充按 phpcs 3.x + PSR-12 书写。*
