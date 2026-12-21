---
title: "从零写一个 DSH 插件并上架 dsh-market：新手实操指南"
date: 2026-12-21T10:45:00+08:00
slug: "dsh-plugin-to-market-guide"
categories: ["工程与架构"]
tags: ["DeepSeek Harness", "DSH 插件", "插件开发", "AI Agent"]
summary: "DSH 插件本质上是一个普通 npm 包。本文用一个能跑的最小插件，串起四个核心文件、本地安装调试、打包发版和向 dsh-market 提交收录 PR 的全过程，并标出新手最容易踩的坑。"
ShowToc: true
comments: false
---

给 DeepSeek Harness（DSH）写插件，门槛比很多人想得低：**插件就是一个普通 npm 包**，没有私有框架要学，也不用先搭一套构建流水线。写几个文件、本地用 `link:` 装上、在界面上看到效果，一个插件就跑起来了。

这篇面向没写过 DSH 插件的新手，用一个完整的最小例子走完两段路：先在本机做出「输入框下方显示一条问候语」的插件，再把它开源到 GitHub、发一个带固定名安装包的 Release，最后向 [dsh-market](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin) 提交收录 PR。文中的文件名可以整体替换成你自己的项目名。

> 环境说明：本文基于 DSH 0.3.0-rc.4、macOS 编写；示例代码通过了静态校验与本地安装测试，但插件接口还在快速迭代，碰到字段对不上时，以你所用 DSH 版本的文档和实际表现为准。

## 先认识一个插件的最小骨架

一个带界面的 DSH 插件通常长这样：

```
dsh-hello/
├── package.json        # npm 清单：声明 dsh.bundle 和 dsh.client
├── cordis.patch.yml    # 告诉宿主激活哪一行插件
├── index.js            # 宿主侧（Node）入口，可以只留空 apply
└── client.js           # 浏览器侧入口，注册插槽和 React 组件
```

四个文件各管一件事：

| 文件 | 作用 | 新手易错点 |
|---|---|---|
| `package.json` | 包名、版本、导出入口；`dsh.bundle` 让插件可安装，`dsh.client` 声明前端代码 | 只写 `dsh.client` 不写 `dsh.bundle` 装不上；声明了 `dsh.client` 却没导出 `./client` 会加载失败 |
| `cordis.patch.yml` | 向 profile 的插件列表插入一行；`name` 填 npm 包名 | `name` 和包名不一致，宿主找不到代码 |
| `index.js` | 宿主侧能力：注册工具、HTTP 路由、读写文件、配置 | 只做界面时可以留空；改它必须重启 DSH |
| `client.js` | 浏览器侧：用 `window.__ModuleLoader__.load` 注册界面 | `id` 必须等于包名；改完刷新页面即可 |

记住一条主线：**包名 `dsh-hello` 要同时出现在 `package.json` 的 `name`、`cordis.patch.yml` 的 `name`、`client.js` 的 `id` 三处**。名字对不上时插件往往不报错，只是安静地不出现。

另外，`locale/`、`docs/`、`icon.svg` 是可选的展示素材，用来在插件页显示标题、描述、详情和图标；最小示例先不写，等功能跑通再加。

## 写出第一个能跑的插件

下面四个文件就是一个完整可运行的插件。在本机新建一个空目录 `dsh-hello`，把内容原样放进去即可。

### package.json

```json
{
  "name": "dsh-hello",
  "version": "0.1.0",
  "description": "Show a tiny greeting above the DSH composer.",
  "license": "MIT",
  "type": "module",
  "exports": {
    ".": "./index.js",
    "./client": "./client.js",
    "./package.json": "./package.json"
  },
  "files": [
    "index.js",
    "client.js",
    "cordis.patch.yml"
  ],
  "engines": {
    "dsh": ">=0.2.2-rc.3"
  },
  "dsh": {
    "bundle": {
      "patch": "./cordis.patch.yml"
    },
    "client": {
      "platform": "web",
      "inject": [
        "@deepseek-ai/dsh-client-ui-slots",
        "@deepseek-ai/dsh-client-ui-conversation"
      ]
    }
  }
}
```

几个字段值得单独说：

- `dsh.bundle.patch` 指向激活补丁，这是插件「可安装」的关键；只有 `dsh.client` 的包不是完整插件。
- `dsh.client.inject` 写的是**宿主提供的客户端模块包名**，只列 `client.js` 真正用到的；漏写会导致 `ctx.slots` 之类的服务取不到。
- `exports` 里必须有 `"./client"`，否则宿主即使声明了 `dsh.client` 也找不到前端包。
- `engines.dsh` 是市场卡片上「宿主要求」徽标的来源，写你实际验证过的下限，不要写 `*`；不写会显示「未声明宿主要求」。

