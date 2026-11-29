---
title: "mac环境下通过homebrew安装的php报错解决：PHP Startup: Unable to load dynamic library"
date: 2016-06-23T18:22:39+08:00
categories: ["环境与服务"]
tags: ["PHP", "Debugging", "Homebrew"]
ShowToc: true
summary: "*注：可以直接查看最下面的解决方案* 事情的起因是这样的： 通过下面的命令安装imagic扩展（不要问我为什么装这玩意儿，抽风了可能） brew install php55-imagick 运行 php --versio"
slug: "brew-install-php-error-php-startup-unable-to-load-dynamic-library"
---

# 背景
>*注：可以直接查看最下面的解决方案*

事情的起因是这样的：
通过下面的命令安装imagic扩展（不要问我为什么装这玩意儿，抽风了可能）

       brew install php55-imagick

运行 `php --version`发现报错信息
![安装imagick报错](brew-install-php-error-PHP-Startup-Unable-to-load-dynamic-library/1240.png)

>注：此处解决方案参考了这里
https://github.com/Homebrew/homebrew-php/issues/1556

报错原因是因为安装的***imagick扩展与php版本不匹配***，通过下面的命令重新安装
  ```
   brew reinstall php55-imagick --build-from-source
  ```
运行 `php --version`发现新的报错信息
![imagick报错信息](brew-install-php-error-PHP-Startup-Unable-to-load-dynamic-library/1240-20181015214159584.png)

这个原因一直没找到

然后我一想：我管它什么原因，这玩意儿我压根就不需要吧，卸载了就是了
执行
```
brew uninstall php55-imagick
```
果然，又报错了：
![](brew-install-php-error-PHP-Startup-Unable-to-load-dynamic-library/1240-20181015214210796.png)

在`stackoverflow`上搜索了半天，几乎所有提供的解决方案都是重装`imagick`
but，前面装过了还是会报错啊

先是在`php.ini`文件中看看在哪里启用了imagick这个扩展，并没有发现
>附：`php.ini`的路径是：
`/usr/local/etc/php/5.5`(如果你跟我一样是通过homebrew安装的php的话)

# 最终解决方案
> 注：最后的解决方法参考这里
 http://stackoverflow.com/questions/5282264/php-warning-php-startup-unable-to-load-dynamic-library

先执行下面的命令，获取所有跟php配置相关的文件的路径，终于找到了通过homebrew安装的扩展的位置
```
php -i | grep ini
```

![](brew-install-php-error-PHP-Startup-Unable-to-load-dynamic-library/1240-20181015214214845.png)

接下来就简单了,打开ext-imagick.ini文件

```
cd /usr/local/etc/php/5.5/conf.d/
vim ext-imagick.ini
```
注销掉`extentions=""`这行就可以了
![](brew-install-php-error-PHP-Startup-Unable-to-load-dynamic-library/1240-20181015214222889.png)

这下，世界终于安静了，每次启动php的时候静悄悄的，再也没有烦人的warning提示了

## 补充：这个报错的通用修法

原文最后“注销掉 `extensions=""` 那一行”能用，但属于对着现象改。真正的规律是：

**`PHP Startup: Unable to load dynamic library` 永远是两种情况之一**——`.so` 文件不存在，或者 `.so` 存在但和当前 PHP 的 API 版本（`php70` / `php71` …）不匹配。`pecl install` 装出来的扩展编译时会绑定当时的 PHP 版本，换了 PHP 版本，扩展就废了。

按这个顺序排查，比逐个注释 ini 文件快得多：

```shell
# 1. 当前 PHP 的版本与扩展目录
php -v
php -i | grep -E 'extension_dir|Loaded Configuration File|Scan this dir'

# 2. 这个扩展到底有没有安装、装在哪
php -m | grep imagick          # 加载成功的才会出现
ls -l "$(php -r 'echo ini_get("extension_dir");')" | grep imagick

# 3. 找出所有启用了该扩展的 ini（含 conf.d）
php --ini | grep -i imagick
grep -rl 'imagick' "$(php --ini | awk -F': *' '/Scan this dir/{print $2}')"
```

三个常见根因：

| 现象 | 根因 |
|---|---|
| 卸载了扩展但启动仍报警告 | 只删了 `.so`，`conf.d/ext-*.ini` 还留着 `extension=` 行 |
| 装了新版扩展仍报警告 | 旧版本 `.so` 还在，`extension_dir` 里有两个同名文件，加载的是旧的那个 |
| Mac 上编译失败 | 缺 `pkg-config` / `autoconf`，`brew install pkg-config autoconf` |

**关于 Homebrew 的现状**：`php55-imagick` 这类“按 PHP 版本打补丁的扩展 formula”已经全部从 Homebrew 移除，现在的做法是 `pecl install imagick`，或用 `shivammathur/extensions` 这个 tap（`brew tap shivammathur/extensions` 后 `brew install imagick@8.3`）。原文里的命令在今天的 Homebrew 上会直接报 “No available formula”。

---

*本文整理于 2016 年，当时用的是 Homebrew 的 php55 系列 formula，现已不存在。*