# Data Mode说明

![](../../figures/zh-cn_image_0000002783865089.png)

**图 I-4** URPC PLOG传输模式0

* Caller发起Call Function，传递请求Data；
* Client封装URPC协议头，使用Send语义将Head、请求Data推送给Server；

![](../../figures/zh-cn_image_0000002754506026.png)

**图 I-5** URPC PLOG传输模式1

* Caller发起Call Function，传递请求Data；
* Client封装URPC协议头，使用Send语义将Head、请求Data以及请求Data的地址推送给Server；
* 当Server预留内存充足，Server直接收取请求Data；
* 当Server预留内存不足，Server申请内存；
* 申请成功，使用Read语义基于Data的地址向Client拉取请求Data；
* 申请失败，返回异常响应给Server；

![](../../figures/zh-cn_image_0000002783944919.png)

**图 I-6** URPC PLOG传输模式2

* Caller发起Call Function，传递请求Data；
* Client封装URPC协议头，使用Send语义将Head、请求Data的地址推送给Server；
* Server申请内存；
* 申请成功，使用Read语义基于Data的地址向Client拉取请求Data；
* 申请失败，返回异常响应给Server；

![](../../figures/zh-cn_image_0000002754346138.png)

**图 I-7** URPC PLOG传输模式3

* Caller发起Call Function，传递响应Data地址；
* Client封装URPC协议头，使用Send语义将Head、响应Data的地址推送给Server；
* Server执行函数后，使用Write语义将响应数据写入响应Data的地址；
* Server写响应Data成功后，发送响应结果给Client；
* Client收到响应结果后Return Funcion；

![](../../figures/zh-cn_image_0000002783865091.png)

**图 I-8** URPC PLOG传输模式4

* Caller发起Call Function，传递响应Data地址；
* Client封装URPC协议头，使用Send语义将Head、响应Data的地址推送给Server；
* Server执行函数后，使用Write\_with\_immediate语义将响应数据写入响应Data的地址，同时发送响应结果给Client；
* Client确定响应数据以及响应结果都收到后Return Funcion；

![](../../figures/zh-cn_image_0000002754506028.png)

**图 I-9** URPC PLOG传输模式5

* Caller发起Call Function，传递请求Data(R)地址、响应Data(W)地址；
* Client封装URPC协议头，使用Send语义将Head、请求Data(R)地址、响应Data(W)地址推送给Server；
* Server执行函数后，使用Read语义从Client拉取请求Data的地址；
* Server执行函数后，使用Write语义将响应数据写入响应Data的地址；

  **表 I-3**  Data Mode

注：RTT（Round-Trip Time）表示往返时间

---

# URPC PLOG EXT Message

为了达成高性能访问存储的目标，在URPC Message的EXT Head区针对存储业务特征定义了扩展传输协议URPC PLOG EXT Message。

Function Defined值为2时，启用本扩展头。

---

# URPC PLOG EXT Request

![](../../../figures/zh-cn_image_0000002783944917.png)

**图 I-2** URPC PLOG EXT Request域段

**表 I-1**  URPC PLOG EXT Request域段

---

# URPC PLOG EXT Response

![](../../../figures/zh-cn_image_0000002754346136.png)

**图 I-3** URPC PLOG EXT Response域段

**表 I-2**  URPC PLOG EXT Response域段

---

# 概述

URPC协议在存储领域应用，支持统一调用存储设备支持的函数，具备以下特征：

* 引用传参：存储数据作为参数，支持引用传递；
* 函数调用行为统一：支持跨主机经过CPU访问存储设备和直访存储设备两种方式，且对外接口统一。程序员可聚焦于业务实现，无需关心Server形态；

![](../../figures/zh-cn_image_0000002754506024.png)

**图 I-1** URPC存储PLOG应用场景

存储PLOG应用将存储数据先封装PLOG协议，再调用统一的URPC接口访问存储，支持两种场景：

* CPU->CPU->SSD：CPU发起的URPC请求，经过目的CPU处理后，再访问存储设备SSD；
* CPU->SSU：CPU发起的URPC请求，直接访问灵衢存储设备SSU；

注：PLOG，分布式存储持久化协议；本示例应用使用的协议；
