# CRC 校验

在CRC30模式下，发送端计算DLLDB的CRC，CRC计算的结果携带在BCRC域段中。接收端计算接收到的DLLDB的CRC，并与Block中携带的BCRC.CRC30域段进行对比校验。该模式下，BCRC由2 bits信息位（bit\[31]：Reserved，bit\[30]： ERROR\_FLAG，用于标错）+ 30 bits的CRC30构成，CRC多项式为：$x ^ { 30 } + x ^ { 28 } + x ^ { 26 } + x ^ { 24 } + x ^ { 23 } + x ^ { 21 } + x ^ { 19 } + x ^ { 16 } + x ^ { 14 } + x ^ { 11 } + x ^ { 9 } + x ^ { 7 } + x ^ { 6 } + x ^ { 4 } + x ^ { 2 } + 1$。

在CRC62模式下，CRC是由CRC30和CRC32组合而成，CRC30和CRC32单独计算，计算方式与校验方式与CRC30模式一致。该模式下，BCRC由2 bits信息位（bit\[63]：Reserved，bit\[62]： ERROR\_FLAG，用于标错）+ 30 bits的CRC30+ 32bits的CRC32构成，CRC30多项式与CRC30模式下多项式一致，CRC32多项式为：$x ^ { 32 } + x ^ { 29 } + x ^ { 28 } + x ^ { 25 } + x ^ { 23 } + x ^ { 22 } + x ^ { 10 } + x ^ { 9 } + x ^ { 7 } + x ^ { 4 } + x ^ { 3 } + 1$。该模式下，CRC30和CRC32均校验通过，才能证明数据完整无误。

其中：

