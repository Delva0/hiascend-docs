# 配置管理模型

![](../../figures/zh-cn_image_0000002783944877.png)

**图 10-2** 配置管理模型结构示意图

UB Controller和UB Switch采用相同的模型结构。如上图所示，UB Controller和UB Switch均由Entity和Port组成，应包含至少一个Entity以及至少一个Port。Port可以是physical Port或virtual Port（vPort），由一个模型结构内的所有Entity共享使用。

1. 一个模型结构包含的多个Entity应从0开始递增编号，且必须连续编号。若包含了N≤65536个Entity，则Entity编号为Entity 0, Entity 1, … ,Entity N-1，应至少包含Entity 0。

2. 一个模型结构包含的多个Port应从0开始递增编号，且必须连续编号。若包含了M≤16384个Port，则Port编号为Port 0, Port 1, … , Port M-1，应至少包含Port 0。

Entity是UB Controller和UB Switch分配其自身资源的基本单元，具有配置空间和资源空间，用于存储配置信息和设备信息。Entity 0额外承担网络层、数据链路层、物理层等公共资源和其它Entity的配置管理功能。Entity的配置空间与资源空间整体视图如下图所示：

![](../../figures/zh-cn_image_0000002754346094.png)

**图 10-3** Entity配置空间与资源空间

1. 每个Entity都有CFG0和CFG1空间，仅Entity 0配置空间中存在CFG0\_PORT\_BASIC、CFG0\_PORT\_CAP和CFG0\_ROUTE\_TABLE。

2. 每个Entity的资源空间（如有）最多可分成三段。

在生产阶段，每个Entity都应被赋予一个GUID，一个模型结构中的多个Entity可以声明不同的功能或服务，使用Class Code编码描述。每个Entity在被使用前都应被分配一个EID，用于标识该Entity的通信对象身份。

---

# 协议组件

![](../../figures/zh-cn_image_0000002754505984.png)

**图 10-1** UB Domain示意图

如上图所示，一个UB Domain的范围可以对应于物理世界中的一个超节点或一台服务器，包含若干个支持不同功能或服务的UBPU。在UB Domain内，支持使用任意拓扑连接UBPU，允许系统资源进行任意组合。

UB Controller和UB Switch是实现UB协议栈的不同组件，分别位于系统中不同的拓扑位置，UB Controller位于叶子节点位置。UB Switch提供路由服务，负责互连UB Controller，可通过级联方式连接更多的UB Controller。UB Controller可为本UBPU提供远端内存访问和消息通信等服务，并负责声明本UBPU可对外提供的功能或服务，使其可被其它UBPU调用；UBPU可通过其本地UB Controller提供的接口调用其它UBPU对外提供的功能或服务。

一个UBPU内可具有多个UB Controller，也可具有多个UB Switch，在具体实现中，UBPU可按需包含不同数量的UB Controller和UB Switch，可通过UB Controller或UB Switch的端口连接其它UBPU，本规范不做约束。

UBFM是UB Domain的管理者，可通过管理命令发现并管理本Domain内的资源，并动态处理系统运行过程中产生的事件。

1. 一个大型UB Domain中可部署多个UBFM实例，一个UBFM实例可只负责UB Domain部分范围的管理，该部分范围可称之为Sub Domain；多个UBFM实例应协同承担UBFM职责，具体的协同实现方式不在本规范定义。

2. UBFM实例的部署应保证可信和可靠性，具体的实现方式不在本规范定义。

3. 在服务器内，UBFM职责可由主机系统软件承担。

UB Controller应按需支持如下能力：

1. 接受UBFM的管理，响应管理命令；
2. 同步或异步的远端内存访问、消息通信等服务；
3. 网络层路由机制；
4. 资源池化，如内存资源池、Entity资源池等；
5. 访问隔离；
6. 复位；
7. 错误处理；
8. 中断；
9. 虚拟化；
10. 其它厂商自定义功能；

UB Switch应按需支持如下能力：

1. 接受UBFM的管理，响应管理命令；

2. 网络层路由机制；

3. 访问隔离；

4. 复位；

5. 错误处理；

6. 上报中断；

7. 其它厂商自定义功能；

---

# 资源管理模型

![](../../figures/zh-cn_image_0000002783865047.png)

**图 10-4** 资源管理模型结构示意图

如上图所示，从通信资源管理维度，UBPU应指定从Entity 0开始连续的若干个Entity承担Management UB Entity（MUE）功能，具体数量由实现决定。

MUE为其所属UBPU内的其它Entity提供TP Channel等共享资源，并负责提供共享资源的管理接口；UBPU内的其它Entity可以使用由对应的MUE提供的共享资源，自身不具有对共享资源的管理权限。在虚拟化场景，Entity可直通给虚机使用，MUE可用于向对应的多个Entity提供Jetty上下文等资源的资源托管服务，从而减少虚机的攻击面。

---

# 通信控制

![](../../figures/zh-cn_image_0000002783944887.png)

**图 10-58** 标准传输模式通信控制参考流程

系统管理员可按需开启UBPU间的通信控制，如上图所示，在使用标准传输模式时，UBPU a和b在需要通信时，先向UBFM发起申请，UBFM根据系统管理员预置的策略判断UBPU a和b之间是否可以通信，若允许通信，UBFM分别向UBPU a和b进行授权。UBPU a和b进行TP Channel协商，协商完成后上报UBFM，UBFM分别激活UBPU a和b对应的TP Channel。TP Channel被激活后UBPU a和b可以开始通信。

在使用CTP模式和TP Bypass模式时，UBFM可以通过控制UB Controller路由表的表项配置实现UBPU间的通信控制，仅在允许通信时下发对应的路由表项。

---

# 访问权限控制

配置空间是Entity开放给UBFM和具有其使用权的UBPU的配置管理接口，存储设备的能力、状态、配置等信息。具有Entity使用权的UBPU拥有其部分管理权限，简称为User。UBFM与User的管理权限不同，说明如下：

1. CFG0：UBFM具有读写权限，User仅具有读权限，不具有写权限。
   1. 管理消息的NTH.Mgmt为1，表示该管理命令由UBFM发出，具有读写权限。
   2. 管理消息的NTH.Mgmt为0，表示该管理命令由User发出。管理消息的UPI匹配Entity的UPI时，具有读权限，不具有写权限。管理消息的UPI与Entity的UPI不匹配时，则为非法命令。

2. CFG1：UBFM具有读写权限，User具有读写权限。
   1. 管理消息的NTH.Mgmt为1，表示该管理命令由UBFM发出，具有读写权限。
   2. 管理消息的NTH.Mgmt为0，表示该管理命令由User发出。管理消息的UPI匹配Entity的UPI时，具有读写权限。管理消息的UPI与Entity的UPI不匹配时，则为非法命令。

---

# 访问机制

系统软件可通过本地UB Controller（如总线控制器，见C.3.2节）发送配置空间访问请求消息，远端UB Controller和UB Switch解析并执行配置管理命令，返回响应消息。本地UB Controller将接收到的响应消息上送给系统软件处理。

如下图所示，系统软件访问配置空间时可并发多个访问请求，每个请求消息和响应消息通过MSN一一对应,即系统软件收到响应消息后，通过MSN来匹配对应的访问请求。

![](../../../figures/zh-cn_image_0000002754346100.png)

**图 10-16** 配置空间访问机制示意图

---

# 配置空间寄存器属性

**表 10-7**  配置空间寄存器属性定义

访问配置空间中未定义的寄存器或寄存器域段时，统一按如下规则处理：

1. 写操作不生效，返回命令执行成功响应；

2. 读操作返回命令执行成功响应，返回数据为全0；

---

# 配置空间结构

![](../../../figures/zh-cn_image_0000002783865053.png)

