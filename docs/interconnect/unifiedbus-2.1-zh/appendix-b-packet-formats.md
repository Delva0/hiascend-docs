# 传输层包格式

传输层包用于传输层本身对业务包的响应及拥塞通知，由传输层产生及处理。

CTP模式下仅实现拥塞控制功能，只支持CNP包；对于请求不需要返回TPACK，因此不支持各种TPACK包。

RTP模式下支持所有类型的传输层包。

其格式参考传输层6.2节。

---

# LPH.CFG==0包格式

LPH.CFG==0的包是数据链路层控制块。数据链路层控制块用于链路两端端口的控制，状态及配置信息交互，实现数据链路层流控，重传，端口信息交互及其它功能。数据链路层控制块由数据链路层产生及处理，不包括NTH、TPH、TAH。包格式及定义详见4.3.3节数据链路层控制块（DLLCB）格式部分。

---

# 基于IP地址的UB包格式

基于IP地址的UB包的LPH.CFG值等于3（IPV4）或4（IPV6），其NTH采用IP包头，修改和新定义了部分网络互连规则，详见网络层；格式中包括UDP包头，UDP的目的端口号等于知名端口号4792；其传输层使用RTP或者UTP模式，包格式中的TPH为RTPH或者UTPH。

依据物理机或者虚拟机通信，其包格式可选包括隔离（UPIH）及身份识别（EIDH）域段。若包含UPIH，则UPI长度为32位；若包含EIDH，则包括128位源EID和128位目的EID。UPIH和EIDH域段参见本章的UPIH（见B.3节）和EIDH（见B.4节）格式。

基本格式如下，其中TPH.NLP==0：

![](../../../figures/zh-cn_image_0000002783865065.png)

**图 B-2** 基于IP的基本UB包格式

![](../../../figures/zh-cn_image_0000002754506004.png)

**图 B-3** 基于IP带UPIH和EIDH的UB包格式

![](../../../figures/zh-cn_image_0000002783944897.png)

**图 B-4** 基于IP带CIPH的UB包格式

![](../../../figures/zh-cn_image_0000002754346116.png)

**图 B-5** 基于IP带CIPH，UPIH，EIDH的UB包格式

---

# TCP/IP包格式

UB支持TCP/IP协议栈，NTH采用TCP/IP协议栈网络层包头，LPH.CFG==3时使用IPv4包头；LPH.CFG==4时使用IPv6包头。其包格式详见网络层5.2.3节。

---

# LPH.CFG==5包格式

LPH.CFG==5的包是网络控制包。

网络控制包支持UB网络对接IP网络管理协议和网络层可靠重路由，其格式详见附录F.2节和5.3.9.4节。

---

# 配置管理包格式

配置管理包用于配置空间访问及资源管理。

配置管理包的LPH.CFG==6，其NTH.NLP==0。

配置管理包格式参考10.4.3节。

---

# 枚举包格式

枚举包用于UBFM进行枚举及简短网络地址（CNA）分配及查询。

枚举包的LPH.CFG==6，其NTH.NLP==1。

枚举包格式参考10.4.3节。

---

# Non-Coherent内存空间访问包格式

LPH.CFG==6的包用于Non-Coherent内存空间及设备资源空间访问，其NTH采用基于16-bit CNA的网络层包头，NTH.NLP==0。

此类型包的传输层采用CTP模式, CTPH.NLP==2。

本小节包使用的UPI长度为16位；EIDH包括20位源EID和20位目的EID。UPI和EID域段参见本章的UPIH和EIDH格式。

![](../../../figures/zh-cn_image_0000002783865067.png)

**图 B-6** Non-Coherent内存空间访问包格式

![](../../../figures/zh-cn_image_0000002754506006.png)

**图 B-7** Non-Coherent内存空间访问带CIPH包格式

---

# LPH.CFG==7包格式

LPH.CFG==7的包是基于24-bit CNA网络层地址的UB包，其NTH采用基于24-bit CNA的网络层包头。

此类包若包含UPIH，则UPI长度为32位；若包含EIDH，则包括128位源EID和128位目的EID。UPIH和EIDH域段参见本章的UPIH和EIDH格式。

根据NTH.NLP值的不同可以带CTPH或RTPH，参见5.2.2节。

**基于24-bit CNA地址及CTP的UB包格式（NTH.NLP==3'b000）：**

