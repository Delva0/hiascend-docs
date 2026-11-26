# Congestion Extended Transport Header（CETPH）

TP Receiver发送至TP Sender的拥塞控制扩展传输头（CETPH），用于实现拥塞控制。由TPACK-CC、TPNAK-CC、TPSACK-CC携带，或由CNP单独携带。

UB可选支持多种拥塞控制算法（LDCP, CAQM, DCQCN等，见6.6节），拥塞控制算法类型在建立TP Channel时进行协商（具体实现方式不在本规范定义）。

**图 6-11** LDCP CETPH格式图

**表 6-3**  LDCP CETPH域段

**图 6-12** CCAQM CETPH格式

**表 6-4**  CAQM CETPH

CNP（Congestion Notification Packet）是单独的拥塞通知包，其CETPH 包头中的ECN字段由TP Packet 网络层包头中携带的FECN字段值决定（见网络层5.3.5.2节节）。CETPH中的ECN字段不会被UB Switch修改。

**图 6-13** CNP CETPH格式

**表 6-5**  CNP CETPH

---

# Selective Acknowledge Extended Transport Header（SAETPH）

用于携带TP Receiver接收TP Packet的BitMap等信息，用在TPSACK，TPSACK-CC传输层应答包中。

**图 6-14** SAETPH格式

**表 6-6**  SAETPH

---

# Transport Header（RTPH/UTPH/CTPH）

RTPH格式如下：

**图 6-8** RTPH格式

UTPH格式如下：

**图 6-9** UTPH格式

**图 6-10** CTPH格式

**表 6-2**  RTPH/UTPH/CTPH域段

---

# 传输层packet格式

传输层packet包括传输层数据包TP Packet和传输层应答包。TP Packet由TP Sender生成，携带了事务请求或响应；传输层应答包由TP Receiver生成，用于对TP Packet的应答（仅限RTP）及拥塞通知（仅限RTP/CTP）。传输层应答包的CFG及NTH类型，和其对应的TP Packet一致。

RTP使用RTPH （Reliable Transport Header）包头，UTP使用UTPH （Unreliable Transport Header）包头，CTP使用CTPH（Compact Transport Header）包头，TP Bypass没有传输层包头。网络层包头的NLP域段指示传输层使用的包头类型或指示使用TP Bypass模式。RTPH/UTPH/CTPH是传输层的基本头。

传输层数据包TP Packet格式：

![](../../figures/zh-cn_image_0000002783944815.png)

**图 6-2** TP Packet格式

传输层应答包可携带不同的扩展包头，格式如下，其中TPACK/TPACK-CC/TPNAK/TPNAK-CC/TPSACK/TPSACK-CC仅在RTP下使用：

1. 基本的传输层应答包（TPACK/TPNAK）:

![](../../figures/zh-cn_image_0000002754346034.png)

**图 6-3** TPACK/TPNAK格式

2. 携带拥塞反馈信号的传输层应答包（TPACK-CC/TPNAK-CC）:

![](../../figures/zh-cn_image_0000002783864987.png)

**图 6-4** TPACK-CC/TPNAK-CC格式

3. 选择性重传传输层应答包（TPSACK）:

![](../../figures/zh-cn_image_0000002754505924.png)

**图 6-5** TPSACK格式

4. 带拥塞控制的选择性重传传输层应答包（TPSACK-CC）:

![](../../figures/zh-cn_image_0000002783944817.png)

**图 6-6** TPSACK-CC格式

5. 单独的拥塞通知包（CNP），不具备对TP Packet的应答能力，仅携带拥塞信息，在RTP/CTP下使用：

![](../../figures/zh-cn_image_0000002754346036.png)

**图 6-7** CNP格式

---

# 传输层事务层交互流程

本章节描述事务层和传输层的交互逻辑。

在事务层，发起事务操作的一端称为Initiator，接收事务操作的一端称为Target。在传输层，发送TP Packet的一端称为TP Sender，接收TP Packet的一端称为TP Receiver。UBPU 的传输层既可以做 TP Sender，也可以做 TP Receiver：考虑UBPU A 作为Initiator和UBPU B作为Target的场景，UBPU A的传输层作为TP Sender发送承载事务操作的TP Packet, UBPU B的传输层作为TP Receiver接收该TP Packet；然而，UBPU B传输层需要作为TP Sender回复承载TAACK的TP Packet，此时UBPU A传输层将作为TP Receiver。因此为了避免混淆，在本章节统一使用Initiator传输层、Target传输层来表示传输层。

---

# 事务层ROI、ROT模式下交互流程