**图 10-17** 配置空间Slice结构示意图

本规范将配置空间分为若干片区间，每片区间称为Slice，存在强相关性的寄存器被定义在同一个Slice内。如上图所示，Slice由Header和Body组成，Header定义版本号和该Slice实际占用的地址空间，Body内排布该Slice的寄存器，Offset Address的单位为4 Bytes。Slice的地址空间为1 KB或1 GB，ROUTE TABLE Slice的地址空间为1 GB，其余Slice的地址空间固定为1 KB。

**表 10-5**  Slice Header寄存器定义

访问Slice中未定义的地址空间时，即访问偏移地址位于\[X,0xFF]或\[X,0xFFF\_FFFF]范围内的地址空间，返回全0值，其中X为Slice Used Size寄存器的值。

**表 10-6**  配置空间Slice的地址空间定义

Start Address和End Address的单位为4字节。

CFG0\_BASIC中CFG0\_CAP Bitmap寄存器指示哪些CFG0 CAP存在。

CFG1\_BASIC中CFG1\_CAP Bitmap寄存器指示哪些CFG1 CAP存在。

CFG0\_PORT\_BASIC中PORT\_CAP Bitmap寄存器指示哪些PORT CAP存在。

CFG0\_BASIC中Route Table Supported寄存器指示CFG0\_ROUTE\_TABLE是否存在。

以上Slice中的具体寄存器列表见10.4.1.4节。

---

# 链路邻居通告

链路邻居通告用于一条UB链路连接的两个UBPU在建链后通过链路层Param\_Exchg Block交换邻居信息，包括：

1. Port Index寄存器值
2. Entity 0的GUID

链路邻居通告功能支持由系统管理员根据枚举范围配置开启或关闭，UBPU接收到链路邻居通告后，将其携带的Port Index和GUID存储到Neighbor Port Info寄存器组中。Neighbor Port Info寄存器信息在端口Link Up后才有效，端口Link Down后UBPU应自行清空Neighbor Port Info寄存器信息，防止邻居节点动态上下线行为导致软件读取到错误的信息。

链路邻居通告使用的Param\_Exchg Block包含Flit0~Flit4共5个Flit，格式如下：

Flit0.PARAMETER\_EXCHANGE\_DATA.Byte0-Byte3={RSVD\[15:0],port\_idx\[15:0]}

Flit1.PARAMETER\_EXCHANGE\_DATA.Byte0-Byte3={GUID\[31:0]}

Flit2.PARAMETER\_EXCHANGE\_DATA.Byte0-Byte3={GUID\[63:32]}

Flit3.PARAMETER\_EXCHANGE\_DATA.Byte0-Byte3={GUID\[95:64]}

Flit4.PARAMETER\_EXCHANGE\_DATA.Byte0-Byte3={GUID\[127:96]}

---

# Configuration Message

配置消息用于配置空间寄存器读写，配置请求消息和配置响应消息由MGMTETAH.Rsp域段指示，承载不同的PDU格式，每个Message仅支持承载一个Request或Response操作。

**图 10-38** 配置请求消息PDU格式

配置请求消息PDU如上表所示，各域段定义如下：

1. Byte\_En：指示是否启用本次写操作byte，域段长度为4 bits，分别对应4 Bytes数据的指示启用位。
   * 1：启用对应byte写操作；
   * 0：不启用对应byte写操作；

2. Entity\_idx：Entity编号，域段长度为16 bits；

3. Request Address：请求地址，域段长度4 Bytes, 单位为4 Bytes;

4. Data：配置数据，域段长度为4 Bytes。

   **图 10-39** 配置响应消息PDU格式

配置响应消息PDU如上表所示，各域段定义如下：

Data：配置读响应返回数据，域段长度为4 Bytes。

---

# Device Security Management Message

1. Device Authentication Interaction

   设备认证交互消息的PDU格式遵守SPDM协议（DMTF DSP0274）。

2. Token Check Configuration

   Token校验配置用于启用或关闭设备端对资源空间访问请求的Token校验，设备端默认处于关闭状态。配置请求消息PDU固定为4 Bytes，启用命令的响应消息PDU长度为8 Bytes，关闭命令的响应消息不携带PDU。

   **图 10-47** Token校验配置请求消息PDU格式

   Token校验配置请求消息PDU如上表所示，各域段定义如下：

   Check\_En：是否启用Token校验，域段长度为1 bit；0：关闭；1：启用。

**图 10-48** Token校验配置响应消息PDU格式

Token校验配置响应消息PDU如上表所示，各域段定义如下：

1. TokenID：访问资源空间应携带的TokenID，域段长度为20 bits;
2. TokenValue：访问资源空间携带的TokenValue，域段长度为32 bits;

---

# Entity Information Exchange Message

1. Resource Space Information Exchange

   资源空间信息交互消息用于加速资源空间配置寄存器组的读写。资源空间信息交互请求消息PDU长度根据Opcode类型而定，当Opcode为0时，长度为4 Bytes；当Opcode为1时，长度为28 Bytes。响应消息PDU同样是变长的，当请求的Opcode为0时，长度为36 Bytes；当请求的Opcode为1时，长度为0。

   **图 10-42** Resource Space Information Exchange请求消息PDU格式

   Resource Space Information Exchange请求消息PDU如上表所示，各域段定义如下：

   1. Opcode：操作码：
      * 0：获取资源空间信息；
      * 1：配置资源空间信息；

   2. ERS0\_SA：资源空间0的起始地址，域段长度为8 Bytes；

   3. ERS1\_SA：资源空间1的起始地址，域段长度为8 Bytes；

   4. ERS2\_SA：资源空间2的起始地址，域段长度为8 Bytes；

   **图 10-43** Resource Space Information Exchange响应消息PDU格式

   Resource Space Information Exchange响应消息PDU如上表所示，各域段定义如下：

   1. ERS0\_SS：资源空间0的大小，域段长度为4 Bytes，单位为SYS\_PGS；若不存在RS0，则该域段值为0；
   2. ERS1\_SS：资源空间1的大小，域段长度为4 Bytes，单位为SYS\_PGS；若不存在RS1，则该域段值为0；
   3. ERS2\_SS：资源空间2的大小，域段长度为4 Bytes，单位为SYS\_PGS；若不存在RS2，则该域段值为0；
   4. ERS0\_SA：资源空间0的起始地址，域段长度为8 Bytes；
   5. ERS1\_SA：资源空间1的起始地址，域段长度为8 Bytes；
   6. ERS2\_SA：资源空间2的起始地址，域段长度为8 Bytes；

2. Obtaining Entity Information

   **图 10-44** Entity信息获取响应消息PDU格式

   Entity信息获取请求消息不携带PDU，Entity信息获取响应消息PDU如上表所示，各域段定义如下：

   1. Entity nums：Entity总数，域段长度为2 Bytes；
   2. MUE nums：MUE数量，域段长度为2 Bytes；
   3. MUE\[i]'s start UE idx：第i个MUE拥有的UE起始索引；若该域段值等于i，表示未绑定UE到该MUE上，域段长度为2 Bytes；
   4. MUE\[i]'s end UE idx：第i个MUE拥有的UE终止索引；若该域段值等于i，表示未绑定UE到该MUE上，域段长度为2 Bytes。

