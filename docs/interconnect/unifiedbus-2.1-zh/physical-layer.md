# 概述

物理层向上为数据链路层提供数据收发服务；向下通过SerDes（Serializer/Deserializer）串行通道与对端UBPU连接。物理层包含物理编码子层，物理媒介适配子层和链路状态管理功能，如下图所示：

![](../../figures/zh-cn_image_0000002783864937.png)

**图 3-1** 物理层概览

物理编码子层（Physical Coding Sublayer，PCS）完成数据的FEC（Forward Error Correction）编解码和扰码。在发送方向上PCS从数据链路层接收数据，对其进行FEC编码和加扰后发送给PMA；在接收方向上PCS从PMA接收数据，完成解扰和FEC译码后将数据发送到数据链路层。

物理媒介适配子层（Physical Medium Attachment，PMA）从串行通道上收发比特流，完成时钟恢复、信号调制解调、格雷编码、预编码、并串转换等功能，支持物理编码子层通过介质无关方式与多种物理链路连接。

链路状态管理通过链路管理状态机实现链路训练及链路故障恢复功能，完成链路两端的速率、链路宽度、均衡参数及编码模式等的协商。成功完成链路训练后，物理层可以向数据链路层提供数据收发服务。

UB物理层具有如下特征：

* 支持自定义速率，不受限于固定的标准速率，充分利用SerDes及信道能力。
* 支持多种FEC模式及FEC模式动态切换，匹配不同的链路误码率（Bit Error Ratio，BER）特征，降低时延。
* 支持故障时降低通道或者速率，支持光模块通路保护，增强链路可用性。
* 支持不对称上下行链路带宽，节省功耗。

---

# 物理层模式

物理层支持两种模式，如下表所示：

**表 1**  UB物理层模式

Port在系统上电前应配置成某一种物理层模式，系统上电后不能动态切换。

UB物理层支持的电气特征如下：

* 在DAC电缆、背板、有重定时的光模块场景，PHY Mode-2中数据速率的电气特征可参考IEEE Std 802.3™‐2022,IEEE Std 802.3ck™‐2022及IEEE Std 802.3dj™。
* 在无重定时的线性光组件场景，106.25 Gbps速率的电气特征可参考OIF CEI-112G-LINEAR-PAM4，212.5 Gbps速率的电气特征可参考OIF CEI-224G-LINEAR-PAM4。
* UB支持224.0 Gbps速率，其电气特征可参考OIF-CEI-06。
* UB可选的在DAC电缆场景支持最大插损42dB(bump2bump,@奈奎斯特频率)。

支持自定义速率的Port在产品出厂前应设定好具体速率值以及调制模式，使用时应确保链路两端支持的此自定义速率值和调制模式相同。

---

# 端口、通道与链路介绍

端口（Port）由发送器（TX）和接收器（RX）组成，分别连接到对端端口的接收器和发送器。每个TX或者RX包括若干条通道（Lane），每条通道是一对高速差分信号线。UBPU的一个端口和对端UBPU的一个端口通过双向若干条通道连接起来组成一条链路（Link）。UB支持电链路，也支持光链路。

TX或者RX包括的通道数可以是1、2、4或8。UB支持对称链路，即一个端口的TX和RX的通道数相同；也支持不对称链路，即一个端口的TX和RX的通道数不同。如下图所示，从PortA的角度来看，TX包括M条通道，RX包括N条通道。M可以等于N，也可以不等于N。

![](../../figures/zh-cn_image_0000002754505876.png)

**图 3-2** UB链路组成示意

UB的不对称链路支持静态配置，也支持在不中断业务时动态改变任一方向的链路宽度（即链路所包括的通道数）。

---

# 格雷编码

当使用PAM4调制时，发往PMA的数据以2比特为粒度进行格雷编码。仅对需要加扰的symbol进行格雷编码。

PAM4信号有四个电平，每个电平映射到2比特，从低到高为00,01,10,11。

当采用PAM4调制时电平之间的容差变小，故而会因此产生相较NRZ调制时更高的误码发生概率。格雷编码的目的是当一个电平被接收器误判为临近电平时，也只会导致1比特错误。

下面是格雷编码映射表：

**表 3-12**  PAM4编码和电平映射表

PAM4编码电压示意图如下：

![](../../figures/zh-cn_image_0000002783944789.png)

**图 3-21** PAM4电平示意图

---

# 物理媒介适配子层

物理媒介适配子层从物理编码子层接收并行数据，完成串行转换（Serializer），执行格雷编码（针对PAM4调制）和预编码功能后发送到TX Lane上；从RX Lane上接收串行码流，执行时钟数据恢复（Clock Data Recovery，CDR），格雷解码（针对PAM4调制）和预解码，完成解串（Deserializer）后发送给物理编码子层。

PMA支持对高速信号提供驱动及预加重，均衡功能，以补偿传输线的高频损耗及缓解高速信号的码间干扰（Inter-Symbol Interference，ISI）问题。

PMA应提供时钟数据恢复功能，从接收的串行码流中恢复时钟信号。

PMA应支持物理编码子层通过介质无关的方式与多种物理介质链路连接，支持每个端口的发送方向或者接收方向工作在x1，x2，x4，x8链路宽度，每个端口的发送方向链路宽度可以和接收方向链路宽度相等，也可以不相等。

PMA应可以工作在PHY Mode-1或者PHY Mode-2，工作模式应在上电前配置好。每种模式支持的速率及调制方式见3.1.2节。

当使用PAM4调制时，PMA应提供格雷编码功能；同时PMA还应提供预编码功能。

---

# 预编码

UB支持预编码功能用于消除突发信道下的错误传递。发送方向上每个通道对数据进行预编码处理，接收方向上每个通道对数据进行解码处理，预编码示意图如下：

![](../../figures/zh-cn_image_0000002754346008.png)

**图 3-22** 预编码示意图

当采用NRZ调制时：

* 在发送方向，输入Precoding数据是Pn，输出数据是Tn，Tn-1代表Precoding前一个UI（Unit Interval）的输出，Tn=(Pn^Tn-1), 如果前一个UI的数据不加扰，Tn-1需要置为1'b1。
* 在接收方向，输入Precoding数据是Rn，输出数据是P'n，Rn-1代表Precoding前一个UI的输出，P'n=(Rn^Rn-1), 如果前一个UI的数据不加扰，Rn-1需要置为1'b1。

当采用PAM4调制时：

* 在发送方向，输入Precoding数据是Pn，输出数据是Tn，Tn-1代表Precoding前一个UI的输出，Tn=(Pn-Tn-1)mod4, 如果前一个UI的数据不加扰，Tn-1需要置为2'b00。
* 在接收方向，输入Precoding数据是Rn，输出数据是P'n，Rn-1代表Precoding前一个UI的输出，P'n=(Rn+Rn-1)mod4, 如果前一个UI的数据不加扰，Rn-1需要置为2'b00。

仅对扰码的比特做Precoding。

---

# EEIB

EEIB（Exit Electrical Idle Block）是一种低频码型，以确保接收器电气空闲退出检测电路能够检测到电气空闲退出信号从而完成电气空闲状态退出。

一个EEIB序列在不同速率下包括的EEIB个数不一样：

速率小于或等于4.0 Gbps时包括1个EEIB；

速率为25.78125 Gbps时包括2个EEIB；

速率为53.125 Gbps时包括4个EEIB；

速率为106.25 Gbps、212.5 Gbps、224.0 Gbps、256.0 Gbps时包括8个EEIB。

一个EEIB序列中的EEIB背对背不中断传输才能被认为是一个EEIB序列。

TX应发送至少1个EEIB序列以唤醒对端处于电气空闲状态的RX通道（例如快速动态链路宽度切换的升Lane场景）。

**表 3-17**  2.578125/4.0 Gbps的EEIB（NRZ）

**表 2**  25.78125 Gbps的EEIB（NRZ）

**表 3-18**  53.125 Gbps的EEIB（PAM4）

**表 3-19**  106.25 Gbps的EEIB（PAM4）

**表 3-20**  212.5/224.0/256.0 Gbps的EEIB（PAM4）

注：自定义速率的EEIB序列由厂商自定义。

---

# 链路管理码

链路管理码LMB（Link Management Block）由物理层产生，用于支持链路训练和链路状态管理。每个LMB由16个symbol组成，每个symbol是8比特。

在一个由多条Lane组成的Link上，同一时刻所有Lane均应发送相同类型的LMB。

LMB包含如下两种类型：

* Link Training Block（LTB）
* Exit Electrical Idle Block（EEIB）

---

# LTB

LTB（Link Training Block）是LMB的一种。在链路训练期间，在一条Link的两端互相收发LTB进行链路训练。

本规范定义了4种类型的LTB：

DLTB（Discovery LTB），CLTB（Config LTB），RLTB（Retrain LTB），ELTB（Equalization LTB）。

如果当前LTB的symbol0 ~ symbol11等于前一个LTB的symbol0 ~ symbol11，并且CRC校验通过，则认为前后两个LTB是连续的。

LTB中的Reserved bit要求如下：

* TX应将Reserved bit置为0；
* RX不能通过检测Reserved bit来判断LTB是否有效；
* RX不能通过检测Reserved bit来决定执行任何的控制功能；
* LTB的symbol0 ~ symbol11参与CRC计算且将CRC结果填入LTB CRC\[7:0]（symbol 12）和LTB CRC\[15:8]（symbol 13）；CRC多项式如下：

x^16 + x^14 + x^12 + x^11 + x^8 + x^5 + x^4 + x^2 + 1

各种LTB的主要功能如下：

**DLTB**：用于在Discovery状态中进行符号锁定，交换链路初始化信息，确定TX/RX Link Width；以及在固定速率模式下用于RXEQ\_Optimize状态中进行符号锁定及RX均衡适配。

**CLTB**：用于在Config状态中协商均衡模式、FEC模式等。

**RLTB**：用于在Retrain状态中进行Link速率切换以及Link宽度调整，错误恢复等。

**ELTB**：用于在Equalization状态中进行链路均衡协商。

