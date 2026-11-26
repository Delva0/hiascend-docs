# 域段定义

**表 H-3**  域段定义

---

# URPC Ack

![](../../figures/zh-cn_image_0000002783944915.png)

**图 H-3** URPC Ack域段

**表 H-5**  URPC Ack域段

---

# URPC Message

URPC Message是URPC Client和URPC Server之间的交互报文，其格式定义如下。

---

# URPC Request

![](../../figures/zh-cn_image_0000002754506022.png)

**图 H-2** URPC Request域段

**表 H-4**  URPC Request域段

---

# URPC Response

![](../../figures/zh-cn_image_0000002754346134.png)

**图 H-4** URPC Response域段

**表 H-6**  URPC Response域段

---

# 概述

本章列出URPC协议支持的消息格式，具体的协议设计见8.5节。

---

# URPC Function

![](../figures/zh-cn_image_0000002783865085.png)

**图 H-1** URPC Function域段

URPC通过Function识别调用哪类UBPU的哪种函数，分为固定的公共函数和可部署的定制函数。公共函数（Public Method）在相同的UBPU类型（UBPU Class）和子类型（UBPU Subclass）中，具有统一的定义，包括函数、接口、参数等。定制函数（Customized Method）可根据场景自定义能力、接口等，URPC协议不做约束，可以动态地在Server/Worker上部署和删除，供Client调用。

**表 H-1**  URPC Function域段

Client可以通过预定义的Method实现对Server/Worker的公共函数/定制函数的查询、定制函数的部署、定制函数的删除等。

保留的P\[rivate] + Method：

* 公共函数：
  * 0b0000\_0000\_0000\_0000\_0000\_0000：查询UBPU支持的公共函数；

* 定制函数：
  * 0b1000\_0000\_0000\_0000\_0000\_0000：查询UBPU支持的定制函数；
  * 0b1000\_0000\_0000\_0000\_0000\_0001：部署新的定制函数；
  * 0b1000\_0000\_0000\_0000\_0000\_0010：删除已部署的定制函数；
  * 0b1000\_0000\_0000\_0000\_0000\_0011：查询指定名称的Method；

**表 H-2**  存储领域URPC公共Function
