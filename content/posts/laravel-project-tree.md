---
title: "Laravel目录结构"
date: 2017-05-17T18:15:38+08:00
slug: "laravel-project-tree"
categories: ["It"]
tags: ["Laravel"]
comments: true
summary: "laravel目录 * routes 路由 * app 模型 * resources/views blade视图 * app/Http/Controllers 控制器 * config 配置文件 * database 数"
---

laravel目录

<img src="laravel-study-note-structure/20170517149501610994155.png" width="492" height="297"/>

<!--more-->

* routes 路由
* app	 模型
* resources/views  blade视图
* app/Http/Controllers 控制器
* config 配置文件
* database  数据库
* database/factory 数据库工厂，和seeds一道生成测试数据
* database/migrations  数据库迁移
* public/css css资源
* public/js js资源
* resources/lang/en  语言包
* tests  单元测试

## 补充：每个目录到底是干什么的

原文只列了目录名。补上用途，这个结构其实和其他 MVC 框架是一致的：

| 目录 | 用途 | 常见误区 |
|---|---|---|
| `app/` | 业务代码（控制器、模型、服务） | 不是所有 PHP 文件都该放这，通用工具类应进 `app/Support` |
| `bootstrap/` | 框架启动文件与 `cache` 目录 | `cache` 里的文件要写进 `.gitignore` |
| `config/` | 配置文件 | 不要在这里放密钥，用 `.env` |
| `database/` | 迁移与种子数据 | 迁移文件一旦上生产就别改，要改就新建一个 |
| `public/` | 唯一的 Web 入口 | **只有这个目录该暴露出去**，Web 服务器 root 指向这里 |
| `resources/` | 视图与前端资源 | 编译产物进 `public/`，不提交编译产物 |
| `routes/` | 路由定义 | 路由缓存后 `routes/` 的改动需要 `route:clear` |
| `storage/` | 日志、缓存、上传 | 需要写权限，但**不能被 Web 直接下载** |
| `tests/` | 测试 | 目录结构应与 `app/` 镜像 |
| `vendor/` | Composer 依赖 | 永远不要提交，永远不要手改 |

一个实操建议：`storage/` 和 `bootstrap/cache/` 这两个目录需要写权限，部署时最常见的 500 就是这两个目录权限不对。

*原文整理于 2017 年，2026 年 11 月补写。目录结构在 Laravel 8 之后基本稳定，补充了用途与部署时的常见坑。*
