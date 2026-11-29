---
title: "magento复写core中的model"
date: 2016-07-07T18:20:15+08:00
slug: "mangeto-rewrite-core-model"
categories: ["Magento"]
tags: ["Magento"]
summary: "与复写controller比较类似的功能,在config.xml的配置上有一些差异 以复写Captcha模块下的Model下的Observer.php为例:"
---

>与复写`controller`比较类似的功能,在`config.xml`的配置上有一些差异



以复写`Captcha`模块下的`Model`下的`Observer.php`为例:

![](mangeto-rewrite-core-model/1468163564079.png)



<!--more-->

先在`Model`文件夹下新建`Nano_App_Model_Observer`类文件，继承原有的类`Mage_Captcha_Model_Observer`：

``` php app/code/local/Nano/App/Model/Observer.php
<?php
/**
 * Rewrite Captcha Observer because error message should be given when captcha is not correct
 */
class Nano_App_Model_Observer extends Mage_Captcha_Model_Observer
{
}
```

再修改`app`模块的配置文件`config.xml`,使得复写生效
``` xml app/code/local/Nano/App/etc/config.xml
<models>
    <nano_app>
        <class>Nano_App_Model</class>
    </nano_app>
    <captcha>
        <rewrite>
            <observer>Nano_App_Model_Observer</observer>
        </rewrite>
    </captcha>
</models>
```

## 补充：复写为什么没生效

这段配置本身没问题，但复写失败时原因高度集中在几处，按出现频率排：

1. **文件路径必须严格匹配 `ClassName` 的斜杠**：`Nano_App_Model_Observer` 必须放在 `app/code/local/Nano/App/Model/Observer.php`，大小写敏感（Linux 服务器上尤其容易踩）；
2. **`<rewrite>` 的位置必须在原模块节点下**：`<captcha><rewrite><observer>…` 的父节点 `captcha` 用的是**模块的 `<models>` 下的键名**（`<captcha>`），不是类名前缀 `Mage_Captcha`；
3. **清 Configuration 缓存**：`config.xml` 会被合并缓存，改完不清缓存等于没改；
4. **检查是否已经在别处被复写过**：同一个类只能被一个模块复写，后加载的会覆盖先加载的，`System > Configuration > Advanced > Developer > Debug` 里的 “Rewrite Conflicts” 能列出冲突。

验证复写是否生效：

```php
echo (string)Mage::getConfig()->getNode('global/models/captcha/rewrite/observer');
```

返回你新写的类名即为生效，返回空或原名说明配置没加载到。

注意这个写法只对 `Mage::getModel('captcha/observer')` 这类**工厂创建**的对象有效；如果原有代码是 `new Mage_Captcha_Model_Observer()` 直接实例化的（在 Magento 1 里很常见），复写不会生效——这也是“复写有时不起作用”的根本原因。

---

*本文整理于 2016 年，代码基于 Magento 1.x。*