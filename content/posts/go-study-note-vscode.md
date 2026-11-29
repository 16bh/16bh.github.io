---
title: "go学习笔记：用vscode搭建go开发环境"
date: 2017-04-11T16:26:03+08:00
slug: "go-study-note-vscode"
categories: ["Software"]
tags: ["VSCode", "Go"]
comments: true
summary: "用vsc开发go。 command+,打开偏好设置 >否则使用vscode的调试功能的时候会报错： Failed to continue: \"Cannot find Delve debugger. Install fro"
---

用vsc开发go。

<!--more-->

# 安装Go插件
![20170411149189925767872.png](go-study-note-vscode/20170411149189925767872.png)

# 修改配置
`command+,`打开偏好设置

```
"go.gopath": "/Users/{user_name}/go",
"go.goroot": "/usr/local/opt/go/libexec"
```

# 安装 golang debug 插件 delve
```
brew install go-delve/delve/delve
```

>否则使用vscode的调试功能的时候会报错：
Failed to continue: "Cannot find Delve debugger. Install from https://github.com/derekparker/delve & ensure it is in your "GOPATH/bin" or "PATH"."

# 安装依赖
当vocode提示缺少以下依赖的时候，选择安装
若安装失败，在终端运行对应的命令
``` shell
go get -u -v github.com/nsf/gocode
go get -u -v github.com/rogpeppe/godef
go get -u -v github.com/golang/lint/golint
go get -u -v github.com/lukehoban/go-outline
go get -u -v sourcegraph.com/sqs/goreturns
go get -u -v golang.org/x/tools/cmd/gorename
go get -u -v github.com/tpng/gopkgs
go get -u -v github.com/newhook/go-symbols
go get -u -v golang.org/x/tools/cmd/guru
```

# 调试
`调试 - 添加配置`
![20170411149189954583746.png](go-study-note-vscode/20170411149189954583746.png)

修改`program`为文件路径

``` json ~/Documents/code/go/.vscode/launch.json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Launch file",
            "type": "go",
            "request": "launch",
            "mode": "debug",
            "program": "~/go"
        }
    ],
    "compounds": []
}
```

开始调试：

![20170411149189917370532.png](go-study-note-vscode/20170411149189917370532.png)



## 补充：这套配置在今天基本作废了

原文写于 2017 年，当时 Go 的 IDE 支持还处在“装一堆独立命令行工具让编辑器去调”的阶段。**今天的插件架构已经完全换了**，照原文配置会得到一个不通用的环境。

### `go.gopath` / `go.goroot` 已不是有效配置

原文里的两个设置项，在现在的 Go 插件里已经查不到（装了也静默无效）。Go 1.8 之后，插件直接调用 `go env` 获取这些路径，`GOROOT` 由 `go` 自己推断，`GOPATH` 有默认值 `~/go`。

如果确实需要覆盖（比如把模块缓存放到外置盘），用 `go env -w` 写进 Go 自己的配置文件，而不是写给编辑器：

```bash
go env -w GOMODCACHE=/Volumes/ssd/go/pkg/mod
```

这样所有工具（终端、IDE、CI）看到的是同一份配置，不会出现“终端能编译、编辑器报找不到包”。

### 那一长串 `go get -u -v ...` 可以直接删掉

原文列的 9 个工具（gocode、godef、golint、go-outline、goreturns、gorename、gopkgs、go-symbols、guru）里：

- `golint` 官方已归档，能力被并进 `staticcheck` 和 `golangci-lint`
- `guru` 被 `gopls` 取代
- `gocode` / `godef` / `go-outline` 这批是给早期补全用的，全部被 `gopls` 替代

现在只需要一个语言服务器：

```bash
go install golang.org/x/tools/gopls@latest
```

VSCode 装官方 Go 插件后，第一次打开 `.go` 文件会提示 `Installing gopls...`，选 `Install` 即可，**不需要再逐条执行 `go get`**。如果公司网络下载失败，问题通常出在 `go get` 的代理上，设一次就好：

```bash
go env -w GOPROXY=https://goproxy.cn,direct
```

### Delve 直接用 `go install`，不再走 brew

原文 `brew install go-delve/delve/delve` 那个 tap 已经不推荐使用，而且 brew 装的是**未链接调试信息的二进制**，调试时可能遇到源文件对不上。标准做法：

```bash
go install github.com/go-delve/delve/cmd/dlv@latest
which dlv     # 应该在 ~/go/bin/dlv
```

装完确认 `~/go/bin` 在 `PATH` 里，VSCode 插件才能找到它。macOS 上如果调试时报 `could not launch process: not permitted`，是系统的代码签名限制，需要在“隐私与安全性 - 开发者工具”里授权终端或 VSCode。

### `launch.json` 里的 `program` 写法

原文把 `program` 设成 `~/go`——**实际上不会工作**，因为 `program` 要指向包目录或 `main.go` 文件，而且 `~` 在 `launch.json` 里不一定被展开。正确写法是：

```json
{
    "name": "Launch Package",
    "type": "go",
    "request": "launch",
    "mode": "auto",
    "program": "${workspaceFolder}"
}
```

`mode: "auto"` 会自己判断该用 `debug` 还是 `test`；`program` 用 `${workspaceFolder}` 变量而不是硬编码路径，换机器、换目录都不用改。

### 调试单个文件之外

要在断点里传命令行参数，用 `args` 数组；要设环境变量用 `env`；调试测试用 `"mode": "test"` 并把 `program` 指到测试所在包。这些都在同一个 `launch.json` 里以多个 `configurations` 并存，不需要每次改文件。

*本文整理于 2017 年，示例基于当时的 VSCode Go 插件与 GOPATH 模式。上述补充按当前 gopls 架构书写。*