### cordis.patch.yml

```yaml
- insert:
    - id: dsh-hello
      name: dsh-hello
```

`id` 是这一行插件的唯一标识，`name` 必须是 npm 包名。

### index.js

```js
export function apply() {}
```

这个例子只做界面，宿主侧不需要做任何事。后面要加工具或接口时，再往这里写。

### client.js

```js
window.__ModuleLoader__.load({
  id: 'dsh-hello',
  factory(require) {
    const React = require('react')
    const h = React.createElement

    function Hello() {
      return h('div', {
        style: {
          padding: '4px 12px',
          fontSize: '12px',
          color: 'var(--dsw-alias-label-secondary)'
        }
      }, 'Hello, DSH 👋')
    }

    return {
      inject: ['slots'],
      apply(ctx) {
        ctx.slots.inject('conversation.composer.dock', function () {
          return ctx.slots.register({
            name: 'conversation.composer.dock',
            id: 'dsh-hello',
            order: 5
          }, Hello)
        })
      }
    }
  }
})
```

这段代码做了三件事：

1. 通过宿主的模块加载器加载客户端模块，`id` 与包名一致；
2. 使用宿主提供的 React 渲染一个小组件，不引入 JSX 和打包器也能写；
3. 把组件注册进 `conversation.composer.dock` 插槽——输入框下方的区域。`ctx.slots.inject` 的插槽名必须和 `ctx.slots.register` 里的 `name` 完全相同，写错了不会报错，只是界面上什么都不出现。

颜色用的是宿主主题变量 `--dsw-alias-label-secondary`，所以浅色、深色模式都能自动跟随。不要写死十六进制颜色，也不要用不存在的 `--dsw-*` 令牌。

> 插槽名不是凭记忆猜的。DSH 会随应用发布各插槽的说明；开发前先确认插槽的名字、类型（list / single / keyed）以及是否需要 `key`。除了输入框下方，常见的还有会话顶部栏、右侧栏、设置页分节等。

## 本地安装、看效果、再迭代

进入插件目录，把它链接进你的 DSH profile：

```sh
cd /path/to/dsh-hello
dsh plugin --profile desktop add link:$PWD
```

`dsh plugin` 会把参数转发给 profile 目录里的 pnpm。`link:` 表示安装的是指向当前目录的软链，不是拷贝，所以改代码不用重新安装。把 `desktop` 换成你正在用的 profile 名即可。

安装后重启 DSH，随便打开一个会话，输入框下方应该出现灰色的 `Hello, DSH 👋`。没看到时按这个顺序查：

1. DSH 的插件页里 `dsh-hello` 是否已启用，`cordis.patch.yml` 里有没有残留的 `disabled`；
2. 包名三处是否一致；
3. `dsh.client.inject` 是否缺少要用的宿主模块；
4. 改的是不是 `index.js`——`client.js` 改完刷新界面即可，`index.js` 改完必须重启 DSH。

卸载命令：

```sh
dsh plugin --profile desktop remove dsh-hello
```

界面类改动不要停在「代码已经写了」。真的在浅色和深色下各看一次，按一遍交互，再继续往下走。这个例子只有一行字，但同样值得看一眼：文字是否出现、位置是否在输入框下方、深色模式下是否还能看清。

## 从能跑到能上架：补齐工程与素材

本地能跑之后，距离上架还差几件「作品门面」的事：

- **代码真实可用**。市场不收占位仓库、纯 README 仓库或空壳。README 里描述的功能和数字要能在代码里对上。
- **README 与截图**。写清楚插件做什么、怎么安装、出现在界面哪里；配一张真实截图。想展示多张，可在插件仓库根目录放 `screenshots.json`，内容是 1–8 张相对路径图片的数组，不要改上游仓库的 `data/screenshots.json`。
- **LICENSE 与 `.gitignore`**。给代码选一个开源许可证；把本地数据、`node_modules`、临时文件挡在仓库外。
- **公开前脱敏**。全局搜一遍本机绝对路径、个人邮箱、内网域名或 IP、Token/Cookie、同事信息和真实业务数据，示例统一换成 `example.com` 或占位符。历史提交也要干净，不是只改当前文件。
- **需要构建就写清构建步骤**。纯 JS 不需要打包器；如果你用 JSX 写界面，可以用 esbuild 把 `client-src.jsx` 编译成 `client.js`，把 `build:client` 脚本、锁文件和编译产物一起提交，别让人拿到一份无法复现的产物。
- **`files` 要包含运行时文件**。除了 `client.js`、`cordis.patch.yml`，如果加了 `locale/`、`docs/`、`icon.svg`，也要列进去。用 `npm pack --dry-run` 核对最终包里有什么。

仓库建好后，给它加上 `dsh-plugin` topic（网页 About 里添加，或命令行）：