3. Link Neighbor Query

   链路邻居查询允许UBFM查询目的节点的指定端口集合的邻居，响应消息PDU携带一个或多个拓扑查询响应的Port\_info TLV，支持实现增量枚举等功能。

   **图 10-45** 链路邻居查询请求消息PDU格式

   链路邻居查询请求消息PDU如上表所示，各域段定义如下：

   1. D（Discrete）：指示查询模式，域段长度为1 bit;
      * 0：针对连续端口号的批量查询，Port\_idx0表示起始端口号，Port\_idx1表示结束端口号；
      * 1：针对离散端口号的批量查询，Port\_idx0、Port\_idx1、Port\_idx2、…分别对应要查询的端口号。

   2. Port\_num：本请求要查询的端口数量，域段长度为1 Byte，UBFM应确保响应消息的大小不超过一个管理消息的承载能力。

   3. Port\_idx：要查询的端口号，域段长度为2 Bytes。

   **图 10-46** 链路邻居查询响应消息PDU格式

链路邻居查询响应消息PDU如上表所示，各域段定义如下：

Port\_info TLVs：响应消息返回的一个或多个TLV，格式定义见10.4.3.2.3节拓扑查询。

---

# Error Message

Error Message用于上报C类错误事件给UBFM，Correctable Error event、Non-Fatal Uncorrectable Error event、Fatal Uncorrectable Error event的PDU格式均相同。

**图 10-35** Error Message PDU格式

Error Message PDU格式如上表所示，各域段定义如下：

1. SCNA：故障发生节点的网络地址，域段长度为24 bits；
2. Port\_idx：发生故障的端口索引，EL=0时有效，域段长度为16 bits；
3. EL：Error Level，域段长度为1 bit，0代表Port级错误；1代表设备级错误；

---

# Link Change Message

1. Link Up/Down Message

   Link Change Message用于上报端口Link状态变化事件给UBFM，触发UBFM处理设备动态上下线、链路故障切换和回切。Link Up event、Link Down event的PDU格式相同。

   **图 10-36** Link Change Message PDU格式

   Link Change Message PDU格式如上表所示，各域段定义如下：

   1. SCNA：发生Link状态变化的端口的网络地址，不存在端口网络地址配置时上报UB Controller或UB Switch的网络地址，域段长度为24 bits；
   2. Port\_idx：发生Link状态变化的端口索引，域段长度为16 bits；

2. Hot-plug Message

   Hot-plug Message用于上报槽位工作状态，包含按键事件和在位状态变化事件。按键事件和在位状态变化事件的PDU格式相同。

   **图 10-37** Hot-plug Message PDU格式

Hot-plug Message PDU如上表所示，各域段定义如下：

Slot\_idx：上报事件的槽位编号索引，域段长度为16 bits。

---

# Management Extended TAH（MGMTETAH）

**表 10-10**  MGMTETAH格式

MGMTETAH格式如上表所示，各域段定义如下：

1. Sub Code：配置管理命令子码；

2. Code：配置管理命令码；

3. Rsp：命令请求消息或命令响应消息；
   1. 0：Request；
   2. 1：Response；

4. Status：命令请求的完成状态，Rsp为1时有效，该域段值为错误码，错误码定义见10.4.3.1节；

5. PDU Length：命令消息携带PDU的长度，单位Byte，范围支持0-1024。

   **表 10-11**  MGMTETAH Code and Sub Code编码

---

# Pooled Resource Management Message

1. Entity Registration

   Entity注册用于UBFM为User分配池化Entity资源，Entity注册请求消息PDU长度固定为92 Bytes，响应消息不携带PDU。

   **图 10-49** Entity注册请求PDU格式

   Entity注册请求消息PDU如上表所示，各域段定义如下：

   1. Entity\_idx：注册给User使用的Entity索引，域段长度为16 bits;
   2. UPI：注册给User使用的Entity的UPI，域段长度为15 bits;
   3. EID：注册给User使用的Entity EID，域段长度为128 bits;
   4. GUID：注册给User使用的Entity的GUID，域段长度为128 bits;
   5. CNA：注册给User使用的Entity的CNA，域段长度为24 bits;
   6. UEID：User的EID，域段长度为128 bits;
   7. ERS0\_SS：资源空间0的地址空间大小，域段长度为32 bits，单位为SYS\_PGS; 若不存在RS0，则该域段值为0；
   8. ERS0\_SA：资源空间0起始地址，域段长度为64 bits;
   9. ERS1\_SS：资源空间1的地址空间大小，域段长度为32 bits，单位为SYS\_PGS; 若不存在RS1，则该域段值为0；
   10. ERS1\_SA：资源空间1起始地址，域段长度为64 bits;
   11. ERS2\_SS：资源空间2的地址空间大小，域段长度为32 bits，单位为SYS\_PGS; 若不存在RS2，则该域段值为0；
   12. ERS2\_SA：资源空间2起始地址，域段长度为64 bits;

2. Entity Deregistration

   Entity注销用于UBFM从User回收已分配的Entity资源，Entity注销请求消息PDU长度固定为20 Bytes，响应消息不携带PDU。

   **图 10-50** Entity注销请求消息PDU格式

   Entity注销请求消息PDU如上表所示，各域段定义如下：

   1. EID：已分配的Entity EID，域段长度为128 bits；
   2. Reason：注销的原因，域段长度为8 bits；
      * 0x00：正常注销
      * 0x01：设备发生异常错误
      * 0x02：设备link异常
      * 0x03-0xFF：保留

3. Bus Instance Create

   Bus Instance创建命令用于为虚机创建总线入口，Bus Instance创建请求消息PDU固定为36 Bytes，响应消息不携带PDU。

   **图 10-51** Bus Instance创建请求消息PDU格式

   Bus Instance创建请求消息PDU如上表所示，各域段定义如下：

   1. GUID：Bus Instance的GUID，域段长度为128 bits;
   2. EID：Bus Instance的EID，域段长度为128 bits;
   3. UPI：Bus Instance的UPI，域段长度为15 bits;
      注：若UBPU存在多个总线控制器，使用该命令创建的总线控制器虚拟实例会在UBPU所有的总线控制器上生效。

4. Bus Instance Destroy

   Bus Instance销毁命令用于销毁虚机的总线入口，Bus Instance销毁请求消息PDU固定为16 Bytes，响应消息不携带PDU。

   **图 10-52** Bus Instance销毁请求消息PDU格式

   Bus Instance销毁请求消息PDU如上表所示，各域段定义如下：

   GUID：Bus Instance的GUID，域段长度为128 bits;

5. Configuration Completion Notification

   配置完成通知用于通知UBPU其总线控制器配置已完成，UB总线驱动可以开始为上层提供服务。请求消息携带36-Byte PDU；响应消息不携带PDU。

   **图 10-53** Configuration Completion Notification请求消息PDU格式

   配置完成通知请求消息PDU如上表所示，各域段定义如下：

   1. GUID：总线控制器虚拟实例的GUID，域段长度为128 bits；F为1时有效；
   2. EID：总线控制器虚拟实例的EID，域段长度为128 bits; F为1时有效；
   3. F：指示是否创建总线控制器虚拟实例给UBPU使用；0：不创建；1：创建。
      注：若UBPU存在多个总线控制器，使用该命令创建的总线控制器虚拟实例会在UBPU所有的总线控制器上生效。在创建总线控制器虚拟实例时，应取总线控制器自身的UPI配置给总线控制器虚拟实例。

6. Port Reset Notification

   端口复位通知用于UBFM通知UBPU执行总线控制器端口的复位操作，包括端口复位准备和端口复位完成。UBPU收到复位准备通知后，应执行复位前的准备工作，包括对共享总线控制器端口的其它控制器进行断流处理等。请求消息PDU长度固定为4 Bytes，响应消息不携带PDU。

   **图 10-54** Port Reset Notification请求消息PDU格式

端口复位通知请求消息PDU如上表所示，各域段定义如下：

1. T：端口复位通知类型，域段长度为1 bit；0：端口复位准备；1：端口复位完成；
2. Port\_idx：域段长度为16 bits，进行复位操作的端口编号。

---

# Vendor Defined Message