CTPH.NLP==1，带UPIH和EIDH：

![](../../figures/zh-cn_image_0000002783944899.png)

**图 B-8** 基于24-bit CNA地址+CTPH+UPIH+EIDH包格式

![](../../figures/zh-cn_image_0000002754346118.png)

**图 B-9** 基于24-bit CNA地址+CIPH+CTPH+UPIH+EIDH包格式

**基于24-bit CNA地址及RTP的UB包格式（NTH.NLP==3'b010）：**

除使用基于24-bit CNA地址的NTH外，此模式的包格式种类及各域段含义都和基于IP地址的UB包格式（LPH.CFG==3,4）相同，参考基于IP地址的UB包格式（LPH.CFG==3,4）。

**基于24-bit CNA地址，TP Bypass的UB包格式（NTH.NLP==3'b100）：**

此类包无传输层包头，无EIDH、UPIH、ICRC。

![](../../figures/zh-cn_image_0000002783865069.png)

**图 B-10** 基于24-bit CNA地址+TAH包格式

---

# LPH.CFG==9包格式

LPH.CFG==9的包使用16-bit CNA网络头（NTH），NTH.NLP==0，无ICRC。

此类包无传输层包头，无EIDH，无UPIH。

此小节按照请求和响应列出LPH.CFG==9的包格式，不同事务操作下TAH包括的具体扩展头类型及格式详见事务层。

Request with payload包格式（Write, Write with BE，Atomic）：

![](../../figures/zh-cn_image_0000002754506008.png)

**图 B-11** CFG9 Request with payload包格式

![](../../figures/zh-cn_image_0000002783944901.png)

**图 B-12** CFG9 Request without payload包格式

![](../../figures/zh-cn_image_0000002754346120.png)

**图 B-13** CFG9 Response with payload包格式

![](../../figures/zh-cn_image_0000002783865071.png)

**图 B-14** CFG9 Response without payload包格式

---

# 包格式

各部分包头的颜色如下，除特殊说明外，适用于本节所有包格式：

* 数据链路层包头（LPH）：定义详见4.3.2.2.2节数据链路层LPH格式。

* 网络层包头（NTH）：根据组网规模或通信对象可选IP包头，24-bit CNA包头，16-bit CNA包头，详见5.2节网络层包头。

* 传输层包头（TPH）：根据传输层模式可选RTPH，UTPH，CTPH，详见6.2.1节。

![](../../figures/zh-cn_image_0000002783865063.png) ![](../../figures/zh-cn_image_0000002754506002.png) ![](../../figures/zh-cn_image_0000002783944895.png)  UPIH（分为32 bits和16 bits），EIDH（分为256 bits和40 bits），定义详见B.3节和B.4节,CIPH详见11.5.2.3节安全扩展包头。

![](../../figures/zh-cn_image_0000002754346114.png)  事务层包头（TAH）：包括基础事务层包头BTAH以及各种扩展事务层包头，在各种场景以及语义下包括的扩展事务包头不一样，详见7.2节事务层包头。

注1：在各种包格式中，对于Pad，Reserved（或者Rsvd）域段，在发送端用全0填充；接收侧忽略该域段值。

---

# EID Header（EIDH）

EID头格式和定义如下：

**图 B-17** EIDH 128 Bits格式

**图 B-18** EIDH 20 Bits格式

**表 B-3**  EIDH域段

---

# 概述

本章列出UB支持的各种包格式排布（若某种包的格式排布包含在相关章节，则本节不列出对应包格式，而是指向相关章节），不包括各层包头格式及域段定义。各层包头格式，域段定义及使用说明请参考相关协议层章节。

UB包格式根据数据链路层包头中的CFG域段值分成几种类型，有些类型根据协议包头域段进一步细分，如下表：

**表 B-1**  基于LPH.CFG值的包分类

---

# UPI Header（UPIH）

UPI是若干个Entity集合的隔离标识符，承担Entity分区访问隔离功能，在Domain内具有唯一性，不同UPI标示的Entity分区不能互相通信。UPI不参与交换机转发。接收侧UPI的校验规则如下：接收包时，本地的UPI与接收的包中携带的UPI进行比较，两者相同才允许访问本地资源。

UPIH格式和定义如下：

**图 B-15** UPIH 32 Bits格式

**图 B-16** UPIH 16 Bits格式

**表 B-2**  UPIH域段
