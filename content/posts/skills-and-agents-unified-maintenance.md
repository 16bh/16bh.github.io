---
title: "多 Agent、多设备下的 Skills 与 AGENTS.md 统一维护方案"
date: 2026-11-29T17:40:00+08:00
draft: false
categories: ["It"]
tags: ["AI", "codex", "claude", "skills", "agents"]
ShowToc: true
comments: false
summary: "同时使用 Claude Code、Codex、DSH 三个 Agent 和两台 Mac 时，同一套规则要改三遍、Skill 散在多处、换设备无法同步；这里记录把它收敛到单一数据源的做法"
---

# 背景：为什么要统一维护

我同时在用三个编码 Agent——Claude Code、Codex、DeepSeek Harness（下称 DSH），手上还有两台 Mac：一台笔记本和一台常驻的机器，换着用。

这个组合会立刻带来三个混乱：

**同一套规则要改三遍。** 每个 Agent 都有自己的全局约定文件：Codex 读 `~/.codex/AGENTS.md`，DSH 读 `~/.dsh/AGENTS.md`，Claude Code 读 `~/.claude/CLAUDE.md`。我最初的做法是复制三份同样的内容，结果就是改了一处、忘了另外两处，或者两个月后根本记不清哪份是最新的。这种多副本没有一个能被人信任。

**同一批 Skill 也散在多处。** 每个宿主都有自己的 skills 目录：`~/.codex/skills`、`~/.dsh/skills`、`~/.claude/skills`。给某个 Skill 修了个 bug，得记得在三个地方各改一遍；新建一个 Skill，得记得往三个目录各塞一份。

**换设备是灾难。** 我两台 Mac 都要用同一套 Agent 配置。纯靠手动复制，就会出现"笔记本上有这个规则、台式机上没有"的情况，而且没有任何版本历史可查，出问题也没法回滚。

这篇文章记录的就是我最后落地的答案：**全局约定和 Skills 各只有一份实体，放在一个 git 仓库里，三个 Agent、两台机器都只是消费方。**

> 说明：本文是个人配置方案的整理，环境是 macOS，涉及两个具体工具（一个用来管理多套 Agent 配置的 cc-switch，和一个公司内部安装器 BiliSC）。前者的思路通用，后者的部分细节可以按自己环境替换。

## 最终拓扑

```
~/.cc-switch/skills/          ← 唯一实体（SSOT），git 仓库，分支 xiaofan
├── .git/
├── AGENTS.md                 ← 仓库自身开发规范（只在 cwd 进入仓库时生效）
├── _config/                  ← 报告格式配置
├── _host/
│   └── AGENTS.md             ← 全局工作约定唯一实体
├── <各 skill 目录>            ← 顶层 100+ 个 skill
└── .claude/                  ← 仓库私有 Claude 配置，已 gitignore

        │ 软链
        ├────────────┬────────────┬────────────┐
        ▼            ▼            ▼            ▼
~/.codex/skills/  ~/.dsh/skills/  ~/.claude/skills/
  软链            软链            软链（不含 _config）

~/.cc-switch/AGENTS.md ┐
~/.codex/AGENTS.md     ├──→ ~/.cc-switch/skills/_host/AGENTS.md
~/.dsh/AGENTS.md       │
~/.claude/CLAUDE.md ───┘     ← 注意 Claude 侧文件名是 CLAUDE.md
```

一句话总结：**Skill 只有一份实体，全局约定也只有一份实体，四处约定文件和三个 skills 目录全是软链。改一处、推一次、三端生效。**

# 几个关键决策

## 为什么 SSOT 放在 `~/.cc-switch/skills` 而不是 `~/.codex/skills`

最初我想过把 `~/.codex/skills` 直接当唯一实体目录，但很快发现不行——**公司内部的 Skill 安装器会往 `~/.codex/skills` 里写文件**，一旦那里是软链或共享目录，安装器的"写入"就变成了对单个宿主的单点依赖。

