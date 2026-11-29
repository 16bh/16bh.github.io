---
title: "后端开发技能树"
date: 2017-04-20T23:54:54+08:00
slug: "backend-develop-skill-tree"
categories: ["It"]
tags: ["PHP"]
comments: true
summary: "后端开发分为几个阶段： 1. 给前端提供接口，负责接口的设计、开发、优化等 2. 数据库、缓存、性能 3. 高并发、大数据 4. 架构"
---

后端开发分为几个阶段：

1. 给前端提供接口，负责接口的设计、开发、优化等
2. 数据库、缓存、性能
3. 高并发、大数据
4. 架构



<!--more-->

- 计算机基础
- PHP
    - 基础语法
    - 各版本新特性
    - PHP7升级
    - php-fpm与FastCGI
    - 常用框架
        - Yii1/Yii2
        - CI
        - thinkphp
        - Laravel
        - magento
    - 扩展
- GO
    - 和其他语言比较
    - goroutine和channel
- nginx/apache
- curl(get/post)
- json
- 前端知识
    - html5
    - css3
    - node.js
    - js
- debug
- 单元测试
- memecached
- redis
   - 数据类型
    - 与memecached比较，与memecached共同使用
    - 缓存穿透
    - 原子性
- 操作系统
    - windows
    - macos
    - linux
- 数据库
  - SQL
      - 常用命令
      - 索引 index
      - 事务 transaction
      - 优化
      - 存储过程
      - 引擎: 种类，使用场景
   - MongoDB
   - Hive （2018-10-16）
- 面向对象
    - 继承
    - 组合(接口)
- 设计模式
    - 23种设计模式
- 异步
    - ajax
    - 队列 queue
- 微服务化
    - 服务间通信
    - 日志
- 工具
    - git
    - soureTree
    - phpStorm
    - phpunit
    - phpcs
    - phpmd
- 大数据时代
    - 用户画像
    - 机器学习
    - 推荐

## 补充：这张技能树今天的变化

原文列的是后端开发需要掌握的技术栈。层次分得是对的（语言 → 框架 → 数据存储 → 网络 → 部署），具体的技术项有几处需要更新：

| 原文项 | 今天的情况 |
|---|---|
| 全站上 LAMP 单机 | 容器 + 编排是常态，单机反而成了特例 |
| 手写部署脚本 / FTP 上传 | CI/CD 流水线是默认配置 |
| 只提 MySQL | 缓存（Redis）、消息队列（Kafka/RabbitMQ）基本也是必备项 |
| 服务器运维靠手动 | 基础设施即代码（Terraform 一类）在提高门槛 |
| 没提可观测性 | 日志、指标、链路追踪现在和后端开发同等重要 |

不变的部分反而更值得注意：**数据结构和 SQL 仍然是这张树里最底层的硬功夫**，无论上面换多少层框架，这两项决定的是同一个工程师的天花板。

*原文整理于 2017 年，2026 年 11 月补写。补的是"哪些层被新工具替换了、哪些层没变"。*
