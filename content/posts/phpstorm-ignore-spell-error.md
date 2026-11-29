---
title: "phpstorm忽略拼写错误"
date: 2017-08-21T11:23:39+08:00
slug: "phpstorm-ignore-spell-error"
categories: ["Software"]
tags: ["PhpStorm"]
ShowToc: true
comments: true
summary: "phpstorm会检查拼写单词的拼写错误 但是有时候会给我们造成困扰，比如我们公司的名称不是一个正规的单词就会报错 打开偏好设置 Editor > Spelling 将要忽略的单词添加到Accepted Words中"
---

phpstorm会检查拼写单词的拼写错误
但是有时候会给我们造成困扰，比如我们公司的名称不是一个正规的单词就会报错

<!--more-->

打开偏好设置

Editor > Spelling

将要忽略的单词添加到`Accepted Words`中

## 补充：拼写检查的三个层次

原文只说了一种做法（把词加进 Accepted Words）。实际上 PhpStorm 提供三个粒度，选错了会很痛苦。

### 三个层次，从窄到宽

| 做法 | 作用范围 | 适用场景 |
|---|---|---|
| 单次忽略（`Alt + Enter` → `Save to dictionary`） | 当前项目或全局词典 | 偶尔出现的业务词 |
| `Accepted Words` 列表 | 全局，所有项目 | 公司名、产品名 |
| 关闭整个 Inspection | 全局 | 不想用这个功能时 |

**原文给的是第二层 `Editor > Spelling`**。如果你只是某个类名老报错，用第一层更快——在红色波浪线上按 `Option + Enter`，选 `Save 'XxxYyy' to project dictionary`，它会在项目里生成一个 `.idea/dictionaries/` 下的词库文件。

### 项目级词典更适合团队

`Editor > Spelling > Accepted Words` 存的是**全局**设置，不进仓库，换机器就没了。要让全团队共享，用项目级词典：

1. 在波浪线上 `Option + Enter`，选 `Save to project-level dictionary`
2. 文件会生成在 `.idea/dictionaries/<用户名>.xml`

注意文件名带用户名——这是 PhpStorm 的默认行为，意味着**这份词典本身不应该提交**（会覆盖别人的）。真要团队共享，把条目手动合并到同一份 `.xml` 并提交 `.idea/`。

### 命名规范导致的“拼写错误”

PHP 里驼峰命名会让拼写检查误判，比如 `getUserIDByMid` 拆出的 `Mid` 不是词典里的词。这种情况下加词只是治标。

更彻底的做法是在 `Settings > Editor > Inspections > Spelling > Typo` 里调整“是否检查代码标识符”——关掉标识符检查，只检查注释和字符串，误报立刻减少一大半，且不影响真正该检查的文本内容。

*本文整理于 2017-08，界面基于当时的 PhpStorm。上述补充按当前 PhpStorm 书写。*
