---
title: "sublime搭建js编译环境及自动根据文件后缀选择对应的编译环境"
date: 2016-07-21T18:50:05+08:00
slug: "sublime-build-js-develop-environment"
categories: ["工具"]
tags: ["Sublime", "JavaScript"]
ShowToc: true
summary: "开始学习js,先在sublime上搭建js的编译环境 > 确保你的电脑已经安装了node.js 编译环境的搭建同之前搭建php的编译环境 菜单栏Tools > Build System > New Build Syste"
---

开始学习`js`,先在`sublime`上搭建`js`的编译环境

<!--more-->

# 搭建js编译环境

> 确保你的电脑已经安装了`node.js`

编译环境的搭建同之前搭建`php`的编译环境

菜单栏`Tools` > `Build System` > `New Build System`

在新建的文件中编辑如下内容（删除自动生成的内容）：

```
{
"cmd": ["/usr/local/bin/node", "$file"],
"selector": "source.js"
}
```

保存并命名为`js.sublime-build`，此时`sublime`的所有编译环境列表在`Tools` > `Build System` 中已经有`js`这一项了，选择它即可
![](sublime-build-js-develop-environment/1469098626551.png)
当你打开`javascript`文件时，按`Command`+`B`就可以编译程序了：
![](sublime-build-js-develop-environment/1469098738991.png)

# sublime中编译js时执行alert命令报错解决方法

`sublime`中无法执行浏览器的弹窗命令，代码中有`alert`的话会报如下错误：

> eferenceError: alert is not defined

`stackoverflow`提供了[解决方法](http://stackoverflow.com/questions/28999738/simulating-alerts-in-sublime-text),在`sublime`的`js`文件开头加入一下代码:

``` js
if((typeof alert) === 'undefined') {
    global.alert = function(message) {
        console.log(message);
    }
}
```
其实就是用`console.log`命令替换了`alert`命令，将要再弹窗中展示的问题直接打印输出

效果如下：
![](sublime-build-js-develop-environment/1469158250092.png)


# 让sublime自动选择编译环境

我们可以在`sublime`中对不同的语言搭建不同的编译环境

当搭建了多个编译环境的时候，选择 `Tools` > `Build System` > `Automatic`可以根据文件的后缀名自动选择对应的编译环境。





## 补充：Node 版本与 build system 的现状

### `"/usr/local/bin/node"` 这条路径在 Apple Silicon 上不对

原文把 node 的绝对路径写死在 build system 里。Apple Silicon 机器上 brew 装的前缀是 `/opt/homebrew`，node 在 `/opt/homebrew/bin/node`，原文的路径会报 `No such file or directory`。

更稳的写法是让 shell 去找：

```json
{
    "cmd": ["node", "$file"],
    "selector": "source.js"
}
```

把 `cmd` 数组第一个元素写成裸命令名，Sublime 会通过 PATH 解析。代价是 Sublime 的 PATH 可能和你终端的不一致（它继承了启动时的环境），从 Dock 启动的 Sublime 往往看不到 nvm/fnm 装的 node。

### 用 nvm/fnm 管理 node 时的坑

如果你用 nvm 或 fnm，node 的路径在 `~/.nvm/versions/node/vX.Y.Z/bin` 下，且随当前激活版本变化，**绝对不能在 build system 里写死**。两种做法：

1. 在 `~/.zshrc` 里配置好，然后从终端执行 `subl .` 启动 Sublime（继承终端的 PATH）；
2. 在 build system 里用 shell 包装：

```json
{
    "cmd": ["bash", "-lc", "node \"$file\""],
    "selector": "source.js",
    "shell": true
}
```

`-l` 让 bash 以登录 shell 运行，会加载你的 nvm 初始化，从而找到当前版本的 node。

### 这是“编译”还是“运行”？

原文标题写“js 编译环境”，实际做的是**用 node 运行这个文件**。这两个概念要分清：

- 用 node 跑 `.js`：这是运行（解释执行）
- 用 `babel`/`tsc`/`esbuild` 转成浏览器能用的代码：这才是编译

如果文件里用了 `import`/`export` 或 `.ts` 语法，直接 `node $file` 会报 `Cannot use import statement outside a module`。这时要么把文件改成 `.mjs`，要么在项目里配 `package.json` 的 `"type": "module"`，要么先用构建工具转译。

### 关于 `alert` 那个问题

原文提到“sublime 里执行 js 时 alert 报错”——原因很简单：**`alert`、`document`、`window` 都是浏览器提供的，node 里没有**。这不是配置问题，是运行环境不对。

想验证浏览器代码，两个办法：

1. 用浏览器打开一个 HTML，把 js 引进去（最直接）；
2. 用 `jsdom` 在 node 里模拟浏览器的全局对象，适合做自动化测试。

### Console 输出在哪

新版 Sublime 默认用 "Build With" 输出到面板，`console.log` 能看到。但如果脚本里有异步逻辑，面板可能在异步结果打印前就显示“Finished”，看起来像没输出——这时把输出改成写入文件或启动 `node --inspect` 更可靠。

*本文整理于 2016-07，写法基于当时的 Node 与 Sublime Text 2/3。上述补充按 Apple Silicon + 现代 Node 书写。*
