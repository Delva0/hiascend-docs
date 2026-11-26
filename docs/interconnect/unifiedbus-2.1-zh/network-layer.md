# 基于16-bit CNA地址格式的包头

**图 5-2** 基于16-bit CNA地址格式的网络层包头

**表 5-1**  基于16-bit CNA地址格式的网络层包头域段

---

# 基于24-bit CNA地址格式的包头

**图 5-3** 基于24-bit CNA地址格式的网络层包头

**表 5-2**  基于24-bit CNA地址格式的网络层包头域段

---

# 基于IP地址格式的包头

**图 5-4** 基于IP地址格式的网络层包头

UB网络层可兼容IP协议，通过在标准IP数据包头部之前添加UB网络层域段，可以支持网络隔离、端网协同的负载均衡以及多种拥塞标记模式。基于IP地址格式的网络层包头如上图所示，各域段定义如下：

**表 5-3**  基于IP地址格式的网络层包头域段

UB协议栈的通信流量使用UDP承载时，目的端口号固定为4792（IANA Service Name and Transport Protocol Port Number Registry），对IP包头和UDP包头部分域段的使用说明如下:

**表 5-4**  UB协议栈使用IPv4包头的说明

**表 5-5**  UB协议栈使用IPv6包头的说明

**表 5-6**  UB协议栈使用UDP包头的说明

---

# CAQM拥塞标记

CAQM是一种主动队列管理方案，支持拥塞标记和发送带宽增量控制。发送端UB Controller在发送数据包时应清除C位，UB Switch应在发生拥塞时将该C位置1。发送端UB Controller在发送数据包时可将I位置1用于请求增加发送带宽，UB Switch如果判断Hint域段指示的增量申请可能导致拥塞产生则将I位置为0，此时UB Switch可将本节点的拥塞程度填充到Hint域段，该拥塞程度的表达可由厂商自定义。

---

# FECN拥塞标记

1. 拥塞检测和标记

   UB Switch应支持根据出端口的拥塞状态对发送的数据包打上FECN标记。

   （1）若FECN为不可标记，则不可对数据包进行FECN标记，无论是否存在拥塞。
   （2）若FECN为可标记，当本节点的拥塞程度高于数据包携带的标记时，则对数据包进行FECN和Loc重新标记，反之则不更改标记，将网络路径上最拥塞位置的拥塞状态传递到目的端。

2. 拥塞扩散检测和避免

   数据链路层信用流控的逐级反压机制可能会导致网络拥塞状态扩散，处于拥塞状态的UB Switch并不一定是产生拥塞的源头。UB Switch可选的支持拥塞扩散检测，只在产生拥塞的源头端口对数据包进行FECN打标。该功能应支持由系统管理员配置开启或关闭。

---

# 一般要求

UB Controller和UB Switch可支持包括Confined Active Queue Management（CAQM）和Forward Explicit Congestion Notification (FECN)在内的多种拥塞标记模式。

1. CAQM：CCI.Mode = 3'b000

   **图 5-10** CAQM拥塞标记模式

   * Enable：CAQM是否启用，
     * 1：启用；
     * 0：未启用。

   * Hint：发送端UB Controller请求增加的带宽，单位可由厂商自定义，UB Controller和UB Switch应保持一致。

   * I：请求确认，UB Switch的可用带宽若满足请求增加的带宽要求则I位置1，否则置0。

   * C：拥塞标记位，若数据包到达时存在拥塞，则C位置1。

   * Loc：表示拥塞发生的位置，用于辅助发送端UB Controller的发送控制，1：接收端边缘UB Switch；0：中间UB Switch。

2. FECN: CCI.Mode = 3'b100

   **图 5-12** FECN拥塞标记模式

   （1） 2'b00，不可标记；
   （2） 2'b01，可以标记，表示轻度拥塞；
   （3） 2'b10，可以标记，表示无拥塞；
   （4） 2'b11，可以标记，表示重度拥塞。

   注：依赖IP ECN的协议栈使用UB链路收发数据包时应实现IP头ECN与CCI域段FECN间的转换，发送数据包时将IP头中的ECN拷贝到CCI域段中的FECN，接收数据包时从CCI域段拷贝FECN到IP头中的ECN域段。

   FECN拥塞标记模式下Loc域段含义与CAQM拥塞标记模式下的Loc域段一致。

