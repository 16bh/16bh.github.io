---
title: "安装magento"
date: 2016-06-24T18:23:45+08:00
slug: "how-to-install-magento"
categories: ["Magento"]
tags: ["Magento"]
ShowToc: true
summary: "1. 搭建开发环境：nginx(apache)+php+php-fpm+mysql 2. 在mysql中新建magento要用的数据库 3. 注册magento官网账号，并下载magento https://magent"
---

# 准备工作
1. 搭建开发环境：nginx(apache)+php+php-fpm+mysql
2. 在mysql中新建magento要用的数据库

3. 注册[magento](https://magento.com)官网账号，并下载magento
https://magento.com

![](how-to-install-magento/1240-20181016234501738.png)
选择社区版，在打开的页面点`Download Now`

![](how-to-install-magento/1240-20181016234506901.png)
选择带sample data的版本（即测试数据，不然安装好了啥都没有，要自己从头弄起，安装好了）

下载完成后解压到本地根目录，文件夹名称修改成你的项目名称，如'jimPractiseMagento',即可以通过`localhost`访问到的目录

# 安装mageno
访问`localhost/jimPractiseMagento`会自动跳转到安装页面

第一步，【用户协议】，勾选`agree`，选择`continue`

![](how-to-install-magento/1240-20181016234509869.png)

第二步，【语言】， 选择`continue`

![](how-to-install-magento/1240-20181016234521824.png)

第三步，【检测问题】一般出问题的都在这一步

常见的错误有两种：
> 1. 缺乏`php`扩展
> 2. 文件路径不可写，如下图所示

![](how-to-install-magento/1240-20181016234512464.png)


缺乏php扩展的时候，根据提示安装对应的扩展即可

如果像图示一样提示：`xxx/media`或`xxx/var`路径不可写的时候，执行下面的命令***修改根目录的文件权限***

``` shell
chmod -R 777 文件根目录路径
```

>注：修改权限以后，`git`可能会将改了权限的文件视为一种修改，并出现在`sourceTree`的未暂存文件中，这里就需要修改git的配置

``` shell
cd 项目根目录
vim .git/config
```

将.git/config文件中的`filemode = true`改为`filemode = false`即可

解决页面提示的错误后刷新下页面，没有错误后点`continue`

第四步，【数据库】，填写数据库信息后，点`continue`，安装完成
（这里比较简单，故略去）

## 补充：Magento 2 的安装已经完全不是这套流程

原文装的是 Magento 1。Magento 1 已于 2020 年 6 月停止官方支持，**现在新项目不存在装 M1 的场景**。

Magento 2 的安装流程（Composer 方式）：

```bash
composer create-project --repository-url=https://repo.magento.com/ magento/project-community-edition=2.4.7 .
bin/magento setup:install \
  --base-url=http://magento.local/ \
  --db-host=127.0.0.1 --db-name=magento --db-user=magento --db-password=*** \
  --admin-firstname=Admin --admin-lastname=User \
  --admin-email=admin@example.com --admin-user=admin --admin-password=***
```

几个原文没提但必需的：

- **`repo.magento.com` 需要认证**，要在 `~/.composer/auth.json` 里放 Commerce Marketplace 的 public/private key。
- **PHP 扩展要求**：`bcmath`、`ctype`、`curl`、`dom`、`gd`、`intl`、`mbstring`、`openssl`、`pdo_mysql`、`simplexml`、`soap`、`xsl`、`zip`，缺一个就装不上。
- **Elasticsearch/OpenSearch 是硬依赖**，2.4 起没有它连安装都过不去。
- 装完一定要 `bin/magento deploy:mode:set developer`，否则改模板看不到效果。

*本文整理于 2016 年，2026 年 11 月补写。Magento 1 已停止支持，原文作为历史记录保留；如需了解 M2 安装，以本文补充的流程为准。*
