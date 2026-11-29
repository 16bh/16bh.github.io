---
title: "记录你的编程习惯 - 编辑器通用插件：WakaTime"
date: 2016-07-11T19:16:05+08:00
slug: "wakatime-record-coding"
categories: ["Software"]
tags: ["WakaTime"]
ShowToc: true
summary: "和RescueTime等软件不同，WakaTime只专注于记录编程相关的活动，即所有你在编辑器中的操作 先上效果图： WakaTime的使用非常简单，先在[wakaTime的网站](https://wakatime.co"
---

>和`RescueTime`等软件不同，`WakaTime`只专注于记录编程相关的活动，即所有你在编辑器中的操作

先上效果图：
![](wakatime-record-coding/1468241463615.png)


<!--more-->

`WakaTime`的使用非常简单，先在[wakaTime的网站](https://wakatime.com)注册一个账号，再根据编辑器的不同安装对应的插件就可以了

# `phpstorm`安装`wakatime`
 - Inside PhpStorm, select Preferences → Plugins → Browse Repositories....

 - Search for wakatime.

 - Click the green Install Plugin button and confirm the installation.

 - Re-launch PhpStorm.

 - Enter your API key , then click Save.


# `sublime`安装`wakatime`
 - Install Package Control.

 - Inside Sublime, select Tools → Command Palette...

 - Type install, then select Package Control: Install Package and press Enter.

 - Type wakatime, then select WakaTime and press Enter.

 - Enter your API key , then press Enter

# `vim`安装`wakatime`

 - Install Vundle for Vim.

 - From terminal run:

echo "Plugin 'wakatime/vim-wakatime'" >> ~/.vimrc && vim +PluginInstall

 - (Re-)start Vim and enter your API key , then press Enter.


 # 隐私设置

 `wakatime`默认会记录你编辑的项目文件名称，如果不想让它记录的话可以修改配置文件`~/.wakatime.cfg`，加上下面这句话：

 ```cfg
hide_file_names = true
hide_project_names = true
 ```



所有的设置如下：

```
[settings]
debug = false
api_key = your-api-key
hide_file_names = false
hide_project_names = false
exclude =
    ^COMMIT_EDITMSG$
    ^TAG_EDITMSG$
    ^/var/(?!www/).*
    ^/etc/
include =
    .*
include_only_with_project_file = false
offline = true
proxy = https://user:pass@localhost:8080
no_ssl_verify = false
timeout = 30
hostname = machinename
[projectmap]
projects/foo = new project name
^~/projects/bar(\d+)/ = project{0}
[git]
disable_submodules = false
```

参考此处：


<div class="github-widget" data-repo="wakatime/wakatime>

</div>

## 补充：WakaTime 今天怎么装

### 1. 安装方式全变了

| 原文 | 今天 |
|---|---|
| PhpStorm：`Preferences → Plugins → Browse Repositories` | 菜单路径变成 `Settings → Plugins → Marketplace`，JetBrains 全系列统一用 Marketplace |
| Sublime：Package Control 内搜索 `wakatime` | 包名已改为 **`WakaTime`（官方维护）**，老的第三方包不再更新。仍然走 Package Control |
| Vim：`Plugin 'wakatime/vim-wakatime'` + Vundle | Vundle 已停止维护，多数人换成了 `vim-plug` 或 `lazy.nvim`。用 vim-plug 时写法为 `Plug 'wakatime/vim-wakatime'` 然后 `:PlugInstall` |

**通用方式**：WakaTime 官方现在提供一个 CLI，装好之后编辑器插件会自动发现它，比逐个配置插件靠谱：

```shell
brew install wakatime-cli
```

### 2. API key 不用手抄

装了 CLI 之后，在编辑器里首次启动会给出授权链接，**浏览器点确认即可**，不必像原文那样手抄 key。手工配置仍是 `~/.wakatime.cfg` 的 `api_key`。

### 3. 隐私配置的两个盲区

原文的 `hide_file_names` / `hide_project_names` 是对的，但只解决了「文件名叫什么」，没解决「内容是什么」。

- **真实代码内容是否会上传**？不会，WakaTime 只上报语言、文件名、行数增量、时长。但文件名本身经常包含项目代号，所以 `hide_project_names = true` 建议默认开。
- **企业项目名泄露**：`[projectmap]` 段可以做重命名映射，把公司项目名映射成 `internal`，这是原文没提但很实用的一个功能：

```ini
[projectmap]
^/Users/your-name/work/.* = internal
```

### 4. 国内网络

WakaTime 的 API 在海外，**在国内可能连不上**，表现为编辑器插件不报错但数据一直是空的。诊断方法：看 `~/.wakatime.log`（或插件自己的日志）里有没有超时。可以配 `proxy`，也可以容忍它离线缓存、下次联网再补传（`offline = true`）。

*本文整理于 2016 年，2026 年 11 月补充。*
