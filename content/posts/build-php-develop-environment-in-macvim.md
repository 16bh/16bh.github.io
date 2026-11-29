---
title: "把VIM打造成php开发的IDE需要哪些插件"
date: 2016-07-01T02:23:07+08:00
slug: "build-php-develop-environment-in-macvim"
categories: ["PHP"]
tags: ["PHP", "Vim"]
summary: "2018-10-16：现在老实多了，基本只用IDE，不瞎折腾编辑器了 --- php开发必备插件列表： （一）Vundle：管理vim插件的插件，必备 （二）nerdtree：文件目录 （三）nerdtree-git-p"
---

2018-10-16：现在老实多了，基本只用IDE，不瞎折腾编辑器了

---



php开发必备插件列表：

（一）Vundle：管理vim插件的插件，必备

（二）nerdtree：文件目录

（三）nerdtree-git-plugin：在文件目录窗口显示git状态

（四）vim-gitgutter：在编辑区显示文件中的改动，可以查看diff

（五）tagbar：显示php文件中的方法，点击跳转到该方法

（六）bufexplorer.zip：管理缓冲区，列出所有你打开的文件

（七）vim-airline： 状态栏美化

（八）YouCompleteMe： 代码自动补全

（九）ctrlp.vim： 查找文件

（十）ctags：方法跳转

（十一）syntastic：语法错误分析

（十二）nerdcommenter：代码注释

（十三）~~~ultisnips：代码片段~~~　　用aText软件替代

## 补充：这份清单放到今天的取舍

原文作者自己在 2018 年就写了“老实多了，基本只用 IDE，不瞎折腾编辑器了”。这句感慨说中了一个事实：**下面这些插件解决的问题，今天的 IDE 已经内置了**。不过对仍然用 Vim/Neovim 的人来说，清单本身还有参考价值，只是有几个必须换。

### 必须替换的三个

| 原文 | 现在的问题 | 替代 |
|---|---|---|
| Vundle | 早已停止维护，且不支持并行下载 | `vim-plug`（单文件、并行安装）或 Neovim 的 `lazy.nvim` |
| YouCompleteMe | 需要编译 C++ 组件，安装重、出错难排查 | `coc.nvim`（走 LSP）或 Neovim 内置 LSP |
| syntastic | 同步执行检查，大文件会卡住整个编辑器 | `ALE` 或 `nvim-lint`（异步） |

`bufexplorer.zip` 这种“下载 zip 手动解压到 `~/.vim`”的装法也过时了，任何插件管理器都能替代。

### ctags + tagbar 仍然是最实用的一组

原文把 `tagbar` 和 `ctags` 分开列，实际它们是一对：`ctags` 生成索引，`tagbar` 用这份索引在侧栏列出方法。生成命令：

```bash
brew install universal-ctags
ctags -R --exclude=vendor --exclude=node_modules .
```

**`--exclude` 两个参数是必须的**：不排除 `vendor/`，索引里会混进几千个第三方类，跳转时全是噪声。另外 Exuberant Ctags 已停止维护，macOS 上用 `universal-ctags`（命令同名）。

生成的 `tags` 文件不要提交进 git，加进 `.gitignore`，改完代码重新生成。

### “方法跳转”这件事的现状

原文第九、十、十一条（ctrlp、ctags、syntastic）本质都在补同一件事：**让编辑器理解代码结构**。今天这件事被 LSP 统一了，Neovim 只需内置的 `vim.lsp` 加一个 `intelephense` 之类服务端，跳转、补全、诊断一次到位，不用再装四个各管一摊的插件。

结论：新配环境装 `lazy.nvim` + `nvim-lspconfig` + `tagbar` 三个就够；照抄原文那 13 个，大部分会互相冲突。

*本文整理于 2016-07，作者注记 2018-10。上述补充按当前 Neovim/Vim 生态书写。*