上述LTB格式及其域段详细定义如下面[表3-13](#_Toc205061371)~[表3-16](#_Toc208081683)所示。

**表 3-13**  DLTB定义表

**表 3-14**  CLTB定义表

**表 3-15**  RLTB定义表

**表 3-16**  ELTB定义表

---

# 数据速率协商

UB Link支持速率协商。

链路使用Data Rate 0作为初始数据速率开始链路训练，Port在Discovery状态期间通过DLTB.Data\_Rate\_Support\_1及DLTB.Data\_Rate\_Support\_2（symbol 5和symbol 6）广播其全部支持的速率，Link的两端Port通过LMSM进行速率协商，并在Retrain状态之后改变到两端广播都支持的共同最高新速率。如果新速率协商失败，LMSM将切换回旧速率。

工作在光链路模式或者固定速率模式的链路不支持速率协商，两端需要静态配置速率。其速率在链路训练期间及训练完成后固定不变，从始至终保持目标链路速率。例如一个光链路模式的链路目标速率是53.125 Gbps，链路训练从始至终都使用53.125 Gbps速率。

一个Port只支持TX和RX工作在同一个速率，不支持TX和RX工作在不同速率。

---

# FEC模式/CRC模式切换

Port在Link\_Active状态允许测量Pre-FEC BER并通过进入Retrain状态进行FEC\&CRC模式协商和切换，Port可以选择使用一种匹配当前Pre-FEC BER相应水平的FEC模式和CRC模式。

如果某个Port检测到当前FEC/CRC模式和当前BER不匹配，希望切换到一个匹配的模式，它可以发起FEC/CRC模式切换请求。对端Port可以根据自己的测量和判断决定接受切换请求或者拒绝请求。

FEC模式和CRC模式切换参考流程见下图：

![](../../../figures/zh-cn_image_0000002783864961.png)

**图 3-27** FEC/CRC模式切换协商流程图

注1：Port允许只切换FEC模式，CRC模式或者同时切换FEC及CRC模式。

注2：在切换后数据链路层需要确保两端的流控交互，及BCRC的产生及验证是正确的。

注3：Port使用携带在RLTB中的FEC模式/CRC模式域段进行切换协商。

注4：软件允许通过更改配置空间中PHY Link Control 6,7,8,9寄存器中相应速率下的FEC模式/CRC模式，然后写PHY Control 1寄存器中的Retrain Link比特来进行FEC/CRC模式切换。在进入Retrain状态之后的流程和上图相同。

---

# 通道极性翻转

为方便板级布线，UB支持Lane极性翻转，即一条Lane的TX正极允许连接到对端RX对应Lane的负极，TX负极连接到对端RX Lane的正极。在链路训练的Discovery状态进行Lane翻转检测和调整。AMCTL被用作Lane翻转的检测指示符号。

TX边每条Lane上发送的AMCTL不翻转，如果对端RX检测到某条Lane上AMCTL被翻转了，则RX将该Lane的正极和负极反过来使用，即RX负责Lane翻转的检测和调整。

在PAM4模式，执行Gray解码之前完成Lane极性翻转。翻转时每一个bit直接翻转，如下表所示：

**表 3-22**  PAM4 Lane极性翻转示例

---

# 通道顺序翻转

通常情况下一个Port的TX Lane0连接到对端的RX Lane0，它的RX Lane0连接到对端的TX Lane0。

有些情况下为了板级布线方便，两个Port之间的Lane连接顺序可以被翻转。比如对于一个x4 Link，PortA的TX0，TX1，TX2，TX3连接到PortB的RX3，RX2，RX1，RX0；PortA的RX0，RX1，RX2，RX3连接到PortB的TX3，TX2，TX1，TX0。

Port在Probe或者Discovery状态期间检测及调整Lane0的位置。详情见3.4.3.2节及3.4.3.4节。

Primary Port和Secondary Port都应支持Lane顺序翻转特性。

---

# 链路均衡

对于Data Rate 1及以上速率的链路来说，链路均衡机制调整SerDes TX和RX均衡参数来改善链路信号质量。

一个Link中全部的Lane都应参与均衡过程。当链路切换到Data Rate 1及以上速率时需要执行均衡过程，除非这个链路两端的Port都声明不需要均衡过程。

一个Port的TX和RX均应在均衡过程结束后存储协商好的均衡参数，以便当再次切换到此速率时使用这些均衡参数。

UB支持如下均衡模式，均衡模式在Config状态期间协商。

**Skip\_EQ模式：**

在此模式链路从初始速率直接切换到两端所支持的最高速率，链路管理状态机不会在任何速率执行均衡过程。此模式用于以前执行过EQ过程的Link，两端存储有协商好的均衡参数，节省链路训练时间。

**Only\_Highest\_Data\_Rate\_EQ模式：**

在此模式链路从初始速率直接切换到两端所支持的最高速率，并且只在此最高速率上执行均衡过程。例如两端支持的速率为2.578125，25.78125，53.125，106.25 Gbps，LMSM将直接从2.578125 Gbps切换到106.25 Gbps，并在106.25 Gbps速率上执行均衡过程。

**Full\_EQ模式：**

在此模式链路应逐级切换直到两端所支持的最高速率，并在每一个Data Rate 1（包含）以上速率执行均衡过程。例如两端共同支持的速率是2.578125，25.78125，53.125，106.25 Gbps，则速率逐级从2.578125 -> 25.78125 -> 53.125 -> 106.25 Gbps跳变，并在25.78125，53.125，106.25 Gbps速率上执行均衡过程。

Link处于光链路模式时仅支持Skip\_EQ模式，且均衡模式在链路训练开始之前配置好。

如果是不对称链路，TX可以使用固定均衡参数，接收端在Equalization状态执行均衡参数适配过程。

---

# 链路状态管理特性

链路状态管理功能支持以下特性：

* 电链路和光链路
* FEC模式协商，支持动态FEC模式切换
* 链路宽度协商，支持动态链路宽度切换
* 故障时强制快速降通道
* 数据速率协商和速率切换
* Lane顺序翻转
* Lane极性检测和翻转
* 均衡协商

---

# 链路宽度协商

一条UB Link由一条或者多条Lanes组成，Lane的数量即为Link Width。UB规范支持的Link Width是x1，x2，x4，x8，这些是标准的Link Width。

当TX发送LMB时，一条Link上所有的Lane在同一时刻发送的LMB类型相同。

UB规范支持对称链路（symmetric Link），即一个Port的TX和RX的Lane的数量是相等的。在链路训练开始之前链路两端Port支持的Lane数可能不同，在Discovery状态之后，将得到协商好的最大Link Width来组成对称链路。

UB也支持两个具有不同的TX和RX Lane数量的Port来建立不对称链路（Asymetrical Link）。不对称链路在每一个方向的Link Width应是标准Link Width。例如，PortA TX是x8，RX是x4；PortB TX是x4，RX是x8；在链路训练完成后，组成的链路将是：从A到B方向的Link Width是x8，而从B到A方向的Link Width是x4。

---

# 端口类型协商

一条UB Link连接的一个端口是Primary Port，另一个端口是Secondary Port，两者在链路训练过程中的角色不同。

如果软件使能了端口类型协商特性，链路训练的Discovery状态期间两个Port会通过端口类型协商机制确定Primary Port和Secondary Port。

每个Port中有一个随机数产生器用于在端口类型协商过程中通过产生随机数来竞争成为Primary Port。

DLTB.Port\_Type (Symbol8.bit0) 代表本Port的当前类型，DLTB.PortNego\_Random\_Value (Symbol8.bits\[7:1])表示本Port的随机数值。

随机数值大的Port为Primary Port。

在Discovery状态期间Link两端通过端口类型协商确定Port类型的流程如下：

![](../../../figures/zh-cn_image_0000002783864959.png)

**图 3-23** 端口类型协商流程图

如果一端收到的DLTB中的随机数等于本端发出去的随机数，则产生一个新的随机数再发送出去。以后只有当接收到的DLTB中的随机数值不等于之前接收的DLTB中的随机数值时才进行比较。

如果没有使能端口类型协商特性，软件配置Link两端的Port类型之后，两个Port就可以依据配置好的Port类型进行链路训练。

---

# 强制快速降通道

UB支持在Link\_Active状态快速降Lane，降Lane过程通过AMCTL的Remote TX Link Width Switch Indicator命令完成，LMSM不用进入Retrain状态，可减少降Lane过程所需的时间，使用此机制时需满足以下规则：

1. 在检测到本端RX Lane异常时，至少RX Lane0是正常的才能走本流程；如果RX Lane0异常，则需要通过跳转到Retrain状态来执行降Lane过程。
2. 发起强制降Lane请求侧，其RX方向必须无Lane reversal。
3. 接收强制降Lane请求侧，在满足上述规则情况下，无需返回ACK或者NAK，直接发起降Lane。
4. 发起侧RX通过异常Lane判断目标Link Width时，必须从Lane0开始确定Link Width，同时Link Width必须为标准的Link Width。

以PortB RX Lane3损坏为例，降Lane流程如下：

![](../../../figures/zh-cn_image_0000002754346010.png)

**图 3-26** Link\_Active下快速降Lane流程图

步骤 1	PortB接收侧周期性检测各Lane是否收到AMCTL，如果部分Lane(非Lane0)连续N次 (0\<N<255，用户自定义配置，默认为3)无法正确检测到AMCTL，则触发快速降Lane流程。

步骤 2	PortB在所有激活的Lane上使用AMCTL向对端发起快速降Lane流程，AMCTL.CTRL\_TYPE置为Remote TX Link Width Switch Indicator，AMCTL.CTRL\_DETAIL置为目标Link Width。

步骤 3	PortA在任意激活的Lane上收到携带Remote TX Link Width Switch Indicator的AMCTL，则根据AMCTL.CTRL\_DETAIL指示，降低本端TX Lane宽度，以降Lane到x2为例，在Lane0-Lane1上发送AMCTL，AMCTL.CTRL\_TYPE==Link Width Switch Indicator，AMCTL.CTRL\_DETAIL==x2；在Lane2-Lane3上发送AMCTL with EEI后，Lane2-Lane3进入电气空闲。

步骤 4	PortB收到AMCTL中携带的降Lane指示后，PortB的Deskew按AMCTL中指示的目标宽度执行，按照x2接收数据，流程结束。

---

# 快速动态链路宽度切换

链路宽度可以通过链路管理状态机来改变，状态流程跳变如下：

Link\_Active->Retrain->Discovery->Config->Send\_NullBlock->Link\_Active

在这种方法中Link跳进了训练状态从而会中断业务数据，这种途径通常在链路异常需要重新协商链路宽度时使用。

UB也支持快速动态链路宽度切换（Quickly Dynamic Link Width Switch，QDLWS）特性，在不中断业务数据的情况下进行链路宽度切换。

在QDLWS被使能的情况下，Primary Port可以请求增加或减少Lane数量的链路宽度切换，Secondary Port可以接受或者拒绝这样的切换请求。

QDLWS需要遵守下列规则：

* Link首先在最大的链路宽度上完成相应速率的均衡协商过程，并训练到Link\_Active状态。
* 新的链路宽度调整请求在前一个调整请求完成至少1us之后发出。
* 请求的链路宽度是标准的链路宽度。
* 一个Port可以独立请求调整TX宽度或者RX宽度，或者同时请求调整TX和RX宽度。
* 收到QDLWS请求的Port如果没有准备好，可以反馈NAK来拒绝请求。

QDLWS流程如下：

**示例1：从TX4RX2到TX2RX2的链路宽度减少流程**

![](../../../figures/zh-cn_image_0000002754505898.png)

**图 3-24** QDLWS链路宽度减少流程图

PortA发起降Lane请求，请求本端TX宽度从x4切换到x2。

**1.A**：PortA的数据链路层发送动态升降Lane的数据链路层控制块LM Block（见4.3.3.7节），LM Block的CMD.Byte0.Bit0 = 1'b1（Change TLW request），CMD.Byte2.Bits\[5:0] = 6'b000010（TX Link Width = x2），向PortB发起降TX Lane到x2的请求。

**2.B**：PortB的数据链路层收到PortA发送的LM Block，解析各个域段，确认当前可以进行降Lane动作，则向PortA发送响应LM Block，LM Block的CMD.Byte1.Bit0 = 1'b1（Change TLW request RSP = ACK），CMD.Byte3.Bits\[5:0] = 6'b000010（RX Link Width = x2），确认接受PortA的降Lane请求。

若PortB没有准备好，或者不接受PortA的降Lane请求，则向PortA发送响应LM Block，LM Block的CMD.Byte1.Bit0 = 1'b0（Change TLW request RSP = NAK），CMD.Byte3.Bits\[5:0] = 6'b000100（RX Link Width = x4），拒绝PortA的降TX Lane请求。

**3.A**：PortA的数据链路层收到PortB发送的LM Block，解析各个域段，确认PortB已返回ACK。

若PortA接收到的LM Block里PortB返回的是NAK，流程结束。

**4.A**：PortA的数据链路层指示物理层发起降Lane过程，物理层在Lane0-Lane1上发送指示TX2的控制AMCTL（AMCTL.CTRL\_TYPE = Link Width Switch Indicator，AMCTL.CTRL\_DETAIL = x2），之后的数据按x2发送；同时在Lane2-Lane3上发送AMCTL with EEI，之后Lane2-Lane3进入电气空闲状态，关闭共模电压等SerDes的电路。

**5.B**：PortB的物理层收到PortA发送指示TX2的AMCTL，之后的数据按x2进行Deskew和解包处理，链路即完成x4->x2的切换过程。

**示例2：从TX2RX4到TX4RX4的链路宽度增加流程**

![](../../../figures/zh-cn_image_0000002783944791.png)

**图 3-25**QDLWS链路宽度增加流程图

PortA发起升Lane请求，请求本端TX宽度从x2切换到x4。

**1.A**：PortA的数据链路层发送LM Block，LM Block的CMD.Byte0.Bit0 = 1'b1（Change TLW request），CMD.Byte2.Bits\[5:0] = 6'b000100（TX Link Width = x4），向PortB发起升TX Lane到x4的请求。

**2.B**：PortB的数据链路层收到PortA发送的LM Block，解析各个域段，确认当前可以进行升Lane动作，则向PortA发送响应LM Block， LM Block的CMD.Byte1.Bit0 = 1'b1（Change TLW request RSP = ACK），CMD.Byte3.Bits\[5:0] = 6'b000100（RX Link Width = x4），确认接受PortA的升Lane请求；同时指示本端物理层的Lane2-Lane3退出电气空闲状态，开启CDR，DFE等电路，准备接收数据。

若PortB没有准备好，或者不允许PortA的升Lane请求，则向PortA发送响应LM Block，LM Block的CMD.Byte1.Bit0 = 1'b0（Change TLW request RSP = NAK），CMD.Byte3.Bits\[5:0] = 6'b000100（RX Link Width = x2），拒绝PortA的升TX Lane请求。

**3.A**：PortA的数据链路层收到PortB发送的LM Block，解析各个域段，确认PortB已返回ACK。

若PortA接收到的LM Block里PortB返回的是NAK，流程结束。

**4.A**：PortA的数据链路层指示本端物理层发起升Lane过程，物理层在Lane0-Lane1上继续发送当前数据，同时指示物理层的Lane2-Lane3退出电气空闲状态，开启发送电路。Lane2-Lane3完成电气空闲退出后，即开始连续不断的发送RLTB码流，除了RLTB.Type == Retrain.LP1\_PHY\_Up之外，RLTB的其它域段值和Retrain.Active状态中RLTB域段值一样（非切速，非EQ request）。在发送RLTB前，需将AMCTL插入周期协商切换为短周期，其周期值可以配置，默认值为6656个symbol插入一次(配置值需保证一个连续的RLTB不被打断)。在升Lane期间，发送数据的Lane和发送RLTB的Lane，需按配置的短周期定期插入AMCTL。

**4.B**：PortB接收端在Lane2-Lane3上持续检测RLTB码流，并校验RLTB的CRC是否正确，如果可以收到连续8个CRC正确的RLTB，则数据链路层向对端发送LM Block，指示PortB当前Lane2-Lane3已经可以正常工作；如果超过一定的时间T0(T0==2ms)仍然无法收到连续8个CRC正确的RLTB，则控制物理层启动RX自适应，调节RX的参数，并持续检测RLTB，如果超过T1(T1==22ms)时间仍然无法收到，则此次升Lane失败，流程结束。

**5.B**：PortB数据链路层向对端发送LM Block， LM Block的CMD.Byte1.Bit2 = 1'b1（RX Lane up），指示PortB当前Lane2-Lane3已经可以正常工作。

**6.A**：PortA的数据链路层收到PortB的LM Block，LM Block信息指示PortB的RX Lane2-Lane3已经准备好,则PortA在Lane0-Lane3上发送指示TX4的控制AMCTL（AMCTL.CTRL\_TYPE = Link Width Switch Indicator，AMCTL.CTRL\_DETAIL = x4）,之后的数据按x4进行发送。

**6.B**：PortB的物理层收到PortA发送指示TX4的AMCTL，之后的数据按x4进行Deskew和解包处理，链路即完成x2->x4的切换过程。在完成升Lane后将AMCTL插入周期协商切换为升Lane前的周期值。

注：当Port发起快速动态升降Lane时，需统计从向本端数据链路层发起升降Lane请求，到对端通过LM Block返回响应的时间，如果时间超过T0+T1（24ms），则取消本次升降Lane请求，回到发起升降Lane前的状态。

---

# Probe

Probe状态的目的是探测每条Lane对端的接收器是否存在，确定初始的链路宽度以及Lane0的位置。处于Probe状态时，Port通过每条Lane的TX发出检测脉冲，依赖于接收端是否有端接，电路RC值会不一样，TX中的检测电路就可以通过检测返回波形来判断对端RX Lane是否存在端接。根据对端RX端接检测结果，可以初步确定每个方向的链路宽度，并确定Lane0的位置。

Probe的子状态描述如下：

---

# Probe.Confirm

* 进入此状态后，TX开始在所有准备激活的TX Lane上发送检测脉冲（在正极和负极上都要发送），以检测对端接收侧是否有端接电阻存在。检测结果可用于决定是否做Lane reversal。

* 如果在全部准备激活的TX Lane上检测到了对端端接，则下一状态是Discovery。

* 如果在任何准备激活的TX Lane上都没有检测到对端端接，则下一状态是Probe.Wait。

* 如果至少一条，但不是全部准备激活的TX Lane上检测到了对端端接，做以下动作：
  * 等12ms；
  * 在全部准备激活的TX Lane上再发送一遍检测脉冲。
    * 如果检测结果和第一次一样，做完以下动作后，跳入下一状态Discovery：

      * 如果Lane0上面没有检测到端接，则根据检测结果进行Lane reversal，依据TX Link宽度，将Lane0翻转到Lane1/3/7。
      * 根据最终检测结果更新变量Tx\_M值留待后用。

      例如：

      如果检测到了Lane1 ~ Lane7有端接，则Lane0翻转到Lane7，更新Tx\_M值为x4；

    * 否则，下一状态是Probe.Wait。

* 激活的TX Lane编号是Lane Tx\_0到Lane Tx\_M-1。

* 依据当前Lane0的位置更新变量rx\_lane0\_id和tx\_lane0\_id。

---

# Probe.Wait

* 所有准备激活的TX Lane均处于电气空闲状态。
* 所有准备激活的RX Lane打开对地端接电阻。
* 链路训练的起始速率是Data Rate 0。如果进入Probe.Wait时的速率不是Data Rate 0，LMSM应该保持在此子状态至少1ms，并在此期间改变速率到Data Rate 0。
* 如果满足下面任一条件，则下一个状态是Probe.Confirm：
  * 在任何准备激活的RX Lane上面检测到电气空闲退出。
  * 12ms超时。

---

# Change\_Speed

光链路模式不支持此状态。

* 在所有激活的Lanes上发送一个AMCTL with EEI之后，TX进入电气空闲状态，直到本端RX也进入了电气空闲状态：
  * 在切速成功的情况下，TX保持在电气空闲状态至少800ns。
  * 在切速不成功的情况下，TX保持在电气空闲状态至少6us但不应超过1ms。

* 只有在RX进入Electrical Idle之后，且TX满足以上条件不需要呆在Electrical Idle之后，才允许切换到新速率。

  注：如果Link已经运行在所支持的最高速率，此时Change\_Speed状态被执行，但是速率不改变。

* 在成功切速后，下一个状态是Retrain.Active。新速率根据以下规则确定：
  * 如果是从Retrain.Confirm进入此状态的，且随后切速成功，则新速率切换到所有配置的Lane上广播的两端公共最高速率，变量changed\_speed\_retrain  = 1。
  * 另外如果是自Link\_Active状态进入Retrain以来的第二次进入此状态，则新速率切换为从Link\_Active状态进入Retrain时的速率，变量changed\_speed\_retrain  = 0。
  * 否则新速率将切换为Data Rate 0，变量changed\_speed\_retrain  = 0。

* 变量change\_speed\_retrain = 0。切速后的新速率被反映在PHY Link Status 1寄存器的Current Link Speed域段。

* 否则，在48ms 超时后，下一个状态是Link\_Idle。

---

# Config.Active

* TX在所有于Discovery状态中确定激活的Lane上发送带有有效 Link ID的CLTB：
  * CLTB.Type = Config.Active。
  * CLTB.TLW设置为变量Tx\_M。
  * CLTB.RLW设置为变量Rx\_N。
  * 各个Lane的Lane ID设置为不重复的，非NULL的值。在同一组激活的Lane中，从Lane Tx\_0到Lane Tx\_M-1从0到M-1的顺序分配Lane ID。
  * 根据PHY Link Control 2寄存器的EQ Mode Control 域段值来设置CLTB.EQ\_Mode值。

* 如果在全部激活的Lane上收到2个连续的带有non-NULL Link ID以及non-NULL Lane ID，且匹配当前Port TX Lane上发送的non-NULL Link ID和non-NULL Lane ID的CLTB（或者如果支持Lane reversal时，匹配reversed Lane ID），且在收到1个CLTB之后发送了至少16个CLTB，且收到的连续2个CLTB满足下列全部条件，则下一个状态是Config.Check：
  * CLTB.Type是Config.Active或者Config.Check。
  * Link ID等于发送的CLTB.Link\_ID。
  * 收到的CLTB.TLW等于变量Rx\_N。
  * 收到的CLTB.RLW等于变量Tx\_M。
  * Lane ID是non-NULL值。

* 否则，满足下列任一条件时，下一个状态是Link\_Idle：
  * 2ms 超时。
  * 没有Link可以被配置。
  * 在全部激活的Lane上收到2个连续的Discovery.Active类型的DLTB。

Primary Port根据己方支持的FEC模式以及Secondary Port广播支持的FEC模式选择一种当前速率下双方都支持的FEC模式。

EQ mode的确定由收到的两个连续的CLTB中的EQ\_Mode值以及自身发送的CLTB中的EQ\_Mode值来决定，如下表：

**表 3-32**  EQ模式协商表

---

# Config.Check

* TX在所有于Discovery状态中确定激活的Lane上发送带有有效Link ID的CLTB：
  * CLTB.Type = Config.Check。
  * CLTB.TLW设置为变量Tx\_M。
  * CLTB.RLW设置为变量Rx\_N。
  * 各个Lane的Lane ID设置为不重复的，非NULL的值。在同一组激活的Lane中，从Lane Tx\_0到Lane Tx\_M-1从0到M-1的顺序分配Lane ID。

* 如果在全部激活的Lane上收到2个连续的带有non-NULL Link ID以及non-NULL Lane ID，且匹配当前Port的non-NULL Link ID和non-NULL Lane ID的CLTB，且在收到1个CLTB之后发送了至少16个CLTB，且收到的CLTB满足下列全部条件，则下一个状态是Config.Confirm：
  * CLTB.Type是Config.Check或者Config.Confirm。
  * Link ID等于发送的CLTB.Link\_ID。
  * 收到的CLTB.TLW等于变量Rx\_N。
  * 收到的CLTB.RLW等于变量Tx\_M。

* 否则，满足下列任一条件时，下一个状态是Link\_Idle：
  * 2ms 超时。
  * 没有Link可以被配置。
  * 在全部激活的Lane上收到2个连续的Discovery.Active类型的DLTB。

---

# Config.Confirm

* TX在所有于Discovery状态中确定激活的Lane上发送带有有效 Link ID的CLTB：
  * CLTB.Type = Config.Confirm。
  * CLTB.TLW设置为变量Tx\_M。
  * CLTB.RLW设置为变量Rx\_N。
  * Lane ID保持和Config.Check状态中发送的相同。

* 如果在全部激活的Lane上收到2个连续的带有有效 Link ID以及non-NULL Lane ID，且匹配当前Port的non-NULL Link ID和non-NULL Lane ID的CLTB，且在收到1个CLTB之后发送了至少16个CLTB，且收到的CLTB满足下列全部条件，则下一个状态是Send\_NullBlock：
  * CLTB.Type == Config.Confirm。
  * Link ID等于发送的CLTB.Link\_ID。
  * 收到的CLTB.TLW等于变量Rx\_N。
  * 收到的CLTB.RLW等于变量Tx\_M。

* 配置好的RX Lane number是：Lane Rx\_0到Lane Rx\_N-1

* 配置好的TX Lane number是：Lane Tx\_0到Lane Tx\_M-1

* LMSM跳变必须发生在准备发送AMCTL的边界。

* 否则，满足下列任一条件时，下一个状态是Link\_Idle：
  * 2ms 超时。
  * 没有Link可以被配置。
  * 在全部激活的Lane上收到2个连续的Discovery.Active类型的DLTB。

---

# Discovery.Active

* 进入该状态后，本端退出电气空闲状态，开始发送DLTB和AMCTL with EDF。
  在从电气空闲状态退出并发送DLTB之前，TX必须要等它的共模电压稳定下来。

* 接收端检测AMCTL以进行symbol lock。如果检测到Lane极性翻转了，则调整Lane的正负极性。

* TX在所有激活的TX Lane（如果跳过 Probe 阶段，则所有 TX Lane为激活状态）上发送具有如下特征的DLTB：
  * DLTB.Type = Discovery.Active。
  * Primary Port将DLTB.Link\_ID设置为一个有效值；Secondary Port设置DLTB.Link\_ID = NULL。
  * DLTB.Lane\_ID值设置为当前Lane的物理Lane ID。
  * DLTB.TLW设置为最新的Tx\_M。
  * DLTB.RLW设置为Rx\_N。
  * DLTB.Data\_Rate\_Support\_1和DLTB.Data\_Rate\_Support\_2广播包括本Port不准备使用的速率在内的所有支持的速率。
  * DLTB.FEC\_Mode\_Support symbol广播本Port支持的所有FEC模式。
  * Primary Port设置DLTB.Port\_Type为1；Secondary Port设置DLTB.Port\_Type为0。
  * 如果端口类型协商没有被激活，则DLTB.PortNego\_Random\_Value设置为NULL。
  * DLTB.RX\_Lane0\_ID应设置为当前Link的逻辑Lane0所在的物理Lane ID。

* 如果收到的DLTB中Port\_Type和发送的Port\_Type一样，则端口类型协商功能被激活。本Port产生一个7比特的随机数，并填入它发送的DLTB.PortNego\_Random\_Value域段。

* 在此子状态应根据收到的AMCTL.LID判断是否发生全乱序。若有全乱序，应根据3.2.3.3节节进行处理。

* 根据在任何激活的RX Lanes上收到的DLTB实时更新以下变量：
  * Tx\_M  (Tx\_M  = Min{RX.DLTB.RLW,TX.DLTB.TLW})；
  * 根据在连续收到的8个DLTB中的RX\_Lane0\_ID值可能翻转TX Lane0；
  * 根据当前TX Lane0位置更新变量tx\_lane0\_id。

* 如果Lane0没有收到8个连续的，且满足以上全部条件的DLTB，则根据激活的RX lanes来翻转（reverse）RX Lane0到Lane7/3/1。

* 在全部激活的RX Lane上收到8个连续的DLTB，并且在收到1个DLTB之后发送了至少一定数量的DLTB（当从Retrain状态进入此状态时此值为256个DLTB；如果是从别的状态进入的，此值为1024个DLTB），且收到的DLTB满足下列全部条件之后，下一个状态是Discovery.Confirm：
  * DLTB.Type是Discovery.Active或者 Discovery.Confirm。
  * 收到的DLTB.Port\_Type和发送的DLTB.Port\_Type不一样。
  * RX.DLTB.TLW是标准的Link Width且小于或等于Rx\_N。
  * RX.DLTB.RLW是标准的Link Width且小于或等于Tx\_M。

* 否则，在超时之后（如果是从Retrain或者Config状态进入本状态的，超时时间是10us；如果从别的状态进入的，超时时间是24ms），如果在任何激活的RX Lane上收到连续8个满足下列全部条件的DLTB，则下一个状态是Discovery.Confirm：
  * DLTB.Type是Discovery.Active或者Discovery.Confirm。
  * DLTB.TLW和DLTB.RLW是有效的。
  * 在收到1个DLTB之后发送了至少1024个DLTB。
  * 收到的DLTB中的Port\_Type和发送的不一样。

* 当状态机跳转时，需要完成以下动作：
  * 根据当前RX Lane0更新变量rx\_lane0\_id
  * 更新变量Rx\_N留待后面使用，Rx\_N  = Min{RX.DLTB.TLW,TX.DLTB.RLW}。

* 如果发送的DLTB.Port\_Type是1，则本Port是Primary Port。

* 激活的RX Lane编号是Lane Rx\_0到Lane Rx\_N-1。

* 否则下一个状态是Link\_Idle。

---

# Discovery.Confirm

* TX在全部激活的TX Lane上发送带有有效 Link ID的DLTB：
  * DLTB.Type = Discovery.Confirm。
  * 当DLTB.Port\_Type是Primary Port时设置DLTB.Link\_ID为一个有效值；当DLTB.Port\_Type是Secondary Port时设置DLTB.Link\_ID为它从激活的RX Lane0上收到的Link\_ID值。
  * DLTB.TLW设置为变量Tx\_M。
  * DLTB.RLW设置为变量Rx\_N。
  * DLTB.Data\_Rate\_Support\_1和DLTB.Data\_Rate\_Support\_2保持和它在Discovery.Active状态中所发送的值相同。
  * DLTB.FEC\_Mode\_Support保持和它在Discovery.Active状态中所发送的值相同。
  * Primary Port设置DLTB.Port\_Type为1；Secondary Port设置DLTB.Port\_Type为0。
  * DLTB.PortNego\_Random\_Value保持和在Discovery.Active状态发送的值一样。

* 如果任何激活的RX Lane收到8个连续的满足以上条件的DLTB，但是Rx.DLTB.RLW !=  Tx\_M：
  * Port可能根据收到的8个连续DLTB中的RX\_Lane0\_ID来翻转TX Lane0。
  * 更新变量Tx\_M  (Tx\_M=Min{RX.DLTB.RLW,TX.DLTB.TLW})。
  * 根据当前TX Lane0位置更新变量tx\_lane0\_id。

* 如果全部激活的RX Lane收到8个连续的DLTB，且在收到1个DLTB之后发送了至少16个DLTB，且收到的8个连续的DLTB满足下列全部条件，则下一个状态是Config：
  * DLTB.Type = Discovery.Confirm。
  * DLTB.Link\_ID和发送的值相同。
  * RX.DLTB.TLW是标准的Link Width且等于Rx\_N。
  * RX.DLTB.RLW是标准的Link Width且等于Tx\_M。
  * 在端口类型协商激活的情况下RX.DLTB.Port\_Type != TX.DLTB.Port\_Type。

* 如果Tx\_M != Rx\_N，则变量symmetric\_link = 0；如果Tx\_M == Rx\_N，则变量symmetric\_link  = 1。

* 否则，在48 ms超时后下一个状态为Link\_Idle。

---

# EQ.Active

* TX在所有配置好的Lane上发送具有以下特征的ELTB：
  * ELTB.Type是Equalization。
  * ELTB.Current\_EQ\_Phase = Active\_Phase

* 如果是光链路模式，Port不需要执行远端FFE training，但是需要做RX CTLE适应调整。

* 如果不是光链路模式，Port需要根据以下要求在每个配置的Lane上独立进行EQ评估：
  * 如果想使用Preset方式，则在发送的ELTB中将ELTB.Preset\_Mode\_En设置为1，将ELTB. TX\_Preset设置为希望评估的Preset值。

  * 如果想使用coefficient方式，则在发送的ELTB中将ELTB.Preset\_Mode\_En设置为0，将Pre-Cursor和Post-Cursor域段设置为希望评估的coefficient值。

  * 一旦更新了一个新EQ值评估请求，此请求必须保持至少1us，或者等到这个评估完成。

  * 等待至少500ns，以确保对端Port（处于EQ.Passive状态的Port）在接受请求后已经使用所请求的EQ setting发送码流，此后本Port可以通过接收码流评估当前setting。

  * 如果收到2个满足下列条件的连续的ELTB：

    * ELTB.Current\_EQ\_Phase == Passive\_Phase。
    * ELTB.EQ\_Reject == 0。
    * ELTB.TX\_Preset（使用Preset方式时）或者Pre-Cursor和Post-Cursor域段值等于本端所请求的EQ值。

    这意味着对端Port已经接受了所请求的EQ值，本端RX可以开始评估当前的EQ setting。

    当前的EQ setting可以被考虑作为候选的最终EQ setting。如果当前setting没有被选为最终EQ setting，本Port可以尝试评估下一组EQ setting。

  * 如果收到2个满足下列条件的连续的ELTB：

    * ELTB.Current\_EQ\_Phase == Passive\_Phase。
    * ELTB.EQ\_Reject == 1。
    * ELTB.TX\_Preset（使用Preset方式时）或者Pre-Cursor和Post-Cursor域段值等于本端所请求的EQ值。

    这意味着对端Port已经拒绝了所请求的EQ值，本端RX不评估当前的EQ setting。

    当前的EQ setting不能被考虑作为候选的最终EQ setting，本Port可以尝试评估下一组EQ Setting。

  * 如果RX在2ms内没有收到2个连续的ELTB.Current\_EQ\_Phase == Passive\_Phase的ELTB，且本状态还没有到24ms 超时，本Port需要放弃当前EQ setting，并开始发出下一个EQ setting请求。

  * 本Port在24ms内完成所有的EQ setting评估。

* 对于Primary Port，如果所有配置好的Lane达到了优化的EQ setting，且其RX如有必要完成了RX EQ参数调优适配过程，下一个状态是Retrain.Active。

  当前速率下的State 1寄存器的Equalization Active Successful，Equalization Complete比特设置为1。

* 对于Secondary Port，如果所有配置好的Lane达到了优化的EQ setting，且其RX如有必要完成了RX EQ参数调优适配过程，下一个状态是EQ.Passive。

  当前速率下的State 1寄存器的Equalization Active Successful，Equalization Complete比特设置为1。

* 在超时（速率<= Data Rate 4时：24ms；速率> Data Rate 4时：48ms。超时值的容差要求是0ms到2ms之间）之后，下一个状态是Change\_Speed：
  * 变量successful\_speed\_change  = 0。
  * 当前速率下的State 1寄存器的Equalization Complete比特设置为1。

---

# EQ.Coarsetune\_Active

进入此子状态时，当前速率下的寄存器State 1中如下域段需要置为0：Equalization Coarsetune Phase Complete, Equalization Active Phase Successful, Equalization Passive Phase Successful, Equalization Complete。

如下变量置为0：eq\_complete\_data\_rate1  ~  eq\_complete\_data\_ratex（eq\_complete\_data\_ratex由本Port支持的最高速率决定），start\_eq\_init。

注：如果RX Lane的顺序和TX Lane的顺序不同，则应在均衡过程中翻转均衡信息。

* TX在所有配置好的Lane上发送具有以下特征的ELTB：
  * ELTB.Type = Equalization。
  * ELTB.Current\_EQ\_Phase = Coarsetune\_Active。
  * 每条Lane的TX\_Preset域段设置为它当前速率相应的TX Preset设置值。
  * 每条Lane的Pre-Cursor和Post-Cursor域段设置为它当前速率相应的TX Pre-Cursor和Post-Cursor值。

* 进入本状态后，端口允许等500ns开始评估接收到的信息。

  如果RX完成了AMCTL锁定，且全部配置的Lane收到2个连续的满足以下所有条件的ELTB，则下一个状态是EQ.Coarsetune\_Confirm：

  * ELTB.Type == Equalization。
  * ELTB.Current\_EQ\_Phase == Coarsetune\_Confirm。
  * 如果需要，RX完成Rx Equalization自适应过程。

* 否则在12ms超时之后：
  * 如果寄存器PHY Link Control 11中域段Skip EQ Coarsetune Enable所指示的当前速率对应比特是1时，下一个状态是EQ.Coarsetune\_Confirm。
  * 否则，下一个状态是Change\_Speed：
    * 变量successful\_speed\_change  = 0，
    * 对应速率的State 1寄存器的Equalization Complete = 1, Equalization Coarsetune Phase Complete = 1。

---

# EQ.Coarsetune\_Confirm

进入此子状态时，当前速率下的寄存器State 1如下域段需要置为0：Equalization Coarsetune Phase Complete, Equalization Active Phase Successful, Equalization Passive Phase Successful, Equalization Complete。

如下变量置为0：eq\_complete\_data\_rate1  ~  eq\_complete\_data\_ratex（eq\_complete\_data\_ratex由本Port支持的最高速率决定），start\_eq\_init。

* TX在所有配置好的Lane上发送具有以下特征的ELTB：
  * ELTB.Type = Equalization。
  * ELTB.Current\_EQ\_Phase = Coarsetune\_Confirm。
  * 每条Lane的TX\_Preset域段设置为它当前速率相应的TX Preset设置值。
  * 每条Lane的Pre-Cursor和Post-Cursor域段设置为它当前速率相应的TX Pre-Cursor和Post-Cursor值。

**对于Primary Port：**

* 进入本状态后，端口允许等500ns开始评估接收到的信息。

* 如果RX完成了AMCTL锁定，且全部配置的Lane收到2个连续的满足以下所有条件的ELTB，且本Port需要执行EQ.Active和EQ.Passive阶段，则下一个状态是EQ.Passive：

  * ELTB.Type == Equalization。
  * ELTB.Current\_EQ\_Phase == Coarsetune\_Confirm。
  * 如果需要，RX完成Rx Equalization自适应过程。

  在跳转到EQ.Passive状态之前完成下列动作：当前速率下的寄存器State 1的Equalization Coarsetune Phase Complete，Equalization Coarsetune Phase Successful比特置为1。

* 否则，如果RX完成了AMCTL锁定，且全部配置的Lane收到2个连续的满足以下所有条件的ELTB，且本Port不需要执行EQ.Active和EQ.Passive阶段，则下一个状态是Retrain.Active：

  * ELTB.Type = Equalization。
  * ELTB.Current\_EQ\_Phase = Coarsetune\_Confirm。
  * 如果需要，RX完成了Rx Equalization自适应过程。

  在跳转到Retrain.Active状态之前完成下列动作：当前速率下的寄存器State 1的Equalization Coarsetune Phase Complete，Equalization Coarsetune Phase Successful，Equalization Active Phase Successful, Equalization Passive Phase Successful, Equalization Complete比特置为1。

* 否则在24ms超时之后：
  * 如果寄存器PHY Link Control 11中域段Skip EQ Coarsetune Enable所指示的当前速率对应比特是1时，下一个状态是EQ.Passive。

    在跳转到EQ.Passive状态之前完成下列动作：当前速率下的寄存器State 1的Equalization Coarsetune Phase Complete，Equalization Coarsetune Phase Successful比特置为1。

  * 否则，下一个状态是Change\_Speed：

    变量successful\_speed\_change = 0；

    当前速率下的寄存器State 1的Equalization Coarsetune Phase Complete，Equalization Complete比特置为1。

**对于Secondary Port：**

* 如果全部配置的Lane收到2个连续的满足以下所有条件的ELTB，则下一个状态是EQ.Active：
  * ELTB.Type == Equalization。
  * ELTB.Current\_EQ\_Phase == Passive\_Phase。

    在跳转到EQ.Active状态之前完成下列动作：当前速率下的寄存器State 1的Equalization Coarsetune Phase Complete，Equalization Coarsetune Phase Successful比特置为1。

* 否则，如果全部配置的Lane收到8个连续的RLTB，则下一个状态是Retrain.Active。

  在跳转到Retrain.Active状态之前完成下列动作：当前速率下的寄存器State 1的Equalization Coarsetune Phase Complete，Equalization Coarsetune Phase Successful，Equalization Complete比特置为1。

* 否则在12ms 超时之后：
  * 如果寄存器PHY Link Control 11中域段Skip EQ Coarsetune Enable所指示的当前速率对应比特是1时，且本Port想执行EQ.Active和EQ.Passive阶段，则下一个状态是EQ.Active。

    在跳转到EQ.Active状态之前完成下列动作：当前速率下的寄存器State 1的Equalization Coarsetune Phase Complete，Equalization Coarsetune Phase Successful比特置为1。

  * 否则，下一个状态是Change\_Speed：

    变量successful\_speed\_change  = 0；

    当前速率下的寄存器State 1的Equalization Coarsetune Phase Complete，Equalization Complete比特置为1。

在完成EQ.Coarsetune\_Confirm阶段之后，Primary Port和Secondary Port的BER都应该小于10-4。

---

# EQ.Passive

* TX在所有配置好的Lane上发送具有以下特征的ELTB：
  * ELTB.Type = Equalization。
  * ELTB.Current\_EQ\_Phase设置为Passive\_Phase

* 如果收到2个连续的ELTB.Current\_EQ\_Phase == Active\_Phase的ELTB：
  * 如果收到的ELTB中的Preset或者coefficient是合法的：
    * 设置TX EQ到所要求的Preset或者coefficient，且确保新设定的EQ值在500ns之内在TX引脚上生效。
    * 在发送的ELTB中，如果EQ请求是Preset形式，则ELTB.Preset\_Mode\_En = 1；如果是coefficient形式，则ELTB.Preset\_Mode\_En = 0。无论是Preset还是coefficient请求，Pre-Cursor和Post-Cursor域段都填充为和当前设定的TX EQ相应的值。ELTB.EQ\_Reject = 0。

  * 如果收到的ELTB中的Preset或者coefficient是非法的：
    * 不改变TX EQ设定。
    * 在发送的ELTB中，如果EQ请求是Preset形式，则ELTB.Preset\_Mode\_En = 1；如果是coefficient形式，则ELTB.Preset\_Mode\_En = 0；通过Pre-Cursor和Post-Cursor值反映所收到的Preset或者coefficient请求值，ELTB.EQ\_Reject = 1。

* 对于Primary Port，如果在所有配置好的Lane上收到2个连续的ELTB.Current\_EQ\_Phase == Passive\_Phase的ELTB，则下一个状态是EQ.Active。
  * 当前速率下的寄存器State 1中Equalization Passive Phase Successful置为1。

* 如果在所有配置好的Lane上收到2个连续的RLTB，则下一个状态是Retrain.Active。
  * 当前速率下的寄存器State 1中Equalization Passive Phase Successful置为1。
  * 保持TX EQ 设定为最近收到的合法的值。

* 在超时（速率<=Data Rate 4时：32ms；速率> Data Rate 4时：64ms）之后，下一个状态是Change\_Speed：
  * 变量successful\_speed\_change  = 0。
  * 当前速率下的寄存器State 1中 Equalization Complete = 1。

---

# Link\_Active

这是可以发送数据链路层包的正常操作状态。

* 变量LinkUp  = 1b。

* 如果Port想启动速率的增加或者降低，设置变量change\_speed  = 1b。

* 如果在任何被配置的Lane上收到一个AMCTL with EDF，则下一个状态是Retrain.Active。

  如果在任何被配置的Lane上收到一个AMCTL with EDF，接收器数据路径应该停止处理数据。

* 在此状态时，如果是固定速率模式，或者在非固定速率模式下当前速率是两端目标速率（即不需要跳入Retrain状态去切换到更高速率）则变量LinkReady = 1。

* 如果满足下列任一条件，在发送一个AMCTL with EDF之后，下一个状态是Retrain.Active。
  * 如果PHY Link Control 1寄存器中的Retrain Link比特被设置为1。
  * Port想进入Discovery进行Link Width的增减，具体由特定的实现确定。
  * 变量change\_speed   = 1（通过Retrain进入Change\_Speed进行切速）。
  * 在任何Lane上没有收到AMCTL with EEI，检测到或者推断出电气空闲，Port可能跳入Retrain.Active状态。
  * 如果Port检测到了AMCTL错误或者其它类型的Framing error，Port可能跳入Retrain.Active状态。

---

# Link\_Idle

* 退出复位后LMSM进入Link\_Idle状态，在此状态全部的TX Lanes处于电气空闲状态。

* LMSM在此状态依据两个Port之间的连接类型来决定是否bypass Probe状态：
  * AC耦合模式：TX发出检测脉冲，通过RC电路（resistor-capacitor circuit）来检测对端接收器是否存在。此模式需要进入Probe状态。
  * 光链路模式：这种模式不发出检测脉冲来检测对端接收器是否存在，此模式bypass Probe状态。

* 在此状态变量初始化如下：

  光链路模式下变量over\_fibre\_optical\_enable置为1；其它情况下置为0。

  光链路模式下或者链路不支持速率切换时，变量fix\_data\_rate\_mode置为1；否则置为0。

  固定速率模式下变量bypass\_equalization  置为1；其它情况下置为0。当变量bypass\_equalization为1时，LMSM不应经过Equalization状态。

  光链路模式下，或者无法或不需要支持Probe时，变量bypass\_Probe 置为1；其它情况下置为0。当变量bypass\_Probe为1时，LMSM不应经过Probe状态。

  变量Tx\_M等于寄存器PHY Link Control 1中Target TX Link Width域段的值。

  变量Rx\_N等于寄存器PHY Link Control 1中Target RX Link Width域段的值。

  注：在PHY Mode-2时，Tx\_M等于Rx\_N。

  变量LinkUp  = 0；

  变量LinkReady  = 0；

  变量change\_speed  = 0；

  变量start\_eq\_init  = 0;

  变量symmetry\_link  = 0；

  变量Retrain\_num  = 0；

  当不使用Skip\_EQ模式时（即需要执行EQ协商过程），变量eq\_complete\_data\_rate1 - eq\_complete\_data\_ratex  复位为0；

  变量rx\_lane0\_id  = 0；

  变量tx\_lane0\_id  = 0；

  准备激活的TX Lane编号是：Lane Tx\_0到Lane Tx\_M-1；

  准备激活的RX Lane编号是：Lane Rx\_0到Lane Rx\_N-1；

* 如果变量bypass\_Probe  == 0且PHY ready且上层指示进入，则下一个状态是：Probe。

* 如果变量fix\_data\_rate\_mode  == 1且PHY ready且上层指示进入，则下一个状态是：RXEQ\_Optimize。

* 如果变量bypass\_Probe  == 1且fix\_data\_rate\_mode  == 0且PHY ready且上层指示进入，则下一个状态是：Discovery。

  “上层指示进入”意味着使用实现特定的方法来启动LMSM开始工作。

---

# 链路管理状态机

两个Port之间的一条或者多条Lane组成一个链路（Link），在完成链路训练之前，链路两端的UBPU不允许发送任何业务数据（Flit）。本节定义链路管理状态机，这是一种控制链路训练的硬件机制，通过链路训练，确定链路宽度，速率，FEC模式，Lane顺序翻转（Lane reversal）及Lane极性翻转（Lane polarity）等，将链路训练到能够进行业务数据收发的状态。

链路两端的每一个Port都有一个链路管理状态机，在电源及时钟信号稳定后，复位信号释放或者软件启动链路管理状态机开始链路训练。

链路管理状态机支持电链路，也支持光链路的链路训练。

链路管理状态机的状态跳转图如下所示：

![](../../../figures/zh-cn_image_0000002754505900.png)

**图 3-28** UB LMSM状态跳转图

UB LMSM状态说明如下。

---

# Retrain.Active

* 变量LinkReady  = 0。

* 如果Port想做或者重做伴随着速率切换的equalization，且变量start\_eq\_init  == 0，则TX在所有配置的Lane上发送具有如下特征的RLTB：
  * RLTB.Type = Retrain.Active。
  * RLTB中的均衡系数值设置到当前链路速率相应的值。
  * 如果Port想重做equalization，则RLTB.Equalization\_Redo\_Request = 1。
  * RLTB.Remote\_Initial\_TX\_Preset被设置为下一个速率的DATA\_RATEx Control寄存器中相应Lane的Remote\_TX\_Preset\_Lanex域段值。
  * 如果寄存器DATA\_RATEx Control中相应Lane的Remote\_TX\_Preset\_Lanex的值是Reserved或者不支持的值，TX使用实现特定的方式选择一个支持的Preset值。
  * Secondary Port通过RLTB.Data\_Rate\_Support\_1和RLTB.Data\_Rate\_Support\_2广播想要使用的全部速率。
  * Primary Port通过RLTB.Data\_Rate\_Support\_1和RLTB.Data\_Rate\_Support\_2广播目标速率及目标速率以下的全部速率。（比如Primary Port和Secondary Port的共同最高速率为106.25 Gbps，工作在PHY Mode-2，使用Full\_EQ模式，则Primary Port在此处的目标速率将依次分别为25.78125 Gbps，53.125 Gbps，106.25 Gbps）。
  * 如果Port想要改变链路速率，或者在任何配置的Lane上收到8个连续的RLTB.Change\_Speed  == 1的RLTB，则变量change\_speed  = 1。
  * 如果变量change\_speed  == 1，则RLTB.Change\_Speed = 1。
  * RLTB.FEC\_Mode\_Ctrl设置为下一个速率要使用的FEC模式。

* 如果Port只想做速率切换，但不想做或者重做equalization，且变量start\_eq\_init  == 0，则TX在所有配置的Lane上发送具有如下特征的RLTB：
  * RLTB.Type = Retrain.Active。
  * RLTB中的均衡系数值设置到当前链路速率相应的值。
  * RLTB.Equalization\_Redo\_Request = 0。
  * RLTB.Remote\_Initial\_TX\_Preset = 0。
  * Secondary Port通过RLTB.Data\_Rate\_Support\_1及RLTB.Data\_Rate\_Support\_2广播想要使用的全部速率。
  * Primary Port通过RLTB.Data\_Rate\_Support\_1及RLTB.Data\_Rate\_Support\_2广播目标速率及目标速率以下的全部速率。（比如Primary Port和Secondary Port的共同最高速率为106.25 Gbps，工作在PHY Mode-2，想要切速到53.125 Gbps，则Primary Port在此处的目标速率是53.125 Gbps及以下速率，不广播106.25 Gbps）。
  * 如果Port想要改变链路速率，或者在任何配置的Lane上收到8个连续的RLTB.Change\_Speed == 1的RLTB，则变量change\_speed  = 1。
  * 如果变量change\_speed  == 1，则发送的RLTB.Change\_Speed = 1。
  * RLTB.FEC\_Mode\_Ctrl设置为下一个速率要使用的FEC模式。

* 如果Port刚刚完成速率切换想做equalization，且变量start\_eq\_init  == 1，则TX在所有配置的Lane上发送具有如下特征的RLTB：
  * RLTB.Type = Retrain.Active。
  * RLTB中的均衡系数值设置到当前链路速率相应的值。
  * RLTB.Equalization\_Redo\_Request = 0。
  * RLTB.Remote\_Initial\_TX\_Preset = 0。
  * Secondary Port通过RLTB.Data\_Rate\_Support\_1及RLTB.Data\_Rate\_Support\_2广播想要使用的全部速率。
  * Primary Port通过RLTB.Data\_Rate\_Support\_1及RLTB.Data\_Rate\_Support\_2广播当前速率及当前速率以下的全部速率。
  * 变量change\_speed  = 0。
  * RLTB.FEC\_Mode\_Ctrl设置为当前Port使用的FEC模式。

* 如果想要做或者重做equalization，对Primary Port来说下一个状态是EQ.Coarsetune\_Confirm，对Secondary Port来说下一个状态是EQ.Coarsetune\_Active：
  * Port在跳进Equalization状态之前发送不超过2个RLTB。
  * 操作在某个速率的Port使用本速率的TX Preset值发送数据，每条Lane的本速率TX Preset值由如下规则确定：
    * 如果在最近跳转的Retrain.Confirm状态中收到8个连续的包含有效TX Preset值的Retrain.EQ\_Initial类型的RLTB，则此TX Preset值被使用。
    * 如果寄存器DATA\_RATEx Control中相应Lane的Local\_TX\_Preset\_Lanex域段包含的TX Preset值有效的话，则使用这个TX Preset值。
    * 否则，使用实现特定的方法获得有效的TX Preset值。

* 否则：
  * TX在所有配置的Lane上发送具有如下特征的RLTB：
    * RLTB.Type = Retrain.Active。
    * RLTB中的均衡系数值设置到当前链路速率相应的值。
    * RLTB.Equalization\_Redo\_Request = 0。
    * RLTB.Remote\_Initial\_TX\_Preset = 0。
    * Secondary Port通过RLTB.Data\_Rate\_Support\_1及RLTB.Data\_Rate\_Support\_2广播想要使用的全部速率。
    * Primary Port通过RLTB.Data\_Rate\_Support\_1及RLTB.Data\_Rate\_Support\_2广播当前速率及当前速率以下的全部速率。
    * RLTB.FEC\_Mode\_Ctrl设置为Port在当前速率想使用的FEC模式。

  * 变量change\_speed  = 0。

  * TX使用最近一次equalization过程中协商好的EQ coefficient设置。

  * 如果是从Equalization状态进入本状态的，且在EQ.Passive状态中接受的是Preset请求，那么发送的RLTB中设置RLTB.Local\_TX\_Preset为最新一次在EQ.Passive状态中接受的Preset值。

* 如果在全部配置的Lane上收到8个连续的RLTB，RLTB.Change\_Speed值等于变量change\_speed值；且在收到一个RLTB之后发出了至少16个RLTB之后，则下一个状态是Retrain.Confirm。

* 如果是从Equalization状态进入本状态的，本Port评估所有Lane上收到的RLTB中的均衡coefficients或者preset，判断它们是否和在Equalization状态中协商好的最终参数相同；如果不同，则在Retrain.Confirm状态中发送的RLTB.Equalization\_Redo\_Request = 1。

  TX使用最近一次均衡过程中协商好的均衡coefficients设置进行发送。

* 如果满足下列条件，则下一个状态是Discovery：
  * 在任何配置的Lane上收到至少2个连续的DLTB。

* 允许Primary Port在此状态评估Pre-FEC BER值以及重新协商FEC模式，通过测量链路的Pre-FEC BER，Port可以选择匹配当前Pre-FEC BER的FEC模式。Primary Port允许通过统计LTB CRC错误来测量Pre-FEC BER。Port测量Pre-FEC BER来选择FEC模式时满足下列要求：
  * 如果想测量Pre-FEC BER，Port设置RLTB.Pre-FEC\_BER\_Measurement\_Status = 2'b01。

  * Port在完成Pre-FEC BER测量及FEC模式选择之后，设置RLTB.Pre-FEC\_BER\_Measurement\_Status = 2'b10。
    注：Port必须在22ms内完成Pre-FEC BER测量及FEC模式选择。

  * 在完成最终FEC模式选择后，Port在RLTB中广播所选择的FEC模式。

  * 如果不想测量Pre-FEC BER，而想使用软件来配置FEC模式，Port设置RLTB.Pre-FEC\_BER\_Measurement\_Status = 2'b00。

* 否则，在24ms 超时之后：
  * 如果在任何配置的Lane上收到8个连续的RLTB.Change\_Speed == 1的RLTB，且当前速率高于Data Rate 0或者在发送和接收的RLTB中广播的共同速率比当前速率更高，则下一个状态是Retrain.Confirm。

  * 如果在进入Retrain后Link当前的速率没有切换到目标速率，且当前操作的速率高于Data Rate 0，则下一个状态是Change\_Speed。在离开Change\_Speed之后新速率变为Data Rate 0。

  * 如果在进入Retrain后Link当前的速率切换到了目标速率，且当前操作的速率高于Data Rate 0，则下一个状态是Change\_Speed。在离开Change\_Speed之后新速率变回到进入Retrain状态时的速率。

  * 当变量fix\_data\_rate\_mode  == 1时，如果自进入此子状态（Retrain.Active）以来任何配置的Lane收到至少两个连续的RLTB或者DLTB，则下一状态是Discovery。

  * 当变量fix\_data\_rate\_mode  == 0时，如果满足下列条件，则下一状态是Discovery：
    \-   自进入此子状态（Retrain.Active）以来在任何配置的Lane收到至少两个连续的RLTB或者DLTB；
    \-   当前速率是Data Rate 0；
    \-   变量changed\_speed\_retrain  == 0，且收到的RLTB.Change\_Speed == 0。

  * 否则，下一个状态是Link\_Idle。

---

# Retrain.Confirm

* 如果Port想做或者重做伴随着速率切换的equalization，且变量start\_eq\_init  == 0，则TX在所有配置的Lane上发送具有如下特征的RLTB：
  * RLTB.Type = Retrain.EQ\_Initial。
  * 将当前Lane上RLTB.Local\_HS和RLTB.Local\_LS设置为下一个速率要用的值。
  * 如果Port想重做equalization，则RLTB.Equalization\_Redo\_Request设置为1。
  * RLTB.Remote\_Initial\_TX\_Preset被设置为下一个速率的DATA\_RATEx Control寄存器中相应Lane的Remote\_TX\_Preset\_Lanex值。
  * 如果寄存器DATA\_RATEx Control中相应Lane的Remote\_TX\_Preset\_Lanex的值是Reserved或者不支持的值，TX使用实现特定的方式选择一个支持的Preset。
  * Secondary Port通过RLTB.Data\_Rate\_Support\_1和RLTB.Data\_Rate\_Support\_2广播想要使用的全部速率。
  * Primary Port通过RLTB.Data\_Rate\_Support\_1和RLTB.Data\_Rate\_Support\_2广播目标速率及目标速率以下的全部速率。
  * 如果Port想要改变链路速率，或者在任何配置的Lane上收到8个连续的RLTB.Change\_Speed == 1的RLTB，则变量change\_speed  = 1。
  * 如果变量change\_speed  == 1，则发送的RLTB.Change\_Speed = 1。
  * RLTB.FEC\_Mode\_Ctrl设置为下一个速率要使用的FEC模式。

* 否则，TX在所有配置的Lane上发送具有如下特征的RLTB：
  * RLTB.Type = Retrain.Confirm。
  * 如果Port想重做equalization，则RLTB.Equalization\_Redo\_Request设置为1。
  * Secondary Port通过RLTB.Data\_Rate\_Support\_1和RLTB.Data\_Rate\_Support\_2广播想要使用的全部速率。
  * Primary Port通过RLTB.Data\_Rate\_Support\_1和RLTB.Data\_Rate\_Support\_2广播目标速率及目标速率以下的全部速率。
  * 如果变量change\_speed  == 1，则发送的RLTB.Change\_Speed = 1。

* 如果满足以下全部条件，TX在全部配置的Lane上发送类型为Retrain.EQ\_Initial的RLTB：
  * Primary Port和Secondary Port在Retrain及Discovery状态广播了Data RateX（X>0）速率，且在进入此状态之前在任何配置的Lane上收到了连续8个 RLTB.Change\_Speed == 1的RLTB。
  * 变量eq\_complete\_data\_ratex\_(x>0)为0，或者寄存器PHY Link Control 2的Perform Equalization域段为1，或者实现特定的机制决定要执行equalization。
  * 当前操作的速率低于Data RateX（X>0）。

* 进入此子状态后，变量start\_eq\_init  = 0。

  当满足下列条件时，变量start\_eq\_init = 1：

  * 两端广播了高于当前速率的目标速率，且目标速率下的变量eq\_complete\_data\_rate\_==0。

* 如果满足下列所有条件，下一个状态是Change\_Speed：

  * 在任何配置的Lane上收到8个连续的RLTB.Change\_Speed == 1，类型为Retrain.Confirm或Retrain.EQ\_Initial的RLTB。

  * 在收到一个RLTB.Change\_Speed == 1的RLTB之后，在同一个配置的Lane上发出了128个RLTB.Change\_Speed = 1的RLTB。

  * 当前速率高于Data Rate 0，或者发送的RLTB及至少8个连续收到的RLTB中广播的最高速率都高于Data Rate 0。
    在Change\_Speed中改变到的新速率是Link两端的Port支持的最高共同速率。
    如果速率是Data Rate 1或者更高，且变量start\_eq\_init  == 1：

  * 在要执行equalization的速率下开始发送数据时，Secondary Port使用在Retrain.Confirm状态期间收到的8个连续的RLTB中的TX preset值作为它的TX setting，并确保满足相应的preset参数定义。

  * 在要执行equalization的速率下开始发送数据时，收到Reserved或者不支持的preset值的Lane使用实现特定的方式选择一个合法的TX preset设置它的TX来发送pattern。

* 如果满足下列任一条件，则下一个状态是Discovery：

  * 如果任何配置的Lane上收到8个连续的DLTB。
  * 如果上层指示进入。

  “上层指示进入”在这里的意思是上层设置寄存器PHY Link Control 1中的Retrain Link 比特来重新配置Link Width。

  在跳转到Discovery之前，应更新如下变量：

  变量Tx\_M应更新为寄存器PHY Link Control 1中域段Target TX Link Width值。

  变量Rx\_N应更新为寄存器PHY Link Control 1中域段Target RX Link Width值。

  在进入Discovery状态时变量changed\_speed\_retrain  = 0。

* 如果满足下列所有条件，则下一个状态是Send\_NullBlock：
  * 全部配置的Lane上收到8个连续的类型为Retrain.Confirm的RLTB，在每一条Lane上的速率支持标识符（RLTB.Data\_Rate\_Support\_1和RLTB.Data\_Rate\_Support\_2）都相等，且满足下列条件之一：
    * 在收到的8个连续的RLTB中RLTB.Change\_Speed == 0。
    * 当前速率是Data Rate 0；且收到的RLTB或者发送的RLTB中没有广播高于Data Rate 0的速率。

  * 在收到一个RLTB之后，发送出去了16个没有被AMCTL打断的RLTB。

  * 当前处于预备发送AMCTL with SDF的边界。

    在进入Send\_NullBlock时变量changed\_speed\_retrain和change\_speed复位为0。

* Port需要判断对端在前一个状态是否做了Pre-FEC BER测量以及FEC模式协商。

  如果做了，且接收到的FEC模式收益低于所要求的FEC模式（即FEC模式纠错能力不够）,则Port需要选择使用默认的FEC模式并在发送的RLTB.FEC\_Mode\_Ctrl域段反映默认的FEC模式且将RLTB.FEC\_Mode\_Reject置为1。

  否则使用对端指定的FEC模式，并在发送的RLTB.FEC\_Mode\_Ctrl中反映此FEC模式且将RLTB.FEC\_Mode\_Reject置为0。

  如果对端收到的RLTB.FEC\_Mode\_Reject == 1，则对端使用默认的FEC模式。

* 如果从Link\_Active进入Retrain以来速率已经改变到了共同的协商速率，且在任何配置的Lane上收到一个AMCTL with EEI或者检测到/推断出电气空闲，且自进入Retrain.Confirm以来没有配置的Lane收到过类型为Retrain.Confirm的RLTB，则下一个状态是Change\_Speed。

  在离开Change\_Speed之后，新速率将变回到从Link\_Active进入Retrain时的速率。

* 如果从Link\_Active进入Retrain以来速率没有改变到共同的协商速率，且在任何配置的Lane上收到一个AMCTL with EEI或者检测到/推断出电气空闲，且自进入Retrain.Confirm以来没有配置的Lane收到过类型为Retrain.Confirm或者Retrain.EQ\_Initial的RLTB，则下一个状态是Change\_Speed。

  在离开Change\_Speed之后，新速率将切换到Data Rate 0。

* 否则，在48ms 超时之后：
  * 如果变量fix\_data\_rate\_mode  == 1，如果自进入此子状态（Retrain.Confirm）以来在任何配置的Lane上收到至少2个连续的RLTB或者DLTB，下一个状态是Discovery。

  * 如果变量fix\_data\_rate\_mode  == 0，如果满足以下全部条件，则下一个状态是Discovery：
    * 自进入此子状态（Retrain.Confirm）以来在任何配置的Lane上收到至少2个连续的RLTB或者DLTB。
    * 当前速率是Data Rate 0。
    * 变量changed\_speed\_retrain  == 0，且收到的RLTB.Change\_Speed == 0。

  * 如果变量Retrain\_num\_小于0xFF且当前速率大于Data Rate 0，则下一个状态是Send\_NullBlock。

    进入Send\_NullBlock状态后，变量changed\_speed\_retrain = 0。

  * 否则下一个状态是Link\_Idle。

---

# RXEQ\_Optimize

* 进入该状态后，链路两端退出电气空闲状态，开始发送DLTB和AMCTL with EDF。
* 接收端检测AMCTL以进行symbol lock；如果需要，RX应该在所有准备激活的RX Lane上执行RX均衡参数适配。
* 在此状态中发送的DLTB除了DLTB.Type = RXEQ\_Optimize外，其它内容和Discovery.Active状态中发送的DLTB一致。
* 如果满足下面任一条件，则下一状态是Discovery.Active：
  * 全部准备激活的RX Lane完成了RX均衡参数适配过程。
  * 在此状态超时。

    超时值如下：

    Data rate <= Data Rate 4：				    	48ms

    Data Rate 4 < Data rate <= Data Rate 6：		72ms

    Data Rate 6 < Data rate <= Data Rate 10：		120ms

---

# Send\_NullBlock

* 满足下列任一条件，则下一个状态是Discovery：

  * 如果上层指示进入Discovery。

  * 如果在任何配置的Lane上收到2个连续的DLTB。

* 否则：
  * TX在全部被配置好的Lane上发送1个AMCTL with SDF来启动Data Stream，在此AMCTL之后发送Null Block。

    如果使能了FEC mode，则全部的发送Data Stream需要进行FEC编码，FEC mode在Config状态被确定。

  * RX等待接收Null Block。

  * LinkUp = 1b。

  * 如果在全部配置好的Lane上收到8个连续的Null Block，且在收到1个Null Block之后发送了至少16个Null Block。且满足下列全部条件，则下一个状态是Link\_Active：
    * Null Block必须是在AMCTL with SDF之后收到的。
    * 在开始Data Stream处理之前必须完成了Lane之间的Deskew。

* 否则，在2ms 超时之后：
  * 如果变量Retrain\_num小于FFh，下一个状态是Retrain.Active。

    每跳入一次Retrain，Retrain\_num就加1。

  * 否则，下一个状态是Link\_Idle。

---

# 链路状态管理

链路状态管理功能通过链路管理状态机（Link Management State Machine，LMSM）来完成链路训练过程，将链路训练成可供数据链路层使用的状态；在链路出现异常情况时执行恢复流程，增强链路的可用性。

---

# 比特交织/解交织

UB Gearbox模式下，一条高速Lane和两条低速Lane之间应以比特为粒度进行交织和解交织。

UB Gearbox应支持高速物理Lane和低速物理Lane之间的比特交织和解交织，包含高速物理Lane的UBPU应支持高速物理Lane和内部Lane之间的比特交织和解交织。

比特交织时两条低速物理Lane或者两条内部Lane上的比特流应以比特为粒度交织发送到一条高速物理Lane上，比特交织示意图如下：

![](../../figures/zh-cn_image_0000002754346012.png)

**图 3-30** UB Gearbox模式下比特交织示意图

交织时每条低速物理Lane或者内部Lane上的所有比特都固定映射到对应高速物理Lane上每个PAM4 UI（Unit Interval）的低位比特，或者全部映射到高位比特。

比特解交织时一条高速物理Lane上的比特流应以比特为粒度解交织发送到两条低速物理Lane或者两条内部Lane上，比特解交织示意图如下：

![](../../figures/zh-cn_image_000000278386496.png)

**图 3-31** UB Gearbox模式下比特解交织示意图

解交织时一条高速物理Lane上每个PAM4 UI的所有高位比特都映射到一条低速物理Lane或者内部Lane上，所有低位比特都映射到另一条低速物理Lane或者内部Lane上。

UB Gearbox及包含高速物理Lane的UBPU交织时映射到PAM4 UI的高位比特或者低位比特应可配置，但是配合解交织之后，UBPU1的Lane序和UBPU2的内部Lane序应保持顺序不变，以正序举例，如下图所示：

![](../../figures/zh-cn_image_0000002783864963.png)

**图 3-32** UB Gearbox模式下比特交织及Lane编号映射示意图

UB Gearbox模式下，包含高速物理Lane的UBPU的内部Lane应满足如下要求：

* 内部Lane应遵守本规范物理层规定的各种编解码及链路状态管理要求；
* 内部Lane的速率和高速物理Lane速率比应为1:2，通道数量比应为2:1；
* 内部Lane和本UBPU对应的高速物理Lane应支持比特交织、解交织。

---

# UB Gearbox模式

UB Gearbox用于连接两个工作在不同速率的UBPU，使得它们可以互相通信。以一个具有4条低速Lane的UBPU（UBPU1）和具有2条高速Lane的UBPU（UBPU2）为例，包括UB Gearbox的连接示意图如下：

![](../../figures/zh-cn_image_0000002783944793.png)

**图 3-29** UB Gearbox模式连接示意图

UB Gearbox一侧通过低速链路连接一个UBPU，另一侧通过高速链路连接另一个UBPU，低速链路和高速链路的速率比为1:2，包含的物理通道数量比为2:1。

UB Gearbox不感知协议，主要功能块包括CDR和比特交织/解交织（bit-mux）。

当链路中包含UB Gearbox时，具有高速Lane的UBPU应配置为UB Gearbox模式，具有低速Lane的UBPU不感知UB Gearbox模式。

UB Gearbox模式下两个UBPU的物理Lane的调制模式均应为PAM4模式，不支持NRZ模式。

---

# UBPU要求

UB Gearbox模式下的UBPU应满足以下要求：

* 两个UBPU应配置为相同的物理层模式。
* 具有高速物理Lane的UBPU应配置为UB Gearbox模式，具有低速物理Lane的UBPU不感知UB Gearbox模式。
* 两个UBPU应遵守本规范物理层规定的各种编解码及链路状态管理要求。对于包含高速物理Lane的UBPU，其物理层编解码以及链路状态管理的对象为其内部Lane。
* 进行链路训练时，包含低速物理Lane的UBPU和包含高速物理Lane的UBPU的内部Lane直接进行链路训练，UB Gearbox对它们是透明的（即UB Gearbox不参与链路训练）。
  * 两个UBPU的FEC模式及交织方式应相同。
  * 两个UBPU应配置为固定速率模式。
  * 两个UBPU的物理Lane的调制模式均应为PAM4模式。

---

# eBCH-16码字选取及位序调整

在NRZ和PAM4调制下，用于AMCTL的eBCH-16码字均应满足symbol直流均衡原则，即每个symbol的0或者1的个数（NRZ）或者负电平和正电平（PAM4）的数量相等。PAM4调制下应使用格雷编码。

从“eBCH（16,5）码字集合”表列出的全部eBCH（16,5）码字集合可选取8个满足直流均衡的比特序列，每个码字的高8比特和低8比特包含的0,1数目相等。eBCH（16,5）码字在NRZ调制下天然满足直流均衡。

eBCH（16,5）码字对原始比特顺序进行调整，使其在NRZ和PAM4下都满足直流均衡，调整规则如下所示：

Byte\_A\_new\[7] = Byte\_A\_orig\[4]

Byte\_A\_new\[6] = Byte\_A\_orig\[3]

Byte\_A\_new\[5] = Byte\_A\_orig\[2]

Byte\_A\_new\[4] = Byte\_A\_orig\[7]

Byte\_A\_new\[3] = Byte\_A\_orig\[5]

Byte\_A\_new\[2] = Byte\_A\_orig\[1]

Byte\_A\_new\[1] = Byte\_A\_orig\[6]

Byte\_A\_new\[0] = Byte\_A\_orig\[0]

Byte\_B\_new\[7] = Byte\_B\_orig\[7]

Byte\_B\_new\[6] = Byte\_B\_orig\[5]

Byte\_B\_new\[5] = Byte\_B\_orig\[4]

Byte\_B\_new\[4] = Byte\_B\_orig\[3]

Byte\_B\_new\[3] = Byte\_B\_orig\[2]

Byte\_B\_new\[2] = Byte\_B\_orig\[1]

Byte\_B\_new\[1] = Byte\_B\_orig\[6]

Byte\_B\_new\[0] = Byte\_B\_orig\[0]

用于AMCTL的8个eBCH-16码字及其位序调整如下表所示：

**表 3-7**  eBCH-16码字位序调整表

---

# eBCH-16编码

由于不在FEC覆盖范围内，AMCTL应采用具有检错和纠错能力的编码。

AMCTL使用eBCH-16编码，eBCH全称为extended Bose-Chaudhuri-Hocquenghem，简写为eBCH编码。

eBCH-16编码具有检错和纠错能力，每个eBCH-16码字具有如下能力：

* 检错能力，可检测7比特错误。
* 纠错能力，可纠正任意3比特随机错误及部分4比特随机错误。

每个eBCH-16码字由BCH(15,5)和1比特偶校验构成，其中BCH(15,5)的净荷部分为5比特，码长15比特，eBCH编码的生成多项式表示为$g \_ { BCH ( 15 , 5 ) } ( x ) = x ^ { 1 0 } + x ^ { 8 } + x ^ { 5 } + x ^ { 4 } + x ^ { 2 } + x + 1$ 。

每个eBCH-16码字包含16比特，分为Byte\_A 和Byte\_B，其格式如下图所示。

![](../../../../figures/zh-cn_image_0000002783864951.png)

**图 3-3** eBCH-16码字格式

整个eBCH码字集合共32个，任意两个码字之间的汉明距离为8，如下表所示。

**表 3-6**  eBCH(16,5)码字集合

---

# eBCH-16纠错能力

eBCH(16,5)在BCH(15,5)基础上增加了1比特偶校验位，具备3比特纠错能力，特定情况下可纠正4比特错误。下图给出了全部可纠正的错误分布示意，说明如下：

1. 整个eBCH码字共16比特，任意位置只出现1比特错误，可纠。
2. 整个eBCH码字共16比特，任意位置只出现2比特错误，可纠。
3. 整个eBCH码字共16比特，任意位置只出现3比特错误，可纠。
4. 整个eBCH码字共16比特，其中BCH码字部分（即eBCH码字前15比特）只出现3比特错误，同时1比特偶校验位置也发生错误，可纠。

![](../../../../figures/zh-cn_image_0000002754505890.png)

**图 3-8** eBCH-16全部可纠正的错误图示

---

# AMCTL控制功能

AMCTL.CTRL\_TYPE定义了各种控制功能，AMCTL.CTRL\_DETAIL定义了每一种控制功能的细分功能。

AMCTL控制功能种类如下：

* **FEC Control**

  用于指示此AMCTL后续码流的FEC打开或者关闭。

* **Link Width Switch Indicator**
  * **x0**：在Link\_Active状态指示EDF（End of Data Flit）。即在发送AMCTL with EDF之后，Link将从发送Flit切换到发送LTB。
  * **x1, x2, x4, x8**:

    * 在Link\_Active状态，在动态Link Width切换时指示TX目标切换宽度。
    * 在Send\_NullBlock状态，指示SDF（Start of Data Flit）。即在发送AMCTL with SDF之后，Link将从发送LTB切换到发送Flit。

* **EI Indicator**

  在TX进入电气空闲时使用。

  在进入电气空闲时（比如切速场景），用于指示当前的Lane在发送完此AMCTL后会进入电气空闲状态。

  UB Port发送AMCTL with Enter Electrical Idle（AMCTL with EEI）通知对端Port，它的发送器将在发送AMCTL with EEI后进入电气空闲状态。

* **AMCTL Insert Period Control**

  本规范支持不同的AMCTL插入周期，除了正常的AMCTL插入周期Period0（通过用户自定义寄存器配置，默认值为6656个Symbols（每个Symbol为8bits））之外，本规范定义了用于快速动态链路宽度切换（QDLWS）升Lane过程中用到的AMCTL插入短周期Period1（通过用户自定义寄存器配置，默认值为6656个Symbols（每个Symbol为8bits））。当AMCTL.CTRL\_TYPE == AMCTL Insert Period Control，并且AMCTL.CTRL\_DETAIL == Period1时，表示后继码流中AMCTL的插入周期为短周期。

* **Remote TX Link Width Switch Indicator**

  此控制模式用于在Link\_Active状态下强制请求对端TX快速降Lane，降Lane过程不进入Retrain状态。详细内容和过程见3.4.2.4节。

AMCTL.CTRL\_TYPE编码定义如下表：

**表 3-10**  AMCTL.CTRL\_TYPE编码功能映射表

AMCTL.CTRL\_DETAIL编码如下表：

**表 3-11**  AMCTL.CTRL\_DETAIL编码功能映射表

---

# AMCTL识别机制

由于两个相邻AMCTL之间的数据长度为定值，接收侧定期检测END。AMCTL采用eBCH-16编码，每个码字都有一定的纠错能力。

当接收到的END在经过纠错后和期望值相同时，接收侧认为接收到了正确的AMCTL。

当接收到的END的错误比特数量超过eBCH-16编码的纠错能力时，接收侧认为未接收到正确的AMCTL，不对其进行任何操作。如果链路处于Link\_Active或者Send\_NullBlock状态时，可能会触发链路管理状态机进入Retrain状态进行链路训练，滑码重新锁定AMCTL；如果链路处于别的状态时，会滑码进行AMCTL的重新锁定，参考AMCTL锁定流程。

LID\[63:0]分为LID\[63:32]和LID\[31:0]，两部分内容应完全一致；若收到的AMCTL中LID\[63:32]和LID\[31:0]不一致，则认为是无效LID。在AMCTL锁定后会记录经过eBCH-16纠错后的LID，如果连续收到两个AMCTL，经过纠错后的LID一致，则刷新当前Lane的Lane ID值。LTB中的Lane ID也可用于判断当前Lane的ID值，具体使用哪种方式由实现决定。

CTRL\_TYPE\[63:0]分为CTRL\_TYPE\[63:32]和CTRL\_TYPE\[31:0],两部分定义完全一样。只要CTRL\_TYPE\[63:32]和CTRL\_TYPE\[31:0]中任意一个经过eBCH-16纠错后成功匹配有效编码，则可认为其为有效值。如果两部分都匹配了有效编码，但是两部分内容不一致，接收端不执行控制动作。

CTRL\_DETAIL\[63:0]分为CTRL\_DETAIL\[63:32]和CTRL\_DETAIL\[31:0]，两部分定义完全相同。只要CTRL\_DETAIL\[63:32]和CTRL\_DETAIL\[31:0]中任意一个经过eBCH-16纠错后成功匹配有效编码，则可认为其为有效值。若两部分都匹配了有效编码，但内容不一致，接收端不执行控制动作。

---

# AMCTL.LID

指示当前的Lane ID编号，用于获取扰码种子，全乱序功能等。

AMCTL.LID编码如下：

**表 3-9**  AMCTL.LID编码表

在传输顺序上，LID\[63:48]映射到Symbol16,17，LID\[47:32]映射到Symbol18,19，LID\[31:16]映射到Symbol20,21，LID\[15:0]映射到Symbol22,23。

CTRL\_TYPE，CTRL\_DETAIL均包括64比特，它们映射到Symbol上的顺序和LID一样。

---

# AMCTL结构

一个AMCTL长度为40个symbol，由BODY、END、LID、CTRL\_TYPE、CTRL\_DETAIL组成。

* BODY是AMCTL的开始域段，有12个symbol，由3组相同的2个eBCH-16码字组合（CW21，CW28）组成。BODY用于AMCTL锁定过程中码流的辅助识别。
* END长度为4个symbol，由2个eBCH-16码字CW22组成。END在AMCTL锁定过程中用于确定AMCTL。
* LID长度为8个symbol，由2组相同的4个symbol组成，每组4个symbol由2个eBCH-16码字组成。LID用于识别当前的Lane ID。
* CTRL\_TYPE长度为8个symbol，由2组相同的4个symbol组成，每组4个symbol由2个eBCH-16码字组成。CTRL\_TYPE用于携带控制命令，不同控制命令种类的编码不同。在无控制命令下发时，CTRL\_TYPE置为No Command，接收侧识别到No Command后忽略CTRL\_DETAIL的内容。
* CTRL\_ DETAIL长度为8个symbol，由2组相同的4个symbol组成，每组4个symbol由2个eBCH-16码字组成。CTRL\_ DETAIL用于区分每种CTRL\_TYPE命令的进一步分类。

AMCTL的结构如下表所示：

**表 3-8**  AMCTL域段结构表

---

# 帧定界与控制码字

UB物理层的帧定界与控制码字AMCTL（Alignment Marker Control）用于完成帧定界，以及扩展多种控制功能。

其主要功能如下：

* 每条Lane的帧定界
* Lane ID信息识别
* 动态链路宽度切换控制
* AMCTL插入周期控制
* 开始发送Flit标识（AMCTL with SDF）
* 结束发送Flit标识（AMCTL with EDF）
* FEC控制指示
* 进入电气空闲状态指示

PCS应在发送方向周期性插入AMCTL。

---

# 接收侧AMCTL处理规则

* 接收侧根据发送侧AMCTL插入规则对AMCTL进行检测及锁定，如[图 3-9](#_Ref208073949)示。
* 接收侧通过识别END来判断AMCTL的边界。
* 接收侧通过设置计数器对相邻两个AMCTL之间比特流进行计数。若AMCTL插入间隔是6656个symbol，每个symbol有8个比特，相邻两个AMCTL之间的数据长度是53248比特，计数器的计数范围为\[0：53248]，计数器从0开始，当计数累加到53248时停止计数。当接收侧识别到END时，计数器清零，并从END后24个symbol处开始重新计数。

**实现参考：AMCTL锁定流程**

在链路训练期间及Link\_Active状态下发送器在每条Lane上周期性发送AMCTL，因此正常情况下接收端AMCTL应该始终处于锁定状态。

每条Lane均应进行AMCTL锁定，下图是AMCTL锁定流程示意：

![](../../../figures/zh-cn_image_0000002783944783.png)

**图 3-9** AMCTL锁定参考流程图

**AMCTL锁定过程涉及的状态：**

* Lock\_Init

  开始AMCTL检测前的初始状态，在此状态中所有变量默认为False。当链路训练开始时，比如进入Discovery状态时，变量AMCTL\_Lock\_EN = True，进入下一个状态AMCTL\_Slip。

* AMCTL\_Slip

  在此状态中，除AMCTL\_Lock\_EN之外的其它变量都复位为False。开始在接收的比特流中滑码寻找END，找到一个有效的AMCTL后，变量AMCTL\_Valid = True，进入下一个状态AMCTL\_Align。

  此状态中AMCTL有效的判断是：END正确，END之前的那个BODY可以作为辅助判断依据。

* AMCTL\_Align

  此状态是一个临时状态，表示找到了第一个AMCTL识别符。滑码寻找过程完成，变量Slip\_Done = True。在END之后再经过24个symbol，变量AMCTL\_CNT\_Start = True，启动计数器计数，以便检查在规定的间隔处AMCTL是否再次按预期出现。在链路训练过程中，AMCTL间隔是416个LTB （6656个symbol，53248比特），计数器记到53248时停止，进入下一个状态AMCTL\_Confirm。

* AMCTL\_Confirm

  在此状态中，变量AMCTL\_CNT\_Done = True。检查是否收到有效的AMCTL。

  * 如果收到了若干个（数量可配置）有效的AMCTL，进入下一个状态AMCTL\_Lock，完成AMCTL锁定。
  * 如果没有收到有效的AMCTL，跳转到AMCTL\_Slip状态。

* AMCTL\_Lock

  此状态为AMCTL锁定状态，是临时状态，设置变量AMCTL\_Lock = True后跳转到AMCTL\_Lock\_Count状态。

* AMCTL\_Lock\_Count

  在此状态在各条Lane上周期性地检查在期望位置是否收到有效的AMCTL。

  * 链路训练状态，间隔周期是6656个symbol。有效AMCTL的判断是END正确，BODY作为辅助判断（比如BODY错误时只记录错误，不影响AMCTL锁定状态）。
  * 在Send\_NullBlock或Link\_Active状态，根据间隔周期在期望的位置检查AMCTL。若未收到有效的END，即认为收到的AMCTL无效。
  * AMCTL有效时，在当前AMCTL结束后启动另一个周期计数，重复在期望的位置判断是否收到有效的AMCTL。
  * 如果在连续若干个（数量可配置）期望的位置没有收到有效的AMCTL：
    * 若此时处于Link\_Active或Send\_NullBlock状态，跳转到链路管理状态机的Retrain状态。
    * 若此时处于其它链路训练状态，跳转到AMCTL锁定参考流程的AMCTL\_Slip状态。

---

# 发送侧AMCTL处理规则

* 发送侧同一个Link中所有Lane上的数据传输应工作在同一个时钟频率下。

* 发送侧周期性地在每条Lane上同时插入长度为40个symbol的AMCTL。

* 链路管理状态机处于Send\_NullBlock和Link\_Active状态时的AMCTL插入规则：
  * 进入Send\_NullBlock状态时首先发送一个AMCTL with SDF，之后周期性插入AMCTL；
  * 在Link\_Active状态下进行动态升Lane时，在发送RLTB前需将AMCTL插入周期协商切换为Period1（若两个插入周期值相同，则无需切换）。在升Lane期间，发送数据的Lane和发送LTB的Lane应按该周期定期插入AMCTL。在完成升Lane后，应将AMCTL插入周期协商切换为升Lane之前的周期。

* 在其它链路训练状态，每隔416个LTB（6656个Symbols，每个Symbol为8bits）发送1个AMCTL。发送的AMCTL类型应默认为AMCTL with EDF；若需要发送其他控制功能AMCTL（比如AMCTL with EEI），应优先发送相应的控制类型AMCTL。

* AMCTL在LTB边界插入。

* AMCTL不参与FEC编码。

* AMCTL不参与扰码和预编码。

---

# 数据通路概述

物理层数据通路包括PCS和PMA。发送方向，PCS从数据链路层接收数据，进行FEC编码（FEC旁路可选）、加扰后，通过PMA的格雷编码（针对PAM4调制需要格雷编码）、预编码及信号调制后发送到链路上。帧定界与控制码字（Alignment Marker Control，AMCTL，见3.2.4节）被定期插入数据流（链路正常工作时）或链路训练码流（链路训练期间）之间，完成帧定界和执行各种控制功能。接收方向执行反向动作。物理层数据通路功能如下图所示：

![](../../figures/zh-cn_image_0000002783944769.png)

**图 3-3** 物理层数据通路功能图

在FEC旁路（FEC Bypass）时，数据不进行FEC编解码，在发送方向数据以symbol为单位顺序发送到各条Lane上（Data striping），接收方向执行反向动作（Data destriping）。

---

# 数据通路低功耗机制

数据链路层无数据发送时，PCS会插入Null Block，经过FEC编码和加扰等处理后发送给SerDes，用以维持对接UBPU的SerDes CDR（Clock Data Recovery）锁定，Null Block的插入会增加物理层的动态功耗。

UB提供了物理层数据通路动态功耗控制功能，PCS可在数据链路层无数据发送时不插入Null Block，关闭FEC编码和加扰等PCS处理逻辑，降低物理层动态功耗。这是一个可选特性。具体流程如下：

**关闭PCS流程：**

1. PCS检测到数据链路层无数据下发后，反压数据链路层并排空当前数据通路的数据，确认PCS内部无数据待发送。
2. 在下一个发送的AMCTL中，AMCTL.CTRL\_TYPE域段置为FEC Control，AMCTL.CTRL\_DETAIL 置为Dynamic Closed FEC。
3. AMCTL发送结束后立即向SerDes各条Lane发送PRBS23码流，同时关闭PCS TX加扰，FEC等逻辑。发送PRBS23码流的目的是维持对接UBPU的SerDes CDR锁定，PRBS23的多项式和扰码保持一致。在发送PRBS23码流期间，仍然周期性插入AMCTL。
4. 对端接收侧收到AMCTL并对内容进行解析，如果AMCTL.CTRL\_TYPE == FEC Control 同时AMCTL.CTRL\_DETAIL == Dynamic Closed FEC，PCS完成数据处理后，关闭RX解扰，FEC等逻辑，但AMCTL锁定电路需持续识别通道上的输入数据，用于监控是否收到打开FEC和扰码的AMCTL控制命令。

**打开PCS处理逻辑流程：**

1. PCS检测到数据链路层有数据下发后，在下一个AMCTL边界停止发送PRBS23码流。
2. 在步骤1发送的AMCTL中，AMCTL.CTRL\_TYPE域段置为FEC Control，AMCTL.CTRL\_DETAIL 置为Dynamic Open FEC。
3. 接收数据链路层数据，进行FEC编码，加扰等PCS处理。
4. 对端接收侧收到AMCTL并对内容进行解析，如果AMCTL.CTRL\_TYPE == FEC Control 同时AMCTL.CTRL\_DETAIL == Dynamic Open FEC，则打开RX解扰，FEC译码等逻辑，开始正常接收数据。

---

# 解交织

当所有码流完成Deskew以及重排序之后，在FEC被使能的情况下PCS根据FEC译码器数量将接收到的数据分发到不同的FEC译码器中进行FEC译码。

---

# 解扰

接收侧根据扰码规则对数据进行解扰。除AMCTL和EEIB外，其他symbol都需要输入到解扰电路中解扰，恢复原始数据。

---

# FEC解码

RS FEC译码器根据FEC码字长度接收一个完整的FEC帧（对于RS(128,120)，一个完整的FEC帧应包含128个Symbol；对于RS(256,240)，一个完整的FEC帧应包含256个Symbol），进行纠错译码，并删除发送侧生成的校验位。

当RS(128,120)工作在纠错能力T=4的模式下, 也写作RS(128,120,T=4)，接收端接收到的128个符号对应的多项式为r(x)=r\_127∙x^127+r\_126∙x^126+⋯+r\_1∙x+r\_0，其中r\_i表示收到的第i个符号(0<=i<=127)，r\_127代表首个收到的符号，r\_0代表最晚收到的符号。解码过程首先计算8个校正子，即第j个校正子S\_j利用公式S\_j=r(α^j )计算(0<=j<8)。

当RS(128,120)工作在纠错能力T=2的模式下, 也写作RS(128,120,T=2)（即只具有2个符号的纠错能力），在接收端计算校正子时仅计算4个校正子即S\_j=r(α^j )，其中(0<=j<4)；另外4个校正子S\_j=r(α^j )在解码完成之后用于验证错误是否被正确纠正时使用，其中(4<=j<8)。

对于RS(256,240,T=8)，接收端收到一个包含256个符号的FEC帧，用r\_i表示收到的第i个符号(0<=i<=255)，r\_255代表首个收到的符号，r\_0代表最晚收到的符号。逻辑上分两部分处理，第一部分处理前255个符号，这255个符号对应的多项式为r(x)=r\_255∙x^254+r\_254∙x^253+⋯+r\_2∙x+r\_1，此部分计算15个校正子，即第j个校正子S\_j利用公式S\_j=r(α^j )计算(0<=j<15)。第二部分计算1个校正子S\_ext，此校正子等于全码字累加，即r\_255+r\_254+r\_253+…+r\_1+r\_0。

当码字所含错误符号数不大于T时，RS FEC译码器应具备对全部错误符号的纠错能力。当码字所含错误符号数大于T时，RS FEC译码器应给出错误符号数超过纠错能力的指示，用于标识FEC纠错失败。FEC纠错失败会触发数据链路层重传机制，重传失败将触发物理层链路管理状态机进入Retrain状态。

FEC译码器可提供链路质量监测功能。当启用此功能时，可设置T+2个计数器，分别对每个FEC码字中包含0,1…T，大于T个错误Symbol的码字数量进行统计（当码字中错误Symbol数大于T时，表示FEC纠错失败）。计数器统计应包括全部FEC译码器。可以设置hi\_FEC\_BER变量用于指示链路质量，当统计的不可纠正的错误符号（每次FEC纠错失败时，错误符号数累加T+1）超过规定阈值时（阈值由具体实现决定），hi\_FEC\_BER置1，表示FEC纠错能力不足，系统可根据该信号进行FEC模式的切换。反之，若长期无错误符号（时间间隔由具体实现决定），表明链路质量非常好，或者FEC纠错能力充足或过剩，系统可尝试切换为更轻的FEC模式或者FEC Bypass。

---

# 帧锁定及Lane对齐

接收侧逐Lane接收比特流。每条Lane按照接收比特的顺序生成对应的数据流。PCS首先进行AMCTL锁定（见3.2.4.4节）；由于AMCTL插入是周期性的，因此接收侧按AMCTL插入的周期进行识别和锁定。

当AMCTL锁定之后，接收侧根据各条Lane收到AMCTL with SDF的时序对各条Lane进行对齐处理，消除Lane之间的skew。PCS在不同速率下支持的最大skew如下表所示。

**表 3-5**  RX Lane在deskew buffer处的最大skew要求

---

# Post-FEC交织

FEC译码器的输出数据按照m-bits为粒度交织合并为一个数据流，恢复发送侧的原始码流，发送到数据链路层。其中m为每个RS FEC符号中所含的比特数（对于RS(128,120)和RS(256,240),m=8）。

---

# 全乱序

PCS Lane的接收序号与发送侧的发送序号可以不同，AMCTL中携带数据码流的Lane序号识别信息AMCTL.LID。

全乱序定义为：Lane0-LaneN-1不按{0,1,2,…,N-1}或者{N-1,…,2,1,0}这样的顺序排列，或者Lane0不在物理通道{0,1,3,7}上。

全乱序支持静态配置或自适应调整。

在静态配置时，Port两端的Lane顺序静态配置好。静态配置全乱序应设置自定义信号通知LMSM，以使LMSM不进行自适应调整。

在自适应调整时，Primary Port应根据收到的AMCTL.LID调整本端的TX和RX的Lane顺序来适配Secondary Port的Lane顺序，Secondary Port保持不变。自适应调整的全乱序场景中链路两个方向的Lane乱序顺序应保持相同。

---

# AMCTL的传输位序

发送方向上的AMCTL长度为40个symbol，每个symbol 长度为8比特。

Symbol传输顺序为symbol0，symbol1，symbol2 …… symbol39。

每个symbol先传输bit0，后传输bit1…bit7。

比如：symbol0~symbol3是AMCTL.BODY，其对应关系如下图所示：

![](../../../figures/zh-cn_image_0000002754505892.png)

**图 3-12**  AMCTL NRZ模式下传输位序图

![](../../../figures/AMCTL-NRZ模式下传输位序图.png "AMCTL-NRZ模式下传输位序图")

**图 3-13**  AMCTL PAM4模式下传输位序图

---

# LMB的传输位序

每个LMB（包括LTB,EEIB。见3.4.1节节）长度为16个symbol，先传输symbol0，后传输symbol1…15。

每个symbol长度为8比特，先传输bit0，后传输bit1…7。

![](../../../figures/zh-cn_image_0000002754346004.png)

**图 3-14** NRZ模式下LMB传输位序图

PAM4模式下LMB在Lane上的传输位序见[图 3-11](symbol-transmission-sequence-on-a-lane/pam4.md)。

---

# FEC Bypass模式下Symbol分发

在Send\_NullBlock及Link\_Active状态下，Link上传输Flit。一个数据链路层packet包括若干个Flit，每个Flit有20个symbol。上层无业务包，或者业务包不能充满Link带宽时，在Link上传输Null Block（见4.3.3.2节）。每条Lane上周期性插入AMCTL以进行物理层帧定界。

FEC Bypass模式下每个symbol的长度是一个Byte。首先传输的是Null Block，在Send\_NullBlock状态中在AMCTL with SDF之后从Lane0开始以symbol为单位按顺序轮转发送到各条Lane上；后续Packet依次发出。

除非要进行链路训练状态跳转，否则数据中间只能间插AMCTL。

每个symbol在Lane上的传输位序见3.2.5.1节。

数据链路层每个Packet包括若干个symbol，每个symbol由Packet No., Flit No., Symbol No.来表达（比如P0.F1.S2代表Packet0的Flit1中的Symbol2）。Packet0发在Link上的第一个symbol是P0.F0.S0，即LPH（Link Packet Header）的Byte0（见4.3.2.2.2节）。数据链路层包第一个Flit包括的Symbol表达示意图见[图 3-15](#_Toc205061348)。

![](../../../figures/zh-cn_image_0000002783864955.png)

**图 3-15** 数据链路层包第一个Flit Symbol示意图

[图 3-16](#_Toc240324844)以RS(128,120)，AMCTL间插周期为640个symbol为例，说明FEC Bypass情况下在一个x8 Link上的数据分发方式。下图中每个AMCTL包括一个完整的AMCTL结构。

每个Null Block包括一个Flit，Null Block的Symbol表达为NB.Sx。

图中包括3个数据链路层包Packet0，Packet1，Packet2以及若干个Null Block。

1. Packet0包括2个Flits，共40个symbol依次进入Link传输， 表达为：P0.F0.S0,  P0.F0.S1 … P0.F0.S19, P0.F1.S0, P0.F1.S1 … P0.F1.S19。
2. Packet1包括2个Flits，共40个symbol依次进入Link传输， 表达为：P1.F0.S0,  P1.F0.S1 … P1.F0.S19, P1.F1.S0,  P1.F1.S1 … P1.F1.S19。
3. Packet2包括1个Flit，共20个symbol依次进入Link传输， 表达为：P2.F0.S0,  P2.F0.S1 … P2.F0.S19。

![](../../../figures/zh-cn_image_0000002754505894.png)

**图 3-16** FEC Bypass数据分发及成帧示意图

---

# FEC交织模式下Symbol分发

以RS(128,120)为例，从数据链路层来的数据以及Null Block以8比特为粒度从S0开始顺序分发到各FEC编码器，FEC编码器附加校验符号p7~p0（p7是MSB）后，各编码器将本FEC帧符号交织发送到各Lane上。

每个符号在Lane上的比特传输顺序见3.2.5.1节。

![](../../../../figures/zh-cn_image_0000002783944787.png)

**图 3-17** RS(128,120)FEC模式下Flit Symbol示意图

以x8为例分发示意图如下，其中mA199~mA0、mB199~mB0 是消息符号；pA7~pA0 、pB7~pB0是FEC的校验符号。

![](../../../../figures/zh-cn_image_0000002754346006.png)

**图 3-18** RS(128,120)FEC交织在x8链路上符号分发示意图

上述示例中FEC符号在Lane上的成帧示意图如下：

![](../../../../figures/zh-cn_image_0000002783864957.png)

**图 3-19** RS(128,120) FEC交织模式数据分发及成帧示意图

---

# FEC模式非交织模式下Symbol分发

以RS(128,120)为例，FEC非交织模式分发规则如下图所示：

![](../../../../figures/zh-cn_image_0000002754505896.png)

**图 3-20** RS(128,120)FEC非交织分发示意图

mA119~mA0是消息符号；pA7~pA0是FEC的校验符号。

---

# NRZ模式

NRZ模式下每个symbol包括8比特（bit7 ~ bit0），其中bit0是lsb，bit7是msb。每个symbol（包括数据、LMB和AMCTL）发到Lane上的顺序是bit0, bit1, … bit7。

NRZ模式下的symbol在Lane上的传输位序如下图所示：

![](../../../../figures/zh-cn_image_0000002754346002.png)

**图 3-10** NRZ模式下Symbol在Lane上的传输位序图

注：NRZ模式下每个UI包括1个比特。

---

# PAM4模式

PAM4模式下每个symbol（包括数据，LMB和AMCTL）包括8比特（bit7 ~ bit0）；bit0是lsb。

PAM4模式下的symbol在Lane上的传输位序如下图所示：

![](../../../../figures/zh-cn_image_0000002783864953.png)

**图 3-11** PAM4模式下Symbol在Lane上的传输位序图

注：PAM4模式下每个UI包括2个比特。

---

# FEC模式

为适配不同的链路误码率场景及支持误码率与时延平衡要求，本规范支持多种码族的FEC模式。

码族一：RS(128,120,T=4)，RS(128,120,T=2)，GF(28)，分别具有纠正4个符号和2个符号的能力。

码族二：RS(256,240,T=8)，GF(28)，具有纠正8个符号的能力。

如果使能了FEC，任何时候发送端和对应的接收端均应使用相同的FEC模式。

当速率小于或等于Data Rate 8时，PCS默认使用RS(128,120,T=4)FEC模式；当速率大于或等于Data Rate 9时，PCS默认使用RS(256,240,T=8)FEC模式。本规范支持在链路训练阶段进行FEC模式协商及正常工作时进行动态FEC模式切换。

各种RS FEC模式如下表所示：

**表 3-2**  RS FEC模式列表

---

# 前向纠错编码

PCS使用RS（Reed-Solomon）码字进行编码。RS码字工作在有限域空间。编码器对接收到的K个FEC消息符号进行编码，生成N-K个校验符号，组成N个RS FEC符号，得到RS(N,K,T)的RS FEC码字，其中T是该码字能够纠正的最大错误符号数目。
RS FEC编码器工作在有限域$GF(2^m)$，其中m为每个RS FEC符号中含有的比特数。

---

# RS FEC编码

RS(128,120)FEC码字的生成多项式如下所示：

$g(x) = \prod\_{j = 0}^{2T-1}\left( x - \alpha^{j} \right) = g\_{2T}x^{2T} + g\_{2T-1}x^{2T-1} + ... + g\_{1}x + g\_{0}$

对于RS(128,120,T=4)及RS(128,120,T=2)，上式中T均取值为4，即编码时RS(128,120, T=2)模式下的8个校验符号与RS(128,120,T=4)模式下的8个校验符号的生成方法和数值相同。

RS(256,240) FEC码字是扩展码字，它是在RS(255,240) FEC码字的基础上增加一个全局校验符号得到。

RS(255,240)FEC码字的生成多项式如下所示：

$g(x) = \prod\_{j = 1}^{15}\left( x - \alpha^{j} \right) = g\_{15}x^{15} + g\_{14}x^{14} + ... + g\_{1}x + g\_{0}$

其中，${\alpha}$为$GF(2^m)$的本原多项式的根。对于$GF(2^8)$有限域，其本原多项式为：

$q(x) = x^{8} + x^{4} + x^{3} + x^{2} + 1$

RS FEC的消息多项式用$m(x)$表示，其表达式如下：

$m(x) = m\_{K - 1}x^{N - 1} + m\_{K - 2}x^{N - 2} + ... + m\_{1}x^{N - K + 1} + m\_{0}x^{N - K}$

其中第$i$个消息符号$m \_ { i } = m \_ { i , 7 } \alpha ^ { 7 } + m \_ { i , 6 } \alpha ^ { 6 } + . . . + m \_ { i , 1 } \alpha + m \_ { i , 0 }$，消息符号输入到RS FEC编码的顺序为$m \_ { K - 1 } , m \_ { K - 2 } , \ldots , m \_ { 1 } , m \_ { 0 }$。

RS FEC校验多项式$p(x)$的表达式如下，系数由$p \_ { N - K - 1 } , p \_ { N - K - 2 } , \ldots , p \_ { 0 }$组成：

$p(x) = p\_{N - K - 1}x^{N - K - 1} + p\_{N - K - 2}x^{N - K - 2} + ... + p\_{1}x + p\_{0}$

校验多项式由消息多项式$m(x)$乘以$x^{N-K}$后除以生成多项式$g(x)$取余得到：

$p(x) = \left( m(x).x^{N - K} \right)\ mod\ g(x)$

RS(256,240)码字的全局校验符号记作$p\_+$，其获得方式为：

$p\_{+} = \left( \sum\_{i = 0}^{239}m\_{i} \right) + \left( \sum\_{i = 0}^{14}p\_{i} \right)$

上式中的加法为有限域$GF(2^m)$上的加法。

RS FEC编码器电路如下图所示，图中的加法和乘法均为有限域$GF(2^m)$上的加法和乘法:

![](../../../../figures/zh-cn_image_0000002783864949.png)

**图 3-4** RS FEC编码电路

RS FEC编码后的符号从先到后依次是：$m \_ { K - 1 } , m \_ { K - 2 } , \ldots , m \_ { 0 } , p \_ { N - K - 1 } , \ldots , p \_ { 0 }$。

对于RS(128,120)，其编码后的符号从先到后依次是：$m \_ { 119 } , m \_ { 118 } , \cdots , m \_ { 0 } , p \_ { 7 } , \cdots , p \_ { 0 }$。

对于RS(256,240)，一个码字由一个RS(255,240)码字和一个全局校验符号组成，其编码后的符号从先到后依次是：$m \_ { 239 } ,  m \_ { 238 } , \ldots , m \_ { 0 } , p \_ { 14 } , \ldots , p \_ { 0 } , p \_ { + }$。

RS(128,120)编码器生成多项式系数表如下：

**表 3-3**  RS(128,120)编码器生成多项式系数表gi (十进制)

RS(255,240)编码器生成多项式系数表如下：

**表 3-4**  RS(255,240)编码器生成多项式系数表gi(十进制)

---

# Post-FEC分发

CA、CB是不同的FEC编码器输出的码字，每个FEC码字中包含N个FEC符号（对RS(128,120）,N=128；对于RS(256,240)，N=256)，Lane<*j*,*i*>代表编码器分发到Lanej上的第i个符号，LaneNum表示TX包括的Lane数量。

FEC符号分发规则如下：

* 当**CodecNum=1**时（非交织）：

* 当**CodecNum=2**时（交织）：
  * if LaneNum=1:

  * if LaneNum=2/4/8:

以RS(128,120)为例，Post-FEC符号分发示意图如[图 3-5](#_Toc240324833)和[图 3-6](#_Toc204785988)所示。CA、CB是不同的FEC编码器输出的码字，每个FEC码字中包含128个符号，由120个消息符号m119~m0和8个校验符号p7~p0组成。

下图以x8链路示例RS(128,120)FEC非交织时的符号分发：

![](../../../figures/zh-cn_image_0000002754505888.png)

**图 3-5** 非交织FEC模式下Post-FEC符号到Lane分发示意图（x8）

下图以x8链路示例RS(128,120)FEC交织时的符号分发：

![](../../../figures/zh-cn_image_0000002783944781.png)

**图 3-6** 交织模式下Post-FEC符号到Lane分发示意图（x8）

---

# Pre-FEC分发

Pre-FEC分发规则如下所示，其中mA、mB表示不同的FEC编码器的消息符号，每个FEC编码器包含K个消息符号，i =（0 : K-1）表示RS FEC消息符号的索引，每个FEC符号包含m比特。对于RS(128,120)，K=120，m=8；对于RS(256,240)，K=240，m=8。

PCS支持一个编码器（FEC非交织模式）或者两个编码器（FEC交织模式）。

从数据链路层来的数据视为一个串行数据流（tx\_data），当PCS支持两个FEC 编码器时数据流以RS FEC符号粒度交织分发到两个编码器。如下公式中CodecNum表示编码器数量。

* **当CodecNum=1时（FEC非交织模式）：**

  mA\<K-1-i> = tx\_data<(m\*i+m-1) : (m\*i)>

* **当CodecNum=2时（FEC交织模式）：**

  mA\<K-1-i> = tx\_data<(2m\*i+m-1) : (2m\*i)>

  mB\<K-1-i> = tx\_data<(2m\*i+2m-1) : (2m\*i+m)>

---

# 扰码

为了改善链路的电气特性，需要对数据进行加扰。

扰码方式使用加性逐Lane扰码，加性扰码应在发送侧及接收侧同步扰码的种子。

扰码种子值通过AMCTL中携带的不同的Lane ID值获取。

TX和RX方向的扰码规则应保持一致，扰码规则如下：

* EEIB（Exit Electrical Idle Block，见3.4.1.2节）的全部symbol不扰码。
* AMCTL的全部symbol不扰码。
* LTB（Link Training Block，见3.4.1.1节）的全部symbol都应进行扰码。
* 全部来自数据链路层的数据都应进行扰码。所有需要加扰及解扰的symbol，lsb（least significant bit）首先进行加扰或解扰，msb（most significant bit）最后进行加扰或解扰。
* 非Send\_NullBlock（见3.4.3.6节）和非Link\_Active（见3.4.3.7节）状态下，AMCTL with EDF（End of Data Flit）及后续每个AMCTL都应复位扰码种子。在Send\_NullBlock状态收到AMCTL with SDF（Start of Data Flit）之后的后续每个AMCTL，以及Link\_Active状态的每个AMCTL不复位扰码种子（AMCTL with SDF应复位扰码种子）。