```sh
gh repo edit <you>/dsh-hello --add-topic dsh-plugin
```

上游还要求仓库创建满 1 天。这不是对你插件质量的评价，只是过滤「PR 前几分钟刚建」的仓库。所以不用卡着当天提 PR：先把代码、README、截图和 Release 都做好，第二天再提交。

## 发布：version、tag、Release 三件事要对齐

先理解 dsh-market 的两种条目形态，决定你要做到哪一步：

| 条目形态 | 用户装到什么 | 有没有版本号 | 更新提示 |
|---|---|---|---|
| 不写 `tarball` | GitHub 仓库默认分支源码 | 没有 | 只能发现「代码有变化」 |
| 写 `tarball`，指向固定名预构建包 | Release 里的 `.tgz` | 有 | 有，按 GitHub Release 判断 |

上游的收录规则里 `tarball` 是可选字段，只从源码安装的插件也收；但如果你希望市场卡片有确定版本、已装用户能收到更新提醒，就按下面的方式发一个**资产名不带版本号**的 tarball。这是实测在 dshmarket 1.85.0 上跑通的路径：客户端会读取 `releases/latest` 对应的 tag，回读该 tag 下的 `package.json` 校验 `name` 和 `version`，再检查固定名资产是否存在。

发版顺序不能颠倒：

```sh
# 1. 确认 package.json 的 version 是 0.1.0，先提交并推送
git add package.json
git commit -m "chore: release v0.1.0"
git push origin main   # 默认分支若是 master，改成 master

# 2. 再打与 version 一致的 tag
git tag -a v0.1.0 -m "v0.1.0"
git push origin v0.1.0

# 3. 打包、改成固定资产名、创建 Release 并上传
npm pack --pack-destination /tmp/dsh-hello-pack
mv /tmp/dsh-hello-pack/dsh-hello-0.1.0.tgz /tmp/dsh-hello-pack/dsh-hello.tgz
gh release create v0.1.0 --repo <you>/dsh-hello --title v0.1.0 \
  --notes "First public release." \
  /tmp/dsh-hello-pack/dsh-hello.tgz
```

三个细节：

- **先提交版本号再打 tag**。tag 指向的提交里 `package.json` 的版本必须等于 tag 去掉 `v` 后的值，否则客户端一致性校验失败，而且不会有显眼报错。
- **资产名永远叫 `dsh-hello.tgz`**，不要带版本号。以后发 0.1.1 也是重新上传同名文件；条目里的 `releases/latest/download/dsh-hello.tgz` 不用改。如果资产名带版本号，市场认不出更新源，用户会一直收不到新版提醒。
- **已发布的 tag 不移动、不重打**。发现 bug 就修代码、升版本、发新 tag，旧 tag 原地不动。

发布后，用一个临时 profile 从 Release 安装一次，确认市场将给出的命令能装上：

```sh
dsh plugin --profile test add https://github.com/<you>/dsh-hello/releases/latest/download/dsh-hello.tgz
```

## 向 dsh-market 提交收录 PR

[dsh-market](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin) 的列表完全由 `data/plugins/*.yml` 生成，两个 README 是脚本产物。你不需要在 README 里排队，也不要手改它——一个插件只对应一个文件。

先在 GitHub 网页把上游仓库 Fork 到自己账号，再克隆并新建分支：

```sh
git clone https://github.com/<you>/awesome-dsh-plugin.git
cd awesome-dsh-plugin
git switch -c add-dsh-hello
```

新建 `data/plugins/<you>__dsh-hello.yml`（注意是双下划线）：

```yaml
url: https://github.com/<you>/dsh-hello
name: <you>/dsh-hello
category: ui
description:
  en: 'Show a tiny greeting above the DeepSeek Harness composer.'
  zh: '在 DeepSeek Harness 输入框上方显示一条问候语。'
tarball: https://github.com/<you>/dsh-hello/releases/latest/download/dsh-hello.tgz
```

字段就这么几个：

- `url`：插件仓库地址；`name`：显示名，新投稿统一写 `owner/repo`。
- `category`：选上游当前允许的类目，例如 `ui`、`dev`、`tools`、`workflow`、`theme`、`fun` 等；选最贴近功能的即可，选偏了通常由维护者调整。
- `description.en`：必填，单行英文，以句号结尾，说清插件做什么；`description.zh` 可选，建议保留中文，中文界面会显示它。含英文冒号加空格时，整个值要用引号包起来。
- `tarball`：上面 Release 里固定名 `.tgz` 的 `latest/download` 地址。写了它，市场才能显示版本并检查更新。
- 不要在 YAML 里写注释；YAML 里的一切都会被当成数据。

一个 PR 只加自己的条目，最多 3 条。提交并创建 PR：