1. MCTP Over UB

   MCTP消息（DMTF DSP0236）作为配置管理消息的PDU在UB链路上传输，MCTP消息不做任何修改。

2. VDM for UB Spec

   VDM for UB Spec由本规范预留，PDU格式如下：

   **图 10-40** VDM for UB Spec PDU格式

3. VDM for Vendor

   VDM for Vendor由厂商自定义，PDU格式如下：

   **图 10-41** Error Message PDU格式

VDM for Vendor PDU格式

前8 Bytes域段来自GUID，用于校验。

---

# 配置CNA

1. 配置CNA请求

   **图 10-31** 配置CNA请求Scan PDU格式

   配置CNA命令用于UBFM下发CNA地址配置，配置CNA请求Scan PDU格式由上表所示，长度应4字节对齐：

   1. CMD: 1。
   2. Opcode：操作码，长度为8 bits

   * 2：配置Primary CNA；
   * 3：配置Port CNA；
   * 4：配置Primary CNA，且同时配置所有端口的Port CNA同Primary CNA；
   * Others：保留。

   3. Length：指示该消息携带的PDU长度，单位是4字节。
   4. MSGQ\_ID：发送该命令请求的消息队列号。
   5. MSN：本消息的序号，该序号是单调递增的序列号，用于UBFM识别其发起的并发消息。
   6. GUID：目的节点的GUID。
   7. Port\_idx：端口索引，Opcode=3时有效；

2. 配置CNA响应

   **图 10-32** 配置CNA响应Scan PDU格式

   目的节点收到配置CNA请求后完成地址配置，向UBFM返回配置响应。配置CNA响应Scan PDU格式由上表所示：

   1. CMD：1。
   2. Opcode：操作码，0：配置完成确认。
   3. Status：完成状态，0：成功；1~255：失败，值标识错误码，错误码定义见10.4.3.1节。
   4. Length：指示该消息携带的PDU长度，单位是4字节。
   5. MSGQ\_ID：返回配置CNA请求携带的MSGQ\_ID。
   6. MSN：返回配置CNA请求携带的MSN。
   7. GUID：本节点的GUID。

---

# 查询CNA

1. 查询CNA请求

   **图 10-33** 查询CNA请求Scan PDU格式

   查询CNA命令用于UBFM查询网络地址配置，查询CNA请求Scan PDU格式由上表所示：

   1. CMD: 2。

   2. Opcode：操作码
      * 2：查询Primary CNA；
      * 3：查询Port CNA；
      * Others：保留。

   3. Length：指示该消息携带的PDU长度，单位是4字节。

   4. MSGQ\_ID：发送该命令请求的消息队列号。

   5. MSN：本消息的序号，该序号是单调递增的序列号，用于UBFM识别其发起的并发消息。

   6. GUID：目的节点的GUID。

   7. Port\_idx：端口索引，opcode=3时有效

2. 查询CNA响应

   **图 10-34** 查询CNA响应Scan PDU格式

   查询CNA响应Scan PDU格式由上表所示：

   1. CMD：2。
   2. Opcode：操作码， 0：查询响应。
   3. Length：指示该消息携带的PDU长度，单位是4字节。
   4. MSGQ\_ID：返回查询CNA请求携带的MSGQ\_ID。
   5. MSN：返回查询CNA请求携带的MSN。
   6. GUID：本节点的GUID。
   7. Status：完成状态，0：成功；1~255：失败，值标识错误码，错误码定义见10.4.3.1节。

---

# Scan Header

UBFM在发起枚举时，UB Controller和UB Switch还未被配置CNA，枚举消息不具备通过路由转发直达的能力。枚举管理消息采用源路由进行转发，Scan Header作为枚举管理消息的源路由扩展网络头，格式如下：

**图 10-22** Scan Header格式

UB Controller和UB Switch收到枚举管理消息后，根据Scan Header的指示进行转发或响应，各域段定义如下：

1. R：长度为1 bit，指示Scan Header是否携带Return path，1：携带；0：未携带。

   注：请求消息总是携带Return path，响应消息总是不携带Return path。目的节点采用请求消息中的Return Path作为回复响应消息的Forward Path。

2. Type：长度为4 bits，指示Forward Path和Return Path的出端口域段位宽。
   1. 0：位宽为4 bits；
   2. 1：位宽为8 bits；
   3. 2：位宽为16 bits；
   4. 3~15：预留。

3. Hops：长度为8 bits，指示Forward Path和Return Path包含的跳数，Forward和Return Path的跳数相同。当Hops为0时表示Scan Header未携带Forward Path信息，可用于UBFM查找本节点的设备信息；当Hops大于0时表示Scan Header携带Forward Path信息。

4. Step：长度为8 bits，指示当前节点转发枚举管理消息的出端口在Forward Path出端口列表中的位置。Step初始值为0，从接收端口上收到枚举管理消息后首先将step加1；当Step与Hops相等时则表示已到达目的节点，当Step小于Hops时则表示需继续转发；

5. Forward Path：指示Forward方向转发路径的出端口列表，出端口域段的位宽由Type决定，Forward Path有效长度为Hops\*出端口域段位宽，Forward Path总长度4 Bytes对齐，不足4 Bytes则用Padding补齐。将Forward Path看作一个数组，当前节点的出端口由Forward Path\[Step]决定。

6. Return Path：指示目的端回复响应消息时的反向出端口列表，每个出端口的位宽由Type决定，Return Path有效长度为Hops\*出端口域段位宽，Return Path总长度4 Bytes对齐，不足4 Bytes则用Padding补齐。

---

# Scan PDU

Scan PDU承载枚举管理命令，首DW定义如下：

**图 10-23** Scan PDU首DW格式

Scan PDU的前2个字节为命令头，用以识别不同的管理命令。

1. Version：长度为8 bits，版本号，当前版本号为1

2. CMD: 长度为8 bits，管理命令字，支持用户在自定义编码区定制命令

   **表 10-8**  管理命令字

---

# 拓扑查询

1. 拓扑查询请求

   **图 10-24** 拓扑查询请求Scan PDU格式

   UBFM发送拓扑查询请求，拓扑查询请求Scan PDU格式由上表所示：

   1. Version：值为1;
   2. CMD: 值为0;
   3. Opcode：长度为8 bits，操作码，值为1：拓扑查询请求。
   4. Slice\_ID：长度为8 bits，本次拓扑查询请求所请求的设备信息分片ID，Slice\_ID从0开始编码。
   5. MSGQ\_ID：长度为8 bits，发送该命令请求的消息队列号，由本地UB Controller为该域段赋值。
   6. Length：域段长度为8 bits，指示该消息携带的PDU长度，单位是4字节。
   7. MSN：长度为16 bits，本消息的序号，该序号是单调递增的序列号，用于UBFM识别其发起的并发消息。
   8. GUID：长度为128 bits，目的节点的GUID。

2. 拓扑查询响应

   **图 10-25** 拓扑查询响应Scan PDU格式

   1. Version：值为1;
   2. CMD：0;
   3. Opcode：长度为8 bits，操作码，0：拓扑查询响应。
   4. Status：长度为8 bits，完成状态，0：成功；1~255：失败，值标识错误码，错误码定义见10.4.3.1节。
   5. MSGQ\_ID：长度为8 bits，返回拓扑查询请求携带的MSGQ\_ID。
   6. Length：长度为8 bits，指示该消息携带的PDU长度，单位是4字节。
   7. MSN：长度为16 bits，返回拓扑查询请求携带的MSN。
   8. GUID：长度为128 bits，本节点的GUID。
   9. Resp\_content：拓扑查询响应的具体内容由多个连续TLV组成，TLV结构如下：

   **图 10-26** 拓扑查询响应的TLV结构

