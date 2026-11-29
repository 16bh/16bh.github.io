---
title: "phpstorm使用代码片段"
date: 2017-04-01T10:22:30+08:00
slug: "phpstorm-live-template"
categories: ["Software"]
tags: ["PhpStorm"]
ShowToc: true
comments: true
summary: "用过magento的人起码手动输入过上百次以下的代码了 其实这些常用的代码可以设置成代码片段 路径：Editor/Live Templates 如图，点击右上角的+号可以新增代码片段 Abbreviation表示设置的片"
---

<img src="phpstorm-live-template/20170726150106594122661.png" width="492" height="297"/>


<!--more-->


用过magento的人起码手动输入过上百次以下的代码了
``` php
Mage::log($test,null,'test.log');
$order = Mage::getModel('sales/order')->loadByIncrementId($orderNumber);
$customer = Mage::getModel('customer/customer')->load($customer_id);
```

其实这些常用的代码可以设置成代码片段
路径：`Editor/Live Templates`

![20170407149153181620126.png](phpstorm-live-template/20170407149153181620126.png)
如图，点击右上角的+号可以新增代码片段
`Abbreviation`表示设置的片段的关键字
`Description`是关键字可以不填
`Template text`是片段的内容

我们新建一个片段叫`order`，内容为：

```php
$order = Mage::getModel('sales/order')->loadByIncrementId($END$);
//$END$是光标最后会停留的位置，可以输入用户自定义的订单编号
```

有两种触发片段的方法

- 按快捷键展开
   ![20170407149153260586416.png](phpstorm-live-template/20170407149153260586416.png)
- 直接输入片段的关键字，`Enter`确认后展开
  ![QQ20170407-104052-HD.gif](phpstorm-live-template/QQ20170407-104052-HD.gif)

可以将多个位置设置成同一变量，如下所示
![20170407149155255061216.png](phpstorm-live-template/20170407149155255061216.png)
效果如图：

![20170407149157042959651.gif](phpstorm-live-template/20170407149157042959651.gif)



---
更新：2017年7月21日

看了一篇文章作者的设定,将最常用的符号也设置为代码片段

d  触发 $
a  触发 =>
o  触发 ->

## 补充：Live Template 的实用细节

### `$END$` 之外还有 `$SELECTION$`

原文只用了 `$END$`（光标最终停留位置）。另一个高频用途是 `$SELECTION$`——把选中的代码包进模板里：

```php
try {
    $SELECTION$
} catch (\Exception $e) {
    Mage::log($e->getMessage(), null, 'error.log');
}
```

选中一段代码，按 `Cmd + Option + T`（macOS 的 Surround With），选这个模板，代码就被包进 try 块。这比自己写了再剪切粘贴快得多。

### 多个同名变量自动联动

原文截图演示了“多个位置设置成同一变量”。规则更精确的说法是：**模板里同名 `$VAR$` 的所有出现处会同步编辑**。配合 `$ORDER_ID$` 这种占位符，敲一次值全部填上。

但要注意：同名变量的值会被**推导成默认值**，如果你只想在最后一处单独改，得先按 `Esc` 退出变量编辑模式。

### 容易踩的两个坑

1. **缩写和已有单词冲突**：原文最后把 `d` 设成 `$`、`a` 设成 `=>`、`o` 设成 `->`。这类单字母缩写会导致——正常敲 `data` 打到 `d` 就可能触发插入 `$`。真正生效的条件是“在可展开的上下文中按 Tab”，但如果你把 `Tab` 改成了别的展开键，或者在字符串里打字，行为就不一样了。单字母缩写建议只在自己非常确定的场景用。
2. **模板存在项目级还是全局**：新增时 `Applicable in` 下方的 scope 决定它只在当前项目可用，还是全局可用。团队共用一套模板，应该导出成 `.jar` 放进仓库，而不是让每个人手动建。

### 导入导出

`File > Manage IDE Settings > Export Settings` 可以把 Live Templates 单独导出，这样换机器或分享给同事时不用一个个重建。原文的“d/a/o 三件套”如果能导出分享，比口口相传靠谱。

### Emmet 已经内置

如果你只是想快速写 HTML，不需要自己建模板——`Emmet` 是 PhpStorm 内置的，输入 `ul>li*3` 按 Tab 直接展开。原文写的“代码片段”和 Emmet 是两套机制，各管各的：Live Template 管你自己的重复代码，Emmet 管 HTML/CSS 的结构缩写。

*本文整理于 2017-04，界面基于当时的 PhpStorm。上述补充按当前 PhpStorm 书写。*