```sh
git add data/plugins/<you>__dsh-hello.yml
git commit -m "feat(plugins): add <you>/dsh-hello"
git push -u origin add-dsh-hello
gh pr create --repo awesome-dsh-plugin/awesome-dsh-plugin \
  --base main --head <you>:add-dsh-hello \
  --title "feat(plugins): add <you>/dsh-hello" \
  --body-file /tmp/pr-body.md
```

PR 正文用英文，写清楚插件做什么、分类、仓库已加 `dsh-plugin` topic、本次只新增了一个条目文件。下面是一份够用的最小正文：

```markdown
### Plugin
- Repository: https://github.com/<you>/dsh-hello
- Entry: `<you>/dsh-hello`
- Category: `ui`
- Topic `dsh-plugin` added to the repository

A tiny plugin that shows a greeting above the composer in DeepSeek Harness.
This PR only adds a single entry file.

### Checklist
- [x] `package.json` declares `dsh.bundle`
- [x] Repository has the `dsh-plugin` topic
- [x] README includes a screenshot
- [x] Only one new file under `data/plugins/`
```

提交后可以本地预检一下条目（在 fork 目录里）：

```sh
npm ci && node scripts/generate-readme.mjs
```

它运行与 CI 相同的条目校验；如果它改写了两个 README，不要把这些 README 改动一并提交，PR 里只保留你的 `data/plugins/<you>__dsh-hello.yml`。

之后用 `gh pr checks <PR号> --repo awesome-dsh-plugin/awesome-dsh-plugin` 看 CI。**CI 全绿是前置条件，不是收录结论**：维护者还会打开你的仓库，看代码是否与描述一致、分类是否合理、是不是重复或空壳。CI 绿、PR 仍开着、市场能搜到，是三件不同的事，别把前一步当成后一步已完成。

PR 合并后，上游会重新生成 README；市场目录由上游定时重建（约每天 14:30 北京时间，镜像波动时可能晚一轮），所以刚合并完搜不到很正常，等下一次目录更新再看。

## 更新版本与常见坑

已收录之后发新版，流程很固定：改代码 → 升 `package.json` 的 `version` → 提交推送 → 打新 tag → 用**同一个资产名**打包上传新 Release。条目 YAML 不用改，旧 Release 不要删。只推代码不升版本，市场不会出现新版本号。

最后把新手最容易踩的坑集中列一遍：

| 现象 | 根因 | 正确做法 |
|---|---|---|
| 插件装上了但市场不认/无法激活 | 只声明了 `dsh.client` | `package.json` 必须同时声明 `dsh.bundle` 和指向真实文件的 `patch` |
| 本地装了却没反应 | 包名三处不一致；`exports` 缺 `./client`；`inject` 漏宿主模块；插槽名写错 | 三处包名对齐，按报错或界面逐项排查；插槽名与 `register` 的 `name` 完全一致 |
| 改了代码没生效 | 改的是 `index.js` 却只刷新了页面 | `client.js` 刷新界面；`index.js` 重启 DSH |
| 深色模式下界面变白块 | 写死颜色或用了不存在的 `--dsw-*` 令牌 | 只用宿主真实存在的主题令牌 |
| 换入口后数据不见了 | 把数据放进了 `localStorage` | 插件数据落宿主侧文件（如 `~/.dsh/<plugin>/state.json`），`localStorage` 只放纯界面偏好 |
| PR 被 CI 拦或要求返工 | 仓库未满 1 天、缺 `dsh-plugin` topic、`description.en` 漏写、描述夸大、改了别的条目 | 对照贡献指南逐项核对，描述只写代码真实具备的能力 |
| 发新版后用户收不到提醒 | Release 资产名带版本号，或 tag 与 `package.json` 版本不一致 | 固定资产名 `<repo>.tgz`；先提交版本号，再打同名 tag，再传资产 |

## 写在最后

回头看，DSH 插件最舒服的一点是「没有魔法」：npm 包 + 一个激活补丁 + 一个模块加载入口，本地 `link:` 装上就能改。真正需要认真对待的是上架之后的工程细节——包名一致、主题令牌、数据落盘位置，以及发版时 `version`、tag、Release 资产三者的对应关系。把这些做对，剩下的就是写一个你自己真的想用的插件。

想参考更完整的真实插件，可以看 [dsh-hhc](https://github.com/16bh/dsh-hhc)（带 JSX 构建、宿主路由与主题样式）和 [dsh-prompt-history-lite](https://github.com/16bh/dsh-prompt-history-lite)（宿主路由 + 文件存储 + 注册给 agent 的工具）。收录规则以 [awesome-dsh-plugin 的贡献指南](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin/blob/main/contributing.md) 为准，动手前先读一遍最新版。