* Type：TLV信息类型（详细定义见下述列表），决定Value域段如何解析。
* Length：该TLV的总长度，单位是字节，Length要求是4的整数倍。
* Value：该TLV携带的信息。

  **表 10-9**  拓扑查询响应的TLV类型

目的节点可以根据需要选择响应消息中携带的TLV类型和数量，下述为响应消息各类型TLV的详细定义：

**图 10-27** 分片信息

若设备信息总量大于一个拓扑查询响应消息的承载能力时，目的节点应将信息划分为固定的分片，并根据UBFM的查询请求返回指定分片的内容。

* Total\_slice：长度为8 bits，设备信息分片的总数。

* Slice\_ID：长度为8 bits，本次拓扑查询响应返回的设备信息分片ID。

  **图 10-28** 端口数量信息

* Total\_num\_ports：长度为16 bits，目的节点的端口总数。

* Num\_port\_TLV：长度为16 bits，本拓扑查询响应携带的端口信息TLV的数量。

  **图 10-29** 端口信息

* T：长度为1 bit，端口类型，0：Port；1：vPort；

* W：长度为1 bit，端口的work mode标记，0：Exclusive work mode，表示总线控制器独占使用该端口；1：shared work mode，表示总线控制器和其他集成控制器共享使用该端口。

* B：长度为1 bit，本地端口是否为boundary端口，0：Non-boundary；1：Boundary。

* S：长度为1 bit，端口link状态，1代表up，0代表down；

* Local\_port\_idx：长度为16 bits，本地端口号；

* Remote\_port\_idx：长度为16 bits，对端端口号。当S为1时有效。

* Remote\_GUID：长度为128 bits，邻居节点Entity 0的GUID。当S为1时有效。

  **图 10-30** 设备能力和配置信息

* Sup\_MTU：长度为3 bits，支持的最大传输层MTU。

* MTU：长度为3 bits，配置的传输层MTU大小。

* DA：device authentication，长度为1 bit，是否支持认证能力，0：不支持；1：支持。

* Class Code：Entity 0的配置空间1中Class Code信息

---

# 管理消息

管理命令用于UB Controller和UB Switch的发现和管理，包括链路邻居通告、枚举管理和配置管理，其中配置管理包括管理命令下发和事件上报。管理命令在UB链路上使用管理消息承载。

枚举管理消息格式如下：

**图 10-20** 枚举管理消息格式

1. LPH.CFG = 6；
2. NTH.Mgmt：UBFM发起的命令该域段值为1；
3. NTH.SCNA：未分配CNA时，该域段为0;
4. NTH.DCNA：未分配CNA时，该域段为0;
5. NTH.NLP = 3'b001；
6. UPIH：16-bit UPI包头，低15 bits为UPI值，UBFM发起的命令该域段值为0x7FFF，0x7FFF为协议保留给UBFM管理使用；
7. Padding：该域段长度2 Bytes，填充为0；
8. Scan Header：详见10.4.3.2节枚举管理；
9. Scan PDU：详见10.4.3.2节枚举管理；
10. ICRC：系统管理员可在上电启动配置中指定是否启用ICRC保护；
11. 枚举管理消息的Scan Header和Scan PDU的总长度≤1024 Bytes，一个枚举管理消息只能承载在一个数据包内。
12. 枚举管理消息没有TAACK确认，不能保证传输的可靠性，由管理软件负责可靠性处理。

配置管理消息格式如下：

**图 10-21** 配置管理消息格式

1. LPH.CFG = 6；
2. NTH.Mgmt：UBFM发起的命令该域段值为1；
3. NTH.DCNA：下发管理命令时为目标管理对象的地址；事件上报时为UBFM或User的地址。
4. NTH.SCNA：下发管理命令时为UBFM或User的地址；事件上报时为产生该事件的节点地址。
5. NTH. NLP = 0；
6. UPIH：16-bit UPI包头，低15 bits为UPI值，UBFM发起的命令该域段值为0x7FFF;User发起的配置管理消息该域段值为User对应的UPI值。
7. BTAH.Opcode = 0x10；
8. 配置管理消息的PDU长度≤1024 Bytes，一个配置管理消息只能承载在一个数据包内；
9. 配置管理消息没有TAACK确认，不能保证传输的可靠性，由管理软件负责可靠性处理。

枚举和配置管理命令响应的错误码定义如下：

1. 0x00: 正常完成；
2. 0x01：管理越权；
3. 0x02：管理目标不存在；
4. 0x03：消息码错误;
5. 0x04：消息长度错误；
6. 0x05~0x1F：保留；
7. 0x20：资源不足；
8. 0x21：权限不足；
9. 0x22: 地址错误；
10. 0x23: 忙碌；
11. 0x24: 对象已存在；
12. 0x25: 对象不存在；
13. 0x26: 参数非法；
14. 0x27: 执行错误；
15. 0x28~0xFE: 保留；
16. 0xFF：未知错误。

---

# 注销流程

注销流程如下图所示:

1. UBFM向User发送Entity注销命令，通知User注销已分配的Entity。
2. User注销设备资源，停止访问远端设备，销毁在OS中创建的设备。
3. User注销完成后响应UBFM的Entity注销命令。
   1. UBFM对注销的Entity进行Entity级复位，回收Entity资源。

![](../../../figures/zh-cn_image_0000002754505994.png)

**图 10-57** 注销流程示意图

此过程中，UBFM应支持：

发送Entity Deregistration命令到User后，应等待User的响应，确认注销完成后再回收对应的Entity资源。如果一段时间（由UBFM软件具体实现决定）内未收到User的响应，则认为注销失败，强制回收对应的Entity资源。

此过程中，User应支持：

1. User在收到UBFM的注销命令后，应记录本次注销行为，每个注销命令仅允许返回一次响应。

2. User在注销Entity时，首先注销在OS中为Entity分配的资源，确保User以及其授权的其它UBPU不会再访问该Entity。

---

# 管理角色

UB Domain内所有Entity声明的功能或服务组成了一个可共享的资源池，Entity资源的管理者和使用者可以分离，UBPU既是资源的提供者，也是资源的使用者。UBFM是池化资源的管理者，将Entity动态分配给UBPU使用。因Entity 0承担了UB Controller的公共配置管理职责，其不应被分配给不可信的UBPU使用。

![](../../../figures/zh-cn_image_0000002754346104.png)

**图 10-55** 池化Entity管理示意图

---

# 注册流程

UBFM负责发现池化资源并纳入管理，包括配置网络地址和路由等。注册流程如下图所示:

1. UBFM配置Entity的EID、UPI和UEID。
2. UBFM向User发送Entity注册命令，将步骤1中配置的Entity分配给User使用。
3. User的UB总线驱动根据注册命令将Entity注册到OS中的UB总线后，并向UBFM返回命令响应。
4. 注册成功后，User在OS中创建设备，并加载设备驱动，开始使用设备功能。

![](../../../figures/zh-cn_image_0000002783865055.png)

**图 10-56** 注册流程示意图

此过程中，UBFM应支持：

发送Entity Registration命令到User后，应等待User的响应，确认注册完成。如果一段时间（由UBFM软件具体实现决定）内未收到User的响应，则认为注册失败，回收Entity资源。

此过程中，User应支持：

1. 读取指定Entity的设备信息，确认Entity可用。

2. User在收到UBFM的注册命令后，应记录本次注册行为，每个注册命令仅允许返回一次响应。

3. User支持基于其本地UB Controller（可以是总线控制器、网络控制器等）调用远端设备功能。

---

# 替换流程

当分配给User的某个Entity发生不可恢复错误后，UBFM可重新选择一个Entity，并将故障Entity的基本配置迁移到新的Entity上，再将该Entity注册给User，用于替换故障Entity。User侧远端设备替换的具体实现方法受Entity声明的设备功能约束，不在本规范定义。