1. CRC计算的初值为全1；
2. 根据DLLDB计算CRC时，按照Byte0-Bit7、Byte0-Bit6的顺序进行计算，具体的CRC计算位序见[图 4-41](#_Toc205104359)；
3. CRC计算结果不需要取反；
4. CRC计算结果和CRC30或CRC32域段的bit位序一一对应，无需调整位序；
5. CRC30或CRC32校验覆盖本DLLDB中CRC30域段前的所有数据。

![](../../figures/zh-cn_image_0000002754346022.png)

**图 4-41** CRC计算位序

---

# 重传机制概述

数据链路层在发送端将已发出的Block备份到Retry Buffer（相关内容见4.8.3.2节）中，在接收端CRC校验出错或FEC解码失败时进行重传，数据链路层采用GoBackN重传机制，即重传CRC校验出错的Block或FEC解码失败的帧对应的首个Flit，以及Retry Buffer中该Flit之后的所有Flits。

接收端在数据链路层DLL\_Param\_Init状态下通过Init Block获取发送端Retry Buffer深度RETRY\_BUF\_DEPTH（相关内容见4.3.3.9节），在此基础上，计算并维护RcvPtr（相关内容见4.8.3.2.2节），RcvPtr用于指示本端等待接收的Flit在对端Retry Buffer中的位置，每个Flit对应一个唯一确定的编号。

在整个重传处理流程中，重传由接收端触发，接收端的处理流程称为收端重传流程，由重传请求状态机（相关内容见4.8.3.3节）控制。发送端响应重传，重新发送Retry Buffer中备份的待重传的Flits，发送端的处理流程称为发端重传流程，由重传应答状态机（相关内容见4.8.3.4节）控制。

---

# 重传应答状态机（RETRY\_ACK\_SM）

当接收到重传请求后，进入发端重传流程，由重传应答状态机管理，实现重传应答序列和重传Block的发送，状态机见[图 4-44](#_Toc205104362)。

![](../../../figures/zh-cn_image_0000002783944805.png)

**图 4-44** 重传应答状态机

重传应答状态机包含2个状态：

1. NORMAL：正常状态，此状态下Block正常收发，当接收到重传请求序列时，触发状态发生迁移。
2. ACK：发送重传应答序列及重传Block状态，此状态下仅可发送重传应答序列和需要重传的Block，接收Block正常进行。为保证对端正确识别出重传应答，必须连续发送1个Retry\_Idle Block和32个Retry\_Ack Block，即发送一个重传应答序列Retry\_Ack\_Set，否则可能导致DLLDP与重传应答识别混乱。

状态迁移规则如下：

1. 进入NORMAL状态条件：
   1. 链路复位；
   2. 在ACK状态下，Retry\_Ack\_Set和需要重传的Block发送完成。

2. 进入ACK状态条件：
   1. 在NORMAL状态下，接收到Retry\_Req\_Set；
   2. 在ACK状态下，发送重传Block时，接收到对端发送的Retry\_Req\_Set。

用户可通过寄存器Data Link State Machine Status中的Retry Ack Status域段获取重传应答状态机的状态，相关内容见D.6.2.3节。

---

# 重传流程

完整的重传流程由Block发送端的RETRY\_ACK\_SM和Block接收端的RETRY\_REQ\_SM共同完成。[图 4-45](#_Toc208672636)和[图 4-46](#_Toc208672637)分别为正常重传流程和Retry\_Req\_Set超时重传流程的示例。示例中使用CRC模式。

![](../../../figures/zh-cn_image_0000002754346024.png)

**图 4-45** 正常重传处理流程示意图

[图 4-45](#_Toc208672636)为正常重传流程：

1. DL0向DL1依次发送DLLDB0~DLLDBn，RETRY\_ACK\_SM处于NORMAL状态；
2. DLLDB0到达DL1后，DL1对DLLDB0的物理层FEC解码失败（启用物理层FEC时）或CRC校验失败，RETRY\_REQ\_SM由NORMAL状态迁移到REQ状态，DLLDB0以及后续接收到的DLLDB1~DLLDBn均丢弃；
3. DL1发送Retry\_Req\_Set，进入WAIT状态；
4. DL0接收到Retry\_Req\_Set后，进入ACK状态，发送Retry\_Ack\_Set，并重传DLLDB0~DLLDBn，然后进入NORMAL状态；
5. DL1接收到Retry\_Ack\_Set后，回到NORMAL状态。

![](../../../figures/zh-cn_image_0000002783864977.png)

**图 4-46** Retry\_Req\_Set超时重传流程示意图

[图 4-46](#_Toc208672637)为Retry\_Req\_Set超时重传流程：

1. DL1发送Retry\_Req\_Set进入WAIT状态（前序流程与[图 4-45](#_Toc208672636)相同），重传超时计数器开始计数；
2. DL0由于误码等原因未能正确接收到Retry\_Req\_Set，仍在NORMAL状态中继续发送DLLCB/DLLDP；
3. DL1在重传超时计数器到达阈值后仍未收到Retry\_Ack\_Set，由WAIT状态进入REQ状态，重新发送Retry\_Req\_Set；
4. DL1连续发送NUM\_RETRY\_THRESHOLD次Retry\_Req\_Set仍未收到Retry\_Ack\_Set，进入RETRAIN状态；
5. DL1在经历NUM\_PHY\_REINIT\_THRESHOLD次RETRAIN状态后，依旧未收到Retry\_Ack\_Set，进入ERROR状态。

---

# 重传请求状态机（RETRY\_REQ\_SM）

当接收到的CRC模式Block的物理层FEC解码失败或CRC校验失败，或Non-CRC模式Flit的物理层FEC解码失败后，Block接收端发起数据链路层重传请求，通过重传请求状态机管理本端重传流程，重传请求状态机见[图 4-43](#_Toc226627700)。

![](../../../figures/zh-cn_image_0000002754505912.png)

**图 4-43** 重传请求状态机

重传请求状态机包含5个状态，定义如下：

1. NORMAL：正常状态，此状态下正常收发Block。当出现FEC解码失败或CRC校验失败或物理层Retrain时（物理层会为数据链路层提供物理层Retrain标志位，数据链路层根据该标志位进入RETRAIN状态，相关内容见3.4.3节），触发状态迁移。
   1. 在此状态设置计数器NUM\_RETRY的值为0，用于记录同一重传事件内物理层Retrain之前发起重传请求的次数，物理层Retrain后清0，重新计数；设置计数器NUM\_PHY\_REINIT的值为0，用于记录物理层Retrain次数。

2. REQ：发送重传请求序列状态，此状态下判断是否满足进入RETRAIN的条件，如不满足则向对端发送重传请求序列。规定如下：
   1. 为保证对端正确识别出重传请求，必须连续发送1个Retry\_Idle Block和32个Retry\_Req Block，即发送一个重传请求序列Retry\_Req\_Set，否则可能导致DLLDP与重传请求识别混乱；
   2. 此状态下数据链路层只支持接收Retry\_Idle Block、Retry\_Req Block和Retry\_Ack Block三种DLLCB，其它类型的DLLCB/DLLDP均会丢弃；
   3. 每次进入REQ状态，NUM\_RETRY的值加1，当NUM\_RETRY值大于等于NUM\_RETRY\_THRESHOLD或物理层Retrain时，触发状态迁移至RETRAIN，NUM\_RETRY值清0。

3. WAIT：等待重传应答状态，此状态下等待接收对端发送的重传应答序列。规定如下：
   1. 此状态下数据链路层只支持接收Retry\_Idle Block、Retry\_Req Block和Retry\_Ack Block三种DLLCB，其它类型的DLLCB/DLLDP均会丢弃；
   2. 此状态下设置超时计数器，计数器的值超过阈值后触发状态迁移至REQ。超时计数器阈值对应的时间建议设置为大于2倍链路时延，推荐时间范围为1μs到10s。

4. RETRAIN：此状态下判断是否满足进入ERROR状态的条件，如不满足则向物理层发送Retrain命令，并等待物理层Retrain成功。若物理层长时间不响应Retrain命令，物理层将上报LinkUp==1'b0，数据链路层恢复到DLL\_Disabled状态。
   1. 每次进入RETRAIN状态，NUM\_PHY\_REINIT计数器值加1，当NUM\_PHY\_REINIT值大于等于 NUM\_PHY\_REINIT\_THRESHOLD时，触发状态迁移至ERROR，NUM\_PHY\_REINIT值清0；
   2. 此状态下数据链路层不支持Block收发。

5. ERROR：此状态下数据链路层不支持Block收发，需上报错误，等待UBFM （UB Fabric Manager）复位。复位后，重传请求状态机重新进入NORMAL状态。

示例：阈值设置示例

NUM\_RETRY\_THRESHOLD建议阈值为15，NUM\_PHY\_REINIT\_THRESHOLD建议阈值为4，可根据实际场景灵活定义。

每个状态转移规则如下：

1. 进入NORMAL状态条件：
   1. 链路复位；
   2. 在WAIT状态下，收到了对端发送的重传应答序列。

2. 进入REQ状态条件：
   1. 在NORMAL状态下，检测到Flit对应的物理层FEC解码失败或Block的CRC校验失败；
   2. 在WAIT状态下，等待重传应答序列超时；
   3. 在RETRAIN状态下，物理层Retrain成功。

3. 进入WAIT状态条件：
   在REQ状态下，发送重传请求序列完成。

4. 进入RETRAIN状态条件：
   1. 在NORMAL状态下，物理层Retrain；
   2. 在REQ状态下，重传次数计数器NUM\_RETRY >= NUM\_RETRY\_THRESHOLD，或物理层Retrain；
   3. 在WAIT状态下，物理层Retrain。

5. 进入ERROR状态条件：

   在RETRAIN状态下，RETRAIN次数计数器NUM\_PHY\_REINIT >= NUM\_PHY\_REINIT\_THRESHOLD。

用户可通过寄存器Data Link State Machine Status中的Retry Req Status域段获取重传请求状态机的状态，相关内容见D.6.2.3节。

---

# Retry Buffer预防互锁

由于携带ACK的Block在发送时都需要在发送端Retry Buffer中进行备份，而发送端Retry Buffer空间的释放要依赖于接收端接收携带ACK的Block，所以存在Retry Buffer在收发两端形成互锁的可能，例如：

数据链路层在传输过程中由于误码率高，导致链路两端均无法快速返还ACK给对端释放Retry Buffer，因此两端Retry Buffer被写满后无法发送新的Block，而此时待返还的ACK全部积攒到本地无法发出，且Retry Buffer中没有备份携带ACK返还信息的Block。此时链路两端在数据链路层形成互锁，无法继续通信。

为预防上述情况发生，对Retry Buffer定义Crd\_Ack Block优先发送阈值从而避免链路两端通信互锁。当Retry Buffer的NumFreeBuf小于此阈值后，暂停DLLDP和其余DLLCB的发送，优先发送Crd\_Ack Block通知对端释放Retry Buffer，以保证在Retry Buffer中一定备份了携带ACK的Crd\_Ack Block，从而解除互锁问题。

---

# Retry Buffer编号与存放内容

Retry Buffer为发送端缓存，用于存储已发送但未被确认应答的Flits。Retry Buffer的最低地址编号为0，最高地址编号为RETRY\_BUF\_DEPTH，空间中任一位置地址表示为相对于0的偏移量，以Flit为单位。当发送端接收到重传请求时，发送端会根据重传请求中的信息，将Retry Buffer中对应的备份Flits重新发送，以实现数据链路层的可靠传输功能。

在Retry Buffer中备份的Flits来自DLLDP以及DLLCB（Null Block、Retry Block除外）。

---

# Retry Buffer空间管理参数

数据链路层通过如下控制参数（单位均为Flit）来进行Retry Buffer的空间管理：

1. NumFreeBuf：表示Retry Buffer的空闲空间。当本端成功接收到ACK后（包括DLLDP通过LPH/LBH的ACK域段返回、Crd\_Ack Block通过ACK\_NUM域段返回两种ACK返回方式），根据ACK类型和对应的粒度计算出本端Retry Buffer空间需要释放的Flit数量，记为ReleaseSize，若NumFreeBuf + ReleaseSize <= RETRY\_BUF\_DEPTH+1，则NumFreeBuf = NumFreeBuf + ReleaseSize，否则触发ACK溢出异常处理，溢出异常处理相关见4.9.2节。当有长度为SendSize个Flits的Block尝试发送时，若NumFreeBuf >= SendSize，才允许发送，并更新NumFreeBuf = NumFreeBuf - SendSize。本端成功接收到ACK或备份Block到Retry Buffer时，首先校验NumFreeBuf，未发生溢出异常和满足发送条件时，才会执行以下的WrPtr和TailPtr参数的改动；
2. WrPtr：表示最新发送的Flit备份到Retry Buffer的位置。本端每发送一个需要备份的Flit，就将该Flit写入Retry Buffer的WrPtr地址处，若WrPtr + 1 == RETRY\_BUF\_DEPTH+1，则WrPtr归零，否则WrPtr=WrPtr+1，然后继续备份后续发出的Flit；
3. TailPtr：表示Retry Buffer中所有待返回ACK的Flit的起始位置。本端接收到ACK后，根据ACK类型和对应的粒度计算出本端需要释放的Buffer空间大小，记为ReleaseSize，若TailPtr + ReleaseSize >= RETRY\_BUF\_DEPTH+1，则TailPtr = TailPtr + ReleaseSize - RETRY\_BUF\_DEPTH-1，否则TailPtr = TailPtr + ReleaseSize；
4. RdPtr：表示下一个待重传的Flit在RetryBuffer的位置。当收到重传请求时，RdPtr被置为重传请求中携带的RcvPtr，之后每读取发出一个Flit，若RdPtr + 1 == RETRY\_BUF\_DEPTH+1，则RdPtr = 0，否则RdPtr = RdPtr + 1，直至RdPtr == WrPtr。RdPtr == WrPtr的位置无数据，该位置不需要重传；
5. RcvPtr：表示Block接收端等待接收的Flit在对端Retry Buffer中的位置。当重传请求状态机（RETRY\_REQ\_SM，见4.8.3.3节）在NORMAL状态下，若使用CRC模式，每正确接收到Flit数量为ReceivedSize的DLLDB或DLLCB（Null Block、Retry Block除外），RcvPtr增加ReceivedSize；若使用Non-CRC模式，每正确接收到一个Flit，RcvPtr增加1，此时ReceivedSize == 1。若RcvPtr + ReceivedSize >= RETRY\_BUF\_DEPTH+1，则RcvPtr = RcvPtr + ReceivedSize - RETRY\_BUF\_DEPTH-1，否则RcvPtr = RcvPtr + ReceivedSize；当发生CRC校验错误或FEC解码失败时，Block接收端通过携带RcvPtr的Retry\_Req Block通知对端从RcvPtr处开始，按照GoBackN机制进行重传。

RcvPtr由重传发起端（数据接收端）维护，WrPtr、TailPtr、RdPtr、NumFreeBuf由重传响应端维护。链路状态机进入到DLL\_Disabled状态时，Retry Buffer空间管理参数会进行初始化，RcvPtr、WrPtr、TailPtr、RdPtr初始值均为0，NumFreeBuf初始值为RETRY\_BUF\_DEPTH+1。

Retry Buffer空间管理示意图如[图 4-42](#_Toc205104360)所示。每个编号标识1个Flit大小的空间，RETRY\_BUF\_DEPTH+1为N，WrPtr为N-2，TailPtr为2，白色部分表示Retry Buffer空闲空间，其大小为NumFreeBuf，灰色部分表示Retry Buffer已被占用的空间。

![](../../../../figures/zh-cn_image_0000002783864973.png)

**图 4-42** Retry Buffer空间管理示意图

---

# Retry Buffer空间释放

在CRC模式下，当DLLDP中DLLDB的物理层FEC解码成功（启用物理层FEC时），且CRC校验通过被本端正确接收后，或在Non-CRC模式下，当DLLDP中Flit的物理层FEC解码成功被本端正确接收后，可通过以下两种方式告知对端释放对应的Retry Buffer空间：

1. 基于DLLDP的随路ACK机制：即通过置位本端发送方向的DLLDP的LPH.ACK域段，或置位DLLDP中DLLDB的LBH.ACK域段，通知对端释放数量为DATA\_ACK\_GRAIN\_SIZE个Flits的Retry Buffer空间；

2. 基于Crd\_Ack Block的ACK机制：即发送Crd\_Ack Block，通过其ACK\_NUM域段通知对端释放ACK\_NUM\*CTRL\_ACK\_GRAIN\_SIZE个Flits的Retry Buffer空间。

---

# 重传触发方式

数据链路层在Non-CRC模式、CRC模式下均支持重传，保证DLLCB/DLLDP在链路上传输的可靠性。

在CRC模式下，数据链路层在发送端为Block添加BCRC域段，BCRC中包含Block的CRC校验信息，发送端发出Block时在Retry Buffer进行备份（Null Block、Retry Block除外）。接收端接收Block时，判断物理层FEC解码状态（启用物理层FEC时），若FEC解码成功则进行CRC校验，若FEC解码失败或CRC校验失败则发出重传请求，触发发送端数据链路层进行重传，CRC校验流程见4.8.2节。

在Non-CRC模式下，接收端数据链路层接收Block时，判断Block对应的物理层FEC解码状态，若FEC解码失败则发出重传请求，触发发送端数据链路层进行重传。

---

# 信用流控过程

数据链路层信用流控过程见[图 4-40](#_Toc205104358)：

![](../../figures/zh-cn_image_0000002783944803.png)

**图 4-40** 信用流控过程

数据链路层的信用流控过程如下（此处使用信用证独占模式）：

1. DL1在DLL\_Credit\_Init状态时通过链路TX方向发送Crd\_Ack Block，为DL0的各个VL分配初始信用证，信用证总数量对应Receive Buffer的空间大小；

2. DL0基于每个VL维护信用证计数器，信用证计数器用于记录对端Receive Buffer中目前可用的Buffer空间大小。RX接收到返还信用证的DLLCB/DLLDP，信用证计数器则增加对应数量的信用证；TX发送DLLDP，信用证计数器则减去DLLDP占用的信用证数量。DL0的VL持有足够的信用证才能将DLLDP发送到DL1对应VL的Receive Buffer中；

3. DL1 Receive Buffer中的DLLDP被读走后释放对应的信用证，释放的信用证数量嵌入到发往DL0的DLLDP或Crd\_Ack Block中返还给DL0对应的VL；

4. DL0收到释放的信用证后，将其加到对应VL的信用证计数器中。

注1：信用证的基本单元为Cell=n\*Flit，n的取值由Init Block中的FLOW\_CTRL\_SIZE域段协商确定，n的取值范围为{1,2,4,8,16,32,64,128}；

注2：信用流控支持的最大信用证数量为65535 Cells，该数量指可分配给所有已启用VL的总信用证量，实际使用的信用证数量根据硬件能力和协商结果确定；

注3：DLLDP消耗的信用证数量计算方法：DLLDP内的Flit数量除以1Cell表示的Flit数量并向上取整。为避免信用证数量异常，消耗和返还的信用证计算方式需保持一致。

注4：通过LPH/LBH中的CRD和CRD\_VL域段返还信用证到发送端对应的VL时，CRD的返还粒度为m\*Cell，m的取值由Init Block中的DATA\_CREDIT\_GRAIN\_SIZE域段协商确定，m的取值可以为{1,2,4,8,16,32,64,128}；

注5：通过Crd\_Ack Block的CRD\_NUM\[95:0]域段返还信用证到发送端对应的VL时，其中CRD的返还粒度为k\*Cell，k的取值由Init Block中的CTRL\_CREDIT\_GRAIN\_SIZE域段协商确定，k的取值可以为{1,2,4,8,16,32,64,128}。

发送端通过信用流控机制实时监测接收端Receive Buffer 的剩余可用空间，在原理上保证接收端Receive Buffer不会溢出，接收端无需考虑链路延时等因素提前反压发送端。

---

# 信用证独占模式

在初始化信用证之前，两端通过Init Block完成了初始化操作，此时已协商好需要启用的VL、Cell粒度大小和信用证独占模式。本端根据Receive Buffer大小和Cell粒度计算支持的信用证数量，根据管理面配置的策略为启用的每个VL分配独占的信用证，即各个VL使用各自的信用证，互不干扰。随后链路两端互相将本端初始化的信用证通过Crd\_Ack Block发送给对端完成初始化操作。

示例：独占信用证工作流程

假设本端Receive Buffer空间为1MB，自协商结果如下：

1. 初始化自协商后启用了VL0~VL8共9个VL；
2. 初始化自协商后1 Cell=8 Flits；
3. 本端Receive Buffer空间不支持VL共享，即每个VL独立占用一块Receive Buffer空间。

基于上述自协商结果，初始化信用证总数应为1MB/(8\*20B)=6553 Cells（计算结果向下取整，保证Receive Buffer不会溢出），用户根据实际需要将6553 Cells信用证分配给9个VL使用，记每个VL的信用初值为INIT\_CRD0~INIT\_CRD8，原则上要求INIT\_CRD0+INIT\_CRD1+⋯⋯+INIT\_CRD8的总数不超过6553 Cells，具体的分配策略可根据实际场景需要设计。

返还信用证时，信用证返还到对应的VL上，各个VL的信用证互相独立。

---

# 信用证介绍

数据链路层支持信用流控，每个链路的接收端根据Receive Buffer的大小和初始化参数分配相应数量的信用证给发送端，对发送端通过信用证进行流控，从而防止接收端的缓存溢出导致DLLDP丢失。信用流控的基本单元是信用证Cell，1个Cell对应1个或多个Flits，具体对应数量在参数初始化阶段由两端链路协商确定，具体见4.4节。

数据链路层每个链路在开始传输DLLDP之前，通过发送Crd\_Ack Block将本端Receive Buffer的接收能力告知对端，此过程在DLL\_Credit\_Init状态下完成。

数据链路层每个链路在完成初始化自协商后会启用部分或全部VL，其中VL0一定会被启用，其它VL根据初始化自协商结果决定是否启用。信用证支持独占和共享两种模式，同样在初始化自协商时决定是否启用信用证共享模式，初始化自协商应符合4.4节相关要求。

---

# 信用证共享模式

在初始化自协商时，链路两端协商使用信用证共享模式。此模式下，初始化流程与信用证独占模式下的流程类似，不同之处在于信用证共享模式下，会将所有接收到的信用证记录到共享信用证计数器SHARE\_CRD中。

为避免VL长期饥饿得不到信用证分配，信用证共享模式下也需要给VL分配独占信用证，即根据管理面配置的策略从SHARE\_CRD中分配部分信用证作为独占信用证给启用的VL。独占信用证不会被其它VL占用，独占数量根据实际场景定义。

信用证初始化完成后，接收到对端返还的信用证时，将返还的信用证汇总到SHARE\_CRD中，并检查各个VL独占信用证是否充足，即是否与初始化时分配的信用证数量一致，不足则进行补充，补充顺序可根据实际场景定义，例如设置各个VL补充信用证优先级。

对比各个VL独占部分信用证的模式，VL间共享信用证的信用流控方案会提高Receive Buffer的资源利用率，发送端可以根据各个VL的流量状态等信息动态调整各个VL信用证数量以提高传输性能。

示例：共享信用证工作流程

假设本端Receive Buffer空间为1MB，自协商和管理面配置结果如下：

1. 初始化自协商后启用VL0、VL1两个VL；
2. 初始化自协商后1 Cell=8 Flits；
3. 本端与对端协商启用共享信用证模式；
4. 对端设置VL0、VL1的独占信用证值分别为128 Cells、128 Cells，数量可根据实际场景设计。

基于上述结果，初始化信用证总数应为1MB/(8\*20B)=6553 Cells，对端将所有信用证汇总到共享信用证计数器SHARE\_CRD中，并分配VL0、VL1独占的信用证。完成初始的信用证分配后，各计数器的值如下：

1. VL0独占信用证计数器值为128；

2. VL1独占信用证计数器值为128；

3. SHARE\_CRD值为6297。

本示例中，发送DLLDP时，各VL优先使用共享信用证发送，当共享信用证数量不足时，使用本VL独占的信用证发送，无需等待共享信用证返还。

假设当前共享信用证剩余64 Cells，VL1待发送DLLDP需消耗128 Cells，共享信用证不足，需使用VL1独占的64 Cells信用证凑齐128 Cells。

返还信用证时，将信用证汇总到SHARE\_CRD中，并检查各个VL独占信用证是否充足，即信用证计数器值是否为128，若不足，则补充各VL独占的信用证，补充顺序可根据实际场景定义。

---

# 信用证返还规则

信用证可以通过DLLDP的LPH/LBH域段和Crd\_Ack Block来返还到对端，信用证独占模式与信用证共享模式下返还规则一致。信用证返还规则如下：

1. 本端维护计数器记录待返还信用证的数量，当数量达到返还粒度时，若本端有DLLDP要发送，则通过DLLDP的LPH/LBH域段将信用证返还到对端。若一个DLLDP内有多个LPH/LBH的CRD域段置为1，则返还多次信用证。
2. 本端无DLLDP发送时，若仍有信用证要返还，则通过发送Crd\_Ack Block将信用证返还到对端。
3. 当本端待返还的信用证达到阈值时（每个VL单独设置阈值，阈值大小根据实际应用配置），需要反压DLLDP发送通道，即反压网络层，并强制发送Crd\_Ack Block，从而及时返还信用证到对端。避免本端发送方向通过DLLDP的LPH/LBH域段无法返还足够的信用证给对端时，影响对端发送DLLDP的性能。同时，为减少发送端发送Crd\_Ack Block对发送性能的影响，初始化协商时应尽量保证配置的LPH/LBH返还信用证粒度能够满足带宽线速要求。

---

# 数据链路状态机

数据链路状态机用于对链路状态进行管理和控制，其状态包括：DLL\_Disabled、DLL\_Param\_Init、DLL\_Credit\_Init 及 DLL\_Normal，状态机设计详见[图 4-2](#_Toc226627660)。

![](../figures/zh-cn_image_0000002783864965.png)

**图 4-2** 数据链路状态机

数据链路状态机中各状态定义如下：

1. DLL\_Disabled：链路在UB设备级或Port级复位后的初始化状态。Entity级复位不会导致链路状态机进入DLL\_Disabled状态，该状态下物理层未建链（物理层信号LinkUp==1'b0），复位相关的具体要求见10.6.1节；
2. DLL\_Param\_Init：参数初始化状态。物理层通告物理链路已建链（物理层信号LinkUp==1'b1），数据链路层在此状态与对端进行信用证返还粒度、ACK返还粒度和VL启用等相关参数的协商，相关内容见4.4节；
3. DLL\_Credit\_Init：信用证初始化状态。成功完成参数协商后，数据链路层在此状态下进行信用证初始化，信用证初始化相关内容见4.6.1节；
4. DLL\_Normal：数据通信状态。本端数据链路层能与对端数据链路层使用DLLDP进行通信。

本端数据链路层根据是否能与链路另一端传输DLLDP，向网络层输出不同状态：

1. DLL\_Status\_Down：本端数据链路层无法与链路另一端数据链路层传输DLLDP；

2. DLL\_Status\_Up：本端数据链路层可以与链路另一端数据链路层传输DLLDP。

处于不同状态下的链路应符合如下要求：

1. DLL\_Disabled：

   1. 处于DLL\_Disabled状态时：

   * 向网络层报告DLL\_Status\_Down状态；
   * 丢弃来自本端网络层下发的Packet和本端物理层接收的DLLCB/DLLDP；
   * 不生成DLLCB。

   2. 跳转到DLL\_Param\_Init的条件为：物理层报告信号LinkUp==1'b1。

2. DLL\_Param\_Init：

   1. 处于DLL\_Param\_Init状态时：

   * 向网络层报告DLL\_Status\_Down状态；
   * 丢弃来自本端网络层下发的Packet和本端物理层接收的DLLDP；
   * 首先发送重传请求序列，直到接收到对端的重传应答序列后，再收发Init Block进行数据链路层初始化自协商。重传序列相关内容见6.4.2节，Init Block相关内容见4.3.3.9节，自协商相关内容见4.4节。

   1. 跳转到DLL\_Credit\_Init状态的条件为：数据链路层完成初始化自协商并且物理层持续宣告信号LinkUp==1'b1。
   2. 跳转到DLL\_Disabled状态的条件为：物理层报告信号LinkUp==1'b0。

3. DLL\_Credit\_Init：

   1. 处于DLL\_Credit\_Init状态时：

   * 向网络层报告DLL\_Status\_Down状态；
   * 丢弃来自本端网络层下发的Packet和本端物理层接收的DLLDP；
   * 收发Crd\_Ack Block进行数据链路层信用证初始化，信用证初始化相关内容见4.6.1节。

   1. 跳转到DLL\_Normal状态的条件为：数据链路层完成信用证初始化并且物理层持续宣告信号LinkUp==1'b1。
   2. 跳转到DLL\_Disabled状态的条件为：物理层报告信号LinkUp==1'b0。

4. DLL\_Normal：

   1. 处于DLL\_Normal状态时：

   * 向网络层报告DLL\_Status\_Up状态；
   * 发送和接收DLLCB和DLLDP。

   2. 跳转到DLL\_Disabled状态的条件为：物理层报告信号LinkUp==1'b0。

---

# DLLCB/DLLDP定界

定界发生在DLLCB/DLLDP接收端，物理层每次以Flit粒度向数据链路层提交收到的数据。数据链路层收到Flit后，进行DLLCB/DLLDP边界定位。CRC模式与Non-CRC模式的定界流程不同，具体说明如下：

CRC模式的DLLCB/DLLDP定界流程见[图 4-37](#_Toc240324897)：

![](../../../figures/zh-cn_image_0000002754346020.png)

**图 4-37** CRC模式定界流程

其中：

1. SOP：Start Of Packet，DLLDP的首个Flit；
2. SOB：Start Of Block，DLLCB/DLLDB的首个Flit；
3. EOP：End Of Packet，DLLDP的最后一个Flit；
4. EOB：End Of Block，DLLCB/DLLDB的最后一个Flit。

需要注意：

1. 为保证定界成功，对发送端有以下要求：
   1. DLLDP内的DLLDB之间不能插入其它DLLDP的DLLDB；
   2. DLLCB仅能在DLLDB间插入（Retry Block除外，Retry Block可在DLLDB内插入，重传优先级最高）。

2. 当FEC解码失败（启用物理层FEC时）或CRC校验失败后数据链路层会发起重传，告知对端重新发送此DLLDB，未收到Retry\_Ack Block前接收到的除Retry\_Idle Block、Retry\_Req Block外的所有DLLCB/DLLDP均丢弃；

3. 物理层建链完成后，数据链路层首先发起重传流程：发送端发起重传请求序列，直到收到重传应答序列。发起重传流程是为了防止物理层建链时间不一致造成DLLCB丢失，导致数据链路层建链失败。该重传流程无特殊要求，按正常重传流程进行即可。重传流程和重传序列相关内容见4.8节。

Non-CRC模式的DLLCB/DLLDP定界流程见[图 4-38](#_Ref205194791)。Non-CRC模式下Block中不包含CRC域段，因此其重传触发条件有所不同。当FEC解码失败后数据链路层会发起重传，丢弃此FEC帧对应的Flit及之后的所有Flit，告知对端从此FEC帧对应的Flit开始重传，未收到重传应答序列前接收到的其它DLLCB/DLLDP均丢弃，注意事项与CRC模式类似，重传应答序列相关内容见4.8.3.4节。

![](../../../figures/zh-cn_image_0000002783864971.png)

**图 4-38** Non-CRC模式定界流程

---

# 接收流程

接收端接收DLLCB和DLLDP时，若使用CRC模式，则在数据链路层判断物理层FEC解码状态 （启用物理层FEC时）和CRC校验结果，若FEC解码失败或CRC校验失败，则触发数据链路层重传流程；若使用Non-CRC模式，则在数据链路层判断物理层FEC解码状态，若FEC解码失败，则触发数据链路层重传流程。

Block通过上述校验后，根据定界结果以及长度信息，识别头部域段LCH/LPH/LBH，并进行头部域段解析。

若接收的为DLLDP，接收端根据DLLDP中PLENGTH域段，获取Payload的边界，丢弃Padding（如果有），并将Payload上送至网络层；若接收的为DLLCB，则由数据链路层完成后续链路管理控制，无需发送至网络层（Param\_Exchg Block除外）。

---

# 发送流程

在发送端，数据链路层将网络层下发的Packet作为数据链路层的Payload，并封装成DLLDP。DLLDP封装是在Payload的基础上添加头部LPH/LBH、Padding(可选)、尾部BCRC/END，然后按头部、Payload、Padding(可选)、尾部的顺序填充到Flit中，具体格式见4.3.2节。

Flit填充规则如下：从首个Flit开始，按Flit顺序逐一填充满Flit。若最后一个Flit无法用Payload填充满20 Bytes，则使用Padding填充剩余位置，Padding值统一设置为0。CRC模式DLLDP示意图见[图 4-39](#_Toc205104357)。

![](../../../figures/zh-cn_image_0000002754505910.png)

**图 4-39** DLLDP发送流程（CRC模式）

DLLCB具有固定的格式，应符合4.3节相关要求。DLLCB由数据链路层生成后下发到物理层。

---

# Block\_Mode\_Chg Block

UB支持数据链路层封装模式切换功能，可以在CRC30、CRC62与Non-CRC模式之间进行切换，数据链路层负责通过Block\_Mode\_Chg Block来传输切换命令给两端的数据链路。Block\_Mode\_Chg Block长度为1 Flit，格式如下[图 4-28](#_Toc208672620)。

**图 4-28** CRC模式Block\_Mode\_Chg Block格式

其中各域段含义为：

1. CLENGTH：值为5'b00000，表示Block\_Mode\_Chg Block长度为1Flit；

2. CFG：值为4'b0000，表示Block为DLLCB类型；

3. CTRL值为4'b0101，SUB\_CTRL值为4'b0000，表示DLLCB类型为Block\_Mode\_Chg Block，其它类型见表 4-7；

4. TYPE：4'b0000表示当前Block\_Mode\_Chg Block为Block\_Mode\_Chg\_REQ类型；4'b0001表示当前Block\_Mode\_Chg Block为Block\_Mode\_Chg\_ACK类型。

示例：封装模式切换示例

通过Block\_Mode\_Chg Block切换CRC30与Non-CRC封装模式的流程，如[图 4-29](#_Toc240324889)所示，具体步骤如下：

1. 封装模式切换有两种来源：一是本端软件需要切换封装模式，通知物理层切换，然后物理层发起封装模式切换；二是物理层根据BER，主动发起封装模式切换。两种来源均由物理层Primary Port发起封装模式切换，触发数据链路层配合完成，物理层Primary Port相关定义见3.4.2.1节；

2. 本端数据链路层接收到来自物理层的模式切换请求后，反压网络层流量；

3. 反压完成后，发起封装模式切换流程，即向对端发送Block\_Mode\_Chg\_REQ，此后本端数据链路层只能发送Crd\_Ack Block或Block\_Mode\_Chg\_ACK；

4. 对端数据链路层收到Block\_Mode\_Chg\_REQ之后，也反压网络层流量；

5. 反压完成后，对端发送Block\_Mode\_Chg\_REQ给本端数据链路层，告知本端Block\_Mode\_Chg\_REQ已收到，此后对端数据链路层只能发送Crd\_Ack Block或Block\_Mode\_Chg\_ACK；

6. 本端数据链路层收到Block\_Mode\_Chg\_REQ后，将本地所有待返回的ACK通过Crd\_Ack Block返回到对端，并发送Block\_Mode\_Chg\_ACK给对端数据链路层，告知对端，本端已收到对端的Block\_Mode\_Chg\_REQ，此后本端数据链路层不发送任何DLLCB/DLLDP；

7. 对端数据链路层收到Block\_Mode\_Chg\_ACK后，将本地所有待返回的ACK通过Crd\_Ack Block返回到本端，并发送Block\_Mode\_Chg\_ACK给本端数据链路层，告知本端，对端已收到本端的Block\_Mode\_Chg\_ACK，此后对端数据链路层不发送任何DLLCB/DLLDP；

8. 本端数据链路层收到Block\_Mode\_Chg\_ACK后，发送模式切换响应给本端物理层，触发本端物理层进行Retrain，同时发送RLTB（Retrain Link Training Block）给对端物理层，对端物理层收到RLTB后，开始Retrain，RLTB相关内容见3.4.1.1节；

9. 本端物理层Retrain完成后，发送新模式启用信号给本端数据链路层，对端也执行对应操作；

10. 本端数据链路层解除对网络层的流量反压，对端也执行对应操作；

11. 至此，整个封装模式切换流程完成，链路两端开始用切换后的封装模式进行通信。

![](../../../figures/zh-cn_image_0000002783944801.png)

**图 4-29** 封装模式切换流程

---

# Crd\_Ack Block

数据链路层支持基于VL的信用流控，数据链路层可以通过发送Crd\_Ack Block给对端返还信用证，信用流控相关内容见4.6节。

数据链路层支持重传功能，其中本端数据链路层可以通过发送Crd\_Ack Block给对端，对Retry Buffer中的Flit进行应答，从而释放对端的Retry Buffer空间，Retry Buffer管理相关内容见4.8.3.2节。

Crd\_Ack Block长度为2 Flits，格式如下[图 4-22](#_Toc205104341)和[图 4-23](#_Toc240324883)。

**图 4-22** CRC模式Crd\_Ack Block Flit0格式

**图 4-23** CRC模式Crd\_Ack Block Flit1格式

其中各域段含义为：

1. CLENGTH：值为5'b00001，表示Crd\_Ack Block长度为2 Flits，Non-CRC模式下长度保持一致，不会将END域段填到第一个Flit；

2. CFG：值为4'b0000，表示Block为DLLCB类型；

3. CTRL值为4'b0010，SUB\_CTRL值为4'b0100，表示DLLCB类型为Crd\_Ack Block，其它类型见表 4-7；

4. SD：SEND\_DONE，初始化信用证发送完成标志，1'b1表示初始化信用证发送完成；1'b0表示初始化信用证发送未完成。只有在Type==1'b1时此域段有效，Type域段定义见下文T域段的描述；

5. T：Type，信用证类型。1'b1表示携带的是初始化信用证；1'b0表示返还的是非初始化信用证。初始化阶段，可能需要发送多个Crd\_Ack Block，当SEND\_DONE==1'b1且Type==1'b1时，指示发送的是最后一个Crd\_Ack Block；

6. ACK\_NUM：位宽16 bits，指示Retry Buffer空间释放数量。ACK\_NUM对应粒度由CTRL\_ACK\_GRAIN\_SIZE指定，释放空间大小为ACK\_NUM\*CTRL\_ACK\_GRAIN\_SIZE个Flits，CTRL\_ACK\_GRAIN\_SIZE大小在初始化中协商，参数初始化协商相关内容见4.4节；

7. CRD\_NUM：共96 bits，每6 bits表示一个VL携带或返还的信用证数量，16个VL携带或返还的信用证数量分别为{Crd\_num\_VL15, Crd\_num\_VL14, ⋯⋯, Crd\_num\_VL0}。信用证粒度由CTRL\_CREDIT\_GRAIN\_SIZE指定，每个VL携带或返还信用证数量为Crd\_num\_VL(N)\* CTRL\_CREDIT\_GRAIN\_SIZE(N)个Cells，CTRL\_CREDIT\_GRAIN\_SIZE大小在初始化中协商， N表示对应的VL编号，Cell为信用流控的基本单元，参数初始化协商相关内容见4.4节，信用证初始化相关内容见4.6.1.1节。

---

# DLLCB头部与类型

数据链路层支持收发DLLCB以实现信用流控、重传等功能。为避免定界出错，DLLCB不能插入到DLLDB内部，即DLLCB只能插入到两个DLLDB之间（Retry Block除外，Retry Block可在DLLDB内插入，重传优先级最高）。DLLCB组成的最小单元为Flit，长度范围为1~32个Flits。DLLCB支持CRC模式和Non-CRC两种模式，DLLCB格式见[图4-15](#_Toc205104334)和[图 4-16](#_Ref205194229)。

![](../../../figures/zh-cn_image_0000002783864969.png)

**图 4-15**  CRC模式DLLCB格式

![](../../../figures/CRC模式DLLCB格式.png "CRC模式DLLCB格式")

**图 4-16**  Non-CRC模式DLLCB格式

LCH（Link Control Header）位于DLLCB的头部，域段具体含义见[表4-6](#_Toc208672858)。

**表 4-6**  DLLCB的LCH域段含义

数据链路层根据CTRL和SUB\_CTRL域段的值定义了不同种类的DLLCB，其中NULL Block/No\_Operation Block/Retry\_Idle Block/Retry\_Req Block/Retry\_Ack Block/Crd\_Ack Block为数据面DLLCB，其余DLLCB为控制面DLLCB，见[表4-7](#_Ref205194428)。

**表 4-7**  DLLCB类型

见[图4-15](#_Toc205104334)和[图 4-16](#_Ref205194229)，在CRC和Non-CRC两种不同模式下，头部LCH域段格式一致，仅尾部有所区别。后续默认以CRC模式下的DLLCB格式举例，Non-CRC模式只需将最后一个Flit的尾部替换，尾部区别如下：

1. CRC模式下的BCRC域段见4.3.2.2.4节；
2. Non-CRC模式下的END域段见[图 4-14](../dlldp-format/non-crc-mode.md#_Toc208672606)和[表4-5](../dlldp-format/non-crc-mode.md#_Toc205104373)描述。

示例：优先级设置示例

数据链路层发送端发送DLLCB/DLLDP时优先级可根据实现调整，此处供参考。可设置优先级从高到低分别为：

Retry\_Ack\_Set（重传应答序列）> Retry\_Req\_Set（重传请求序列）> Block\_Mode\_Chg Block > Crd\_Ack Block（Type == 1'b0）> Lane\_Manage Block > Param\_Exchg Block > Crd\_Ack Block（Type == 1'b1）> Init Block > No\_Operation Block > DLLDP > Null Block

---

# Init Block

数据链路层参数初始化阶段需要收发Init Block，实现以下功能：

1. 在DLL\_Param\_Init状态下，两端数据链路层互相收发Init Block完成握手，从而确保数据链路层通信正常；
2. 在DLL\_Param\_Init状态下，数据链路层发送Init Block，Init Block中携带初始化参数告知对端数据链路层本端配置的工作模式，从而完成自协商。

Init Block的长度N可变，N可以为6~32个Flits，前5个Flits是基本的初始化参数，最后一个Flit用于存放BCRC/END，因此N至少为6。多余的Flits可在扩展初始化参数时使用。Init Block格式如下[图 4-30](#_Toc226627688)至[图 4-36](#_Toc240324896)。

**图 4-30** CRC模式Init Block Flit0格式

**图 4-31** CRC模式Init Block Flit1格式

**图 4-32** CRC模式Init Block Flit2格式

**图 4-33** CRC模式Init Block Flit3格式

**图 4-34** CRC模式Init Block Flit4格式

**图 4-35** CRC模式Init Block Flit5~Flit(N-2)格式

**图 4-36** CRC模式Init Block Flit(N-1)格式

其中各域段含义为：

1. CLENGTH：值为5'b00101~5'b11111，表示Init Block长度为6~32 Flits；
2. CFG：值为4'b0000，表示Block为DLLCB类型；
3. CTRL值为4'b1100，SUB\_CTRL值为4'b1000，表示DLLCB类型为Init Block，其它类型见表 4-7；
4. R：RXBUF\_VL\_SHARE域段解释见[表4-9](#_Ref205194709)。
5. P：PACKET\_RATE\_CONTROL\_MODE域段解释见[表4-9](#_Ref205194709)。

Init Block中Flit0~Flit4携带了初始化参数内容，所有初始化参数内容见[表4-9](#_Ref205194709)。

**表 4-9**  Init Block域段信息

注：协议中定义的初始化参数内容必须在Init Block中发给对端链路层，不允许只发送部分初始化参数内容。

Init Block参与的初始化流程和自协商过程见4.4节。

---

# Lane\_Manage Block

UB物理层支持动态升降Lane功能：本端物理层向本端数据链路层发起Lane切换请求，触发本端数据链路层通过Lane\_Manage Block（LM Block）给两端的物理层传输动态升降Lane命令，详细流程见3.4.2.3节。Lane\_Manage Block长度为1 Flit，格式如下[图 4-27](#_Toc208672619)。

**图 4-27** CRC模式Lane\_Manage Block格式

其中各域段含义为：

1. CLENGTH：值为5'b00000，表示Lane\_Manage Block长度为1 Flit；

2. CFG：值为4'b0000，表示Block为DLLCB类型；

3. CTRL值为4'b0100，SUB\_CTRL值为4'b0001，表示DLLCB类型为Lane\_Manage Block，其它类型见表 4-7；

4. CMD域段内容见[表4-8](#_Toc226627927)。

   **表 4-8**  CMD域段

---

# No\_Operation Block

No\_Operation Block（NOB）用于实现包率控制，具体使用方式见4.7节。NOB发送时会在本端的Retry Buffer中保存，长度为1 Flit，格式见[图 4-18](#_Toc240324878)，接收方数据链路层收到NOB后将其丢弃。

**图 4-18** CRC模式NOB格式

其中各域段含义为：

1. CLENGTH值为5'b00000，表示NOB长度为1 Flit；
2. CFG值为4'b0000，表示Block为DLLCB类型；
3. CTRL值为4'b0000，SUB\_CTRL值为4'b0001，表示DLLCB类型为NOB。

---

# Null Block

Null Block是在数据链路层无DLLDP传输时，即链路空闲时发送的Block，对端接收到Null Block后直接将其丢弃。Null Block的发送和丢弃可以实现在链路层或物理层，与实现相关，此处不做限定。Null Block长度为1 Flit，格式见[图 4-17](#_Toc205104336)。

**图 4-17** CRC模式Null Block格式

其中各域段含义为：

1. CLENGTH：值为5'b00000，表示Null Block长度为1 Flit；
2. CFG：值为4'b0000，表示Block为DLLCB类型；
3. CTRL值为4'b0000，SUB\_CTRL值为4'b0000，表示DLLCB类型为Null Block，其它类型见[表4-7](dllcb-header-and-type.md#_Ref205194428)。

---

# Param\_Exchg Block

此Block专门为网络层提供服务，用于交换邻居通告信息。当数据链路层进入DLL\_Normal状态后，如果本端设备仍然需要和对端设备进行信息交互，数据链路层支持通过传输Param\_Exchg Block来进行信息交互。Param\_Exchg Block长度为1~32个Flits，假设某Param\_Exchg Block的Flit数为N，格式如下[图 4-24](#_Toc226627682)到[图 4-26](#_Toc205104345)。

**图 4-24** CRC模式Param\_Exchg Block格式Flit0

**图 4-25** CRC模式Param\_Exchg Block格式Flit1~Flit(N-2)

**图 4-26** CRC模式Param\_Exchg Block格式Flit(N-1)

其中各域段含义为：

1. CLENGTH：值为5'b00000~5'b11111，表示Param\_Exchg Block长度为1~32个Flits；

2. CFG：值为4'b0000，表示Block为DLLCB类型；

3. CTRL值为4'b0011，SUB\_CTRL值为4'b0000，表示DLLCB类型为Param\_Exchg Block，其它类型见表 4-7；

4. PARAM\_EXCHG\_DATA：表示邻居通告信息，相关内容见10.4.4节；

---

# Retry\_Ack Block

Retry\_Ack Block用于向对端返回重传应答，长度为1 Flit。

**图 4-21** CRC模式Retry\_Ack Block格式

其中各域段含义为：

1. CLENGTH：值为5'b00000，表示Retry\_Ack Block长度为1 Flit；

2. CFG：值为4'b0000，表示Block为DLLCB类型；

3. CTRL值为4'b0001，SUB\_CTRL值为4'b0010，表示DLLCB类型为Retry\_Ack Block，其它类型见表 4-7；

4. NUM\_RETRY：一次重传事件内重初始化物理层之前发起重传请求序列的次数，重初始化物理层后清0，重新计数；

5. NumFreeBuf：Retry Buffer的空闲空间，单位为Flit；

6. RdPtr：本次重传事件的Retry Buffer读指针；

7. WrPtr：本次重传事件的Retry Buffer写指针。

---

# Retry\_Idle Block

Retry\_Idle Block用于隔离DLLDP和Retry\_Req/Retry\_Ack Block，防止接收端误将Payload识别为Retry\_Req/Retry\_Ack Block导致处理错误。Retry\_Idle Block长度为1 Flit。

**图 4-19** CRC模式Retry\_Idle Block格式

1. CLENGTH：值为5'b00000，表示Retry\_Idle Block长度为1Flit；

2. CFG：值为4'b0000，表示Block为DLLCB类型；

3. CTRL值为4'b0001，SUB\_CTRL值为4'b0000，表示DLLCB类型为Retry\_Idle Block，其它类型见表 4-7。

---

# Retry\_Req Block

Retry\_Req Block用于发出重传请求，长度为1Flit。

**图 4-20** CRC模式Retry\_Req Block格式

1. CLENGTH：值为5'b00000，表示Retry\_Req Block长度为1 Flit；
2. CFG：值为4'b0000，表示Block为DLLCB类型；
3. CTRL值为4'b0001，SUB\_CTRL值为4'b0001，表示DLLCB类型为Retry\_Req Block，其它类型见表 4-7；
4. RcvPtr：重传的起始地址，即待重传的第一个Flit在对端Retry Buffer中的编号；
5. NUM\_RETRY：一次重传事件内重初始化物理层之前发起重传请求序列的次数，重初始化物理层后清0，重新计数；
6. NUM\_PHY\_REINIT：一次重传事件内重初始化物理层的次数。

---

# BCRC格式

BCRC存储了DLLDB的CRC校验信息，同时包含Reserved和ERROR\_FLAG域段，ERROR\_FLAG（仅在DLLDP的尾Flit有效）用于指示该DLLDP是否包含错误。BCRC位置见[图 4-5](dlldp-format.md#_Ref205195640)，BCRC域段位于每个DLLDB的最后一个Flit。CRC30模式下，Flit内部格式见[图 4-11](#_Toc226627669)，CRC62模式下，Flit内部格式见[图 4-12](#_Toc226627670)。Payload在DLLDP的结束位置分别为在DLLDP内倒数第二个Flit位置终结或者在倒数第一个Flit位置终结。如果此Flit为DLLDP/DLLDB的第一个Flit，则携带相应的LPH/LBH头部域段。

**图 4-11** CRC30模式DLLDB的最后一个Flit格式

**图 4-12** CRC62模式DLLDB的最后一个Flit格式

若DLLDB只包含1个Flit，则此Flit的头部会根据DLLDB的位置，携带相应的LPH或LBH域段。

CRC30模式下，BCRC域段共32 bits，其中各bit含义见[表4-3](#_Toc240325233)。

CRC62模式下，BCRC域段共64 bits，其中各bit含义见[表4-4](#_Toc205104372)。

**表 4-3**  CRC30模式BCRC域段

**表 4-4**  CRC62模式BCRC域段

---

# CRC模式DLLDP格式

CRC30模式下，DLLDP中First Block的前4字节为LPH（Link Packet Header），Middle Block 和Last Block的前2字节为LBH（Link Block Header），每个DLLDB的最后一个Flit的后4字节为BCRC（Block Cyclic Redundancy Check）。CRC62模式除BCRC域段外与CRC30模式一致，CRC62模式下，每个DLLDB的最后一个Flit的后8字节为BCRC。如无特殊说明，数据链路层的BCRC域段默认为4字节，即默认使用CRC30模式。CRC模式可选启用物理层FEC，当启用物理层FEC时，数据链路接收Flit后需要判断FEC解码是否成功，若FEC解码成功，则通过LPH/LBH完成定界、信用流控等功能，并通过CRC校验完整性；若FEC解码失败或CRC校验出错，则通过数据链路层重传机制进行重传。CRC模式DLLDP格式示意图见[图 4-5](#_Ref205195640)。

![](../../../../figures/zh-cn_image_0000002754346016.png)

**图 4-5** CRC模式DLLDP格式

---

# LBH格式

LBH（Link Block Header）用于存储DLLDB的描述和控制信息，包括是否返还信用证等信息。LBH域段位置见[图 4-5](dlldp-format.md#_Ref205195640)，LBH位于Middle Block和Last Block的第一个Flit，Flit内部格式见[图 4-10](#_Ref205194108)，根据Payload长度不同，Payload\[31:0]域段也可能为BCRC。

**图 4-10** Middle Block和Last Block的第一个Flit格式

LBH共2 Bytes，其中各bit含义见[表4-2](#_Toc240325232)。

**表 4-2**  CRC模式LBH域段

---

# LPH格式

LPH用于存放DLLDP的描述和控制信息，包括DLLDP的长度、是否返还信用证等信息。DLLDP第一个Flit的格式见[图 4-6](#_Ref205194030)，根据Payload长度不同，Payload\[31:0]域段也可能为BCRC。

**图 4-6** DLLDP第一个Flit格式

LPH共占用4 Bytes，其中各个域段的定义见[表4-1](#_Toc226627920)。

**表 4-1**  CRC模式LPH域段

* 注1：每个点到点链路最多支持16个VL；

* 注2：由于BCRC或END位置和长度限制，Payload可能会在最后一个Flit或者倒数第二个Flit终结，Payload终结的位置通过PLENGTH\[4:0]来指示；

* 注3：发送端封装Packet过程中，识别出最后一个拥有Payload的Flit，然后根据该Flit剩余Payload的字节数量，计算出PLENGTH\[4:0]的值，填入LPH中。接收端解析Packet过程中，通过PLENGTH\[4:0]计算得到Payload的长度，丢弃Padding。

示例：PLENGTH\[4:0]换算示例

发送端在封装Packet时需要计算PLENGTH\[4:0]并填入域段。

如[图 4-7](#_Toc208672600)所示，该DLLDB为DLLDP中最后一个DLLDB。Payload在倒数第二个Flit中终结（排除上述PLENGTH\[4:0]含义中规则1的情况），终结位置Flit的Payload为16 Bytes，检查PLENGTH范围确定为规则3的情况，使用公式Payload = PLENGTH\[4:0] - 11，得PLENGTH\[4:0]=27，因此将PLENGTH\[4:0]域段的值设置为27。

![](../../../../figures/zh-cn_image_0000002783864967.png)

**图 4-7** PLENGTH换算示例DLLDP/DLLDB格式1

如[图 4-8](#_Toc208672601)所示，该DLLDP中仅有一个DLLDB。Payload在倒数第一个Flit中终结（只能使用规则1），终结位置Flit的Payload为10 Bytes，根据规则1，使用公式Payload = PLENGTH\[4:0] + 1，得PLENGTH\[4:0]=9，因此将PLENGTH\[4:0]域段的值设置为9。

![](../../../../figures/zh-cn_image_0000002754505906.png)

**图 4-8** PLENGTH换算示例DLLDP/DLLDB格式2

如[图 4-9](#_Toc205104329)所示，该DLLDB为DLLDP中最后一个DLLDB。Payload在倒数第一个Flit中终结（只能使用规则1），终结位置Flit的Payload为14 Bytes，根据规则1，使用公式Payload = PLENGTH\[4:0] + 1，得PLENGTH\[4:0]=13，因此将PLENGTH\[4:0]域段的值设置为13。

![](../../../../figures/zh-cn_image_0000002783944799.png)

**图 4-9** PLENGTH换算示例DLLDP/DLLDB格式3

---

# DLLDP的组成

链路两端的数据链路层以DLLDP为粒度将上层业务数据传输给对端，DLLDP组成的最小单元为Flit，DLLDP最大长度为512 Flits。当DLLDP长度小于等于32 Flits时，使用1个对应Flit数量的数据链路层数据块（Data Link Layer Data Block，DLLDB）进行传输；当DLLDP长度大于32 Flits时，会将其切分为最多16个DLLDB分段传输。DLLDP内第一个DLLDB称为First Block，最后一个DLLDB称为Last Block，其它DLLDB称为Middle Block。每个DLLDB的最大长度为32 Flits，DLLDP、DLLDB 和Flit对应关系见[图 4-3](#_Toc240324863)。每个Flit大小固定为20 Bytes，不足20 Bytes时需要用Padding补齐，发送端补齐Padding时每bit均填0，接收端忽略Padding。

![](../../../figures/zh-cn_image_0000002754505904.png)

**图 4-3** DLLDP、DLLDB和Flit关系图

示例：CRC模式Padding填充Flit

如[图 4-4](#_Toc205104324)，DLLDB由3个Flits组成，只需使用Padding填充满最后一个Flit即可，CRC模式相关内容见3.4.2.2节。

![](../../../figures/zh-cn_image_0000002783944797.png)

**图 4-4** Padding填充示例

---

# Non-CRC模式

Non-CRC模式DLLDP的First Block前4字节为LPH，Middle Block和Last Block的前2字节为LBH，Last Block的最后一个Flit的最后1字节为END域段。END域段各bit含义见[表4-5](#_Toc205104373)，数据链路层通过END域段对Packet进行标错。Non-CRC模式下必须启用物理层FEC功能，若数据链路层接收到的Flit对应的物理层FEC解码失败，则通过重传机制进行数据重传。Non-CRC模式DLLDP格式见[图 4-13](#_Ref205195673)。

![](../../../figures/zh-cn_image_0000002754346018.png)

**图 4-13** Non-CRC模式DLLDP格式

Non-CRC模式下的LPH、LBH格式与CRC模式一致，LPH格式见4.3.2.2.2节，LBH格式见4.3.2.2.3节。见[图 4-13](#_Ref205195673)，END域段位于每个DLLDP的最后一个Flit。Flit格式见[图 4-14](#_Toc208672606)，Payload在DLLDP的结束位置分别为在DLLDP内倒数第二个Flit位置终结或者在倒数第一个Flit位置终结。如果此Flit为DLLDP/DLLDB的第一个Flit，则携带相应的LPH/LBH头部域段。

**图 4-14** Non-CRC模式DLLDP最后一个Flit格式

**表 4-5**  END域段

---

# DLLCB和DLLDP收发概述

数据链路层支持收发DLLCB和DLLDP，DLLCB和DLLDP均支持两种封装模式：Non-CRC模式和CRC模式（CRC模式下又分为CRC30和CRC62两种模式，如无特殊说明，数据链路层的CRC模式默认指CRC30模式），两种模式应用于不同链路状况的场景。封装模式切换由物理层发起，数据链路层配合完成模式切换。BER测量及封装模式切换相关内容见3.4.2.8节和4.3.3.8节。

---

# 信用证相关异常处理

信用证机制运行过程中，若发生以下异常，应上报错误：

1. 若数据链路层接收到的DLLDB导致接收端Receive Buffer溢出，应上报Receive Buffer Overflow错误；
2. 若数据链路层接收到返还的信用证导致信用证计数超出初始化的信用证数量，即信用证溢出，应上报Flow Control Overflow错误；
3. 数据链路层每个链路维护信用证返回超时计数器，若有信用证需要返还且长时间未返回信用证，则触发信用证返还超时，应上报DL Protocol Error错误。

当出现上述异常时，数据链路层已无法正常工作，上报错误后，等待UBFM复位重启，故障上报和处理流程应符合10.6.2节相关要求。

---

# 错误DLLDP处理

数据链路层在发送DLLDP时可以不实现攒齐从而降低发送/转发的时延，即不等待DLLDP数据完全就绪，以DLLDB粒度发出。可能导致如下错误：当DLLDP的前几个DLLDB已经发送给物理层后，数据链路层发现读取到的数据有错误（例如内存ECC错误），此时在发送方向已经无法丢弃此DLLDP。

为解决上述问题，数据链路层支持在DLLDP的最后一个Flit的ERROR\_FLAG域段上对此Packet进行标错，对端数据链路层将此Packet作为正常DLLDP解析并发送给上层，最终在DLLDP做攒齐的位置将其丢弃。

实现注意事项如下：

1. 数据链路层在接收标错Packet时，按正常DLLDP来处理，不触发重传（除非有误码触发CRC校验错误）；
2. 链路上由误码引入的错误依靠物理层FEC/数据链路层CRC和重传来实现数据恢复，不会将链路误码问题引入到上层。

---

# 断链处理

物理层检测到断链，上报LinkUp==1'b0到数据链路层，数据链路层收到物理层未建链信息后，进行如下处理：

1. 发送端将从上层接收的数据全部丢弃；

2. 若接收端未实现DLLDP攒齐，则需要将已部分转发给上层的DLLDP补齐（Payload填0），并置位BCRC.ERROR\_FLAG或END.ERROR\_FLAG域段；

3. 将信用证计数器清零（应符合4.6.2节相关要求）；

4. 将Retry Buffer的WrPtr、TailPtr、RdPtr和RcvPtr清零，NumFreeBuf置为Retry buffer的深度值（应符合4.8.3.2.2节相关要求）；

5. 数据链路状态机进入DLL\_Disabled状态，等待重新初始化。

---

# 重传相关异常处理

重传机制运行过程中，若发生以下异常，应上报错误：

1. 若数据链路层发起Retry\_Req\_Set后长时间未收到Retry\_Ack\_Set，即发送端等待Retry\_Ack\_Set超时，应上报DL Retry ACK Timeout错误；
2. 若数据链路层对相同的RcvPtr重传NUM\_RETRY\_THRESHOLD次后仍然重传失败，即重传超次，应上报DL Retry Rollover错误；
3. 若数据链路层尝试NUM\_RETRY\_THRESHOLD\*NUM\_PHY\_REINIT\_THRESHOLD次重传后仍然重传失败，重传请求状态机进入ERROR状态，应上报DL Retry Error错误；
4. 若数据链路层接收到ACK导致Retry Buffer的NumFreeBuf参数溢出，应上报DL Protocol Error错误。

异常1和2发生后，数据链路层自行重试，具体见4.8节。

异常3和4发生后，数据链路层已无法正常工作，上报错误后，等待UBFM复位重启，故障上报和处理流程应符合10.6.2节相关要求。

---

# 初始化自协商

数据链路在DLL\_Disabled状态下，检测到物理层已建链后，进入DLL\_Param\_Init状态进行初始化，应符合4.2节节相关要求。

在DLL\_Param\_Init状态下数据链路层通过收发Init Block完成数据链路层的握手，从而完成初始化参数交换，保证后续的正常通信。在自协商时，链路两端的数据链路层发送Init Block没有规定的先后顺序，进入DLL\_Param\_Init状态即可发送。当在链路上产生误码导致Init Block被丢弃时，数据链路层通过重传机制实现Init Block重传，保证Init Block的正确接收。

数据链路层在初始化过程中，通过Init Block获取到对端数据链路层支持的能力，协商后两端数据链路层使用相同的工作参数，工作在相同模式。协商规则见[表4-10](#_Toc208672862)：

**表 4-10**  数据链路层初始化自协商规则

在设备出厂时，会将设备的能力记录在Data Link Capability寄存器中，具体寄存器定义参考附录D.6.2.1节，该寄存器的内容对用户为只读，用户无法修改。在两端进行初始化协商时，将想要协商的工作模式记录在Data Link Configuration寄存器中，具体寄存器定义参考附录D.6.2.2节。在两端设备自协商完成后，将协商启用的能力记录在Data Link Status寄存器中，Data Link Status寄存器用于记录Link实时的状态，具体寄存器定义参考附录D.6.2.3节，该寄存器的内容对用户为只读，用户无法修改，由硬件实时修改维护。

为保证初始化协商一定成功，要求数据链路层必须具备如下能力，下列能力硬件默认支持，软件无需配置：

1. Crd\_Ack Block必须具备信用证返还粒度1 Cell能力；
2. DLLDP必须具备信用证返还粒度4 Cells能力；
3. Crd\_Ack Block必须具备ACK返还粒度1 Flit能力；
4. DLLDP必须具备ACK返还粒度32 Flits能力；
5. 必须具备信用流控最小单元Cell按8 Flits处理的能力；
6. 必须具备通过VL0进行DLLDP传输的能力，即VL\_ENABLE\[0]=1'b1。

示例：协商示例

以协商FLOW\_CTRL\_SIZE为例：在配置FLOW\_CTRL\_SIZE粒度时，8 Flits默认支持，软件无需配置，软件只需配置希望支持的值。

假设DL0配置为{32,16}，DL1配置为{64,32,16}，则协商后FLOW\_CTRL\_SIZE的取值为16。假设DL0配置为{32}，DL1配置为{16}，则协商失败，采用默认的工作模式，FLOW\_CTRL\_SIZE的取值为8。

数据链路层各个域段初始化协商不成功时默认工作模式为：

1. DATA\_CREDIT\_GRAIN\_SIZE=0x04040404040404040404040404040404（在16个VL中，DLLDP的每个VL信用证返还粒度均为4 Cells）；

2. CTRL\_CREDIT\_GRAIN\_SIZE=0x01010101010101010101010101010101（在16个VL中，Crd\_Ack Block每个VL的信用证返还粒度均为1 Cell）；

3. FEATURE\_ID=0x0001（本规范该值为1）；

4. RXBUF\_VL\_SHARE=0x0（Receive Buffer不支持共享信用证）；

5. DATA\_ACK\_GRAIN\_SIZE=0x20（DLLDP的ACK返还粒度为32 Flits）；

6. CTRL\_ACK\_GRAIN\_SIZE=0x01（Crd\_Ack Block的ACK返还粒度为1Flit）；

7. FLOW\_CTRL\_SIZE=0x08（1个信用证大小为8 Flits，即1 Cell=8 Flits）；

8. VL\_ENABLE=0x1（VL0启用，其它VL都禁用）。

---

# 概述

![](../figures/zh-cn_image_0000002754346014.png)

**图 4-1** 数据链路层概览

如上图所示，数据链路层位于物理层和网络层之间，为上层提供点到点数据包可靠传送的服务。数据链路层主要支持如下特性：

1. 数据链路层控制块（Data Link Layer Control Block，DLLCB）和数据链路层数据包（Data Link Layer Data Packet，DLLDP）的封装和解析能力，分别实现链路管理控制以及正常数据收发功能，相关内容见4.3节；
2. CRC（Cyclic Redundancy Check）和Non-CRC两种封装模式，应用于不同物理链路质量情况，可选通过CRC模式实现更高可靠性，或通过Non-CRC模式实现更高链路带宽利用率和更低时延，相关内容见4.3节；
3. 虚拟通道（Virtual Lane，VL）机制，数据链路层每个链路提供最多16个VL，为上层提供流量隔离能力，相关内容见4.5节；
4. 信用流控能力，基于VL实现信用证流量控制，在发送端精确感知和使用接收端Receive Buffer空间，相关内容见4.6节；
5. 包率控制能力，通过在发送端插入NOB，降低对接收端包率处理能力的要求，包括静态包率控制模式和动态包率控制模式，相关内容见4.7节；
6. 点到点重传能力，在接收端收到的DLLCB/DLLDP出错时发起重传请求，触发发送端重传，保证DLLCB/DLLDP的无损可靠传送，相关内容见4.8节。

---

# 包率控制模式

数据链路层支持包率控制机制，通过在发送端的DLLDP间增加一定数量NOB控制DLLDP发送的包率，以此降低对接收端接收包率的能力要求。由于接收端小包处理速率有限，需要发送端降低小包发送速率，否则会出现流量激增导致接收端无法处理的情况。发送端在小包后面紧跟着填充若干 NOB，以满足不同包率控制模式中对连续两个 DLLDP 间间隔的要求。

数据链路层支持静态包率控制和动态包率控制两种模式。当发送端采用静态包率控制模式时，小包是指长度小于PACKET\_MIN\_INTERVAL的DLLDP；当发送端采用动态包率控制模式时，小包是指长度小于AVERAGE\_PACKET\_LENGTH的DLLDP。

链路两端可独立设置包率控制模式。本端在DLL\_Param\_Init状态中通过Init Block的PACKET\_RATE\_CONTROL\_MODE域段向对端通告本端的包率控制模式。

当本端发送端处于静态包率控制模式时，本端发送端根据待发送DLLDP的长度和对端接收端静态包率控制参数计算在待发送DLLDP之后插入的NOB数量，静态包率控制参数见4.7.2节。静态包率控制参数在DLL\_Param\_Init状态由Init Block的PACKET\_MIN\_INTERVAL域段确定，且确定后无法动态更改。

当本端发送端处于动态包率控制模式时，本端发送端根据当前待发送DLLDP的长度和对端接收端动态包率控制参数计算在待发送DLLDP之后插入的NOB数量，动态包率控制参数见4.7.2节。动态包率控制参数在DLL\_Param\_Init状态由Init Block的PACKET\_MIN\_INTERVAL、AVERAGE\_PACKET\_LENGTH、AVERAGE\_DU\_LENGTH和PACKET\_BURST\_SIZE域段确定，且确定后无法动态更改。

---

# 包率控制参数

静态包率控制模式需要的参数如下：

1. PACKET\_MIN\_INTERVAL：表示连续两个DLLDP间的最小包间隔要求，单位Flit。

动态包率控制模式需要的参数如下：

1. PACKET\_MIN\_INTERVAL：表示连续两个DLLDP间的最小包间隔要求，单位Flit；
2. AVERAGE\_PACKET\_LENGTH：表示平均包长，由数据链路层最大带宽除以接收端单位时间内最大包处理个数获得，计算结果按Flit向上取整，单位Flit；
3. DEVICE\_DU\_LENGTH：表示设备内部数据单元长度（先进设备内部一般会将包切分为若干个等长的数据单元进行处理），单位Flit；
4. AVERAGE\_DU\_LENGTH ：表示平均数据单元长度，由接收端数据链路层最大带宽除以接收端单位时间内最大数据单元处理个数获得，计算结果按Flit向上取整，单位Flit；
5. PACKET\_BURST\_SIZE：对端接收Buffer能支持的突发Flit个数，单位Flit。

注1：DEVICE\_DU\_LENGTH可与链路两端协商的信元（Cell）包含的Flit数量一致。设备内数据单元处理能力与包处理能力一般不相同。

注2：AVERAGE\_PACKET\_LENGTH以及AVERAGE\_DU\_LENGTH与设备的包处理能力、数据单元处理能力、链路层满载运行带宽相关，由厂家实现决定。此处给出一种AVERAGE\_PACKET\_LENGTH以及AVERAGE\_DU\_LENGTH的计算方法示例。

假设设备接口物理层速率为X且FEC模式配置为RS(128,120)，在扣除FEC以及AMCTL所占据的开销带宽后，数据链路层能使用的最大带宽为X\*120/128\*6656/6696。假设设备的包处理能力是Y，则AVERAGE\_PACKET\_LENGTH为\[(X\*120/128\*6656/6696)/Y]，计算结果按Flit向上取整。

同理，假设设备的数据单元处理能力是Z，则AVERAGE\_DU\_LENGTH为\[(X\*120/128\*6656/6696)/Z]，计算结果按Flit向上取整。

---

# 动态包率控制规则

本端发送端数据链路层获取到对端接收端给定的动态包率控制参数值后，按如下规则插入NOB：

1. 计算待发送DLLDP满足最小包间隔要求的发送长度（PKT\_FLIT\_NUM）：
   1. 当DLLDP长度大于等于PACKET\_MIN\_INTERVAL，则PKT\_FLIT\_NUM等于DLLDP的长度（即LPH.PLENGTH\[13:5]域段的值加1）；
   2. 否则PKT\_FLIT\_NUM等于PACKET\_MIN\_INTERVAL；

2. 计算待发送DLLDP满足平均数据单元长度要求时所占用的数据单元总长度（PKT\_DU\_LENGTH）。PKT\_DU\_LENGTH = AVERAGE\_DU\_LENGTH × \[Floor(LPH.PLENGTH\[13:5] / DEVICE\_DU\_LENGTH) + 1]；

3. 维护计数器CNT\_1，用于统计已发送的DLLDP不满足AVERAGE\_PACKET\_LENGTH而亏欠的数据长度，单位为Flit，CNT\_1初始值为0；

4. 维护计数器CNT\_2，用于统计已发送的DLLDP不满足AVERAGE\_DU\_LENGTH而亏欠的数据长度，单位为Flit，CNT\_2初始值为0；

5. 根据CNT\_1和CNT\_2的值，每发送一个DLLDP进行如下计算：
   1. 当（CNT\_1 + AVERAGE\_PACKET\_LENGTH - PKT\_FLIT\_NUM）> PACKET\_BURST\_SIZE并且（CNT\_2 + PKT\_DU\_LENGTH - PKT\_FLIT\_NUM）> PACKET\_BURST\_SIZE都满足时：
      * 如果AVERAGE\_PACKET\_LENGTH > PKT\_DU\_LENGTH，NOB\_NUM = AVERAGE\_PACKET\_LENGTH – （LPH.PLENGTH\[13:5] + 1）；
      * 否则NOB\_NUM = PKT\_DU\_LENGTH – （LPH.PLENGTH\[13:5] + 1）；

   2. 当（CNT\_1 + AVERAGE\_PACKET\_LENGTH - PKT\_FLIT\_NUM）≤ PACKET\_BURST\_SIZE并且（CNT\_2 + PKT\_DU\_LENGTH - PKT\_FLIT\_NUM）> PACKET\_BURST\_SIZE时，NOB\_NUM = PKT\_DU\_LENGTH –（LPH.PLENGTH\[13:5] + 1）；

   3. 当（CNT\_1 + AVERAGE\_PACKET\_LENGTH - PKT\_FLIT\_NUM）> PACKET\_BURST\_SIZE并且（CNT\_2 + PKT\_DU\_LENGTH - PKT\_FLIT\_NUM）≤ PACKET\_BURST\_SIZE时，NOB\_NUM = AVERAGE\_PACKET\_LENGTH – （LPH.PLENGTH\[13:5] + 1）；

   4. 否则 NOB\_NUM = PKT\_FLIT\_NUM – （LPH.PLENGTH\[13:5] + 1）。

6. 更新计数器CNT\_1，计数规则如下：
   1. 当（CNT\_1 + AVERAGE\_PACKET\_LENGTH - PKT\_FLIT\_NUM）> PACKET\_BURST\_SIZE时， CNT\_1保持不变；
   2. 当（CNT\_1 + AVERAGE\_PACKET\_LENGTH）< PKT\_FLIT\_NUM时， CNT\_1置0；
   3. 否则，CNT\_1 = CNT\_1 + AVERAGE\_PACKET\_LENGTH – PKT\_FLIT\_NUM。

7. 更新计数器CNT\_2，计数规则如下：
   1. 当（CNT\_2 + PKT\_DU\_LENGTH - PKT\_FLIT\_NUM）> PACKET\_BURST\_SIZE时，CNT\_2保持不变；
   2. 当（CNT\_2 + PKT\_DU\_LENGTH）< PKT\_FLIT\_NUM时，CNT\_2置0；
   3. 否则，CNT\_2 = CNT\_2 + PKT\_DU\_LENGTH – PKT\_FLIT\_NUM。

---

# 静态包率控制规则

本端发送端数据链路层获取到对端接收端的静态包率控制参数值后，按如下规则插入NOB：

1. 在上一个DLLDP发送结束后，根据PACKET\_INTERVAL计算是否需要在下一个DLLDP发送后插入NOB；
2. PACKET\_INTERVAL表示上一个DLLDP的SOP与下一个DLLDP的SOP之间的间隔，单位为Flit；
3. 当PACKET\_INTERVAL>=PACKET\_MIN\_INTERVAL时，无需插入NOB；
4. 当PACKET\_INTERVAL\<PACKET\_MIN\_INTERVAL时，需要插入NOB，插入NOB数量为NOB\_NUM = PACKET\_MIN\_INTERVAL - PACKET\_INTERVAL。

---

# 虚拟通道标识

数据链路层在传输DLLDP时，通过该DLLDP的LPH.VL和LBH.VL来表示其对应的虚拟通道。

---

# 虚拟通道介绍

VL是一种在单个物理通道上实现多个逻辑通信通道的机制。数据链路层每个点到点链路支持最多16个VL，信用流控基于VL粒度实现。DLLDP内的所有DLLDB使用同一个VL传输，不同的DLLDP可能会使用不同的VL。同一VL内的DLLDP以先来先服务（First Come First Service，FCFS）的方式进行传输，不同VL的传输顺序与实现的调度算法相关。

DLLCB不占用信用证，因此传输DLLCB时不指定VL。
