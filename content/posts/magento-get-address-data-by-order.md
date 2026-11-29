---
title: "Magento根据订单获取地址信息"
date: 2017-04-06T14:35:24+08:00
slug: "magento-get-address-data-by-order"
categories: ["Magento"]
tags: ["Magento"]
comments: true
summary: "给一个订单号，取出收货地址的街道、城市、电话、收件人等字段；文中给出 Model 加载与地址解析的具体代码"
---

根据orderid获取address信息


<!--more-->
代码实现：

``` php
$orderModel = Mage::getModel('sales/order')->loadByIncrementId($orderId);
$address = $orderModel->getShippingAddress();
$street = $address->getStreet();
$address_data = array(
    'name' => $address->getData('lastname').$address->getData('firstname'),//姓名
    'phone' => $address->getData('telephone'),//手机号
    'province' => $address->getData('region'),//省
    'city' => $address->getData('city'),//市
    'district' => $street[0],//区
    'street' => $street[1],//街道
);
```


原理：

``` php app/code/core/Mage/Sales/Model/Order.php
public function getShippingAddress()
{
foreach ($this->getAddressesCollection() as $address) {
    if ($address->getAddressType()=='shipping' && !$address->isDeleted()) {
        return $address;
    }
}
return false;
}

 public function getAddressesCollection()
{
    if (is_null($this->_addresses)) {
        $this->_addresses = Mage::getResourceModel('sales/order_address_collection')
            ->setOrderFilter($this);

        if ($this->getId()) {
            foreach ($this->_addresses as $address) {
                $address->setOrder($this);
            }
        }
    }

    return $this->_addresses;
}
```


``` php app/code/core/Mage/Customer/Model/Address/Abstract.php
/**
 * get address street
 *
 * @param   int $line address line index
 * @return  string
 */
public function getStreet($line=0)
{
    $street = parent::getData('street');
    if (-1 === $line) {
        return $street;
    } else {
        $arr = is_array($street) ? $street : explode("\n", $street);
        if (0 === $line || $line === null) {
            return $arr;
        } elseif (isset($arr[$line-1])) {
            return $arr[$line-1];
        } else {
            return '';
        }
    }
}
```

## 补充：M2 的读取方式

原文讲的是 M1 里通过订单拿到地址数据。M2 里订单与地址的关联是：

```php
$order = $this->orderRepository->get($orderId);

foreach ($order->getAddresses() as $address) {
    // address_type: 'billing' | 'shipping'
    $type = $address->getAddressType();
    $street = $address->getStreet();   // 返回值是数组，不是字符串
    $city = $address->getCity();
    $postcode = $address->getPostcode();
}
```

容易踩的两个坑：

1. **`getStreet()` 返回数组**（多行地址），直接当字符串用会报 `Array to string conversion`。
2. **`getData('billing_address')` 拿不到东西**。M2 的 `Order` 对象默认不加载地址对象，必须先 `getAddresses()` 或者用 Repository 显式加载。这是从 M1 迁过来最容易翻车的一处。

获取 billing 地址的另一种写法：

```php
if ($order instanceof \Magento\Sales\Api\Data\OrderAddressInterface) {
    // ...
}
$billing = $order->getBillingAddress();
```

但 `getBillingAddress()` 在部分场景（如纯 API 加载的实例）返回 null，所以用 `getAddresses()` 遍历更稳妥。

*本文整理于 2017 年，2026 年 11 月补写。*