---

# 远端内存注册控制

![](../../figures/zh-cn_image_0000002754346106.png)

**图 10-59** 远端内存注册控制参考流程

系统管理员可按需开启UBPU的远端内存注册的集中控制，应设置UB Controller的Decoder MATT jurisdiction寄存器为UBFM控制模式。UBFM在查询到Entity的资源空间地址信息或获取到其它UBPU的内存段地址信息后，将地址信息写入UBPU a的Decoder内存地址转换表，UBPU a的处理器核即可使用Load/Store访问远端内存。

---

# 资源空间

资源空间是Entity开放给软件操作的配置管理接口，用于存放中断信息、功能或服务相关的配置信息和厂商自定义信息的设备存储区域。每个Entity的资源空间最多可分成三段，通过CFG1\_BASIC中的ERS寄存器组进行配置。资源空间整体布局如下图所示：

![](../../figures/zh-cn_image_0000002754505992.png)

**图 10-18** 资源空间整体布局

当支持Type 2中断时，资源空间0如下图所示，用于存放中断向量表、中断地址表和中断Pending表信息。资源空间1和资源空间2是Entity开放给设备驱动软件的配置接口，由厂商自定义。

![](../../figures/zh-cn_image_0000002783944885.png)

**图 10-19** 资源空间0

User可将Entity资源空间以MMIO方式映射到自身的内存地址空间中，User为所有Entity分配的地址空间范围不能重叠。User可以通过基于LPH.CFG=6数据包承载的Read/Write操作实现对Entity资源空间的访问，数据包携带User侧UPI，Entity在接收时校验UPI，UPI不匹配则为非法命令。

---

# 概述

UBFM是UB Domain的管理者，负责Domain内的互连、通信和计算资源管理，动态处理系统运行过程中产生的事件。UB Domain内所有Entity和Port资源都是UBFM的管理对象，UBFM基于Entity的全局唯一身份标识（Globally Unique Identifier，GUID）识别和调度资源，并动态管理Entity的通信对象身份标识（EID），使不同Entity之间可基于对方的EID实现直接访问。

一个Entity在访问另一个Entity所在UBPU的内存时，携带该UBPU发放的Token作为访问凭据，Target Entity基于Token对事务请求进行鉴权。在安全管控下，一个Entity在获得Exclusive权限后可仅携带TokenID作为访问凭据去访问目标内存，包括UBPU内存和其它Entity的资源空间，从而提升访问效率。Entity基于UB分区实现访问隔离，UBFM将Entity加入指定的分区，属于不同分区的Entity访问隔离。

所有Entity声明的功能或服务在UB Domain内都可以是共享的资源，在UBFM完成资源调度和注册后，一个UBPU可以基于其UB Controller提供的接口调用其它Entity声明的功能或服务。UB可支持多种远端功能或服务的调用方式，包括MMIO映射方式、消息通信方式以及URPC调用方式等，UBPU可根据具体的系统环境选择合适的调用方式。

UB定义了一套错误处理和事件通知机制，一个设备在运行过程中产生的本地事件，可以使用UB信号中断或消息通知方式通知对应的故障处理单元进行处理。例如，设备运行过程中产生的错误可以通过Error Message上报给UBFM处理，Entity在处理功能调用时产生的错误可通过中断通知对应的UBPU处理，Target Entity在处理内存访问请求时产生的异常可通过响应包携带的错误码或Poison标记通知Initiator Entity处理。

---

# A类错误处理策略

A类错误通过Completion Queue上报时，错误通常上报至对应的编程接口进行处理。因为A类错误可以对应到某个事务，用户可以根据实际应用场景采用以下处理策略：

1. 软件层面进行事务重试；
2. 复位Jetty；
3. 复位TP Channel；
4. 复位Entity。

---

# B类错误处理策略

B类错误通过Event Queue上报时，通常交由对应的设备驱动进行处理。设备驱动可根据错误码采用以下处理策略：

1. 复位Jetty；
2. 复位TP Channel；
3. 复位Entity。

---

# C类错误处理策略

C类错误通过Error Message上报时，通常先上报给本地Firmware处理，Firmware进行预处理后再将错误上报给UBFM处理。UBFM可根据错误的严重级别进行Port级、设备级复位。

---

# 错误消息队列

错误消息队列（Error Message Queue）通常只位于部署了错误信息处理软件的节点，即错误上报的目的节点。错误消息队列由软件进行配置，详细的错误消息队列寄存器见D.2.4.3节。

---

# 错误现场记录

错误现场记录用于存储错误产生的第一现场的错误信息，详细的错误现场记录寄存器请参照配置空间的CFG0\_CAP和CFG0\_PORT\_CAP中的ERR\_RECORD寄存器组（见10.4.1.4节）。

---

# 一般要求

错误记录功能是指硬件将检测到的错误按指定格式记录到寄存器，后续软件的错误搜集定位及错误恢复都依赖错误记录。错误记录主要基于下述原则进行设计：

1. 错误记录需要提供尽可能完备的错误信息，支持快速寻找到出错点并精准地进行错误恢复。
2. 错误记录功能定义统一且标准的记录格式。

使用Event Queue和Completion Queue上报的错误在事务层的相关数据格式中说明，下面的内容主要体现以下两种错误记录方式：

1. 错误现场记录Error Record。

2. 错误消息队列Error Message Queue。

![](../../../../figures/zh-cn_image_0000002783944889.png)

**图 10-62** 错误记录

---

# 错误分类

本规范将错误事件分为以下三个类别：

1. A类：此类错误的特征是UB Fabric的物理拓扑是完好的，错误发生之后能对应到单个事务，错误发生之后不影响其它事务的执行。例如SQ中的单个SQE执行发生了错误，通常可以通过CQ上送错误事件，由软件进行处理。
2. B类：此类错误的特征是UB Fabric的物理拓扑是完好的，但错误发生之后无法对应到单个事务，仅能对应到单个Entity、TP Channel或Jetty等（Entity级错误、TP Channel级错误、Jetty级错误等），需要对错误单元的全部资源进行处理。通常可以上报错误事件，由设备驱动进行处理。
3. C类：此类错误的特征是设备级或端口级的公共资源发生错误。例如UB Fabric的物理拓扑损坏，通常可以上报错误事件，由UBFM进行处理。C类错误可以进一步分为可纠正错误（Correctable Error）和不可纠正错误(Uncorrectable Error)两类：
   1. 发生可纠正错误后可以自恢复，业务不会受到影响。
   2. 发生不可纠正错误后无法自恢复，需要软件介入处理。不可纠正错误可进一步细分为Non-Fatal Uncorrectable Error（NFUE）和Fatal Uncorrectable Error（FUE），其中FUE造成的影响更大。不可纠正错误中的部分错误（具体错误详见10.4.1.4节）可以通过配置寄存器设置为NFUE或FUE。

设备应提供自下而上的分层错误检测能力，并将检测到的错误对应到本规范定义的错误类别。

---

# A类错误列表

**表 10-12**  A类错误列表

---

# B类错误列表

**表 10-13**  B类错误列表

---

# C类错误列表

C类错误根据影响范围可区分为Port级和设备级。当错误无法确定为某个Port时，上报设备级错误，Error Message的EL域段置1；当错误能确定为某个Port时，上报Port级错误，Error Message的EL域段置0。

C类错误主要出现在物理层、数据链路层和网络层，物理层和数据链路层的所有错误均为Port级，错误记录到Uncorrectable Error Status或Correctable Error Status寄存器。

**表 10-14**  C类错误列表

---

# 一般要求