3. FECN\_RTT: CCI.Mode = 3'b010

   **图 5-13** FECN\_RTT拥塞标记模式

   FECN\_RTT拥塞标记模式下Loc和FECN域段含义与FECN拥塞标记模式下的Loc和FECN域段一致。

4. 保留: CCI.Mode = Others

---

# 死锁避免

数据链路层信用流控的逐级反压机制可能会造成UB Switch缓存的循环依赖，形成死锁，导致整个路径上的所有数据包都无法传输。一个典型的死锁场景如下图所示，节点D无法及时处理来自节点B的数据包，会反压UB Switch 4；UB Switch 4会反压UB Switch 3；UB Switch 3会反压节点C与UB Switch 2；UB Switch 2会反压节点B与UB Switch 1；UB Switch 1会反压节点A与UB Switch 4；UB Switch 4 又会反压节点D与UB Switch 3，造成死锁。

![](../../figures/zh-cn_image_0000002754505918.png)

**图 5-14** 典型死锁场景示意图

可基于以下几种机制的组合实现死锁避免和解除：

1. 路由防死锁：可基于具体的网络拓扑选择特定的路由算法破除死锁形成的条件。
2. VL主动切换防死锁：在支持多VL的网络中，可通过配置网络拓扑特定节点上的Input VL-Output VL映射关系，通过强制切换VL消除环路依赖，从而避免死锁。
3. 超时丢包解死锁：如果队列超过约定时间都没有得到调度，可认为发生了死锁，此时将队列中的数据包全部丢弃，可打破死锁依赖条件。

---

# ICRC

UB Controller或UB Switch在发送数据包时生成ICRC并添加到数据包中，在接收到数据包后进行ICRC校验，若校验不通过则丢弃数据包。32-bit ICRC域段位于数据包的尾部，提供端到端保护，覆盖数据包中不可被改变的域段：

1. LPH.CFG=3/4的数据包，覆盖范围从IP头开始；
2. LPH.CFG=6/7的数据包，覆盖范围从NTH开始；

ICRC计算原则如下：

1. 采用以太0X04C11DB7的CRC-32多项式（IEEE Std 802.3™‐2022）；
2. 初始值为0xFFFFFFFF；
3. NTH中的CCI域段和LBF域段替换成全1进行ICRC计算；
4. IPv4头（IETF RFC791）中的Time to Live、Header Checksum、Type of Service（DSCP & ECN）域段替换成全1进行ICRC计算；
5. IPv6头（IETF RFC8200）中的Traffic Class（DSCP & ECN）、Flow Label、Hop Limit域段替换成全1进行ICRC计算；
6. UDP头中checksum域段替换成全1进行ICRC计算；
7. 数据包每个Byte内bit0-bit7做bit翻转后计算CRC，对CRC做bit翻转并取反后得到ICRC，举例如下图所示：

![](../../figures/zh-cn_image_0000002783944811.png)

**图 5-15** bit翻转ICRC计算示例

---

# 最大数据包长度

UB Controller和UB Switch支持的最大数据包长度应大于等于数据净荷最大长度（即传输层MTU）加上链路层及以上所有分层头部和尾部长度的总和，包括LPH、NTH、TPH、TAH等数据包头和ICRC。

---

# 网络地址管理

![](../../figures/zh-cn_image_0000002754346026.png)

**图 5-5** 网络地址格式

UB网络支持128-bit/32-bit/24-bit/16-bit网络地址，如上图所示，共享一个端口的多个Entity可按需使用同一个网络地址，UB链路上传输的数据包可以携带完整的网络地址格式，也支持携带简短网络地址（CNA）格式，例如：

1. 可使用完整的32-bit/128-bit网络地址作为IP地址在Domain内或跨Domain通信，例如LPH.CFG=3/4类型数据包（见B.2节）。

2. 可使用16-bit或24-bit 简短网络地址在Domain内通信，例如LPH.CFG=6/7/9类型数据包（见B.2节）。