最终选 `~/.cc-switch/skills`，理由是它有一个可以复用的"钩子"：那个安装器在开始前会检测目标目录是不是 cc-switch 环境（判断依据是该目录下的 `bilisc-*` 是否为软链），一旦命中，它就改为"先同步到共享目录，再回链到 `~/.codex/skills`"。

所以只要软链结构存在，安装器的每次升级都会自动落到 SSOT 里，不需要额外定制。**这是选这个目录而不自建一个目录的核心理由。**

## 为什么全局约定放在 `_host/` 而不是仓库根

仓库根已经有 `AGENTS.md` 了，那是这个 skills 仓库自身的开发规范（怎么写 skill、哪些上游 Skill 不许改）。这和"我在所有项目里都希望遵守的工作习惯"是两件事，混在一起会让两种职责互相干扰——改 skill 编写规范时会误改全局习惯，反之亦然。

所以全局约定单独放进 `_host/AGENTS.md`，`_host` 目录名以下划线开头，不会被宿主当成 skill 扫到。

## 为什么从硬链接改成软链

最早我是用硬链接（hard link）做的：同一个 inode，改一个其他跟着变，看起来很方便。

问题是**硬链接没有任何版本历史**。改了发现不对劲，没有任何办法回退；两台机器之间也没法比对"哪台是旧的"。改成软链指向 git 仓库里的文件后，每次修改都是一次可以 review、可以回滚的 git 变更，还能通过 push/pull 让两台机器保持一致。

这里有个验证细节值得记一下：**不能用 inode 相同来判断软链是否一致。** 软链路径本身有自己独立的 inode，`stat -f %i ~/.codex/AGENTS.md` 得到的是软链自己的，和目标文件无关。正确的判断方式是比对 `readlink` 的输出。

## Claude 侧为什么必须叫 `CLAUDE.md`

这是加入 Claude Code 后最容易踩错的一点。Claude Code 确实**支持**读 `AGENTS.md`，但有两个硬条件：

- **版本门槛**：直接读 `AGENTS.md` 需要较新的 Claude Code 版本；
- **覆盖规则**：只要工作目录或其上级目录里存在 `CLAUDE.md`，Claude 就**只读 `CLAUDE.md`，完全不读 `AGENTS.md`**。

所以用户级软链必须落在 `~/.claude/CLAUDE.md`。用户级的 `CLAUDE.md` 在覆盖判定里不算数，会始终加载，正好同时避开上面两条限制。

**副作用要提前知道**：因为 `~/.claude/CLAUDE.md` 存在，Claude 在任何目录都不会再自动读项目里的 `AGENTS.md` 了——只读 `CLAUDE.md`。所以以后新项目如果只写 `AGENTS.md`，Claude 会看不见。两个解决办法：

```bash
# 方案 A：把 Claude 的 Project instructions 改成同时读两种文件
# /config → Project instructions，或写进 ~/.claude/settings.json，
# 让每个目录先读 CLAUDE.md 再读 AGENTS.md，且同一文件不会被读两遍

# 方案 B：项目里不放实体 CLAUDE.md，改为软链（与全局做法一致）
ln -sfn AGENTS.md <项目根>/CLAUDE.md
```

我倾向方案 B：和全局保持一致，只有一份实体，天然不会有内容漂移。

## 为什么不用 Claude 的 rules/ 目录承载全局约定

`~/.claude/rules/*.md` 里可以放一堆规则文件，看起来很适合放全局约定。但那个目录**只有 Claude 能读**，三个宿主共用不了。

而 `CLAUDE.md` 指回 `_host/AGENTS.md` 之后，三个 Agent 读到的是同一份字节。既然目标是"一套规则三端生效"，就不能把规则塞进任何单宿主的私有目录。

# 日常操作

## 修改已有 Skill

直接在 `~/.cc-switch/skills/<name>/` 改，三个宿主立即生效（软链都指向同一实体）。改完精确提交：

```bash
cd ~/.cc-switch/skills
git add <具体目录>
git commit -m "fix(<name>): ..."
git push origin xiaofan
```

## 新建 Skill

