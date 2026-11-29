---
title: "go学习笔记 - 语法"
date: 2017-07-31T18:16:25+08:00
slug: "go-study-note-grammar"
categories: ["It"]
tags: ["Go"]
ShowToc: true
comments: true
summary: "记录学习go语言过程中的一些语法知识。 - 语法简易 - 自动格式化代码，保证所有人代码风格一致 - 并发处理 - 垃圾回收 - 函数多返回值，返回错误 - 要有main包和main函数 - 变量必须要使用，引入的包必须"
---

<img src="go-study-note-grammar/20170802150164469935152.png" width="492" height="297"/>

记录学习go语言过程中的一些语法知识。


<!--more-->

# 特点

- 语法简易
- 自动格式化代码，保证所有人代码风格一致
- 并发处理
- 垃圾回收
- 函数多返回值，返回错误


# 代码规范

- 要有main包和main函数
- 变量必须要使用，引入的包必须要使用
- 表达式可以省略括号，不能省略花括号，左花括号必须在行尾

``` go
package main

import (
	"fmt"
)

func main() {
	a := 3
	if a > 1 {
		fmt.Printf("%T,%v", a, a)
	}
}
```

# 包

引入多个包

```go
package main

import (
	"fmt"
	"math"
)
```
不可以import未被使用的包

# 变量


``` go
var a int8 = 4
var a = 4
a := 8    //:=只能用在函数内
```

byte: unit8

rune: int32


# 自增

不能前置，不能用作表达式

```go
a++;  //right
++a;  //wrong
if (a++) {  //wrong
```

# 数组及遍历

``` go
package main

func main() {
	a := [3]int{1, 2, 3}
	for i, s := range a {
		println(i, s)
	}
}
```


# 指针
指针不能运算

``` go
package main

func main() {
	a := 3
	var p *int = &a
	print(*p)
}
```
# switch

对比下php和go的swithc语句

``` php
<?php
$a = 1
switch ($a) {
    case 1:
    case 2:
        echo 1;
        break;
    case 3:
        echo 3;
        break;
    default:
        echo 'default';
        break;
}
```

输出为1

``` go
package main

func main() {
	a := 1
	switch a {
	case 1:
	case 2:
		println(1)
		break
	case 3:
		println(3)
	default:
		break
	}
}
```

输出为空

go会自动在语句为空的case后面补上break，相当于没有执行任何操作

要实现php中的多个case执行相同的语句，应该使用下面的写法：

``` go
case 1,2:
	println(1)
	break
```

# for
初始语句和结束语句可以省略

```go
for sum < 1000 {
	sum += sum
}
```

# 函数
需指定入参和出参的类型，可以返回多个值

```go
//x后面的int可省略，根据王垠的博客说的最好保留
func add(x int, y int) int {
	return x + y
}
```

# defer

```go
package main

import "fmt"

func main() {
	defer fmt.Println("world")

	fmt.Println("hello")
}
```

>输出结果：

>hello
>
>world

# struct
用点号`.`访问结构体中的字段

```go
type Vertex struct {
	X int
	Y int
}
```

# slice

```go
s := []int{2, 3, 5, 7, 11, 13}

//slice长度
len(s)

//slice转string,第二个参数是分隔符
strings.Join(s,'_')

//打印slice
fmt.Printf("%v", s)
```

# map

# 函数

函数可以作为函数的入参

闭包

>Go 函数可以是一个闭包。闭包是一个函数值，它引用了函数体之外的变量。 这个函数可以对这个引用的变量进行访问和赋值；换句话说这个函数被“绑定”在这个变量上。

# 并发
goroutine
channel

```go
ch <- v    // 将 v 送入 channel ch
v := <-ch  // 从 ch 接收，并且赋值给 v
```

# 错误处理

# gc


# 参考

- [官网tutorial](https://tour.go-zh.org/list)
- [《Go语言学习笔记》，雨痕著](https://github.com/qyuhen/book)
- [王垠：对Go语言的综合评价](http://www.yinwang.org/blog-cn/2014/04/18/golang)

## 补充：几处会直接编译不过的地方

### `strings.Join` 的第二个参数必须是 string

原文示例写成 `strings.Join(s, '_')`，这行**编译不过**：

```
cannot use '_' (untyped rune constant 95) as string value in argument to strings.Join
```

单引号在 Go 里表示 rune（字符），双引号才是字符串。正确写法：

```go
strings.Join(s, "_")
```

如果确实拿一个 rune 当分隔符，得显式转换：`strings.Join(s, string('/'))`。这一点在新手代码里非常常见，因为 PHP/JS 里单双引号等价，肌肉记忆会带错。

### `switch` 不需要 `break`，但 `fallthrough` 是另一回事

原文说“Go 的 switch 每个 case 结束后会自动 break”，这是对的，也是 Go 相对 C/Java 最大的省事之处。但要注意反向的坑：**如果真想让上一个 case 继续往下执行，得显式写 `fallthrough`**，而且 `fallthrough` 只能用在 case 的最后一行、不能带条件。

```go
switch n {
case 1:
    fmt.Println("one")
    fallthrough          // 会继续执行 case 2 的语句
case 2:
    fmt.Println("two")
}
```

另外 Go 的 `switch` 可以不带表达式（等价于 `switch true`），这时每个 case 就是一个布尔条件，比一长串 `if/else if` 清爽得多。

### `defer` 的求值时机

原文提到 `defer` 在函数返回前执行，但漏了更关键的一半：**参数在 `defer` 语句出现的那一刻就求值了**，只是函数调用推迟。

```go
func f() {
    i := 0
    defer fmt.Println("defer:", i)  // 这里 i 已经确定是 0
    i = 100
    fmt.Println("now:", i)          // 输出 now: 100
}
// 输出：
// now: 100
// defer: 0
```

要延迟读取变量值，得用闭包：`defer func() { fmt.Println(i) }()`。这个区别决定了“`defer` 关文件/释放锁时到底关的是哪个对象”，尤其是循环里的 `defer`。

### 循环里的 `defer` 与变量捕获

```go
for _, f := range files {
    fp, err := os.Open(f)
    if err != nil { return err }
    defer fp.Close()      // 全部在函数结束时才关，文件句柄会一直占着
}
```

大循环里这样写会耗尽文件描述符。应该把循环体抽成独立函数，让 `defer` 每次函数返回时就执行。顺带一提：**Go 1.22 起 `for` 循环变量每轮都是新变量**，之前那种“循环里起 goroutine 全都捕获到最后一个值”的经典 bug 已经不会发生了，但如果你读的是老代码或老教程，仍然要留意这个差异。

### `map` 的遍历顺序是随机的

原文列了 map 的用法但没提这点：Go 故意让 `range map` 的每次顺序不同，防止程序依赖顺序。需要有序输出必须自己排序：

```go
keys := make([]string, 0, len(m))
for k := range m { keys = append(keys, k) }
sort.Strings(keys)
for _, k := range keys { fmt.Println(k, m[k]) }
```

Go 1.21 起也可以用 `slices.Sorted(maps.Keys(m))` 一行搞定。

*本文整理于 2016 年，示例基于 Go 1.6/1.7。上述补充按 Go 1.21+ 的现状书写。*