网络地址支持分配给UB Controller及其端口使用，也支持分配给UB Switch使用，表示其在互连拓扑中的位置。分配给UB Controller使用的简短网络地址称为Primary CNA，分配给UB Controller端口使用的简短网络地址称为Port CNA。

系统管理员应为UB Domain规划网络地址前缀，具体划分方式由系统管理员决定。UBFM根据互连拓扑管理本Domain内的网络地址和路由配置。

---

# UB Controller的网络隔离

UB Controller应支持NPI的可信配置和防仿冒。发送端发送数据包时添加NPI，接收端接收数据包时检查NPI，若NPI不匹配，则进行丢弃处理。UB Controller应支持两种工作模式：严格模式（Strict Mode）和宽松模式（Loose Mode），如下图所示。

![](../../../figures/zh-cn_image_0000002754346028.png)

UB Controller工作模式

1. 严格模式（Mode-S）：UB Controller不信任软件栈的网络接口设备。
   1. 基于一个Entity创建的多个网络接口设备（包括子接口设备）都属于且仅属于一个NPI。
   2. 发送数据包时，NPI A被封装在包头中，UB Controller只允许发送携带NPI A的数据包。
   3. 接收数据包时，UB Controller进行NPI的检查，检查不通过则丢包。

2. 宽松模式（Mode-L）：UB Controller信任软件栈的网络接口设备。
   1. 基于一个Entity创建的多个网络接口设备可以属于不同的NPI，每个网络接口设备属于且仅属于一个NPI。
   2. 发送数据包时，对应网络接口设备的NPI被封装在包头中。
   3. 接收数据包时由对应的网络接口设备进行NPI检查，检查不通过则丢包。UB Controller可辅助进行NPI过滤，丢弃NPI非法的数据包，拦截拒绝服务攻击。

---

# UB Switch的网络隔离

![](../../../figures/zh-cn_image_0000002783864981.png)

**图 5-10** UB Switch的网络隔离

UB Switch可支持网络隔离，基于端口配置NPI过滤规则，一个端口可加入一个或多个NPI。边缘UB Switch在发送和接收数据包时对NPI域段进行检查，丢弃不符合过滤规则的数据包。IP数据包的目的地为UB Switch时，UB Switch收到数据包后可进行NPI检查，防止非法访问或恶意攻击流量。

当管理员不信任端侧时，可启用UB Switch的网络隔离功能。UB Switch可支持分别在发送数据包或接收数据包时启用NPI替换功能，将数据包的NPI域段替换为配置值。

---

# NPI

Network Partition是一组提供IP网络接口设备服务的UB Controller集合，不同Network Partition之间网络通信隔离。Network Partition Identifier（NPI）是Network Partition的分区标识。

![](../../../figures/zh-cn_image_0000002783944809.png)

**图 5-8** NPI定义

NPI域段长度为25 bits，高1-bit Permission是权限位，24-bit ID代表分区值：

1. 不同ID标识的分区间通信隔离。

2. 相同ID标识的分区需要进一步通过权限位进行是否可互通的判断，权限位为0代表high权限，为1代表low权限。具有high-high权限以及high-low权限的UB Controller之间可以互相通信，具有low-low权限的UB Controller之间无法互相通信。

3. ID值为0表示无效值，UB Controller在没有被配置有效NPI前，禁止发送LPH.CFG=3/4的IP数据包。

4. ID值为1表示默认分区。

---

# 服务质量

网络层使用服务优先级（Service Level, SL）标识链路上不同数据包的优先级，SL的取值由具体业务规划，不在本规范定义。

如果实现了多个VL，UB Controller应支持SL-VL映射和VL间调度，UB Switch应支持VL间调度，具体实现方式不在本规范定义。

---

# 可靠重路由机制概述

当UBPU端口检测到断链（LinkUp==1'b0），且UBPU启用可靠重路由功能时，触发UBPU通过备用路径进行重路由。故障链路的接收端通过备用路径发送ReliableRerouting\_LastAckMsg（Reliable Rerouting Last Acknowledgement Message）到对端UBPU；对端UBPU根据ReliableRerouting\_LastAckMsg中携带的信息确定重路由数据在Retry Buffer中的起始位置，并在读取Retry Buffer中的数据后进行重路由。

