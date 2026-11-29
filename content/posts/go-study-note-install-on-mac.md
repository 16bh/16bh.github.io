---
title: "go学习笔记：安装并运行hello world"
date: 2017-04-11T11:53:15+08:00
slug: "go-study-note-install-on-mac"
categories: ["It"]
tags: ["Go"]
comments: true
summary: "- homebrew安装go - 配置环境变量 - 在终端运行go程序。 查看安装的路径： 编辑~/.zshrc 保存后执行 新建文件hello.go，编辑如下并保存 在终端执行 也可以先用build命令编译，再执行 >"
ShowToc: true
---

- homebrew安装go
- 配置环境变量
- 在终端运行go程序。


<!--more-->

# 通过homebrew安装go

```shell
brew update
brew install go
```

查看安装的路径：

```shell
➜  ~ which go
/usr/local/bin/go
```



# 添加环境变量

编辑`~/.zshrc`

```
export GOROOT=/usr/local/opt/go/libexec
export GOPATH=$HOME/go
export PATH=$PATH:$GOROOT/bin:$GOPATH/bin
```
保存后执行

```
source ~/.zshrc
```


# 在终端环境运行go程序

新建文件`hello.go`，编辑如下并保存
``` go ~/code/go/src/hello.go
// hello.go
package main
import "fmt"

func main() {
  fmt.Printf("Hello, world!")
}
```

## go run
在终端执行
```shell
cd ~/code/go/src/hello.go
go run hello.go
```
<img src="go-study-note-install-on-mac/20170727150113791458287.png"/>


## go build
也可以先用`build`命令编译，再执行

```
go build hello.go  //生成可执行文件hello
./hello
```

<img src="go-study-note-install-on-mac/20170727150114608372047.png" />


## go tool objdump 查看执行过程

>[https://golang.org/cmd/objdump/](https://golang.org/cmd/objdump/)
> Objdump prints a disassembly of all text symbols (code) in the binary. If the -s option is present, objdump only disassembles symbols with names matching the regular expression.

```
go build hello.go
go tool objdump -s "main\.main" hello
```

<img src="go-study-note-install-on-mac/20170727150114621467973.png" />

# 参考
>https://golang.org/doc/install?download=go1.8.1.darwin-amd64.pkg


## 补充：这些步骤在今天已经不需要了

原文写于 2016 年，当时 Go 还在 1.6/1.7 阶段，装完必须手动配 `GOROOT`、`GOPATH` 三件套，代码必须放在 `$GOPATH/src` 下。**从 Go 1.11 引入模块、Go 1.16 默认开启模块模式之后，这些约定基本作废了。**

### 不用再设的三个环境变量

| 原文 | 现在 |
|---|---|
| `export GOROOT=/usr/local/opt/go/libexec` | 不用设。`brew install go` 装完 `go` 自己知道根目录在哪，手动设反而容易和实际安装路径不一致 |
| `export GOPATH=$HOME/code/go` | 不用设。默认值是 `~/go`，只在 `go install` 装二进制时用到 `$GOPATH/bin` |
| `export PATH=$GOPATH/bin:$PATH` | 只在这一条还有用：想让 `go install` 装的命令行工具能在终端直接调用时，要把 `~/go/bin` 加进 `PATH` |

现在 `go env` 能看到全部路径，不需要凭记忆配：

```bash
go env GOROOT GOPATH GOMODCACHE
```

如果确实要改（比如把模块缓存挪到外置盘），用 `go env -w GOFLAGS=...` 写进 `go env -w` 的配置文件，比 `export` 更可靠——`export` 只对当前终端生效，换个 IDE 或新开窗口就丢。

### 代码不用再放进 `src` 目录

原文的 `cd ~/code/go/src/hello.go` 有两个问题：

1. **`hello.go` 是文件不是目录**，`cd` 到文件会报 `Not a directory`，应该进到所在目录；
2. 项目不必再放在 `$GOPATH/src` 下，任意目录 `go mod init` 就是独立项目。

今天起一个项目的标准动作：

```bash
mkdir hello && cd hello
go mod init example.com/hello     # 生成 go.mod，项目身份就建立了
cat > main.go <<'GO'
package main

import "fmt"

func main() {
    fmt.Println("Hello, 世界")
}
GO
go run .
```

`go mod init` 里的模块路径不要求真实存在，但如果你打算把它发布给别人 `go get`，就得是真实可解析的路径（通常就是仓库地址）。

### `go install ./...` 相关

原文最后一步是 `go install ./...` 把项目装到 `$GOPATH/bin`。今天绝大多数情况直接用 `go build` 在当前目录产出二进制就够了；只有做**可执行工具**（给别的项目调用）时才需要 `go install`，而且 Go 1.16 后 `go install` 不再改 `go.mod`，也不会把依赖偷偷加进去。

### objdump 那一步要先产出二进制

原文直接 `go tool objdump -s main\.main $GOPATH/bin/hello`。今天 `go run` 的产物在临时目录、跑完即删，`go tool objdump` 找不到目标。正确顺序是先构建再反汇编：

```bash
go build -o hello .
go tool objdump -s main\.main ./hello
```

`-s` 是正则，`main\.main` 中间的 `\` 是为了不让 `.` 被当成通配符。

### 卸载

```bash
brew uninstall go
rm -rf ~/go          # 模块缓存与已装工具，体积可能几个 G
```

*本文整理于 2016 年，命令基于 Go 1.6/1.7 + Homebrew。上述补充按 Go 1.21+ 的现状书写，若你的 Go 版本更老，以原文为准。*
