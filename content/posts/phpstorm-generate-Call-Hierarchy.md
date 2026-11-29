---
title: "phpstorm生成函数调用关系"
date: 2017-10-16T16:25:39+08:00
categories: ["Software"]
tags: ["PhpStorm"]
ShowToc: true
comments: true
summary: "知乎上有人提问如何生成函数调用路程图 原问题见： https://www.zhihu.com/question/34495043/answer/244410441"
slug: "phpstorm-generate-call-hierarchy"
---

知乎上有人提问如何生成函数调用路程图

原问题见：
https://www.zhihu.com/question/34495043/answer/244410441



<!--more-->

phpstorm也有检查函数调用这个功能

在偏好设置中搜索关键字 Call Hierarchy

找到快捷键 ctrl+alt+h

<img src="phpstorm-generate-Call-Hierarchy/20171016150814248321882.png" />


使用效果如下：

选中一个函数array_slice，按快捷键，在右边生成了该函数所有的调用关系

与查看用例find usage不同的是，Call Hierarchy功能会递归的寻找用例的用例，直到找到没有入口函数为止

<img src="phpstorm-generate-Call-Hierarchy/20171016150814276075001.png" />

## 补充：Call Hierarchy 与 Find Usages 的实际差别

### 递归深度与范围不同

原文说“Call Hierarchy 会递归寻找用例的用例，直到找到没有入口函数为止”，这个描述是对的，但要补一句关键差异：**Find Usages 默认只找直接引用，Call Hierarchy 是沿着调用链一路上溯**。

排查“这个方法到底是谁调进来的”时，用 Call Hierarchy 能一次看到完整链路；想改函数签名时，用 Find Usages 看所有调用点更直接（它还能按文件、测试代码过滤）。

### 用 PHP 时要注意动态调用

这是原文没提、但用 PHP 时最容易踩空的地方：**PHP 有大量运行时才确定的调用**，静态分析看不到：

```php
$method = 'getData';
$obj->$method();                 // 变量方法名
call_user_func([$obj, 'getData']);   // 回调字符串
Mage::getModel('sales/order')->load(); // Magento 的魔术方法
```

这些调用 **Call Hierarchy 全都不会显示**。所以在 Magento 这类重魔术方法的框架里，Call Hierarchy 找到的只是“静态可见的那部分”，不代表完整调用关系。真要追动态派发，`grep` 加运行时打点比 IDE 更可靠。

### 快捷键在不同 keymap 下不一样

原文写的是 `Ctrl + Alt + H`。这个键位是 **macOS 默认（macOS keymap）** 的组合。如果你像原文另一篇笔记那样把 keymap 换成了 Sublime 或 Atom 风格，这个快捷键会跟着变，甚至可能被占用。

两个稳妥的进入方式：

- `Navigate > Call Hierarchy`（菜单栏），或者连续按两次 `Shift` 打开 Search Everywhere，输入 `Call Hierarchy`
- `Option + Command + H` 是“Show Call Hierarchy”的另一种默认绑定，视 keymap 而定

在设置里搜 `Call Hierarchy` 能看到当前实际的绑定，比记 dead key 靠谱。

### 生成“调用图”这件事它做不到

原文标题是“生成函数调用关系”，但 Call Hierarchy 给的是**树形列表**，不是能贴进文档的流程图。知乎那个问题问的“调用路程图”需要导出图片，PhpStorm 没有这个能力。

真要做可视化，主流做法是用外部工具扫描源码生成：

```bash
# 生成 PHP 代码的结构图，需先装 graphviz
composer require --dev clue/graph-composer
graph-composer show src/ | dot -Tpng -o structure.png
```

或者用 `php-parser` 之类工具自己遍历 AST。IDE 的 Call Hierarchy 适合**即时导航**，不适合**出图**，两者的目标不同。

*本文整理于 2017-10，快捷键基于当时的 macOS keymap。上述补充按当前 PhpStorm 书写。*