---

# 有直连备用路径

如[图 5-17](#_Ref24369)和[图 5-18](#_Toc240324924)所示，当链路两端的UBPU间互联可达的链路数量大于等于2条时，可配置其中一条链路为另一条链路的备份路径，实现有直连备用路径时的可靠重路由。

UBPU初始上电后，由UBFM配置UBPU 0的Port1为Port0的备份端口，UBPU 2的Port1为Port0的备份端口。UBPU 0通过UBPU 2向UBPU 1发送数据，UBPU 0通过UBPU 2接收来自UBPU 1的数据，UBPU 2通过内部表项保存该路由信息。

如[图 5-17](#_Ref24369)所示，当UBPU 0 Port0与UBPU 2 Port0之间的链路发生故障，UBPU 0向UBPU 2数据发送方向的可靠重路由流程如下：

1. UBPU 2 Port0检测到端口RX方向断链，将状态上报至上层处理单元，上层处理单元根据上报状态的端口ID，查内部表项获取故障链路对端UBPU CNA（即UBPU 0 CNA），并读取断链端口的RcvPtr\_Packet，生成ReliableRerouting\_LastAckMsg。ReliableRerouting\_LastAckMsg详细格式见5.3.9.4节；
2. UBPU 2的上层处理单元将ReliableRerouting\_LastAckMsg发出，通过备用路径从UBPU 2 Port1发送给UBPU 0 Port1；
3. UBPU 0 Port1收到ReliableRerouting\_LastAckMsg，根据ReliableRerouting\_LastAckMsg中的LPH.CFG和NTH.NLP域段识别为ReliableRerouting\_LastAckMsg，并转发给上层处理单元。UBPU 0的上层处理单元根据ReliableRerouting\_LastAckMsg中的端口ID和RcvPtr\_Packet获取Retry Buffer中待可靠重路由的DLLDP起始位置，并指示Port 0 TX将Retry Buffer中待可靠重路由的DLLDP通过UBPU 0 Port1发出；
4. UBPU 2接收到可靠重路由的DLLDP，并根据可靠重路由的DLLDP中的DCNA转发给UBPU 1；
5. UBPU 1收到可靠重路由的DLLDP，且UBPU 0的Port0 Retry Buffer中积压的数据完成传输后，UBPU 0向UBPU 2数据发送方向的可靠重路由流程结束。

![](../../../../figures/zh-cn_image_0000002783864983.png)

**图 5-17** 有直连备用路径时UBPU 0向UBPU 2数据发送方向的可靠重路由

如[图 5-18](#_Toc240324924)所示，当UBPU 0 Port0与UBPU 2 Port0之间的链路发生故障，UBPU 2向UBPU 0数据发送方向的可靠重路由流程如下：

1. UBPU 0 Port0检测到端口RX方向断链，将状态上报至上层处理单元，上层处理单元根据上报状态的端口ID，查内部表项获取故障链路对端UBPU CNA（即UBPU 2 CNA），读取断链端口的RcvPtr\_Packet ，生成ReliableRerouting\_LastAckMsg。ReliableRerouting\_LastAckMsg详细格式见5.3.9.4节；
2. UBPU 0的上层处理单元将ReliableRerouting\_LastAckMsg发出，通过备用路径从UBPU 0 Port1发送给UBPU 2 Port1；
3. UBPU 2 Port1收到ReliableRerouting\_LastAckMsg，根据ReliableRerouting\_LastAckMsg中的LPH.CFG和NTH.NLP域段识别为ReliableRerouting\_LastAckMsg，并转发给上层处理单元。UBPU 2上层处理单元根据信息包ReliableRerouting\_LastAckMsg中的端口ID和RcvPtr\_Packet获取Retry Buffer中待可靠重路由的DLLDP起始位置，并指示Port 0 TX将Retry Buffer中待可靠重路由的DLLDP通过UBPU 2 Port1发出；
4. UBPU 0收到可靠重路由的DLLDP，且UBPU 2的Port0 Retry Buffer中积压的数据完成传输后，UBPU 2向UBPU 0数据发送方向可靠重路由流程结束。

![](../../../../figures/zh-cn_image_0000002754505920.png)

**图 5-18** 有直连备用路径时UBPU 2向UBPU 0数据发送方向的可靠重路由

---

# 无直连备用路径

如[图 5-19](#_Toc240324925)和[图 5-20](#_Toc240324926)所示，当链路两端的UBPU间互联可达的链路数量仅有1条时，且同时与第三个UBPU都有互联可达的链路，可通过第三个UBPU完成ReliableRerouting\_LastAckMsg和可靠重路由DLLDP数据转发，实现无直连备用路径时的可靠重路由。

UBPU初始上电后，由UBFM配置UBPU 0的Port1为Port0的备份端口，UBPU 2的Port2为Port0的备份端口。UBPU 0通过UBPU 2向UBPU 1发送数据，UBPU 0通过UBPU 2接收来自UBPU 1的数据，UBPU 2通过内部表项保存该路由信息。

如[图 5-19](#_Toc240324925)所示，当UBPU 0 Port0与UBPU 2 Port0之间的链路发生故障，UBPU 0向UBPU 2数据发送方向的可靠重路由流程如下：

1. UBPU 2 Port0检测到端口RX方向断链，将状态上报至上层处理单元，上层处理单元根据上报状态的端口ID，查内部表项故障链路对端UBPU CNA（即UBPU 0 CNA），读取断链端口的RcvPtr\_Packet，生成ReliableRerouting\_LastAckMsg。ReliableRerouting\_LastAckMsg其详细格式见5.3.9.4节；
2. UBPU 2的上层处理单元将ReliableRerouting\_LastAckMsg断链信息包发出，通过UBPU 2 Port2向UBPU 3 Port2发出；
3. UBPU 3收到ReliableRerouting\_LastAckMsg后根据ReliableRerouting\_LastAckMsg的DCNA转发给UBPU 0；
4. UBPU 0 Port1收到ReliableRerouting\_LastAckMsg，根据ReliableRerouting\_LastAckMsg中的LPH.CFG和NTH.NLP域段识别为ReliableRerouting\_LastAckMsg，并转发给上层处理单元。UBPU 0上层处理单元根据ReliableRerouting\_LastAckMsg中的端口ID，RcvPtr\_Packet获取Retry Buffer中待可靠重路由的DLLDP起始位置，并指示Port0 TX将Retry Buffer中待可靠重路由的DLLDP通过UBPU 0 Port1发出；
5. UBPU 3根据可靠重路由的DLLDP中的DCNA转发给UBPU 1；
6. UBPU 1收到可靠重路由的DLLDP，且UBPU 0的Port0 Retry Buffer中积压的数据完成传输后，UBPU 0向UBPU 2数据发送方向的可靠重路由流程结束。

![](../../../../figures/zh-cn_image_0000002783944813.png)

**图 5-19** 无直连备用路径时UBPU 0向UBPU 2数据发送方向的可靠重路由

如[图 5-20](#_Toc240324926)所示，当UBPU 0 Port0与UBPU 2 Port0之间的链路发生故障，UBPU 2向UBPU 0数据发送方向的可靠重路由流程如下：

1. UBPU 0 Port0检测到端口RX方向断链，将状态上报至上层处理单元，上层处理单元根据上报状态的端口ID，查内部表项获取故障链路对端UBPU CNA（即UBPU 2 CNA），读取断链端口的RcvPtr\_Packet，生成ReliableRerouting\_LastAckMsg。ReliableRerouting\_LastAckMsg详细格式见5.3.9.4节；
2. UBPU 0的上层处理单元将ReliableRerouting\_LastAckMsg发出，通过UBPU 0 Port1向UBPU 3 Port0发出；
3. UBPU 3收到ReliableRerouting\_LastAckMsg后根据DCNA路由转发给UBPU 2；
4. UBPU 2 Port2收到ReliableRerouting\_LastAckMsg，根据ReliableRerouting\_LastAckMsg中的LPH.CFG和NTH.NLP域段识别为ReliableRerouting\_LastAckMsg，并转发给上层处理单元。UBPU 2上层处理单元根据ReliableRerouting\_LastAckMsg中的端口ID，RcvPtr\_Packet获取Retry Buffer中待可靠重路由的DLLDP起始位置，并指示Port0 TX将Retry Buffer中待可靠重路由的DLLDP通过UBPU 2 Port2发出；
5. UBPU 3根据可靠重路由的DLLDP中的DCNA转发给UBPU 0；
6. UBPU 0收到重传的DLLDP，且UBPU 2的Port0 Retry Buffer中积压的数据完成传输后，UBPU 2向UBPU 0数据发送方向的可靠重路由流程结束。

![](../../../../figures/zh-cn_image_0000002754346032.png)

**图 5-20** 无直连备用路径时UBPU 2向UBPU 0数据发送方向的可靠重路由

---

# 基于16-bit CNA地址格式的ReliableRerouting\_LastAckMsg

当故障链路接收端的对端UBPU采用16-bit CNA地址格式时，ReliableRerouting\_LastAckMsg格式如[图 5-21](#_Ref240043115)所示。

**图 5-21** 基于16-bit CNA地址格式的ReliableRerouting LastAckMsg封装格式

**表 5-8**  基于16-bit CNA地址格式的ReliableRerouting LastAckMsg域段

---

# 基于24-bit CNA地址格式的ReliableRerouting\_LastAckMsg

当故障链路接收端的对端UBPU采用24-bit CNA地址格式时，ReliableRerouting\_LastAckMsg封装格式如[图 5-22](#_Toc240324928)所示。

**图 5-22** 基于24-bit CNA地址格式的ReliableRerouting LastAckMsg封装格式

**表 5-9**  基于24-bit CNA地址格式的ReliableRerouting LastAckMsg域段

---

# ReliableRerouting\_LastAckMsg发送和接收要求

可靠重路由触发后，故障链路接收端应向对端连续发送3次ReliableRerouting\_LastAckMsg，宜在500ms内完成。对端只要收到1个CRC正确的ReliableRerouting\_LastAckMsg即可将RETRY\_BUFF中待可靠重路由的DLLDP通过备份端口发送。若发送侧超过1s仍未收到ReliableRerouting\_LastAckMsg，对端应上报ReliableRerouting\_TO（Reliable Rerouting Time Out）故障。

---

# 可靠重路由Retry Buffer管理

当可靠重路由功能开启后，在4.8.3.2节Retry Buffer管理的基础上，UBPU应满足如下要求。

Retry Buffer应支持RcvPtr\_Packet控制参数。若DLLDP接收端当前有DLLDP正在接收，RcvPtr\_Packet表示该DLLDP的SOP在对端Retry Buffer中的位置；若DLLDP接收端当前无DLLDP正在接收，RcvPtr\_Packet表示下一个待接收DLLDP的SOP在对端Retry Buffer中的位置。DLLDP接收端维护RcvPtr\_Packet指针，初始值为0，单位为Flit。每正确接收到Flit数量为ReceivedSize的DLLDP或DLLCB，RcvPtr\_Packet增加ReceivedSize。若DLLDP中间插DLLCB，在间插的DLLCB完成接收后，不应更新RcvPtr\_Packet，避免DLLDP后续故障导致RcvPtr\_Packet维护异常。若RcvPtr\_Packet + ReceivedSize >= RETRY\_BUF\_DEPTH+1，则RcvPtr\_Packet = RcvPtr\_Packet + ReceivedSize - RETRY\_BUF\_DEPTH-1，否则RcvPtr\_Packet = RcvPtr\_Packet + ReceivedSize。

由于Retry Buffer以Flit为粒度进行写入或者释放，待接收的DLLDP SOP在对端Retry Buffer中可能被提前释放或覆盖，导致RcvPtr\_Packet指针所在位置并不是DLLDP接收端正在接收包或待接收包的SOP。因此，当可靠重路由功能启用时，数据链路层发送端的Retry Buffer应支持延迟释放，至少预留一个完整DLLDP深度，从而避免Retry Buffer中RcvPtr\_Packet所处位置被提前释放或覆盖。如[图 5-16](#_Toc240324922)所示，当TailPtr所处位置（addr M+1）不是DLLDP的SOP，应预留addr 2到addr M的Retry Buffer空间（即WrPtr指针不能超过addr 2）。当数据链路层发送端设备收到的ACK使得本端Retry Buffer需要释放的位置到达 addr M+N-2位置后，预留的Retry Buffer空间才能释放。

![](../../../figures/zh-cn_image_0000002754346030.png)

**图 5-16** 可靠重路由启用后Retry Buffer预留空间示意图

---

# 基本路由机制

网络层支持使用全长网络地址和简短网络地址进行路由，UB Switch和UB Controller应支持路由处理单元，本规范不约束路由处理单元的具体实现。如下图所示，UB Switch或UB Controller将目的网络地址输入路由处理单元即可得到一组出端口列表、对应的Cost（如有）以及其它厂商自定义信息（如有），可选实现的Cost代表从每个出端口到达目的地的路径权值（Cost值可以通过跳数或带宽表示，或由用户自定义）。UB Controller或UB Switch应根据Routing Type（RT）和多路径选择因子从该一组出端口列表中为数据包选择对应的发送端口，其中多路径选择因子由厂商自定义实现。

![](../../../figures/zh-cn_image_0000002783864979.png)

**图 5-6** 网络层路由机制

RT是上层协议基于通信任务特征（保序要求、网络利用率等）生成并下发给网络层使用的多路径路由选路信息，UB Controller或UB Switch都可以根据RT信息进行负载均衡选路。包头中RT域段定义如下：

**表 5-7**  RT域段定义

当上层协议需要网络层提供保序传输时，应选择逐流负载均衡模式。 当上层协议不需要网络层提供保序传输时，可选择逐包负载均衡模式。UBPU可将负载均衡模式与不同的负载均衡算法（例如，轮询、随机和自适应路由）结合，具体负载均衡算法种类支持要求和实现方式不在本规范中定义。

---

# UB Controller路由

UB Controller（Initiator）在发送事务请求给Target时应为其选择出端口，并基于选择的出端口获取封装网络层包头需要的源网络地址，如下图所示：

![](../../../figures/zh-cn_image_0000002754505916.png)

**图 5-7** UB Controller的路由机制示意图

1. 当事务请求使用Target的Primary CNA作为数据包的目的网络地址时，Target可从其所有端口接收对应的数据包。

2. 当事务请求使用Target的某个Port CNA作为数据包的目的网络地址时，Target可从该端口接收对应的数据包。

3. 事务请求数据包的源网络地址可以使用Initiator对应发送端口的Port CNA或者实现者为优化设计而设定的其它CNA。

4. 事务响应数据包的目的网络地址可使用对应事务请求数据包的源网络地址，使事务响应数据包能够被发送该事务请求数据包的Initiator端口接收。

---

# UB Switch路由

一个UB Switch可以只配置一个网络地址用于管理和控制。

UB Switch可以从所有端口上接收并捕获目的网络地址是自己的数据包。

---

# 概述

![](../figures/zh-cn_image_0000002783944807.png)

**图 5-1** 网络层概览

如上图所示，网络层位于数据链路层之上，为传输层和事务层提供服务，主要特性如下：

1. 网络地址管理：网络地址支持标准IP地址格式和简短网络地址格式，满足上层协议对兼容性和效率的不同要求，支持动态管理或静态配置方式管理UB Domain内的网络地址。

2. 路由和多路径负载均衡：为上层协议提供UB Domain内和跨UB Domain的路由服务，支持端到端的多路径通信能力，提供逐包和逐流两种负载均衡模式，支持由上层协议指定业务流的工作模式，充分提升多路径网络的利用率。

3. 服务质量：基于SL-VL映射及VL间调度为上层协议提供差分服务。

4. 拥塞标记：支持多种拥塞标记模式。

5. 网络隔离：支持IP网络接口设备间的通信隔离功能。

6. 死锁避免：支持基于路由、VL主动切换、超时丢包等机制的组合实现死锁避免和解除。

7. ICRC：覆盖数据包中不可被改变的域段，保障端到端数据的完整性。

8. 可靠重路由：支持在链路故障时通过备用路径保证数据包可靠传输。