本章节以Write事务为例，描述事务层ROI、ROT模式下RTP传输层传输流程如[图 6-34](#_Ref207273600)所示（注：此处的流程示例中事务操作大小为2个TP Packet，且Initiator传输层和Target传输层发送前协商的起始PSN为m和n）。事务层的应答包为TAACK/TANAK，值得说明的是，从传输层看，事务层下发的事务操作以及TAACK都由若干个TP Packet组成，因而在Initiator传输层收到承载事务层TAACK的事务操作时，应回复TPACK。

1. Initiator传输层接收事务层下发的操作并根据传输层MTU进行切包和封装。假设此事务操作可以用两个TP Packet承载，TP Sender发送PSN=m和PSN=m+1的两个TP Packet。
2. Target传输层根据收到的TP Packet的PSN判断PSN=m的TP Packet为正序包，因此回复携带PSN=m的TPACK，之后又收到PSN=m+1的正序包，同理回复携带PSN=m+1的TPACK。
3. 因为本示例中事务操作用两个TP Packet承载，所以接收到PSN=m+1的TP Packet意味着事务操作的成功接收。Target传输层上报Target事务操作成功接收，Target事务层回复TAACK。Target传输层发送承载TAACK的PSN=n的TP Packet。
4. Initiator传输层收到PSN=m+1的TPACK，即指示PSN为m+1及之前的TP Packet已被成功接收，更新本地发送状态。
5. Initiator传输层收到承载TAACK的PSN=n的TP Packet后，回复PSN=n的TPACK。因为这个TP Packet接收成功后，对应的事务操作（TAACK）也接收成功，Initiator传输层上报Initiator事务层。

![](../../figures/zh-cn_image_0000002754346046.png)

**图 6-34** Write操作流程图（ROI和ROT模式）

因为CTP传输层不生成TPACK，在事务层ROI和ROT模式下由事务层生成TAACK。

---

# 事务层ROL模式下交互流程

事务层ROL模式与其它事务层模式不同，事务层ROL模式不生成独立的事务层应答包，而由传输层应答包捎带事务层应答。此时传输层应答包不仅承载了对TP Packet的应答，也承载了事务操作的应答信息，所以传输层应答需要等待事务层的响应结果。本章节以Write事务为例，描述事务层ROL模式下RTP传输层传输流程，如[图 6-35](#_Toc208672687)所示。

1. Initiator传输层接收事务层下发的事务操作并进行切包和封装。此事务操作用两个TP Packet承载，TP Sender发送携带PSN=m和PSN=m+1的TP Packet（Initiator传输层的起始PSN为m）。
2. Target传输层根据收到的TP Packet的PSN判断PSN=m的TP Packet为正序包，因此回复携带PSN=m的TPACK。当收到PSN为m+1的TP Packet时，与ROI等其它事务层模式不同的是，此时TP Receiver不会立即回复TPACK。
3. 因为PSN=m+1为承载事务操作的最后一个TP Packet，此TP Packet的成功接收也意味着事务操作的成功接收。Target传输层上报Target事务层事务操作成功接收，Target事务层处理完成通知Target传输层。Target传输层生成PSN=m+1的TPACK，此应答同时承载了Target传输层和事务层对Initiator传输层和事务层的应答。
4. Initiator传输层接收到PSN=m+1的TPACK，即指示PSN=m和PSN=m+1的两个TP Packet已被成功接收，因此更新本地发送状态。因为此TPACK同时承载了对Initiator事务层的应答，所以Initiator传输层会通知事务层事务完成情况。

![](../../figures/zh-cn_image_0000002783864999.png)

**图6-35** Write操作流程图（ROL模式）

因为CTP传输层不生成TPACK，在事务层ROL模式下由事务层生成TAACK。

---

# 接收侧处理逻辑

若TP Receiver正确接收到TP Packet，未触发重传，则生成TPACK-CC，将data\_size\_recvd通过TPACK-CC中的CETPH.Ack\_seq域段返回TP Sender。

UB支持选择性重传和GoBackN两种重传算法，在不同重传算法下TP Receiver处理方式有所不同。

在使用GoBackN重传时：当TP Receiver收到乱序TP Packet时，data\_size\_recvd不增加，生成TPNAK-CC，同时data\_size\_recvd通过TPNAK-CC中的CETPH.Ack\_seq域段返回给TP Sender。

在使用选择性重传时：若TP Receiver收到乱序TP Packet，但TP Packet处于乱序区间内，则正常接收该TP Packet，data\_size\_recvd增加对应TP Packet大小，生成TPSACK-CC，同时data\_size\_recvd通过TPSACK-CC的CETPH.Ack\_seq域段返回TP Sender。

TPACK-CC/TPNAK-CC/TPSACK-CC中的CETPH除携带基本的Ack\_seq域段外，在不同拥塞控制算法下，还会携带其它拥塞信息，相应的CETPH格式应符合6.2.2节相关要求。

---

# 发送侧处理逻辑

TP Sender发送数据前需要检查可用窗口(available window,aval\_win)是否足够，aval\_win为TP Sender当前可以向网络中注入的数据量，当aval\_win大于等于TP Packet所对应的数据量时数据才能发出。aval\_win由拥塞窗口（cw）减去飞行流量（inflight）得到，即aval\_win = cw - inflight。

TP Sender通过感知网络拥塞状态调整cw值。一般地，TP Sender在检测到拥塞时执行减小cw操作，在检测到拥塞解除时执行增加cw操作。TP Sender通过TPACK-CC/TPNAK-CC/TPSACK-CC中CETPH携带的拥塞信息检测拥塞状态。例如当TP启用LDCP时，TP Sender通过CETPH.Ce\_Seq获取被打标的TP Packet数量，从而减少cw值。

TP Sender需要统计飞行流量（inflight），飞行流量指的是TP Sender已经发送到网络中、但是还未被确认的数据量。inflight的更新分别发生在TP Sender发出TP Packet和收到TPACK-CC/TPNAK-CC/TPSACK-CC时。当发送出新的TP Packet时，inflight变量增加TP Packet大小；在收到TPACK-CC/TPNAK-CC/TPSACK-CC时，inflight变量减少其确认接收的TP Packet大小；特别地，在触发重传时，inflight变量需相应减少。

为了计算inflight，TP Sender需要维护data\_size\_sent变量，初始化为0。每发出一个TP Packet，该变量增加对应的数据量。TP Sender和TP Receiver分别维护data\_size\_recvd，用于记录已经被TP Receiver确认接收的数据量。TP Receiver产生TPACK-CC时，data\_size\_recvd通过CETPH的Ack\_seq域段返回，用于更新TP Sender维护的data\_size\_recvd。TP Sender所维护的inflight由data\_size\_sent减去data\_size\_recvd得到。

UB支持选择性重传和GoBackN两种重传算法，在不同重传算法下inflight变量的更新方式有所不同。

在使用GoBackN重传时：当TP Sender发起GoBackN重传时，data\_size\_sent回退至TPNAK-CC中的CETPH.Ack\_seq，此时inflight会减为0，即重传时放弃所有飞行流量。

在使用选择性重传时：当TP Sender发起选择性重传时，data\_size\_sent需要额外减去TPSACK-CC指示的需重传的TP Packet大小，用于inflight的更新。

特别地，当TP Sender检测到超时重传时，直接重置inflight为0。等到下一个TPACK-CC/TPNAK-CC/TPSACK-CC返回时，恢复按照以上逻辑执行inflight计算。

---

# 接收侧状态

TP Receiver维护data\_size\_recvd变量，初始化为0，每正确收到一个TP Packet (通过PSN校验），该变量增加TP Packet大小。

---

# 发送侧状态

TP Sender需维护CC（Congestion Control）Context，用于控制拥塞窗口，CC Context的维护粒度为TP Channel，即每条TP Channel都有单独的CC Context。CC Context中与拥塞控制相关的变量见[表6-10](#_Toc240325259)。其中数据量将传输层包头、传输层Payload与ICRC统计在内，与拥塞窗口单位一致。

**表 6-10**  CC Context中与拥塞控制相关的变量

---

# 交换侧状态及处理逻辑

UB Switch对经历拥塞的TP Packet打上拥塞标记，具体机制应符合网络层5.3.5.2节相关要求。

---

# 基于窗口的拥塞控制

拥塞控制以调节发送窗口的方式控制网络拥塞时，该窗口被称为拥塞窗口(congestion window,cw)。拥塞窗口的单位在建立TP Channel 时协商，默认以1字节为单位，其大小受到网络拥塞情况的影响。

---

# CAQM域段

在TP Sender，随TP Packet携带“窗口增加的请求”需要三个域段，分别是拥塞标记位(1 bit)、请求增加指示位(1 bit)和Hint域段(8 bits)，其中拥塞标记位（C位）表示该TP Packet在传输过程中是否经历过拥塞，请求增加指示位（I位）用于指示Hint域段是否有效，当I位的值为1时，Hint域段携带的是TP Sender请求的拥塞窗口增加量（见5.3.5.3节）。此三个域段在TP Packet中由网络层CCI域段来承载。UB Switch依据这三个域段携带的信息运行CAQM算法，算法得出的决策结果由C位和I位表示。这三个域段通过TPACK-CC/TPNAK-CC/TPSACK-CC的CETPH返回给TP Sender。

---

# CAQM接收侧流程

TP Receiver处理方式分两种情况：在TPACK未聚合场景下，TP Receiver直接将收到的TP Packet的网络层包头NTH.CCI域段中的C、I、Hint域段通过应答中（TPACK-CC/TPNAK-CC/TPSACK-CC）的CETPH头部返回TP Sender。在TPACK聚合场景下，TP Receiver需在本地维护Hint、C、I变量用于聚合拥塞信息。TP Receiver每收到一个TP Packet，若NTH.CCI域段的C域段为0且I域段为1时，则本地Hint累加，且将本地I变量设置为1；若NTH.CCI的C域段为1，则本地C变量累加1。在TP Receiver返回应答时将本地维护的C、I、Hint变量通过应答包对应域段带回TP Sender，并将TP Receiver本地维护的C、I、Hint变量清零。

---

# CAQM发送侧流程

TP Sender发送TP Packet时，随TP Packet携带窗口增加请求。具体地，C位清零，I位置1，在Hint域填充其期望的窗口增加量（如果不需要增加，I位置0即可）。

TP Sender接收到返还的应答包（TPACK-CC/TPNAK-CC/TPSACK-CC）时，根据CETPH中的C、I、Hint信息调整cw窗口的大小，窗口调整规则如[表6-11](#_Toc205021190)所示：

**表 6-11**  窗口调整规则

---

# CAQM交换侧流程

TP Packet经过UB Switch时，UB Switch根据自身拥塞情况，更新网络层CCI中的C、I控制比特，具体机制应符合5.3.5.2节相关要求。

---

# 基于交换机主动队列管理的拥塞控制

UB可选支持基于交换机主动队列管理的拥塞控制（Confined Active Queue Management，CAQM），其采用端网结合（TPEP和UB Switch配合）的方式，UB Switch可以根据自身拥塞状况，决策是否批准TP Sender的窗口增长请求。在TP Sender，随TP Packet携带“窗口增加的请求”，网络路径上的每个UB Switch视自身的空闲转发能力决策是否批准该请求，决策的结果随TP Packet到达TP Receiver。TP Receiver把决策结果通过TPACK-CC/TPNAK-CC/TPSACK-CC返回至TP Sender，TP Sender据此更新窗口。CAQM可以配合基于窗口或者速率的拥塞控制使用，本小节中描述CAQM与基于窗口的拥塞控制配合的逻辑。

---

# 拥塞控制适配多路径负载均衡

对于RTP而言，拥塞控制上下文一般以TP Channel为粒度进行维护，而在逐包负载均衡下，共享同一个TP Channel的TP Packet可能经历不同的网络路径。在逐包负载均衡下，如果拥塞控制的速率调整对网络拥塞过于敏感而产生过度响应，单条网络路径的拥塞可能会引起TP Channel内所有流量的发送速率降低，从而可能导致网络欠吞吐。在逐包负载均衡下，建议将拥塞控制和负载均衡协同设计，例如拥塞控制仍以TP Channel为粒度进行拥塞控制上下文的维护，但拥塞控制不对TP Channel内TP Packet经历的每条网络路径的拥塞进行精细化控制，而将网络当做一个整体进行控制，识别流量在所有可选路径上的整体拥塞状态，在所有可选路径发生拥塞时进行降速。

启用逐流负载均衡的场景下，选择相同TP Channel的TP Packet将经过相同的网络路径。因此，TPG中的每条TP Channel可单独维护上下文并进行拥塞控制。

---

# 基于速率的拥塞控制

与基于窗口的拥塞控制相比，基于速率的拥塞控制有以下特点：

1. TP Sender根据应答包中带回的网络拥塞信息，以一定的速率发送TP Packet。因为TP Sender不设置发送窗口，不能精确控制网络的飞行中TP Packet。
2. 因为没有发送窗口的限制，不需要计算inflight和aval\_win，因此应答包中不需要携带Ack\_seq，TP Sender的CC Context中不需要维护和序列号相关的变量。资源占用量相对较少。

---

# CTP拥塞控制机制

CTP开启拥塞控制时，以{目的Entity, VL}（其中VL为物理链路上独立的逻辑通道）为粒度进行粗粒度的拥塞控制。轻量级模式下无传输层应答，支持以单独拥塞反馈包（如CNP）带回拥塞信号。

CTP适配逐包负载均衡使用时和RTP适配逐包负载均衡类似，可将网络当做整体进行拥塞控制。

---

# RTP拥塞控制机制

UB传输层提供拥塞控制机制用于控制TP Sender的发送窗口或发送速率以避免或缓解网络拥塞。UB支持多种拥塞控制算法，也支持用户自定义拥塞控制算法。拥塞控制算法在建立TP Channel时协商确定，TP Channel的建立流程具体实现方式不在本规范定义。传输层端侧有TPACK-CC、TPNAK-CC、TPSACK-CC和CNP四种可以向发送侧反馈拥塞信号的packet，其类型由TPOpcode指定，具体拥塞控制信息由packet中的CETPH（Congestion Extended Transport Header）包头来携带，不同拥塞控制算法拥有不同结构的CETPH，CETPH包头应符合6.2.2节相关要求。

传输层TP Sender可以基于发送窗口或者发送速率对发出的数据量进行控制。UB传输层可选支持LDCP（Low Delay Control Protocol），LDCP为基于窗口的拥塞控制算法；UB也可选支持CNP能力，可用以实现DCQCN；UB可选支持UB交换机主动队列管理拥塞控制算法（Confined Active Queue Management，CAQM）。除UB支持的几种拥塞控制算法外，UB也支持用户自定义拥塞控制算法。

---

# 基于TP Channel负载均衡

一个UBPU可能包含多个端口，且一对UBPU之间可能存在多条网络路径，传输层可以通过在一对UBPU间建立多个TP Channel，充分利用UBPU和UB Switch的带宽。通过TPG管理或者事务层选定TP Channel的方式，不同事务操作可以被调度到多个TP Channel中进行发送。

示例：TPG多路径示例

UB可以通过建立多TP Channel的方式在逐流负载均衡下使用网络多路径。[表6-9](#_Toc240325258)描述了TP Sender建立多个TP Channel并由TPG管理，在使用逐流负载均衡、packet使用UDP包格式时的示例（使用CNA包格式时，通过指定不同LBF字段建立不同TP Channel，此处不赘述）：UBPU发送端通过分别指定不同UDP source port对一个UBPU接收端建立了TP Channel1、TP Channel2、TP Channel3、TP Channel4共4个TP Channel，并组成TPG；其中TP Channel1和TP Channel2使用相同的源物理端口1，TP Channel3和TP Channel4使用相同的源物理端口2。

**表 6-9**  TPG示例

TPG调度其管理的TP Channel发出TP Packet，调度方式用户可自定义（如根据TP Channel队列深度等），调度到TP Channel1时，TP Packet的source port域段将被设置为source port1并发出，依此类推；TPG通过调度多个TP Channel充分均匀使用了UBPU多个物理端口的带宽。UB Switch选路时，从一个TP Channel发出的流量因为具有包括source port域段在内相同的用于选路的元组，会经过相同的路径；因为从四个TP Channel发出的TP Packet会分别携带不同source port域段，可能会经过不同的路径，从而充分利用了网络的带宽。

---

# 乱序接收适配逐包负载均衡

逐包负载均衡可能导致TP Packet乱序。UB支持乱序接收，乱序接收程度即PSN乱序区间的大小，可基于TP Channel为粒度进行配置。乱序区间大小可在\[128,256,512,1024,2048]中选择，单位为TP Packet个数。UB支持通过设置TP Sender的最大发送窗口的方式限制单个TP Channel的在途TP Packet数目，将TP Channel的乱序度控制在可接受范围内，必要时可配合UB多TP Channel能力保证业务带宽。

---

# 重传机制适配逐包负载均衡

重传机制6.4.2节中介绍了UB协议中支持设置快速重传和超时重传。在启用逐包负载均衡场景下，为了避免乱序TP Packet触发不必要的重传，TP Sender可设置超时重传的方式进行重传；为了减少应答包的发送，用户可配置TP Receiver设置累计接收的乱序包数量作为返回TPSACK的触发条件。

---

# RTP控制逐包负载均衡

从TP Channel发出的packet，在网络中会执行选路。在事务层指定事务操作可支持逐包负载均衡时，UB传输层可以为每个packet分别设置不同的负载均衡因子值（见5.2节），控制一个TP Channel内发出的不同TP Packet选择不同的网络路径。

具体地，TP Sender可为TP Packet设置不同的UDP source port（IP/UDP包格式下）或LBF字段（CNA包格式下），以主动控制实现逐包负载均衡。

---

# RTP多路径负载均衡

RTP支持适配多路径负载均衡。为了充分利用UBPU和UB Switch的带宽，一般可以在一对UBPU之间建立多条TP Channel，或启用逐包负载均衡机制，使得一对UBPU之间的流量使用多路径传输；且此两种机制可以叠加使用。其中逐包负载均衡机制可以通过 (i) 在UB传输层更换包头中Srcport/LBF等域段，从而主动控制packet在UB Switch上的路径选择的方式实现，也可以通过 (ii) 在UB Switch启用逐包负载均衡的方式实现（见5.3.2节，本章节不做赘述）。本章节中主要讨论在一对UBPU之间建立多条TP Channel，以及利用方式(i)在传输层控制逐包负载均衡的两种机制。

在逐包负载均衡模式下，因为每条路径的带宽、时延、拥塞程度等可能不同，从而导致通过同一条TP Channel传输的TP Packet乱序到达传输层接收端。UB传输层接收端支持乱序接收TP Packet，并且支持配置相应的重传算法以避免或减少不必要的重传。

---

# TPG机制

TPG是UB传输层可靠传输服务为事务层提供传输服务的传输通道组。TPG由若干个TP Channel构成，并对其TP Channel进行管理。TPG负责将承载不同事务操作的TP Packet根据一定的策略（如RoundRobin地选择TP Channel，或优先选择拥塞程度轻的TP Channel）分发到不同的TP Channel上，实现流量在TP Channel间的负载均衡。TPG需负责将相同的事务操作分发到一个相同的TP Channel进行发送。TPG中的TP Channel可以绑定相同端口或不同端口，一个TP Channel只能隶属于一个TPG。

示例：UB TPG与事务层交互示例

TPG的使用示意图如[图 6-33](#_Toc240324961)所示，图中每对UBPU间维护一个TPG，每个TPG均包含3个TP Channel，每个TP Channel两端为一对TPEP。UBPU之间进行数据传输时，事务层下发事务操作给传输层，TPG负责将事务操作分发到其绑定的TP Channel中。

![](../../../figures/zh-cn_image_0000002783944827.png)

**图 6-33**  TPG与事务层交互示意图

---

# CTP控制逐包负载均衡

同时，和RTP类似，逐包负载均衡机制可以通过 (i) CTP指定负载均衡因子LBF字段，从而控制packet在UB Switch上的路径选择的方式实现，也可以通过 (ii) 在UB Switch启用逐包负载均衡的方式实现（见5.3.2节，本章节不做赘述）。

---

# 基于Entity负载均衡

CTP提供灵活、轻量级的负载均衡机制。CTP支持基于Entity的负载均衡，通过Entity灵活绑定多个端口，在多个端口间做负载均衡。在逐流负载均衡下，CTP Sender可以通过为每个目的Entity指定CNA包头中的负载均衡因子LBF字段，控制UBPU网络层在Entity绑定的多个端口间的选择；在逐包负载均衡下，CTP Sender可以通过为每个CNA包头指定不同的LBF字段，或者根据RoundRobin、端口负载情况选择合适的端口。

---

# 概述

UB传输层位于事务层和网络层之间，如[图 6-1](#_Toc240324929)所示。UB传输层基于传输端点（Transport Endpoint，TPEP）为事务层提供端到端可靠/不可靠的传输服务。TPEP是一种逻辑端点，具备发送和接收传输层packet的能力，其中负责发送传输层数据包（Transport data Packet，TP Packet）的TPEP为传输发送方（Transport Sender，TP Sender），负责接收TP Packet的TPEP为传输接收方（TP Receiver，Transport Receiver）。TP Sender接收事务层的事务操作，并负责将其切分并封装为若干个TP Packet后下发给网络层。TP Receiver负责从网络层接收TP Packet，并在可靠服务下检查事务操作的完整接收。当事务操作接收完成时，传输层负责通知事务层执行。

![](../figures/zh-cn_image_0000002754505922.png)

**图 6-1** 传输层概览

传输层可靠传输服务通过PSN机制、重传机制等可靠性机制，保证TP Packet能够可靠地送达TP Receiver，并且保证同一TP Packet只会上报事务层执行一次。此外，UB传输层还提供多路径负载均衡和拥塞控制，降低动态传输时延，实现TP Packet的高效传输。不可靠的传输服务不提供重传机制，不保证TP Packet送达TP Receiver。

UB传输层为事务层提供共享传输通道（Transport Channel，TP Channel），提高可靠传输服务的可扩展性，并可通过建立传输通道组（Transport Channel Group，TPG）实现一对UB处理单元（UB Processing Unit，UBPU）间多个TP Channel的统一管理。UB事务层在使用可靠传输服务之前，需要为TP Sender与TP Receiver建立TP Channel。TP Channel可以被多个Initiator和Target对共享，用以减少TP Channel建立和维护的资源开销。同时，一对UBPU之间可以建立多个TP Channel，多个TP Channel可组成TPG。TPG向事务层呈现为一个整体，统一为事务层提供传输服务，负责若干个事务操作在多个TP Channel之间的负载均衡。

此外，UB传输层的设计支持与细粒度负载均衡算法（如逐包负载均衡等）的适配，以提高整网利用率。具体地，UB传输层支持使能乱序接收。

为适应事务层差异化的需求，传输层（Transport，TP）提供了可选择的传输模式，分别是可靠传输模式（Reliable Transport，RTP）、轻量级传输模式（Compact Transport，CTP）和不可靠传输模式（Unreliable Transport，UTP）。此外，传输层还可配置为旁路模式（Transport Bypass，TP Bypass）。四种模式支持的传输层特性如[表6-1](#_Ref206766817)所示。RTP为事务层提供可靠传输服务，CTP联合下层协议栈为事务层提供可靠传输服务，UTP为事务层提供不可靠的传输服务，TP Bypass不提供传输层服务。

1. RTP提供端到端传输服务，以及基于TP Channel的负载均衡和拥塞控制机制，一般用于对可靠性要求较高的场景。RTP可通过TP Channel被多个Initiator和Target对共享，提高可扩展性。

2. UB协议要求CTP联合其下层协议栈，为事务层提供可靠传输服务。CTP提供粗粒度拥塞管理机制：提供基于Entity的多路径负载均衡，以及基于目的Entity和VL（Virtual Lane）粒度的拥塞控制机制。CTP一般用于链路质量较高或者UBPU直连的场景。

3. UTP提供不可靠的传输服务，一般用于对丢包不敏感的业务如带内建立连接等业务。

4. TP Bypass无传输层特性，无传输层协议栈开销，一般配合Load/Store同步访问内存事务使用。

   **表 6-1**  不同传输模式下支持的特性

---

# GoBackN重传-配合快速重传

一般来说，在TP Packet不会因为路由产生乱序的场景下（如启用逐流负载均衡场景），GoBackN重传可以配合快速重传使用。

TP Receiver收到TP Packet时根据其携带的PSN与本地维护的EPSN判断TP Packet所在的区间（见6.4.1节），更新本地接收状态如EPSN，并回复应答包将接收信息带回TP Sender。(i) 如果TP Packet是正序包，TP Receiver正常接收，TP Receiver将EPSN的值增加1，并回复TPACK，其中RTPH.PSN值为TP Receiver维护的EPSN-1。(ii) 如果TP Receiver接收到的TP Packet落在重复区间，丢弃TP Packet，本地维护的EPSN值不变；回复TPACK，其携带的PSN值为EPSN-1。 (iii) 如果TP Receiver接收到的TP Packet落在乱序区间，则TP Receiver丢弃乱序包；本地维护的EPSN值不变；回复错误应答TPNAK，其携带的PSN值为EPSN。特别地，如果连续收到乱序包，不重复回TPNAK。(iv) 如果TP Packet落在无效区间，直接丢弃该TP Packet，本地维护的EPSN值不变；不回复应答。

TP Sender在收到的错误应答TPNAK时，立即重传TPNAK所确认接收到的TP Packet的后续所有TP Packet。

本章节中结合典型场景描述GoBackN重传-配合快速重传算法，在TP Packet丢失和应答包丢失场景下的流程。其中TP Packet丢失，分为首次丢失、非首次丢失和尾丢失三种典型场景；应答包丢失分为TPACK丢失、TPACK尾丢失和TPNAK丢失三种典型场景。

---

# TP Packet丢失重传流程

1. 首次TP Packet丢失

   GoBackN重传-配合快速重传，在TP Packet首次丢失场景下的重传流程如[图 6-18](#_Toc240324946)所示。

   1. TP Sender发送PSN=m至PSN=m+3的TP Packet。
   2. TP Packet(PSN=m)到达TP Receiver。TP Receiver根据收到的TP Packet的PSN判断该TP Packet是否为正序包。因为TP Receiver维护的EPSN=m与TP Packet(PSN=m)携带的PSN相同，TP Receiver判断TP Packet(PSN=m)为正序包，正确接收TP Packet(PSN=m)并回复TPACK(PSN=m)后更新EPSN为m+1。
   3. TP Packet(PSN=m+1)在传输过程中被丢失。
   4. TP Packet(PSN=m+2)到达TP Receiver，因为此时TP Receiver维护的EPSN为m+1，TP Receiver判断TP Packet(PSN=m+2)为乱序包，丢弃TP Packet(PSN=m+2)，并且回复TPNAK(PSN=m+1)，其中PSN=m+1标识TP Receiver期待接收到的PSN。
   5. TP Packet(PSN=m+3)到达TP Receiver，因为此时TP Receiver维护的EPSN为m+1，TP Receiver判断TP Packet(PSN=m+3)为乱序包，丢弃TP Packet(PSN=m+3)。因为已经回复过TPNAK(PSN=m+1)，不重复回复应答包。
   6. TP Sender收到TPNAK(PSN=m+1)后开始重传PSN=m+1之后的所有TP Packet，即从PSN=m+1至PSN=m+3的TP Packet。
   7. TP Receiver正确接收到PSN=m+1至PSN=m+3的TP Packet后分别回复PSN=m+1至PSN=m+3的TPACK并被TP Sender正确接收。

   此外，为了减少TPACK回复的开销，TP Receiver可以支持聚合TPACK，即成功接收多个TP Packet后回复TPACK。

![](../../../../../figures/zh-cn_image_0000002754346038.png)

**图 6-18** GoBackN重传-配合快速重传，首次TP Packet丢失传输流程

2. 非首次TP Packet丢失

   GoBackN重传-配合快速重传，在TP Packet非首次丢失场景下的重传流程如[图 6-19](#_Toc240324947)所示。

   1. TP Packet(PSN=m+1)首次丢失后发起重传的逻辑和首次丢失重传(1)-(6)流程相同，此处不赘述。
   2. TP Packet(PSN=m+1)在传输过程中被再次丢失。
   3. TP Receiver收到重传的TP Packet(PSN=m+2)和TP Packet(PSN=m+3)。因为此时TP Receiver维护的EPSN为m+1，TP Receiver判断TP Packet(PSN=m+2)和TP Packet(PSN=m+3)为乱序包，丢弃packet；而因为TP Receiver已经回复过TPNAK(PSN=m+1)，TP Receiver不重复回复应答包。
   4. TP Sender等待TPACK的时间达到RTO，触发超时重传，开始重传PSN=m+1至PSN=m+3的TP Packet。
   5. TP Receiver正确接收到PSN=m+1至PSN=m+3的TP Packet后回复PSN=m+1至PSN=m+3的TPACK并被TP Sender正确接收。

![](../../../../../figures/zh-cn_image_0000002783864991.png)

**图 6-19** GoBackN重传-配合快速重传，非首次TP Packet丢失传输流程

3. 尾TP Packet丢失

   GoBackN重传-配合快速重传，在TP Packet尾丢失场景下的重传流程如[图 6-20](#_Ref204965362)所示。

   1. TP Sender发送PSN=m至PSN=m+3的TP Packet。
   2. TP Packet(PSN=m)和TP Packet(PSN=m+1)被TP Receiver正确接收，TP Receiver回复应答包TPACK(PSN=m)和TPACK(PSN=m+1)并被TP Sender正确接收。
   3. TP Packet(PSN=m+2)和TP Packet(PSN=m+3)在传输过程中被丢失。
   4. TP Sender等待TPACK的时间达到RTO，触发超时重传，开始重传PSN=m+2和PSN=m+3的TP Packet。
   5. TP Receiver正确接收到PSN=m+2和PSN=m+3的TP Packet后分别回复PSN=m+2和PSN=m+3的TPACK并被TP Sender正确接收。

![](../../../../../figures/zh-cn_image_0000002754505928.png)

**图 6-20** GoBackN重传-配合快速重传，尾TP Packet丢失传输流程

---

# TPACK/TPNAK丢失重传流程

1. TPACK丢失，但后续TPACK未丢失

   GoBackN重传-配合快速重传，在TPACK丢失场景下的重传流程如[图 6-21](#_Toc205021149)所示。

   1. TP Sender发送PSN=m至PSN=m+2的TP Packet并被TP Receiver正确接收。
   2. TP Receiver回复PSN=m至PSN=m+2的TPACK，TPACK(PSN=m)和TPACK(PSN=m+2)被TP Sender正确接收，TPACK(PSN=m+1)在传输过程中被丢失。
   3. TP Sender收到TPACK(PSN=m+2)，因为TPACK(PSN=m+2)可以累计确认PSN<=m+2的TP Packet被正确接收，所以TP Sender会更新发送状态为PSN<=m+2的TP Packet均被正确接收。

![](../../../../../figures/zh-cn_image_0000002783944821.png)

**图 6-21** GoBackN重传-配合快速重传，TPACK丢失传输流程

2. 尾TPACK丢失

   GoBackN重传-配合快速重传，在TPACK尾丢失场景下的重传流程如[图 6-22](#_Toc240324950)所示。

   1. TP Sender发送PSN=m至PSN=m+2的TP Packet并被TP Receiver正确接收。
   2. TP Receiver回复PSN=m至PSN=m+2的TPACK，TPACK(PSN=m)和TPACK(PSN=m+1)被TP Sender正确接收，TPACK(PSN=m+2)在传输过程中被丢失。
   3. TP Sender等待TPACK的时间达到RTO，触发超时重传，开始重传TP Packet(PSN=m+2)。
   4. TP Packet(PSN=m+2)到达TP Receiver，TP Receiver检测到该TP Packet落在重复包区间，丢弃该TP Packet并回复TPACK(PSN=m+2)。
   5. TPACK(PSN=m+2)被TP Sender正确接收。

![](../../../../../figures/zh-cn_image_0000002754346040.png)

**图 6-22** GoBackN重传-配合快速重传，尾TPACK丢失传输流程

3. TPNAK丢失

   GoBackN重传-配合快速重传，在TPNAK丢失场景下的重传流程如[图 6-23](#_Toc208672675)所示。

   1. TP Sender发送PSN=m至PSN=m+2的TP Packet。
   2. TP Packet(PSN=m)被TP Receiver正确接收，TP Receiver回复TPACK(PSN=m)。
   3. TP Packet(PSN=m+1)在传输过程中被丢失，乱序包TP Packet(PSN=m+2)到达TP Receiver后被丢弃，TP Receiver回复TPNAK(PSN=m+1)。
   4. TPNAK(PSN=m+1)在传输过程中被丢失。
   5. TP Sender等待TPACK的时间达到RTO，触发超时重传，开始重传TP Packet(PSN=m+1)和TP Packet(PSN=m+2)。
   6. TP Packet(PSN=m+1)和TP Packet(PSN=m+2)被TP Receiver正确接收后，TP Receiver回复TPACK(PSN=m+1)和TPACK(PSN=m+2)并被TP Sender正确接收。

![](../../../../../figures/zh-cn_image_0000002783864993.png)

**图 6-23** GoBackN重传-配合快速重传，TPNAK丢失传输流程

---

# GoBackN重传-无快速重传

在TP Packet会因为路由产生乱序（如启用逐包负载均衡场景）的场景下，GoBackN重传一般不启用快速重传，且此时需要使能TP Receiver的乱序接收能力，维护用于接收乱序包的BitMap。在此类场景下，TP Receiver接收到乱序包并不意味着一定发生了TP Packet丢失，所以使用超时重传减少或避免不必要的TP Packet重传。

TP Receiver收到TP Packet时根据其携带的PSN与本地维护的EPSN判断TP Packet所在的区间（见6.4.1节），更新本地接收状态如EPSN/BitMap，并回复应答包将接收信息带回TP Sender。(i) 如果TP Packet是正序包，TP Receiver正常接收，并更新本地用于乱序接收的BitMap；本地维护的EPSN为TP Receiver接收到的最大正序TP Packet PSN加1；TP Receiver回复TPACK，其中RTPH.PSN域段携带的PSN值为EPSN-1。(ii) 如果TP Receiver接收到的TP Packet落在重复区间，则丢弃TP Packet，EPSN值不变；回复TPACK，其携带的PSN值为EPSN-1。(iii) 如果TP Receiver接收到的TP Packet落在乱序区间，若本地用于乱序接收的BitMap指示数据包未被接收过，则TP Receiver接收此乱序包，并更新BitMap；若BitMap指示已接收过此数据包，则丢弃此数据包；EPSN值不变；不回复应答。(iv) 如果TP Packet落在无效区间，直接丢弃该TP Packet，EPSN值不变；不回复应答。

TP Sender需要根据收到的TPACK更新发送状态，维护收到的TPACK中携带的最大PSN（记为MaxPSN）；并且在TP Packet发出后启动超时重传的定时器，在超时发生时，重传所有PSN>=MaxPSN+1的TP Packet。

本章节中结合典型场景描述GoBackN重传-无快速重传，在TP Receiver接收到属于乱序区间的TP Packet和应答包丢失场景下的流程。其中TP Receiver接收到属于乱序区间的TP Packet的场景，分为首次检测到TP Packet乱序（丢包未实际发生、或丢包实际发生）、TP Packet非首次丢失、和尾丢失三种典型场景；应答包丢失分为TPACK丢失和TPACK尾丢失两种典型场景。

---

# TP Receiver接收到乱序区间TP Packet

1. 首次检测到TP Packet乱序（丢包未实际发生）

   GoBackN重传-无快速重传，在首次检测到TP Packet乱序（丢包未实际发生），即TP Receiver接收到属于乱序区间的TP Packet场景下的重传流程如[图 6-24](#_Toc226627742)所示。

   1. TP Sender发送PSN=m至PSN=m+3的TP Packet。
   2. TP Packet(PSN=m)被TP Receiver正确接收，TP Receiver回复TPACK(PSN=m)，TP Receiver更新EPSN为m+1。
   3. TP Packet(PSN=m+2)和TP Packet(PSN=m+3)到达TP Receiver，此时TP Packet(PSN=m+1)还未收到。因为TP Receiver使能乱序接收能力，乱序包TP Packet(PSN=m+2)和TP Packet(PSN=m+3)被TP Receiver正确接收。注意因为此时重传触发的条件是超时，TP Receiver无需回复TPNAK。
   4. TP Packet(PSN=m+1)在传输过程中因为网络拥塞等原因晚于TP Packet(PSN=m+2)和TP Packet(PSN=m+3)到达TP Receiver，TP Packet(PSN=m+1)携带的PSN和TP Receiver维护的EPSN相同，即此时TP Receiver收到顺序包，回复TPACK(PSN=m+3)。
   5. TP Sender收到TPACK(PSN=m+3)，因为TPACK(PSN=m+3)可以累计确认PSN<=m+3的TP Packet被正确接收，所以TP Sender会更新发送状态为PSN<=m+3的TP Packet均被正确接收，TP Sender取消超时重传计时。

![](../../../../../figures/zh-cn_image_0000002754505930.png)

**图 6-24** GoBackN重传-无快速重传，首次检测到TP Packet乱序（丢包未实际发生）传输流程

2. 首次检测到TP Packet乱序（丢包实际发生）

   GoBackN重传-无快速重传，在首次检测到TP Packet乱序（丢包实际发生）场景下的重传流程如[图 6-25](#_Toc208672677)所示。需要指出的是，这种情况在链路质量较高、丢包率非常低的场景下出现的可能性较低。

   1. TP Sender发送PSN=m至PSN=m+3的TP Packet。
   2. TP Packet(PSN=m)被TP Receiver正确接收，TP Receiver回复TPACK(PSN=m)。
   3. TP Packet(PSN=m+1)在传输过程中被丢失。
   4. TP Packet(PSN=m+2)和TP Packet(PSN=m+3)到达TP Receiver，因为TP Receiver使能乱序接收能力，乱序包TP Packet(PSN=m+2)和TP Packet(PSN=m+3)被TP Receiver正确接收。
   5. TP Sender等待TPACK的时间达到RTO，触发超时重传，开始重传PSN=m+1至PSN=m+3的TP Packet。
   6. TP Receiver正确接收TP Packet(PSN=m+1)并回复TPACK(PSN=m+3)；TP Receiver检测TP Packet(PSN=m+2)和TP Packet(PSN=m+3)为重复包，丢弃并分别回复TPACK(PSN=m+3)。

![](../../../../../figures/zh-cn_image_0000002783944823.png)

**图 6-25** GoBackN重传-无快速重传，首次检测到TP Packet乱序（丢包实际发生）传输流程

3. 非首次TP Packet丢失

   GoBackN重传-无快速重传时，非首次TP Packet丢失的重传流程与首次检测到TP Packet乱序（丢包实际发生）的重传流程类似。

4. 尾TP Packet丢失

   GoBackN重传-无快速重传时，尾TP Packet丢失的重传流程与GoBackN重传-配合快速重传时，尾TP Packet丢失的重传流程类似；因为在尾包丢失场景下，此两种重传算法触发重传的条件均为超时。

---

# TPACK丢失

GoBackN重传-无快速重传时，TPACK丢失的重传流程与GoBackN重传-配合快速重传时，TPACK丢失的重传流程类似；因为在TPACK丢失场景下，此两种重传算法触发重传的条件均为超时。

---

# GoBackN重传

GoBackN重传可以配合快速重传和超时重传使用。UB传输层在启用GoBackN重传算法-配合快速重传时，重传由TPNAK触发，TP Sender根据收到的错误应答TPNAK，重传确认接收到的TP Packet的后续所有TP Packet。TP Receiver收到TP Packet时需根据其携带的PSN判断TP Packet所在的区间（见6.4.1节）并回复应答包TPACK或TPNAK，其中TPACK为正确应答，TPNAK为错误应答。TPACK中会携带PSN信息，其标识了被TP Receiver正确并按序接收的TP Packet的最大序列号；TPNAK中携带的PSN域段标识EPSN信息。TP Sender通过TP Receiver的应答包确认TP Packet的接收状态，并根据TPNAK返回的PSN域段重传此PSN及其后续所有已发送的TP Packet。UB传输层在启用GoBackN重传算法-无快速重传时，重传完全由超时触发；TP Sender在触发超时后，重传未被TPACK确认的所有TP Packet。

GoBackN算法实现简单、重传的数据量较大，一般用于丢包率非常低的场景。在逐包负载均衡场景下，一般不配合快速重传使用，以避免不必要的重传。

GoBackN重传下，传输层应答类型由RTPH中的TPOpcode和RSPST域段联合指定：对于不携带拥塞控制扩展包头且非事务层ROL模式的应答包，TPACK由TPOpcode=0x2，RSPST=3'b000域段表征，TPNAK类型由TPOpcode=0x2、RSPST=3'b011表征。对于携带拥塞控制扩展包头或事务层ROL模式下的应答包域段设置参照6.2节相关要求。

---

# MarkPSN机制

为了避免重复重传，非首次丢失的TP Packet重传一般需要等待超时之后再次重传，而超时重传时间较难设置（见6.4.2.1节）。为此，UB协议支持在逐流负载均衡模式下启用MarkPSN机制，优化非首次丢失的TP Packet的重传性能，使非首次丢失的TP Packet可以被快速识别并再次重传，无需等待超时重传。

MarkPSN机制周期性地快速识别和重传TP Packet。MarkPSN机制将整个传输过程分为(i)新包发送阶段和(ii)丢包重传阶段，两个阶段交替进行。在新包发送阶段下，只发送新的TP Packet，对于检测为丢失的TP Packet，加入待重传集合而不进行重传；丢包重传阶段只重传上一新包发送阶段下记录的丢失的TP Packet，不发送新的TP Packet。两种阶段转移的关键变量为MarkPSN。MarkPSN由TP Sender为每个TP Channel单独维护，表示上一次丢包重传阶段转移后发出的第一个新TP Packet的PSN，初始设置为首个TP Packet的PSN。当处于新包发送阶段时，若TP Sender收到的TPSACK应答中指示大于等于MarkPSN序列号的TP Packet被接收，说明MarkPSN及以前的所有TP Packet已经被TP Receiver成功接收或已丢失，则新包发送阶段切换至丢包重传阶段。当处于丢包重传阶段时，若所有待重传的TP Packet均重传完毕，则切换回新包发送阶段，并用新发的第一个TP Packet的PSN更新MarkPSN。

新包发送阶段需要准确检测丢失的TP Packet。MarkPSN机制为每个TP Channel记录最晚发出的首次重传TP Packet的PSN（记为LastFirstRtx），用以区分首次丢失TP Packet和非首次丢失的TP Packet。TPSACK应答中指示的未接收到的TP Packet中，PSN大于LastFirstRtx的TP Packet为首次丢失的TP Packet，首次丢失的TP Packet立即被加入待重传集合；对于其它未接收到的TP Packet，因为上一轮已经重传过，可能仍然在飞行中，因而需等待TP Sender收到的TPSACK应答中指示大于等于MarkPSN序列号的TP Packet被接收（即满足新包发送阶段到丢包重传阶段的跳转条件），才可被确认为非首次丢失TP Packet并被加入待重传集合，同时TP Sender进入新一轮丢包重传阶段。

特别地，存在两种边界情况使得MarkPSN机制不生效，此时退化为超时重传：

1. 重传完成后无新TP Packet可发送；
2. TP Packet尾包丢失。

---

# TP Packet丢失重传流程

1. 首次TP Packet丢失

   当TP Sender收到指示TP Packet首次丢失的TPSACK应答时，会触发重传。为了避免重复重传，TP Sender维护HighRtxPSN，记录重传过的TP Packet的最大PSN。收到新的TPSACK时，从HighRtxPSN开始重传。

   选择性重传-配合快速重传，在TP Packet首次丢失场景下的重传流程如[图 6-26](#_Ref204965425)所示。

   1. TP Sender发送PSN=m至PSN=m+3的TP Packet。
   2. TP Packet(PSN=m)到达TP Receiver。TP Receiver根据收到的TP Packet的PSN判断该TP Packet是否为正序包。因为TP Receiver维护的EPSN=m与TP Packet(PSN=m)携带的PSN相同，TP Receiver判断TP Packet(PSN=m)为正序包，正确接收TP Packet(PSN=m)并回复TPACK(PSN=m)后更新EPSN为m+1。
   3. TP Packet(PSN=m+1)在传输过程中被丢失。
   4. TP Packet(PSN=m+2)到达TP Receiver，因为此时TP Receiver维护的EPSN为m+1，TP Receiver判断TP Packet(PSN=m+2)为乱序包，接收TP Packet(PSN=m+2)，更新维护的Bitmap；并且回复TPSACK(PSN=m,\[1,0,1])，其中PSN=m标识TP Receiver顺序接收到的最大PSN，bitMap\[1,0,1]标识TP Packet(PSN=m+1)未被正确接收，TP Packet(PSN=m)和TP Packet(PSN=m+2)均已被正确接收。为了方便描述，本章节中使用TPSACK(PSN,bitMap)的方式，在逻辑上表征TPSACK中RTPH.PSN和Bitmap所携带的信息。
   5. TP Packet(PSN=m+3)到达TP Receiver，类似地，TP Receiver回复TPSACK(PSN=m,\[1,0,1,1])，标识PSN=m+1以外的其它PSN<=m+3的TP Packet均被正确接收。
   6. TP Sender收到TPSACK(PSN=m,\[1,0,1])，仅发起TP Packet(PSN=m+1)的重传，并记录HighRtxPSN=m+1。
   7. TP Sender收到TPSACK(PSN=m,\[1,0,1,1])，指示TP Packet(PSN=m+1)未收到，但因为TP Sender维护的HighRtxPSN=m+1说明TP Packet(PSN=m+1)通过TPSACK触发过重传，TP Sender不进行重复重传。
   8. TP Receiver正确接收到TP Packet(PSN=m+1)后回复TPACK(PSN=m+3)并被TP Sender正确接收。

![](../../../../../figures/zh-cn_image_0000002754346042.png)

**图 6-26** 选择性重传-配合快速重传，首次TP Packet丢失传输流程

此外，为了减少TPSACK回复的开销，TP Receiver可以支持聚合TPSACK。

特别地，当因为TP Receiver申请不到BitMap导致乱序TP Packet被丢弃时，对应的TPSACK应答中不会携带此TP Packet的接收情况，也不会触发TP Sender对应TP Packet的重传。

2. 非首次TP Packet丢失（不使用MarkPSN机制）

   选择性重传-配合快速重传，在TP Packet出现非首次丢失，且不使用MarkPSN机制场景下的重传流程如[图 6-27](#_Toc226627745)所示。

   1. TP Packet(PSN=m+1)首次丢失后发起重传的逻辑和首次丢失重传(1)-(5)流程相同，此处不赘述。
   2. TP Sender发起TP Packet(PSN=m+1)的重传，和新包TP Packet(PSN=m+4)的传输。
   3. TP Packet(PSN=m+1)在传输过程中被再次丢失。
   4. TP Packet(PSN=m+4)到达TP Receiver，TP Receiver回复TPSACK(PSN=m, \[1,0,1,1,1])。
   5. TP Sender收到TPSACK(PSN=m, \[1,0,1,1,1])，因为无法区分此TPSACK是否为重传TP Packet(PSN=m+1)到达前发出的应答包，因此不发起TP Packet(PSN=m+1)的二次重传。
   6. TP Sender等待TPACK的时间达到RTO，触发超时重传，重传TP Packet(PSN=m+1)。
   7. TP Receiver正确接收到TP Packet(PSN=m+1)，回复TPACK(PSN=m+4)并被TP Sender正确接收。

![](../../../../../figures/zh-cn_image_0000002783864995.png)

**图 6-27** 选择性重传-配合快速重传，非首次TP Packet（无MarkPSN机制）丢失传输流程

3. 非首次TP Packet丢失（使用MarkPSN机制）

   选择性重传-配合快速重传，在TP Packet非首次丢失，且使用MarkPSN机制场景下的重传流程如[图 6-28](#_Toc205021156)所示。

   1. TP Packet(PSN=m+1)首次丢失后发起重传的逻辑和首次丢失重传(1)-(5)流程相同，此处不赘述。
   2. TP Sender发起TP Packet(PSN=m+1)的重传，和新包TP Packet(PSN=m+4)的传输。因为TP Packet(PSN=m+4)为重传TP Packet发送后发出的第一个TP Packet，TP Sender需要记录MarkPSN=m+4。
   3. TP Packet(PSN=m+1)在传输过程中被再次丢失。
   4. TP Packet(PSN=m+4)到达TP Receiver，TP Receiver回复TPSACK(PSN=m,\[1,0,1,1,1])。
   5. TP Sender收到TPSACK(PSN=m,\[1,0,1,1,1])，确认了除PSN=m+1以外的PSN<=m+4的TP Packet均被接收。因为此时TP Sender维护的MarkPSN=m+4，且TP Packet(PSN=m+4)被正确接收，此时可以重传TP Packet(PSN=m+1)。
   6. TP Receiver正确接收到Packet(PSN=m+1)后回复TPACK(PSN=m+4)并被TP Sender正确接收。

![](../../../../../figures/zh-cn_image_0000002754505932.png)

**图 6-28** 选择性重传-配合快速重传，非首次TP Packet（使用MarkPSN机制）丢失传输流程

4. 尾TP Packet丢失

   选择性重传-配合快速重传，在TP Packet尾丢失场景下的重传流程如[图 6-29](#_Toc208672681)所示。

   1. TP Sender发送PSN=m至PSN=m+4的TP Packet。
   2. TP Packet(PSN=m+1)和TP Packet(PSN=m+4)在传输过程中被丢失。
   3. 与首次TP Packet场景中的流程类似，TP Sender在收到TPSACK(PSN=m, \[1,0,1])后开始重传TP Packet(PSN=m+1)并被TP Receiver成功接收。
   4. 因为TP Receiver无法检测尾包丢失，TP Sender等待TPACK的时间达到RTO，触发超时重传，重传TP Packet(PSN=m+4)。

![](../../../../../figures/zh-cn_image_0000002783944825.png)

**图 6-29** 选择性重传-配合快速重传，尾TP Packet丢失传输流程

---

# TPACK/TPSACK丢失重传流程

1. TPACK丢失

   选择性重传-配合快速重传时，TPACK丢失的重传流程与GoBackN重传-配合快速重传时，TPACK丢失的重传流程类似。

2. 尾TPACK丢失

   选择性重传-配合快速重传时，尾TPACK丢失的重传流程与GoBackN重传-配合快速重传时，尾TPACK丢失的重传流程类似。

3. TPSACK丢失

   选择性重传-配合快速重传，在TPSACK丢失场景下的重传流程如[图 6-30](#_Toc208672682)所示。

   1. TP Sender发送PSN=m至PSN=m+3的TP Packet。
   2. TP Packet(PSN=m+1)在传输过程中被丢失。
   3. TP Receiver在收到TP Packet(PSN=m+2)时回复TPSACK(PSN=m,\[1,0,1])；类似地，在收到TP Packet(PSN=m+3)时回复TPSACK(PSN=m,\[1,0,1,1])。
   4. TPSACK(PSN=m,\[1,0,1])在传输过程中被丢失。
   5. TP Sender在收到TPSACK(PSN=m,\[1,0,1,1])后确认PSN=m+1以外的其它PSN<=m+3的TP Packet均被正确接收，发起TP Packet(PSN=m+1)的重传。
   6. TP Receiver正确接收到Packet(PSN=m+1)后回复TPACK(PSN=m+3)并被TP Sender正确接收。

![](../../../../../figures/zh-cn_image_0000002754346044.png)

**图 6-30** 选择性重传-配合快速重传，TPSACK丢失传输流程

1. 尾TPSACK丢失

   选择性重传-配合快速重传时，尾TPSACK丢失的重传流程与GoBackN重传-配合快速重传时，TPACK丢失的重传流程类似；因为在尾包丢失场景下，此两种重传算法触发重传的条件均为超时。

---

# 选择性重传-配合快速重传

一般来说，在TP Packet不会因为路由产生乱序的场景下（如启用逐流负载均衡场景），选择性重传可以配合快速重传使用。

本章节中结合典型场景描述选择性重传-配合快速重传算法，在TP Packet丢失或应答包丢失场景下的流程。其中TP Packet丢失，分为首次丢失、非首次丢失、和尾丢失三种典型场景；应答包丢失区分TPACK丢失或TPACK尾丢失两种典型场景。其中非首次丢失又分为不使用MarkPSN机制的场景和使用MarkPSN机制的场景。

---

# 选择性重传-无快速重传

在TP Packet会因为路由产生乱序（如启用逐包负载均衡场景）的场景下，选择性重传一般不启用快速重传，且此时需要使能TP Receiver的乱序接收能力。在此类场景下，TP Receiver接收到乱序TP Packet并不意味着一定发生了TP Packet丢失，用户可以配置TP Receiver设置累计接收的乱序TP Packet数量作为返回TPSACK的触发条件，用于减少连续收到乱序TP Packet时TPSACK的发送开销。

本章节中结合典型场景描述选择性重传-无快速重传，在TP Receiver接收到属于乱序区间的TP Packet和应答包丢失场景下的流程。其中TP Receiver接收到属于乱序区间的TP Packet的场景，分为首次检测到TP Packet乱序（丢包未实际发生、或丢包实际发生）、TP Packet非首次丢失、和尾丢失三种典型场景。

---

# TP Receiver接收乱序区间TP Packet

1. 首次检测到TP Packet乱序（丢包未实际发生）

   选择性重传-无快速重传，在首次检测到TP Packet乱序（丢包未实际发生），即TP Receiver接收到属于乱序区间的TP Packet场景下的重传流程如[图 6-31](#_Toc205021159)所示。

   1. TP Sender发送PSN=m至PSN=m+3的TP Packet。
   2. TP Packet(PSN=m+1)在传输过程中因为网络拥塞等原因晚于TP Packet(PSN=m+2)和TP Packet(PSN=m+3)到达TP Receiver。
   3. TP Receiver在收到TP Packet(PSN=m+2)和TP Packet(PSN=m+3)时分别回复TPSACK(PSN=m, \[1,0,1])和TPSACK(PSN=m, \[1,0,1,1])。
   4. TP Sender在收到TPSACK(PSN=m, \[1,0,1])和TPSACK(PSN=m, \[1,0,1,1])后确认PSN=m+1以外的其它PSN<=m+3的TP Packet均被正确接收。
   5. TP Receiver在收到TP Packet(PSN=m+1)后回复TPACK(PSN=m+3)。
   6. TP Sender收到TPACK(PSN=m+3)，因为TPACK(PSN=m+3)可以累计确认PSN<=m+3的TP Packet被正确接收，所以TP Sender会更新发送状态为PSN<=m+3的TP Packet均被正确接收，TP Sender取消超时重传计时。

![](../../../../../figures/zh-cn_image_0000002783864997.png)

**图 6-31** 选择性重传-无快速重传，首次TP Packet丢失（丢包未实际发生）传输流程

2. 首次TP Packet丢失（丢包实际发生）

   选择性重传-无快速重传，在首次检测到TP Packet乱序（丢包实际发生），即TP Receiver接收到属于乱序区间的TP Packet场景下的重传流程如[图 6-32](#_Toc205021160)所示。

   1. TP Sender发送PSN=m至PSN=m+3的TP Packet。
   2. TP Packet(PSN=m+1)在传输过程中被丢失。
   3. TP Receiver在收到TP Packet(PSN=m+2)和TP Packet(PSN=m+3)时分别回复TPSACK(PSN=m, \[1,0,1])和TPSACK(PSN=m, \[1,0,1,1])。
   4. TP Sender等待TPACK的时间达到RTO，触发超时重传，重传TP Packet(PSN=m+1)。
   5. TP Receiver正确接收到Packet(PSN=m+1)后回复TPACK(PSN=m+3)并被TP Sender正确接收。

![](../../../../../figures/zh-cn_image_0000002754505934.png)

**图 6-32** 选择性重传-无快速重传，首次TP Packet丢失（丢包实际发生）传输流程

3. 非首次TP Packet丢失

   选择性重传-无快速重传时，非首次TP Packet丢失的重传流程与选择性重传-配合快速重传时，非首次TP Packet丢失的重传流程类似。

4. 尾TP Packet丢失

   选择性重传-无快速重传时，尾TP Packet丢失的重传流程与选择性重传-配合快速重传时，尾TP Packet丢失的重传流程类似。

---

# TPACK/TPSACK丢失

选择性重传-无快速重传时，TPACK/TPSACK丢失的重传流程与选择性重传-配合快速重传时，TPACK/TPSACK丢失的重传流程类似，因为在TPACK/TPSACK丢失场景下，此两种重传算法触发重传的条件均为超时。

---

# 选择性重传

在UB传输层启用选择性重传时，TP Sender根据TPSACK携带的TP Packet接收情况，只重传TP Receiver未收到的TP Packet，不重传已经被TP Receiver正确接收的TP Packet。选择性重传机制相比GoBackN重传，重传的数据量小，但实现相对复杂，且需要TP Receiver支持乱序接收，即TP Receiver可以正确接收一定乱序范围内的乱序包（见6.5.1.4.1节）。选择性重传一般用于链路质量较低、丢包率相对较高的场景。

启用选择性重传时，TP Receiver本地维护BitMap，记录接收到的TP Packet的PSN。TP Receiver收到TP Packet时需根据TP Packet携带的PSN判断其所在的区间（见6.4.1节）并回复应答包TPACK或TPSACK，其中TPACK为正确应答，TPSACK为选择性应答。TP Receiver回复的应答包中会携带PSN信息，其标识了被TP Receiver正确并按序接收的TP Packet的最大序列号；TPSACK中还额外携带了标识TP Packet详细接收情况的SAETPH.BitMap，表征序列号在\[RTPH.PSN, RTPH.PSN+SAETPH.BitMapSize-1]范围内的TP Packet接收情况。TP Sender通过TP Receiver的应答包确认TP Packet的发送状态，并根据TPSACK返回的BitMap域段重传未被确认接收的TP Packet。

TP Receiver收到TP Packet时需根据其携带的PSN判断其所在的区间，并发送TPACK/TPSACK应答包，是否发送TPSACK取决于TP Receiver维护的BitMap范围内是否存在乱序包。(i) 如果TP Packet是正序包，则TP Receiver正常接收，EPSN更新为接收到的最大正序包的PSN+1；若此时TP Receiver的BitMap中没有乱序包，回复TPACK，其中RTPH.PSN域段携带的PSN值为EPSN-1；若此时TP Receiver的BitMap中存在乱序包，回复TPSACK，其中RTPH.PSN域段携带的PSN值与BitMap\[0]所表征的PSN相同，TP Sender根据BitMap中第一个0值的前一个PSN确定被顺序接收的最大PSN。(ii) 如果TP Receiver接收到的TP Packet落在重复区间，丢弃TP Packet，EPSN值不变；类似地，依据接收端TP Receiver的BitMap中是否存在乱序包，回复TPACK/TPSACK。(iii) 如果TP Receiver接收到的TP Packet落在乱序区间，EPSN值不变；回复TPSACK。(iv) 如果TP Packet落在无效区间，直接丢弃TP Packet，EPSN值不变；不回复应答。

TP Sender接收到TPSACK时，若MaxRcvPSN（TP Receiver收到的最大PSN）< BitMap所能表达的最大PSN，即RTPH.PSN + BitMapSize（其中BitMapSize表征标识的bit数），则重传PSN区间\[RTPH.PSN+1，MaxRcvPSN]中TP Receiver未收到的TP Packet；否则重传PSN区间\[RTPH.PSN+1，RTPH.PSN+BitMapSize]中TP Receiver未收到的TP Packet。上述设计考虑MaxRcvPSN可能大于等于TPSACK包BitMap所能代表的最大PSN的情况。例如，TP Receiver收到乱序包，但申请不到BitMap，TP Receiver丢弃此乱序包，但MaxRcvPSN仍更新为此PSN。MaxRcvPSN单调递增。

选择性重传可以配合快速重传和超时重传使用，两者的重传触发条件不同：在启用快速重传时，TP Sender在收到TPSACK时更新TP Packet被接收的状态并立即开始重传；在不启用快速重传时，TP Sender在收到TPSACK时仅做TP Packet接收状态的更新，等待超时后触发重传。

TP Receiver发送的应答包类型由RTPH的TPOpcode和RSPST域段联合指定：对于不携带拥塞控制扩展包头且非事务层ROL模式的应答包，TPACK由TPOpcode=0x2，RSPST=3'b000域段表征，TPSACK类型由TPOpcode=0x5表征。对于TPSACK类型，需携带SAETPH包头，用于携带指示TP Receiver接收TP Packet情况的BitMap域段和标识TP Receiver收到的最大PSN的MaxRcvPSN域段，SAETPH包头应符合6.2.3节相关要求。

---

# 重传机制

UB传输层支持GoBackN重传和选择性重传两种重传机制，其规定了重传的TP Packet范围，其中选择性重传UB传输层可选支持。在两种重传机制下，依据重传触发条件又可以配合快速重传或超时重传。UB使用快速重传作为重传触发条件时，在TP Sender收到错误应答后，立即进行重传；超时重传则需TP Sender等待重传超时时间（Retransmission Timeout，RTO）后才启动重传。超时重传必须启用，快速重传可选启用；在两者同时启用时，超时重传作为快速重传的兜底机制存在：例如在尾包丢失发生时，会触发超时重传。因为超时重传默认启用，为了避免混淆，本章节中将UB支持的重传算法分为GoBackN重传-配合快速重传、GoBackN重传-无快速重传、选择性重传-配合快速重传和选择性重传-无快速重传，分别进行描述。

UB传输层使用的重传算法可由用户配置，且上述四种重传算法适用的场景如[表6-7](#_Toc240325256)所示。当路由可能会引起乱序接收时（即通过同一TP Channel传输的TP Packet在网络中使用多路径传输，如使用逐包负载均衡），为了避免不必要的重传，一般不使用快速重传作为重传触发条件。

**表 6-7**  重传算法推荐使用场景描述

---

# 重传触发条件

UB使用快速重传作为重传触发条件时，在TP Sender收到错误应答后，立即进行重传；超时重传则需TP Sender等待RTO后才启动重传，重传未被确认接收的TP Packet。本章节详细描述超时重传的详细设计。

示例：超时重传计时器设置逻辑示例

在一轮计时流程中，发送第一个新包时启动计时器，收到TPACK/TPSACK应答包携带的PSN大于等于TP Sender最小未被确认的TP Packet PSN时重置计时器，在确认此轮所有TP Packet接收成功后关闭计时器，否则在达到所设定的超时时间后进行重传并重置计时器。

UB传输层可选两种超时方式，分别为静态超时和动态超时，UB传输层采用超时重传时，至少支持静态超时或动态超时的一种，同时推荐基于TP Channel粒度分别设计超时时间，其中静态超时时间配置后固定不变，动态超时的超时时间在连续超时重传时，随重传次数动态变化。

示例：静态超时时间配置示例

静态超时时间在建立TP Channel时可配置，配置的时间阈值可在\[512μs,16ms,128ms,4s]中选择。

动态超时时间采用指数退避的原则，下一次重传间隔是上一次重传间隔的2^N倍。动态超时重传的超时间隔计算公式：RTO = Base\_time \* 2^(N\*Times)。Base\_time表示首次超时时间间隔，Base\_time取值范围为4~2097152，单位μs；一般建议Base\_time设置为和RTT（Round-Trip Time）正相关，UB支持通过测量得到RTT；N为用户可配置的超时间隔系数；Times表示当前已超时重传次数，Times初始值为0，每超时重传一次Times加一，最大允许重传次数可设置，连续超时重传次数超过设置的最大重传次数时，判定为路径不可达，UB支持上报携带重传超过次数的错误类型CQE到事务层。

示例：动态超时时间配置示例

设置N=3，最大重传次数=7，第1次超时重传周期设置为20μs，则7次重传的间隔如[表6-8](#_Toc226627944)所示。

**表 6-8**  动态超时重传间隔表

超时间隔逐次增大，比固定超时间隔的好处在于：

1. 首次超时重传间隔小，有利于快速重传尾丢失的TP Packet，有助于误码丢包等非拥塞场景造成的偶发性丢包进行快速恢复。

2. 当网络出现拥塞时，会导致RTT变长。通过逐次增加超时重传时间，相比设置较小的超时时间，可以减少无效重传，避免网络带宽的浪费；相比设置较大的超时时间，可以减少尾包丢失时的等待时间。

3. TPEP感知的一条端到端的TP Channel在网络上存在多条可达路径。当多平面网络故障导致一条路径不可达时，可能会发生需要路由重新收敛的情况。而TPEP连续超时重传一定次数后，会判定传输路径不可达。当超时间隔设置较小时，可能导致TPEP判定传输路径不可达所经历的时间小于路由下发所需时间，从而误判传输路径不可达。

---

# PSN机制

UB可靠传输服务使用PSN（Packet Sequence Number）机制检测TP Packet是否为正序包。PSN是为TP Sender发送的每个TP Packet分配的单调递增序列号，其唯一标识了TP Packet在隶属同一TP Channel的TP Packet中的位置。特别地，事务层ROL模式下PSN还承担事务保序的功能。

TP Sender负责对非重传TP Packet进行PSN的顺序编号，TP Sender发出的TP Packet携带的PSN标识了其序列号；TP Receiver发出的TPACK和TPSACK应答包携带的PSN标识了被正序接收TP Packet的最大序列号，TPNAK应答包携带的PSN标识了TP Receiver期望接收的PSN （Expected PSN，EPSN），其中TP Packet特指UB传输层根据事务层下发的操作拆分成的数据包。建立TP Channel时，TP Sender和TP Receiver双方协商PSN初始值，PSN初始值在0~(2^24-1)之间随机。每个TP Channel独立维护PSN。

TP Sender维护PSN，初始值设置为协商后的PSN值，TP Sender在发送的TP Packet的RTPH.PSN域段中携带TP Sender所维护的PSN，每顺序发出一个TP Packet后，其本地维护的PSN值增加1。TP Packet以外的其它packet（即传输层应答包，如TPACK等）不占用PSN，不会导致PSN的增加。TP Receiver维护期望收到的EPSN，EPSN为TP Receiver期望收到的下一个TP Packet的PSN，即期望收到的正序PSN，其初始值为双方协商的PSN初始值。TP Receiver接收TP Packet时，根据TP Packet的PSN和所维护的EPSN判断此TP Packet为正序包还是非正序包。TP Receiver检查TP Packet携带的PSN与其维护的EPSN是否相等；若相等，说明此TP Packet为正序包，TP Receiver接收该TP Packet，EPSN增加1；若不相等，则说明此TP Packet非正序包，EPSN不变。TP Receiver收到非正序包时，需要判断TP Packet落在重复区间、乱序区间、还是无效区间。重复区间表示TP Receiver先前已经接收到的TP Packet所在的区间，TP Receiver丢弃该TP Packet。当TP Receiver使能乱序接收时，需设置乱序区间，乱序区间范围起始值为EPSN+1，区间大小为所设置的最大允许的乱序程度；落在乱序区间内的TP Packet被正常接收。EPSN、重复包区间和乱序区间之外的PSN区间为无效区间，TP Receiver丢弃该TP Packet。

PSN位宽24bits，其表示范围为0~2^24-1。当PSN超过24bits表示范围时，高位溢出。TP Sender被允许发出的TP Packet的最大PSN减去等待应答的最小PSN应不超过2^23-1。以下举例说明：

1. 等待应答的最小PSN=0，允许发送的最大PSN=2^23-1（8,388,607）；
2. 等待应答的最小PSN=2^23（8,388,608），允许发送的最大PSN=2^24-1（16,777,215）；
3. 等待应答的最小PSN=5*2^21（10,485,760），允许发送的最大PSN=9*2^21-1（18,874,367），9\*2^21-1超过24bits的表示范围，高位溢出，即允许发送的最大PSN=2^21-1（2,097,151）。

PSN区间图如[图 6-16](#_Toc226627734)所示。\[EPSN-2^23,EPSN-1]为最大重复包区间。乱序区间大小可被配置为 \[128,256,512,1024,2048]中的值。

![](../../figures/zh-cn_image_0000002754505926.png)

**图 6-16** PSN区间图

示例：PSN使用示例

事务操作和事务响应（如TAACK）在TP Sender拆分并封装成TP Packet进行传输，并共用一套PSN，传输层应答包TPACK/TPNAK/TPSACK不属于TP Packet范畴，不与TP Packet共用PSN。如[图 6-17](#_Toc240324945)所示， UBPU A和UBPU B通过一个TP Channel互发流量，A和B分别维护一套PSN，UBPU A往UBPU B发送TP Packet时，使用APSN设置PSN，初始化为10；类似地，UBPU B往UBPU A发送TP Packet时使用BPSN，初始化为0。为了突出PSN的使用，图中省略了事务层和传输层的交互过程，并且假设Write操作长度正好为一个TP Packet。UBPU A往UBPU B发送承载事务层Write操作的TP Packet，携带PSN为APSN的初始值10，当UBPU B成功收到此TP Packet后，回复TPACK应答且应答中设置的PSN为10。由于Write操作仅被拆分成单个TP Packet，该TP Packet 的成功接收将直接触发事务操作的完成。UBPU B的事务层处理完该操作后，会回复 TAACK，此TAACK在传输层会被封装成一个 TP Packet，其携带的PSN为BPSN的初始值0。UBPU B往UBPU A发送承载事务层Write操作的TP Packet过程与上述过程类似。

![](../../figures/zh-cn_image_0000002783944819.png)

**图 6-7** PSN使用示例

---

# TP Receiver接收TP Packet

TP Receiver接收TP Packet的处理流程如下：

1. TP Packet接收
   TP Receiver接收对应的TP Packet。

2. 提交事务层
   CTP模式下，每个TP Packet都携带一个完整的事务操作。因此TP Receiver接收到TP Packet时，直接通知事务层执行该TP Packet对应的事务操作。

3. 操作接收完成检查（事务层）
   事务层执行事务操作成功后，若返回TAACK给TP Receiver，传输层将该TAACK作为TP Packet发出；注意此时该TP Receiver转换为TP Sender的角色发送载荷为TAACK的TP Packet，对端传输层接收后会执行其TP Receiver逻辑接收TP Packet。

---

# TP Sender发送TP Packet

TP Sender发送TP Packet的处理流程如下：

1. 操作码生成

   CTPH中操作码TPOpcode长度为2bits，CTP下，事务层下发的事务操作均可用一个TP Packet承载，设置TPOpcode\[1:0]的值为0x0。

2. 载荷生成

   有效载荷的长度必须介于0~传输层MTU之间。

---

# TP Receiver接收TP Packet

TP Receiver接收TP Packet的处理流程如下：

1. TP Packet接收
   根据TP Packet中的RTPH. DstTPN找到对应的TP上下文，接收对应TP Packet。

2. PSN校验
   TP Receiver根据维护的EPSN字段与TP Packet携带的PSN进行校验，具体处理逻辑见6.4.1节。

3. 提交事务层
   将TP Packet中的Payload提交事务层。

4. 操作接收完成检查

TP Receiver需检查收到的TP Packet是否为当前操作的最后一个TP Packet，该信息通过RTPH中的TPOpcode\[7]（即last标记）来确定，当前操作的编号由RTPH中的TPMSN确定。若last标记为0，说明TP Packet不是当前操作的最后一个TP Packet。若last标记为1，则说明TP Packet是当前操作的最后一个TP Packet。若已接收到当前操作的最后一个TP Packet，且之前的所有TP Packet也都接收完毕，说明当前操作已被完整接收，传输层通知事务层编号为TPMSN的操作接收完成，事务层可以执行该操作。事务层执行操作成功后，若返回TAACK给TP Receiver，传输层将该TAACK作为TP Packet发出；注意此时该TP Receiver转换为TP Sender的角色发送载荷为TAACK的TP Packet，对端传输层接收后会执行其TP Receiver逻辑接收TP Packet并发出TPACK/TPNAK/TPSACK。

---

# TP Receiver发送传输层应答

三种传输层应答的生成逻辑见6.4.2节。特别地，传输层应答还可用于携带事务层的应答信息（见7.3.1节）。

---

# TP Sender接收处理传输层应答

1. 传输层应答类型包含TPACK/TPNAK/TPSACK三种类型，TP Sender处理应答包逻辑见6.4.2节。

---

# TP Sender发送TP Packet

TP Sender发送TP Packet的处理流程如下：

1. TP Channel选择

2. 传输层从事务层接收事务操作，通过事务信息得到TPN或TPGN（TPG编号），选中相应的TP Channel或TPG来传输数据；若使用TPG，还需根据TPG Context，以一定的策略（见6.5.1.1节）根据事务操作的粒度选择一条合适的TP Channel传输数据。

3. PSN生成

4. TP Sender会将事务层下发的操作以传输层MTU（Maximum Transmission Unit）的大小切分为TP Packet进行传输。TP Sender必须在TP Packet的RTPH中设置PSN。

5. TP Sender根据当前维护的PSN值为TP Packet进行编号。TP Sender每生成一个非重传的TP Packet后，当前PSN的值加一。

6. 根据以上规则，设当前PSN为curr\_PSN，下一个PSN为next\_PSN，则next\_PSN = (curr\_PSN + 1) mod 2^24。再次生成TP Packet包时，令curr\_PSN = next\_PSN，然后继续计算出next\_PSN。

7. 操作码生成

8. RTPH中操作码TPOpcode长度为8bits，其中TPOpcode\[6:0]表示packet类型，该场景下类型为TP Packet，因此TPOpcode\[6:0]的值应设置为1；TPOpcode\[7]（记为last标记）表示该TP Packet是否为当前事务操作的最后一个TP Packet，last标记为0时，此TP Packet非当前操作的最后一个TP Packet；last标记为1时，此TP Packet为当前事务操作的最后一个TP Packet。

9. 载荷生成

10. 如果操作码指定了当前TP Packet为非当前操作的最后一个TP Packet，则传输层有效载荷（指事务层数据，不包含事务层包头）的长度必须等于一个传输层MTU，如果操作码指定了当前TP Packet为当前操作的最后一个TP Packet，则有效载荷的长度必须介于0至传输层MTU之间。当事务操作对应的有效载荷总长度超过一个MTU，即传输层需要执行切包时，最后一个TP Packet的有效载荷长度必须大于0。

---

# CTP传输层模式

UB协议要求CTP联合其下层协议栈，对事务层提供可靠传输服务。本规范中描述一种CTP实施例，CTP可将可靠传输机制卸载至下层协议栈：CTP不生成传输层应答包和提供重传机制，配合链路层提供的点到点重传功能，在UBPU直连场景或链路质量较高场景下，为事务层提供可靠传输服务。在此场景下，packet丢失可能性低，因此不需要使用开销较大的端到端重传机制保证可靠性。

CTP还提供粗粒度的拥塞管理机制（见6.5节和6.6.2节）。

---

# RTP传输层模式

RTP（Reliable Transport）提供可靠传输服务。可靠传输服务基于传输端点（Transport Endpoint，TPEP）为事务层提供端到端可靠传输服务，保证传输发送方（Transport Sender，TP Sender）发送的TP Packet可靠地送达传输接收方（Transport Receiver，TP Receiver），并确保同一TP Packet只会上报事务层执行一次（exactly once）。

RTP提供的可靠传输服务包括PSN机制和TP Packet重传机制在内的可靠传输机制（见6.2节）。TP Packet通过packet序列号（Packet Sequence Number，PSN）进行编号，PSN唯一标识了TP Packet在属于同一TP Channel的一组TP Packet中的位置，是可靠传输机制实现的前提。TP Sender和TP Receiver进行TP Packet传输前，需协商一致建立TP Channel并且在传输过程中维护数据传输的上下文，TP Channel建立流程的具体实现方式不在本规范定义。TP Receiver根据所接收到的PSN，检测TP Packet的PSN，并对TP Sender回复相应的应答包。应答包类型包括传输正确应答（Transport Acknowledgement，TPACK）、传输错误应答（Transport Negative Acknowledgement，TPNAK）和传输选择性应答（Transport Selective Acknowledgement，TPSACK）。TP Sender根据收到的应答包更新TP Packet的接收状态；若TP Sender检测到丢包，根据所启用的重传算法进行重传。

RTP提供的可靠传输服务流程如[图 6-15](#_Toc205021141)所示。

1. TP Sender发送携带PSN的TP Packet，PSN根据发送的非重传TP Packet数量依次递增。
   1. TP Receiver根据收到的TP Packet的PSN判断该TP Packet是重复包、正序包、乱序包还是位于无效区间的包，并通过向TP Sender发送应答包TPACK/TPNAK/TPSACK告知TP Packet送达情况。
   2. TP Sender根据应答包TPACK/TPNAK/TPSACK信息更新已发送TP Packet的送达情况，如果收到TPNAK或TPSACK，还需要重传发生丢失的TP Packet。

![](../../figures/zh-cn_image_0000002783864989.png)

**图 6-15** 可靠传输服务流程

特别地，RTP传输模式提供捎带事务层应答的能力，供事务层ROI、ROT和ROL模式（见7.3.1节相关要求）使用。具体地，事务层ROL模式下，传输层应答包承载事务层TAACK应答。此外，传输层应答可以携带事务层响应TAACK，或RNR、Page Fault等事务层错误信息（事务层应答类型由RTPH中的RSPST和RSPINFO域段联合指定）。

RTP提供基于TP Channel粒度的UBPU多端口间负载均衡（见6.5.1节）和拥塞控制机制（见6.6.1节）。RTP的TP Channel可被属于多个Initiator和Target对的不同事务操作共享。

---

# UTP传输层模式

UTP的不可靠传输服务提供了无连接、尽力而为的传输服务，不保证TP Sender发送的TP Packet可以正确到达TP Receiver。UTP无需建立TP Channel，不生成传输层应答包，也不支持重传机制。