1. 在 `~/.cc-switch/skills/` 下创建；
2. 提交推送到 `xiaofan`；
3. 安装器只会补 `~/.codex/skills` 的链接，**DSH 和 Claude 侧要手动补**：

```bash
for h in ~/.codex/skills ~/.dsh/skills ~/.claude/skills; do
  mkdir -p "$h"
  for d in ~/.cc-switch/skills/*/; do
    name="$(basename "$d")"
    case "$name" in .*|_host) continue;; esac
    ln -sfn "${d%/}" "$h/$name"
  done
done
```

注意 `ln -sfn` **只加不删**：删掉或重命名 skill 之后，消费端会留下指向不存在目标的悬空链，必须单独清理（见下文的验收不变量）。

## 修改全局工作约定

```bash
vim ~/.cc-switch/skills/_host/AGENTS.md
cd ~/.cc-switch/skills && git add _host/AGENTS.md
git commit -m "docs(host): ..." && git push origin xiaofan
```

改完 DSH 会实时重载（会话里会直接带出新全文），无需重启；Claude 与 Codex 在下次会话加载。Claude 侧可以用 `/context all` 在 **Memory files** 列表里确认 `~/.claude/CLAUDE.md` 已被加载。

# 已知的坑

**1. 安装器不维护 `~/.dsh/skills` 和 `~/.claude/skills`**

它只负责 `~/.codex/skills`。后果是新增或改名 skill 后，另外两端缺链接——**不报错，只是看不见**。这就是为什么"新建 Skill"这一步必须手动补链。

**2. 安装器的托管块会被整体重写，而且里面写死了本机路径**

安装器每次升级会重写 `<!-- BILISC:START -->` … `<!-- BILISC:END -->` 之间的内容，其中包含本机绝对路径。所以：

- 不要手改托管块内部；要纠正事实，写在块外；
- **两台机器用户名不同时，这里会产生 git 冲突**。处理办法是升级后执行 `git checkout -- _host/AGENTS.md` 保持仓库干净，本地显示另一台机器的路径属于可接受的说明性偏差。

**3. 文档与真实机器会漂移**

我第一次写方案时照抄了自己另一台机器的部署情况（比如某个工具目录在不在、是不是软链），结果在主力机上完全不成立。教训是：**写进方案的每条事实都要在当前机器上实测**，不能从别的机器的经验里推断。

**4. 有些"在 SSOT 里但不在 git 里"的目录**

`.gitignore` 里会忽略一些运行时产物（缓存、字体、截图目录等）。其中如果有被三端链接的目录，它在当前机器上工作正常，但**换机后不会自动出现**。这是"唯一数据源"说法的一个反例，需要单独记一笔。

**5. `~/project` 之类的路径不要写死单机事实**

`_host/AGENTS.md` 通过 git 在两台机器间共享。只要写死了"某台机器上才有"的东西（特定安装路径、只在笔记本装过的工具、某台磁盘上恰好存在的仓库副本），另一台机器上就会读到假规则。这类内容要么删掉，要么改写成"按事实分流"——例如"如果这个目录存在且是目标仓库，就用本地副本；否则临时签出，用完即删"。

**6. 两类 `AGENTS.md` 曾经互相冲突**

仓库根的 `AGENTS.md` 和 `_host/AGENTS.md` 一度对产物保存路径给出了不同要求，还出现过"自动 commit + push"这种容易被读成"可以绕过检查"的表述。修法是把两处职责拆干净，并把"自动"改成"主动提交但仍需精确暂存 + 发布前检查"。

# 新机器部署

前置：macOS、git、Python 3.9+，以及能访问 Skill 仓库的 SSH key。

## 步骤 1：建 SSOT

```bash
mkdir -p ~/.cc-switch
git clone -b xiaofan <skills 仓库地址> ~/.cc-switch/skills
```

> **坑**：`~/.cc-switch/skills` 可能已存在（某些工具会建空目录）。clone 到已存在的空目录没问题，但如果你把已有仓库 `mv` 进来，会**嵌套成 `skills/skills/`**，`.git` 也跟着下沉，之后所有 `git -C ~/.cc-switch/skills` 都报 `not a git repository`。搬迁前务必 `ls -A ~/.cc-switch/skills` 确认是空的。

