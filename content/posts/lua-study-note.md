---
title: "Lua学习笔记"
date: 2017-01-03T22:23:05+08:00
slug: "lua-study-note"
categories: ["It"]
tags: ["Lua"]
summary: "开始学习Lua啦。 学会了就可以去搭建openApi平台 n(*≧▽≦*)n - Lua快，LuaJIT更快 - 用源码的方式安装LuaJIT 2.1版本，虽然是beta版本，但是比正式版本的2.0的效率高 - 安装好L"
---

开始学习Lua啦。
学会了就可以去搭建openApi平台 n(*≧▽≦*)n


<!--more-->
- Lua快，LuaJIT更快
- 用源码的方式安装LuaJIT 2.1版本，虽然是beta版本，但是比正式版本的2.0的效率高
- 安装好Lua后运行`ln -sf luajit-2.1.0-beta1 /usr/local/bin/luajit`才能在命令行使用luajit命令
- type()方法显示变量类型
- nil表示空类型
- boolean:0和false为假，其他为真
- 除单引号、双引号外可以用长括号的方式定义字符串,[[0级,[=[1级,[==[2级
- 字符串会内化（intern）,值相同的字符串存储在相同的地址中，比较两个字符串值是否相同即比较他们的地址是否一致
- 函数也是一种数据类型，有名函数的定义本质上是匿名函数对变量的赋值
- ^指数
- ~=不等于
- a and b a为nil返回a,否则返回b
- a or b a为nil返回b,否则返回a
- 不要在循环中进行大量的字符串的拼接，会生成很多新的字符串，用table和table.contact代替，或使用table.new
- ..用来进行字符串的拼接
- elseif和else if不同，else if表示在else中嵌套了if
- while语句有break，没有continue；没有do-while，有repeat
- repeat-until直到条件为真时结束
- for var=begin,finish(,step) do step可省略,默认为1，不想设置上限时，可以让finish=math.huge
- for i,v in ipairs(array) do 通过迭代器ipairs遍历数组中的值
- 其他迭代器包括：io.lines迭代文件中的每行;pairs迭代table元素；string.gmatch迭代字符串
- ipairs()可以被JIT编译，pairs()只能被解释执行。在性能敏感的场景，避免对表遍历
- return只能写在语句块的最后，一旦执行了return语句，该语句之后的所有语句都不会再执行
- 全局变量会污染全局变量空间，有性能损耗，尽量使用局部变量和局部函数：local

## 补充：几条需要更正的说法

这篇笔记是边学边记的，绝大多数条目经得起检验，但有几处表述在今天的 Lua 上不再准确，用之前最好知道。

### LuaJIT 2.1 早已不是 beta

原文说“虽然是 beta 版本，但是比正式版 2.0 的效率高”。这在 2017 年是准确的描述，但 LuaJIT 2.1 的滚动版本一直以 `2.1.0-beta3` 的名义发布，**实际上已经是社区事实上的稳定版本**，绝大多数生产环境用的就是它。真正的 LuaJIT 2.1 release 到 2023 年才发布。

需要区分两件事：LuaJIT 和官方 Lua 是**两个不同的实现**，不是版本关系。官方 Lua 现在是 5.4（引入整数子类型和 `<const>`/`<close>` 属性），LuaJIT 长期停留在 Lua 5.1 语法加部分 5.2 扩展。**依赖 `table.new` 这类扩展的代码无法在官方 Lua 上运行**，反过来用 5.4 整数语义写的代码在 LuaJIT 上行为可能不同。

### `table.contact` 应为 `table.concat`

原文写“用 table 和 `table.contact` 代替”，实际函数名是 **`table.concat`**（拼接、连接），`contact` 是笔误。这个函数接受一个 table 和可选分隔符，返回拼接后的字符串：

```lua
local parts = {}
for i = 1, 1000 do
    parts[#parts + 1] = tostring(i)
end
local s = table.concat(parts, ",")
```

注意它要求 table 是**连续数组**（下标 1..n），遇到 nil 会中断。

### `for` 里“不能设置上限”的说法

原文写“不想设置上限时，可以让 finish = math.huge”。这个写法能用，但更常见的做法是 `while true do ... break ... end`，因为 `math.huge` 循环配合浮点累加在极端情况下可能不精确。另外要记住 **Lua 数值 for 的上限是“含”的**（`for i = 1, 3` 执行 3 次），和 C 家族习惯不同。

### `ipairs` 与 `pairs` 的性能差异有前提

原文“ipairs 可被 JIT 编译、pairs 只能解释执行”这条，前提是**表结构在编译期能被推断为数组**。如果表里混入了字符串键，或者在中途被修改，JIT 会退化回解释执行，这时两者性能差别就消失了。

更实际的风险不在性能而在语义：`ipairs` 遇到第一个 `nil` 就停，因此下面是经典陷阱：

```lua
local t = {1, nil, 3}
for i, v in ipairs(t) do print(i, v) end   -- 只打印 1  1
print(#t)                                   -- 长度未定义，可能是 1、3 或别的
```

**不要在序列中间挖洞**。需要稀疏结构时用 `pairs` 或显式记录长度。

### 字符串内化的描述是对的，但有边界

“值相同的字符串存储在同一地址”这条在 Lua 里成立（字符串是 interned 的），但**不要据此用 `==` 判断性能**——Lua 的 `==` 本来就先比长度和类型再比内容指针，字符串比较一直很快。真正需要避免的是在循环里反复拼接生成新字符串，这一点原文写对了。

*本文整理于 2017-01，笔记内容基于 Lua 5.1/LuaJIT 2.1 的边学边记。上述补充按当前 Lua 5.4 与 LuaJIT 2.1 release 书写。*
