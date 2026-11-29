---
title: "magento复写core中的controller"
date: 2016-07-07T18:20:00+08:00
slug: "magento-rewrite-core-controller"
categories: ["Magento"]
tags: ["Magento"]
summary: "我们想要对core中的一些模块的controller里的一些方法进行修改，自然不能直接在controller中修改，要通过复写(rewrite)的方法在local中操作 复写的原理是同名的模块会按优先级覆盖，优先级为：l"
---

>我们想要对`core`中的一些模块的`controller`里的一些方法进行修改，自然不能直接在`controller`中修改，要通过复写(`rewrite`)的方法在`local`中操作
>复写的原理是同名的模块会按优先级覆盖，优先级为：`local` > `community` > `core`

以复写`Customer/AccountController.php`为例

![](magento-rewrite-core-controller/1468163108242.png)


<!--more-->

先在`controllers`目录下新建`Customer`文件夹,建立`Nano_App_AccountController`类文件，继承原有的`Mage_Customer_AccountController`类

``` php app/code/local/Nano/App/controllers/Customer/AccountController.php
<?php
require_once Mage::getModuleDir('controllers', "Mage_Customer").DS."AccountController.php";
class Nano_App_AccountController extends Mage_Customer_AccountController
{
    /**
     * Login post action
     */
    public function loginPostAction()
    {
        echo 'login post has been rewritten';
    }
}
```

再修改`app`模块的配置文件`config.xml`，在`global`标签下对`AccountContoller`进行复写

``` xml app/code/local/Nano/App/etc/config.xml
<global>
    <!-......-->
     <rewrite>
         <Nano_App>
              <from><![CDATA[#^/customer/account/loginPost/#]]></from>
              <to>/app/customer/account/loginPost/</to>
          </Nano_App>
      </rewrite>
      <!-......-->
</global>
```

## 补充：M2 里改名了，叫 Plugin

原文讲的是 M1 的控制器重写（`<rewrite>` 或复制控制器到本地代码池）。M2 里对应的是 **Plugin**，写法和思路都不同：

```xml
<!-- etc/di.xml -->
<config xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
        xsi:noNamespaceSchemaLocation="urn:magento:framework:ObjectManager/etc/config.xsd">
    <type name="Magento\Checkout\Controller\Cart\Add">
        <plugin name="custom_add_plugin"
                type="Vendor\Module\Plugin\Cart\AddPlugin"
                sortOrder="10"/>
    </type>
</config>
```

```php
class AddPlugin
{
    public function beforeExecute(\Magento\Checkout\Controller\Cart\Add $subject)
    {
        // 可以改参数，但不能阻止执行
    }

    public function aroundExecute($subject, callable $proceed)
    {
        // 可以决定是否调用 $proceed()
        return $proceed();
    }

    public function afterExecute($subject, $result)
    {
        // 可以改返回值
        return $result;
    }
}
```

要点：

- **`before` 只能改参数，`after` 只能改返回值，`around` 才能决定是否执行原方法**。优先用前两者，`around` 会包住整个方法，性能和可读性都更差。
- 一个类可以有多个 Plugin，靠 `sortOrder` 控制顺序。
- **Plugin 不能拦截 `final` 方法、静态方法和 `__construct`**。

*本文整理于 2017 年，2026 年 11 月补写。M1 的 rewrite 在 M2 中视为反模式。*
