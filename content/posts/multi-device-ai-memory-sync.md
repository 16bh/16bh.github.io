---
title: "用 dsh-mnemon 把 DSH 记忆同步到两台 Mac：一份可照着做的实操记录"
date: 2026-11-30T10:30:00+08:00
slug: "multi-device-ai-memory-sync"
categories: ["工程与架构"]
tags: ["Git", "AI Agent", "DeepSeek Harness"]
summary: "两台 Mac 都在跑 DeepSeek Harness，用 dsh-mnemon 的 Git 同步把记忆合并成一份。附逐条可复现的目录、字段、核对命令与两个真实踩过的坑。"
ShowToc: true
comments: false
---

我用 [DeepSeek Harness（DSH）](https://github.com/deepseek-ai) 做日常开发，两台 Mac 各跑一份。记忆来自 DSH 的插件 [dsh-mnemon](https://github.com/omdsh-dev/dsh-mnemon)：它把工作习惯、项目约定、排查结论存成本地的运行时记忆和项目文档，每轮对话自动注入给模型。

两台机器各自积累，记忆库就分裂成了两份。dsh-mnemon 自带「Git 同步」，把记忆打成包推到 Git 仓库，可以用它做一个中转点。这篇文章不讲原理，讲我实际怎么做的：目录在哪、字段叫什么、点哪个按钮、用什么命令核对，以及两个真实踩到的坑。仓库地址统一用"自建 GitLab"代指。

## 环境与版本

| 项 | 值 |
|---|---|
| 宿主 | DeepSeek Harness（DSH） |
| 插件 | dsh-mnemon 0.5.56 |
| 两台机器 | macOS，同一份配置 |
| 中转仓库 | 自建 GitLab，SSH 地址，分支 `mnemon-sync` |
| 插件配置位置 | `~/.dsh/profiles/<profile>/cordis.patch.yml` 中 `dsh-mnemon` 的 `config` 段 |
| 插件实现 | `~/.dsh/profiles/<profile>/node_modules/dsh-mnemon/lib/index.js` |

同步开关在插件配置里叫 `syncEnabled`，具体仓库信息不写在配置文件，而是写在数据目录的 `state/sync-git.json` 里（GUI 里改）。我改过的那几项：

```jsonc
// ~/.mnemon/state/sync-git.json
{
  "repoUrl": "git@git.example.internal:me/dsh-mnemon.git",
  "branch": "mnemon-sync",
  "subdir": "mnemon/",
  "autoBackupMinutes": 60
}
```

仓库里还有一个镜像工作副本 `~/.mnemon/state/sync/git`，里面的 remote 名字不是 `origin` 而是 `[mnemon]`，直接用 `git remote -v` 会看不到，要 `git config --get-all remote.mnemon.url`。

## 本地数据目录长什么样

Git 同步的对象是 `~/.mnemon` 这一整个数据根（环境变量 `MNEMON_DATA_DIR` 可改）：

```
~/.mnemon/
├── runtime/memories.json      # 运行时记忆主数据
├── runtime/MEMORY.md          # 工作参考（注入用）
├── runtime/USER.md            # 用户画像（注入用）
├── documents/index.json       # 项目文档索引
├── documents/active/          # 文档正文 .md
├── state/tombstones.json      # 墓碑标记
├── state/machine.json         # 本机设备标识
└── state/sync-git.json        # 同步配置
```

推送后在仓库的 `mnemon/payload/` 下能看到对应的 `runtime/memories.json`、`documents/index.json` 等文件。核对时**直接读远端分支上的这份 payload**，不要看本地镜像的工作区——镜像可能还停在上一次拉取的状态。

```bash
# 读远端分支上某个文件的当前内容
git -C ~/.mnemon/state/sync/git fetch mnemon mnemon-sync
git -C ~/.mnemon/state/sync/git show FETCH_HEAD:mnemon/payload/runtime/memories.json
git -C ~/.mnemon/state/sync/git show FETCH_HEAD:mnemon/manifest.json
```

## 主机：先合并、再推送

每次点「立即同步」，dsh-mnemon 做的是：拉远端包 → **以 merge 模式**把远端包导入本机 → 导出整包 → commit → push。所以第二台机器第一次同步不会覆盖第一台，结果是两边的并集。这条在 `lib/index.js` 的 `pushOnce` 里能直接看到，导入用的是 `mode: "merge"`。

但"合并"是哪一种合并，决定了后面所有的失败模式。

## 合并语义：按内容哈希去重

运行时记忆的合并键是 `target + "\0" + 条目全文` 的 sha256：

```js
// lib/index.js
function tombstoneHash(entry) {
  return sha256(`${entry.target}\0${entry.content}`);
}
```

含义很直接：

- 两边**逐字相同**的条目算同一条，不会重复；
- 改了**一个字**就是新条目，本地追加，旧的原样保留；
- 所以"同主题两种写法"会同时存在，直到用界面里的「记忆整理」去归并。

删除走另一套机制：删一条会写一条墓碑，字段是 `{ target, contentHash, deletedAt }`。读远端包时，命中墓碑且 `deletedAt >= 条目的 updated_at` 的条目会被过滤。注意这个时间比较——这就是坑一。

文档是另一套规则：按文件名对应，同名但内容不同时不覆盖，而是复制成一份带 `(import conflict xxxxxxxx)` 后缀的副本，等你决策。

## 坑一：改完没立刻同步，旧写法在另一台复活了

这是我实际踩的，过程值得完整记一遍：

1. 我在 A 机上用 replace 把三条记忆改成了新写法，旧写法被删除，写入墓碑；
2. 但清空本地数据并修改配置期间，A 机停用了自动同步，改完之后我**先去改了别的配置，没有立刻手动同步**；
3. B 机同步时推上去的包里，这三条还是**旧写法**；
4. 回到 A 机，A 机执行同步 → 导入远端包（`mode: "merge"`）。三条旧写法在 A 机的墓碑里 `deletedAt` 是 11-29 07:56，而远端旧写法的 `updated_at` 是 11-29 08:32、08:35，**墓碑删不掉它们，于是复活成新条目**；
5. 之后每次整理（replace），被替换掉的旧原文又留在远端，下一次合并继续捡回来。

结果就是本地 35 条、远端 36 条，4 条是同主题的旧写法。根因不是推送失败，是「内容哈希去重 + 时间窗过滤」这套设计的固有边界：**写和同步之间只要断开过，旧内容就有复活的窗口**。

对策只有一条，而且必须是纪律而不是提示：

> **每条记忆的 replace / delete 之后，紧接着点一次「立即同步」。** 不要攒、不要等定时任务。

如果已经错位了，修法是逐条 replace 成正确写法 → 删掉旧条目 → **立刻同步一次**（让墓碑带着新的 `deletedAt` 推上去）→ 再到另一台同步一次。修完两边条数应该相等，墓碑数量应该不变。

## 坑二：比字节会误判"没同步"

排查时我 `diff` 了本地 `memories.json` 和远端包里的同名文件，发现哈希不一致，一度以为推送丢了。实际原因是：`collectExport` 在导出时会给**没有 origin 字段的条目**补一个本机标签（见下一节），本地工作副本不带。内容本身完全一致。

正确的比较方式是比语义：

```python
# 以 target+content 的 sha256 作为主键，做双向差集
import json, hashlib
def key(e):
    return hashlib.sha256((e["target"] + "\0" + e["content"]).encode()).hexdigest()
local  = {key(e) for e in json.load(open("~/.mnemon/runtime/memories.json"))["entries"]}
remote = {key(e) for e in json.load(open("远端导出的memories.json"))["entries"]}
print("仅本地有", len(local - remote), "仅远端有", len(remote - local))
```

文档同理，但**不要**对 `.md` 文件直接算 sha256——`documents/index.json` 里存的 `contentHash` 是去掉 frontmatter 后对正文 `.trim()` 的哈希，路径字段叫 `filename` 不是 `fileName`。

## 来源标签：能看出每条记忆是哪台机器写的

导出时会为没有来源标记的条目盖章：

```jsonc
"origin": { "machine": "<设备 UUID>", "label": "<设备名>", "at": "<写入时间>" }
```

用法和限制：

- 注入给模型的快照里，来自其他机器的条目会标 `(from <设备名>)`，模型做记忆整理时能先知道哪些是另一台写的；
- 在 `memories.json` 里统计 `origin.label` 的分布，就是一份现成的一致性证据——我这次是「A 机 35 条 + B 机 5 条」；
- **标签记的是首次来源，不是最后修改位置**，跨机修改不会改写它；
- 本地文件里只有"来自其他设备"的条目才带 `origin`，本机自己写的不带。
- 当前版本的客户端 UI **不渲染** origin，只能在数据文件或模型上下文里看到。

## 一份可以直接抄的核对清单

不要只看"点了没报错"。我每次同步后按顺序核对，第 3 步最关键：

```bash
cd ~/.mnemon/state/sync/git
git fetch mnemon mnemon-sync
git show FETCH_HEAD:mnemon/manifest.json   # pushedAt / machine
# 用上面的 python 片段做双向差集
```

1. **commit 哈希**是否就是本机刚生成的（说明真的推上去了）；
2. **manifest** 的 `pushedAt` 是刚刚、`machine` 是本机；
3. **运行时条数**：同步前 A 有 35、B 独有 5，同步后应该是 40；
4. **双向差集**：两个方向都为 0。只比单向会漏掉"本地有、远端没有"的丢数据；
5. **墓碑**：条数不变。变了说明有东西复活或被误删；
6. **文档**：按 `contentHash` 比，两边条数一致；
7. **元数据**：同一条的 `importance`、`pinned`、`updated_at` 是否都对齐。

## 要记住的六条纪律

1. **先修干净，再接新设备。** 多一台机器就多一份并集来源，旧写法只会翻倍。等两台都对齐了再接第三台。
2. **每次改写后立刻同步。** 理由见坑一，这是唯一一条不能商量的。
3. **整理放在同步之后。** 整理要看到所有机器的条目才能判断"同主题"，本地还没拉到就整理，必然漏。
4. **两边同时推会拒一次，重试即可。** 后推的一方会重拉、合并、再推；这是设计好的行为，不是 bug。
5. **别用备份恢复代替同步。** 备份恢复有 merge 和 replace 两种模式，选错就是覆盖。Git 同步链路自带合并。
6. **存储根必须一致。** 插件支持全局目录和按工作区隔离两种存储根，Git 同步**只覆盖当前存储根**。一台用全局、一台用隔离，推成功了也永远收不到对方的记忆。

## 小结

整套东西真正的价值，不是"能同步"这三个字，而是它的失败模式是**可见且可逆**的：改完不同步会让旧写法复活，但数据不丢；比字节会误判，换个维度就对；一切状态都以 commit 留在历史里，最坏能回到任意一个同步点。

代价是要接受一个前提：**同步机制保证"不丢"，不保证"收敛"。** 同主题的多种写法会一直共存，收敛靠人工整理，而整理完必须立刻再同步一次。记住这条边界，比记一堆操作步骤有用得多。