## 步骤 2：建消费端软链（三端一次到位）

用上面「新建 Skill」的循环即可。跳过 `.` 开头的条目和 `_host`：`_host` 是全局约定的实体目录，不该出现在宿主的 skills 目录里；`.git` 更不该。Claude 侧如果不想要 `_config`，链完单独删掉即可。

**不要用固定数字验收**。skill 数量会不断变化，拿某个数字比对，结果一定是误判。判据是「链接数 == SSOT 中可链接目录数」。

## 步骤 3：装 Skill（进共享目录模式）

此时 `~/.codex/skills/bilisc-*` 已经是软链，安装器会检测到并改为直接写进共享目录。装完 `git status` 只应有 skill 内容更新。

## 步骤 4：全局约定接入四端

```bash
# 先把安装器生成的实体文件备份掉，否则软链会覆盖它
[ -f ~/.codex/AGENTS.md ] && [ ! -L ~/.codex/AGENTS.md ] && mv ~/.codex/AGENTS.md ~/.codex/AGENTS.md.bak-$(date +%Y%m%d)
[ -f ~/.claude/CLAUDE.md ] && [ ! -L ~/.claude/CLAUDE.md ] && mv ~/.claude/CLAUDE.md ~/.claude/CLAUDE.md.bak-$(date +%Y%m%d)

H=~/.cc-switch/skills/_host/AGENTS.md
ln -sfn "$H" ~/.codex/AGENTS.md
ln -sfn "$H" ~/.dsh/AGENTS.md
ln -sfn "$H" ~/.cc-switch/AGENTS.md
ln -sfn "$H" ~/.claude/CLAUDE.md      # 注意文件名是 CLAUDE.md
```

用 `ln -sfn` 而不是 `ln -s`：目标已存在时 `ln -s` 会退化成在目录里建链接或直接报错，`-sfn` 才是幂等的。

# 验收不变量

**数字会过期，不变量不会。** 任何时候都应满足以下三条，按已安装的宿主逐个比对：

1. **SSOT 可链接目录数 == 每个宿主的软链数**（排除 `_host` 和 `.` 开头的条目）；
2. **四处约定文件的 `readlink` 输出完全一致**，且 Claude 侧必须是 `CLAUDE.md`；
3. **悬空链为 0**。

```bash
ssot=$(find ~/.cc-switch/skills -mindepth 1 -maxdepth 1 -type d -not -name '.*' -not -name '_host' | wc -l | tr -d ' ')
echo "SSOT 可链接目录: $ssot"
for h in ~/.codex/skills ~/.dsh/skills ~/.claude/skills; do
  [ -d "$h" ] || { echo "$h 未安装，跳过"; continue; }
  echo "$h: $(find "$h" -maxdepth 1 -type l | wc -l | tr -d ' ') links, $(find "$h" -maxdepth 1 -type l ! -exec test -e {} \; | wc -l | tr -d ' ') 悬空链"
done
readlink ~/.codex/AGENTS.md ~/.dsh/AGENTS.md ~/.cc-switch/AGENTS.md ~/.claude/CLAUDE.md
```

清理悬空链（`ln -sfn` 只加不删，删过 skill 之后必然留下）：

```bash
for h in ~/.codex/skills ~/.dsh/skills ~/.claude/skills; do
  find "$h" -maxdepth 1 -type l ! -exec test -e {} \; -delete
done
```

再加两条人工检查：`git -C ~/.cc-switch/skills status` 应该干净、与远端同步；在任一宿主里随便点名一个 skill 确认能加载。

# 总结

这套方案的核心只有三条，跟具体工具都可以解耦：

1. **实体只有一份，放在受版本控制的目录里**，其他位置一律软链；
2. **每类宿主都按它自己的文件名建链**，不要指望一个文件名被所有 Agent 认；
3. **验收用不变量，不用数字**，因为内容一直在长。

如果你也在多个 Agent、多台设备之间来回切换，这套结构的收益是从第一次"改了忘了同步"就开始显现的。
