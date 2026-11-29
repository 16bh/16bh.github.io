---
title: "使用composer"
date: 2017-08-04T15:27:25+08:00
slug: "using-composer"
categories: ["It"]
tags: ["Composer"]
ShowToc: true
comments: true
summary: "方法一： 修改 composer 的全局配置文件（推荐方式） 打开命令行窗口（windows用户）或控制台（Linux、Mac 用户）并执行如下命令： 方法二： 修改当前项目的 composer.json 配置文件： 打"
---

<img src="using-composer/20170804150183174467257.png" width="492" height="297"/>


<!--more-->

# 安装composer

```shell
brew install composer
```

# 修改源

方法一： 修改 composer 的全局配置文件（推荐方式）
打开命令行窗口（windows用户）或控制台（Linux、Mac 用户）并执行如下命令：

```shell
composer config -g repo.packagist composer https://packagist.phpcomposer.com
```

方法二： 修改当前项目的 composer.json 配置文件：
打开命令行窗口（windows用户）或控制台（Linux、Mac 用户），进入你的项目的根目录（也就是 composer.json 文件所在目录），执行如下命令：

```shell
composer config repo.packagist composer https://packagist.phpcomposer.com
```

上述命令将会在当前项目中的 composer.json 文件的末尾自动添加镜像的配置信息（你也可以自己手工添加）：
```json
"repositories": {
    "packagist": {
        "type": "composer",
        "url": "https://packagist.phpcomposer.com"
    }
}
```

# composer使用



```shell
A package-based dependency manager for PHP projects.

- Add a package as a dependency for this project, adding it to `composer.json`:
    composer require user/package-name

- Install all the dependencies in this project's `composer.json`:
    composer install

- Uninstall a package from this project, removing it as a dependency from `composer.json`:
    composer remove user/package-name

- Update all the dependencies in this project's `composer.json`:
    composer update

- Update composer to the latest version:
    composer self-update
```

## 补充：镜像源那行今天已经失效

原文配置的镜像是 `https://packagist.phpcomposer.com`。这个源属于 Laravel 中国社区，**已经停止服务多年**，继续用会导致 `composer install` 卡住或报错。

现在的可选做法：

| 做法 | 说明 |
|---|---|
| 官方源 | 什么都不配，直接用 `packagist.org`。国内访问慢但可用，失败会自动重试 |
| 官方镜像 | Composer 2.x 自带镜像机制，设置 `composer config -g repos.packagist composer https://mirrors.aliyun.com/composer/` 或腾讯云对应地址 |
| 还原 | `composer config -g --unset repos.packagist` |

其他几处更新：

- **`composer install` 与 `composer update` 的区别**：前者严格按 `composer.lock` 安装，后者会更新版本并改写 lock。**部署环境永远只用 install**，这是原文没强调但最容易出事的一条。
- **`composer.lock` 必须提交进仓库**。应用类项目不提交 lock 等于每次部署装的版本都不同。
- `--no-dev` 在生产部署时应当加上，否则会把 phpunit 之类的开发依赖一起装上。

*本文整理于 2017 年，2026 年 11 月补写。`composer.json` 的字段结构到现在基本没变，失效的主要是镜像地址与部署习惯。*