UB定义了一系列的错误检测、处理、记录和上报的机制，支持故障定位和恢复。错误处理应遵守如下原则：

1. 不扩散错误，降低错误影响范围；
2. 支持快速恢复，缩短错误影响时间；
3. 分类处理和就近处理策略；
4. 提供错误记录。

---

# 管理命令复位

设备级复位寄存器只在Entity 0中存在，其它Entity不存在该寄存器。

UBPU收到设备级复位命令后立即执行复位操作，无需回复响应。UBFM可延迟查询复位完成状态。

---

# Pin复位

UBPU可支持通过信号线触发的设备级复位操作，当该信号线的电平满足要求时，触发复位操作。

---

# 复位范围

设备级复位将一个UBPU内所有Entity及其声明的功能或服务、Port全部复位到上电初始状态。设备级复位过程中，可能会导致未完成的任务异常或响应超时。

---

# Entity级复位

Entity级复位将Entity的配置空间1和资源空间复位到上电初始状态，Entity级复位不影响网络层、数据链路层、物理层等公共资源的配置。

Entity的User可通过配置管理命令控制各自使用的Entity进行复位。

注：在接收到Entity级复位命令后，Entity宜尽快完成复位操作，且保证复位后可以被正常访问。

---

# 一般要求

UBPU应支持复位功能，包括设备级复位、Entity级复位、Port级复位。

UBPU应支持基于管理命令下发的复位操作，可支持Pin信号触发的复位操作，也可支持自复位，自复位操作的具体实现不在本规范定义。

---

# Port级复位

Port级复位将指定Port的配置复位到上电初始状态，复位后应对Port进行重新配置。UBFM通过配置管理命令写Port的复位寄存器可以实现Port级复位。

Port在复位状态时，应在路由表中将其描述为不可使用状态。当一个UBPU的所有Port都处于复位状态时，该UBPU将无法被访问。

---

# Entity初始化

Entity在被使用前，应通过如下流程进行初始化：

1. 配置EID和UPI。
2. 配置资源空间。

---

# Entity中断

在虚拟化场景下，Entity的中断可直通到虚机。

---

# Entity复位

在虚拟化场景下，如需要进行设备的替换，可以对被替换设备进行Entity级复位，确保信息安全，并让Entity回到初始状态；新的Entity导入虚机之前，可以进行Entity级复位，使Entity处于初始状态。

---

# 虚拟化机制

![](../../figures/zh-cn_image_0000002783865057.png)

**图 10-60** 基于UB的虚拟化系统

Hypervisor虚拟化软件栈在拉起虚机时，应先为虚机创建独立的总线入口Entity，该总线入口会被分配EID和UPI，设备可以基于此总线入口Entity的EID访问虚机内存，虚机之间也可以基于此总线入口Entity的EID访问对方的内存，不同用户的虚机和设备基于UB分区实现访问隔离，见10.3节。

![](../../figures/zh-cn_image_0000002754505996.png)

**图 10-61** 虚拟化机制

在Host OS为Entity分配资源后，Hypervisor应完成如下功能以实现设备虚拟化：

1. 将Entity包装成一个设备给虚机使用，实现数据面直通、管理面接管。
   1. Entity的数据面直通虚机，包括资源空间访问、中断、设备功能数据流，虚机的宿主机无法访问Entity数据面。
   2. Entity的管理面由Hypervisor接管，对Entity的管理通过配置空间的访问来完成。

2. 实现对UB总线的支持，按照管理员指定的拓扑形式模拟互连结构，并呈现给虚机。

---

# Entity访问

![](../../figures/zh-cn_image_0000002754505986.png)

**图 10-5** EID示意图

EID是一个128-bit ID，有且仅有一个ID地址空间。系统管理员应为UB Domain规划EID前缀，具体规划方式由系统管理员决定，本规范不做约束。一个UB Domain可占用一个前缀标识的子ID地址空间，由UBFM规划并可信配置Domain内Entity的EID，其中20-bit EID的0值由协议保留使用，不应被分配。在具体实现中，UB链路上传输的数据包可以携带全长128-bit EID格式，也可以携带简短EID格式（20-bit EID）或不显式地携带EID。

一个Entity可使用一个或多个网络地址实现多端口聚合通信，共享物理端口的多个Entity可使用相同的网络地址。一个Entity被分配EID后，应与其所在拓扑位置的网络地址绑定，该Entity迁移后，应被重新绑定到对应拓扑位置的网络地址。EID与网络地址绑定的具体实现不在本规范定义。

![](../../figures/zh-cn_image_0000002783944879.png)

**图 11-6** Entity间访问示意图

如上图所示，一个Entity在访问另一个Entity前，应先获取到目标Entity的EID和目标内存的Token、UBA等信息，该信息可由上层应用指定，或使用其它方式得到，不在本规范定义范围。以内存访问为例，Initiator Entity发起的访问请求包应携带Target Entity的EID（作为DEID）、Token和UBA，以及自身EID（作为SEID）。Target在接收到访问请求包后，使用DEID确认应处理该访问请求的Entity，Entity基于数据包携带的Token进行鉴权防止非法访问。只要持有Target发放的访问凭据，任意Entity可以使用该访问凭据访问Target目标内存，访问凭据可以是Target直接授予的，也可以是其它Entity转授的。

---

# Entity隔离

UB Partition是一组Entity的集合，一个Entity属于且仅属于一个UB Partition，属于不同UB Partition的Entity之间无法互相访问。UB Partition Identifier（UPI）是UB Partition的分区标识，应遵守如下规则：

1. UPI应支持可信配置和防仿冒。
2. Entity的UPI缺省值为0。
3. UPI值为0的Entity，不能与其它Entity通信。
4. 发送端发送数据包时添加UPI，接收端接收数据包时检查UPI，若UPI不匹配，则丢弃数据包。
5. UPI支持15-bit和24-bit两种长度，通信流量可按需使用，详见B.3节。

![](../../figures/zh-cn_image_0000002754346096.png)

**图 10-7** Entity间访问隔离示意图

如上图所示，Entity m和Entity n属于同一个UB Partition 4，Entity n允许Entity m访问，不允许Entity a访问；Entity b属于另一个UB Partition 2，不允许Entity m访问。

---

# 功能调用

![](../../figures/zh-cn_image_0000002783865049.png)

**图 10-8** 基于MMIO的功能调用示意图

如上图所示，Entity a注册给UBPU使用时，UBPU拥有Entity a的部分管理权限。在UBPU将Entity a的资源空间映射到其自身内存地址空间的MMIO空间后，处理器可以通过读写MMIO空间的方式实现对Entity a声明的功能或服务的调用。当UBPU将访问凭据授权给Entity b后，Entity b可以通过DMA等方式读写Entity a资源空间实现对Entity a声明的功能或服务的调用。

![](../../figures/zh-cn_image_0000002754505988.png)

**图 10-9** 基于Message的功能调用示意图

如上图所示，Entity a被UBPU使用时，UBPU拥有Entity a的部分管理权限。UBPU可使用其本地UB Controller提供的消息通信接口发送命令给Entity a，Entity a解析并执行该命令，从而使UBPU能够调用Entity a所声明的功能或服务。当UB Controller支持URPC时，UBPU可以通过URPC调用Entity a声明的功能或服务。当UBPU将访问凭据授权给Entity b后，Entity b可以以同样的方式调用Entity a声明的功能或服务。

---

# 中断机制

![](../../../figures/zh-cn_image_0000002783944881.png)

**图 10-10** 中断机制示意图

UB Controller或UB Switch的配置空间寄存器应描述其是否支持中断功能，其所有Entity应同时支持或同时不支持中断功能，其中断功能应对接到系统平台的中断子系统。

UB驱动为Entity向中断管理子系统申请中断，并将中断配置下发给Entity。Entity在上报中断时将中断信息写入到中断控制器，中断控制器回调中断管理子系统，中断管理子系统再调用UB驱动处理对应的中断。

Entity产生的UB Signaled Interrupt（USI）使用Write类事务操作承载，USI消息中的目标内存地址应与中断子系统指定的中断地址一致。

UB定义了Type 1和Type 2两种中断实现方式，在实际部署中应选取其中一种使用。

---

# 中断消息

**图 10-12** USI消息PDU格式

Interrupt ID：标识上报中断的Entity身份，Entity发送USI消息时使用CFG1中Interrupt ID寄存器的值。

Interrupt Data：标识上报的中断向量编号，Entity发送USI消息时生成规则详见10.3.4.2节和10.3.4.3节中断寄存器描述。

---

# Type 1中断寄存器

**表 10-1**  Type 1中断配置寄存器组

CFG1\_CAP Bitmap寄存器指示Entity是否支持Type 1中断，若支持则CFG1应实现上表所示的Type 1中断配置寄存器组，详见D.4.3节，各寄存器说明如下：

1. Interrupt Enable：软件配置该寄存器控制Entity中断功能是否启用。

2. Interrupt Number：指示Entity支持的中断向量数量。

3. Interrupt Enable Number：软件将Entity启用的中断向量数量配置到该寄存器。

4. Interrupt Data：软件将中断向量的起始编号配置到该寄存器，Entity上报中断时USI消息应携带对应的中断向量编号，规则如下：
   1. 当启用1个中断向量时，Entity上报的中断数据为X，X为配置到Interrupt Data寄存器的值。
   2. 当启用N个中断向量时，Entity上报的中断数据为\[X，X+N-1], 取值与中断向量顺序对应，X为配置到Interrupt Data寄存器的值

5. Interrupt Address：软件将中断子系统分配的中断地址配置到该寄存器，Entity上报的中断信息应写入到该地址指示的内存中。Entity发送USI消息时，使用Interrupt Address寄存器的值作为UBA，DEID使用CFG0的UEID寄存器值，TokenID使用CFG1的DEV\_TOKEN\_ID寄存器值。

6. Interrupt ID：软件将中断子系统分配的中断标识配置到该寄存器，Entity上报中断时USI消息应携带Interrupt ID。

7. Interrupt Mask：软件配置该寄存器控制Entity对应的中断上报是否被屏蔽，32 bits分别对应32个中断向量编号，bit 0描述中断向量0，bit 1描述中断向量1，依次类推。当中断向量没有启用时，该寄存器对应的bit无实际意义。

8. Interrupt Pending：指示对应的中断向量上报状态，32 bits分别对应32个中断向量编号，bit 0描述中断向量0，bit 1描述中断向量1，依次类推。当中断向量没有启用时，该寄存器对应的bit无实际意义。

---

# 中断地址表

**表 10-3**  Type 2中断地址表结构

中断地址表存放在Entity资源空间0中，每个表项占用32 Bytes，由Address Index索引，结构如上表所示，各域段定义如下：

1. Valid：表项有效位，1为有效，0为无效；
2. DEID：中断处理节点的身份标识；
3. TokenID：中断处理节点赋予的访问凭证，Entity发送USI消息时，应在消息中携带该凭证；
4. Interrupt Address：软件将中断子系统分配的中断地址配置到该域段，Entity发送USI消息时，使用Interrupt Address域段的值作为UBA。

软件应按照4 Bytes对齐方式更新中断地址表配置，将表项中Valid域段置为无效后再更新其它域段。

---

# 中断能力寄存器组

**表 10-2**  Type 2中断能力寄存器组

CFG1\_CAP Bitmap寄存器指示Entity是否支持Type 2中断，若支持则CFG1应实现上表所示的Type 2中断能力寄存器组，详见D.4.4节，各寄存器说明如下：

1. Max Index of Interrupt Address：指示中断地址的最大索引，Entity支持配置的中断地址数量为M+1,M为该寄存器的值；

2. Max Index of Interrupt Vector：指示中断向量的最大索引，Entity支持的中断向量数量为N+1,N为该寄存器的值；多个中断向量可使用相同的中断地址。

3. Interrupt Vector Table Start Address：指示中断向量表的起始地址；

4. Interrupt Address Table Start Address：指示中断地址表的起始地址；

5. Interrupt Pending Table Start Address：指示中断Pending表的起始地址；

6. Interrupt ID：软件将中断子系统分配的中断标识配置到该寄存器，Entity上报中断时USI消息应携带Interrupt ID。

7. Interrupt Mask：软件配置该寄存器控制Entity的所有中断上报是否被屏蔽。

8. Interrupt Enable：软件配置该寄存器控制Entity中断功能是否启用。

---

# 中断Pending表

中断Pending表存在Entity资源空间0中，表结构是一个bitmap。每个bit对应中断向量表的一个表项，且为顺序对应关系，标识对应中断的Pending状态，为1时表示当前中断为Pending状态。

中断Pending状态清除可通过以下方式：

1. 软件配置清除中断屏蔽状态时，Entity上报中断后，清除Pending状态。
2. Entity复位后Pending状态自动清除。

---

# 中断向量表

**表 10-4**  Type 2中断向量表结构

中断向量表存放在Entity资源空间0中，每个表项占用8 Bytes，由Vector Index索引，结构如上表所示，各域段定义如下：

1. Mask：中断屏蔽状态，1为屏蔽，0为不屏蔽；
2. Interrupt Data：软件将中断向量的编号配置到该域段，Entity上报中断时USI消息应携带对应的中断向量编号；
3. Address Index：中断地址索引，不同的中断向量可使用相同的中断地址索引。

软件应按照4 Bytes对齐方式更新中断向量表配置，确认Mask位有效后再更新其它域段，避免更新正在使用中的表项。

---

# 寄存器结构

![](../../../../figures/zh-cn_image_0000002754346098.png)

**图 10-11** Type 2寄存器结构示意图

如上图所示，Type 2中断寄存器分为4组，中断能力寄存器组确定中断向量表和中断地址表的起始地址及表项数量，每个中断向量都通过Address Index指向对应的中断地址，中断Pending表与中断向量表对应，每个bit分别指示对应中断向量的上报状态。

---

# 本地事件通知

![](../../../figures/zh-cn_image_0000002783865051.png)

**图 10-13** 本地事件通知机制

1. Completion Queue

   当本地产生A类错误需要处理时，Entity通过Completion Queue上报，在CQE中填写错误的编码，用于通知软件某个事务出现异常。

2. Event Queue

   当本地产生B类错误需要处理时，Entity通过Event Queue上报。此方式常用于找不到对应CQ的异常事件的上报。

3. Error Message Queue

   当本地产生C类错误时，Entity 0应通过Error Message Queue上报，上报流程如下图所示。

![](../../../figures/zh-cn_image_0000002754505990.png)

**图 10-14** Error Message事件上报流程示意图

---

# 远端事件通知

![](../../../figures/zh-cn_image_0000002783944883.png)

**图 10-15** 远端事件通知流程示意图

如上图所示，当检测到发生错误时，UB支持根据错误类型将错误事件通过不同方式传递到故障处理节点，包括以下方式：

1. Inline Error
   1. 响应包携带错误信息：

      Target在处理事务请求过程中发生错误时，可将错误信息携带在响应包的Status域段内返回到Initiator，通知Initiator其事务请求发生了错误。

   2. 数据包携带Poison指示：

      使用BTAH的Poison域段指示数据包携带的数据是否存在错误，标记Poison的数据在到达目的端后不能被视为正常数据进行处理。

2. Error Message

   当产生C类错误时，Entity 0可发送Error Message将错误事件传递到UBFM处理。
