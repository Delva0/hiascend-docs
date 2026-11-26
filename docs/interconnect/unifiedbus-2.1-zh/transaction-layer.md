# 概述

事务层位于传输层之上，向上层提供多种事务服务以及事务操作能力。事务层接收上层编程模型（包括Load/Store同步访问、URMA异步访问）等的事务调用，联合下层协议完成Initiator、Target之间的事务操作。为优化传输效率，针对Load/Store同步访问发起的事务操作，如内存读写，事务层可选使用TP Bypass模式以及精简包格式。

![](../figures/zh-cn_image_0000002783944829.png)

**图 7-1** 事务层概览

事务层提供可靠事务服务以及不可靠事务服务两种模式。针对可靠事务服务，事务层除要求下层协议保证事务层包可靠传输外，针对可处理的异常（如资源不足），事务层支持事务重传，针对不能处理的异常，事务层应将事务状态上报给上层，由上层完成异常处理；针对不可靠事务服务，事务层不要求下层协议提供可靠性，且事务层不会对异常事务做重传处理。在多个事务需要处理时，有些事务和其它事务之间有特定的顺序要求，包括执行顺序以及完成顺序。事务层通过多种机制保证有顺序要求的事务按照指定顺序执行或者完成。

根据是否提供可靠性以及执行序保证，事务层提供Reliable and Ordered by Initiator（ROI）、Reliable and Ordered by Target（ROT）、Reliable and Ordered by Lower layer（ROL）、Unreliable and Non-Ordering（UNO）4种事务服务模式，供上层调用。每种事务操作可使用的事务服务模式见7.4节。不同的事务服务模式由于在可靠以及保序方面的要求不同，对下层协议要求也不同，配合关系见7.3.4节。

为保障事务操作的安全性，事务层交互过程中支持携带访问凭据，用于访问权限控制。校验机制包括对内存操作的权限校验、对消息对象访问的权限校验等。

UB事务层具有以下核心特点：

1. 统一的事务操作，支持被不同编程模型使用。

2. 提供多种事务服务模式，满足事务操作在可靠、保序上的差异化要求。

3. 提供安全机制，保障事务操作安全执行。

4. 针对Load/Store同步访问发起的事务，可采用TP Bypass模式以及精简包格式，提升传输效率。

---

# AcknowledgeTransaction Header（ATAH）

ATAH是所有事务响应必须包含的事务层包头。包括完整格式以及精简格式，和BTAH格式对应，即如果BTAH采用完整格式，ATAH也应采用完整格式，如果BTAH采用精简格式，ATAH也应采用精简格式。

完整ATAH格式如下：

**图 7-5** 完整ATAH格式

精简ATAH格式如下：

**图 7-6** 精简ATAH格式

各域段描述如下：

**表 7-3**  ATAH域段

不同事务响应使用的包格式如下：

**表 7-4**  事务响应包格式

注：\[\*]为可选包头，是否携带见7.4节。

---

# Basic Transaction Header（BTAH）

BTAH是所有事务请求必须包含的事务层包头。BTAH包括完整格式以及精简格式。当CFG=9或者(CFG=7\&NTH.NLP=4)时，采用精简格式，其他情况采用完整格式。

完整BTAH格式如下：

**图 7-2** 完整BTAH格式

CFG=9时的精简BTAH格式如下：

**图 7-3** 精简BTAH格式（CFG=9）

CFG=7\&NTH.NLP=4时的精简BTAH格式如下：

**图 7-4** 精简BTAH格式（CFG=7\&NTH.NLP=4）

BTAH包含域段如下所示：

**表 7-1**  BTAH域段

不同事务操作使用的包格式如下表所示：

**表 7-2**  不同事务操作包格式

注：\[\*]为可选包头，是否携带见7.4节。

---

# Byte Enable Extended Transaction Header（BEETAH）

BEETAH用于指示Payload的字节有效情况。Write\_with\_be、Writeback\_with\_be应携带该扩展头。

BEETAH格式如下（以8B为例）：

**图 7-16** BEETAH格式（以8B为例）

各域段描述如下：

**表 7-12**  BEETAH域段

---

# Immediate Extended Transaction Header（IMMETAH）

IMMETAH携带立即数信息，Target会将立即数存放至CQE内上报给用户。Send\_with\_immediate和Write\_with\_immediate应携带该扩展头。

IMMETAH格式如下：

**图 7-14** IMMETAH格式

各域段描述如下：

**表 7-10**  IMMETAH域段

---

# Management Extended Transaction Header（MGMTETAH）

Management事务应携带该扩展头。包格式见10.2.2节。

---

# Memory Access Extended Transaction Header（MAETAH）

MAETAH携带内存访问中Target内存段（见8.2.1.1节）的地址信息、数据长度和TokenID。MAETAH包含完整格式以及精简格式，和BTAH格式对应，即如果BTAH采用完整格式，MAETAH也应采用完整格式，如果BTAH采用精简格式，MAETAH也应采用精简格式。

完整MAETAH格式如下：

**图 7-7** 完整MAETAH格式

CFG=9时的精简MAETAH格式如下：

**图 7-8** 精简MAETAH格式（CFG=9）

CFG=7\&NTH.NLP=4时的精简MAETAH格式如下：

**图 7-9** 精简MAETAH格式（CFG=7\&NTH.NLP=4）

各域段描述如下：

**表 7-5**  MAETAH域段

---

# Message Target Extended Transaction Header（MTETAH）

MTETAH用于描述Target处理消息事务的对象信息，即事务队列RQ信息（见8.2.3节节），事务层中使用TCID（Target Context ID）作为消息事务处理对象的索引。携带该扩展头时，BTAH.MT\_EN应置为1。

MTETAH格式如下：

**图 7-10** MTETAH格式

各域段描述如下：

**表 7-6**  MTETAH域段

---

# Notify Extended Transaction Header（NTFETAH）

NTFETAH携带Notify数据和该数据要写入的地址信息以及访问凭据。Write\_with\_notify应携带该扩展头。

NTFETAH格式如下：

**图 7-15** NTFETAH格式

各域段描述如下：

**表 7-11**  NTFETAH域段

---

# Offset Extended Transaction Header（OFSTETAH）

OFSTETAH携带偏移量信息，用于指示该包在事务层多个包内的偏移位置。

OFSTETAH格式如下：

**图 7-13** OFSTETAH格式

各域段描述如下：

**表 7-9**  OFSTETAH域段

---

# Payload（PLD）

Payload用于承载数据内容，搭配事务层包头使用，网络传输字节序格式如下（以8 Bytes payload为例）。

---

# Task ID Extended Transaction Header（TAIDETAH）

TAIDETAH携带Task ID信息，用于Initiator索引到对应的事务。

TAIDETAH格式如下：

**图 7-12** TAIDETAH格式

各域段描述如下：

**表 7-8**  TAIDETAH域段

---

# TokenValue Extended Transaction Header（TVETAH）

TVETAH携带TokenValue，用于Target安全校验（见8.2.4节）。如果不启用访问权限校验，则无需携带该扩展头。携带该扩展头时，BTAH.TV\_EN应置为1。

对于Send/Send\_with\_immediate事务请求，该域段用于Jetty/JFR/Jetty Group（见8.2.2.3节）的安全校验，Target基于MTETAH的TCID索引到TokenValue进行安全校验。当Payload长度为0时，Jetty/JFR/Jetty Group仍需进行安全校验。

对于Read/Atomic/Write事务请求，该域段用于Target内存段的安全校验，Target基于MAETAH的TokenID索引到TokenValue进行安全校验。当Payload长度为0时，访问Target内存段时无需进行安全校验。

TVETAH格式如下：

**图 7-11** TVETAH格式

各域段描述如下：

**表 7-7**  TVETAH域段

---

# User Defined Extended Transaction Header（UDETAH）

UDETAH可携带厂商自定义内容，其长度为4 Bytes，由BTAH.UD\_Flag域段指示是否携带UDETAH。

**图 7-17** UDETAH格式

**表 7-13**  UDETAH域段

---

# 与下层配合关系

事务层提供可靠事务服务时，分为包传输可靠性以及事务执行可靠性。包传输可靠性依赖下层协议保证。

事务层可根据上层需要提供事务保序能力。当采用Initiator保序（ROI模式）或Target保序（ROT模式）时，事务层包可多路径传输，以充分利用网络带宽。实现多路径的方式，可以在传输层指定TPG或多TP Channel，也可以在网络层指定负载均衡模式，或者二者搭配使用，详细描述参考传输层以及网络层。当事务保序能力卸载到下层处理（ROL模式）时，可分为两种情况：

1. 当传输层采用RTP时，可利用TP Channel按序处理能力实现事务间保序，即需要保序的事务可通过指定相同的TP Channel实现保序。此情况下，事务层包仍可以在路径中乱序传输，由Target传输层恢复顺序。
2. 当传输层采用CTP或者TP Bypass时，传输层无保序能力，针对有保序要求的事务，需要通过单路径传输。此时，应配置多路径模式为逐流均衡。

当事务有保序要求时，事务服务模式与传输层以及网络层、数据链路层的组合关系如下表所示。

**表 7-15**  事务层和下层配合关系（针对有执行序要求的事务）

当事务无执行序要求时，事务默认可以多路径传输以及乱序执行，事务服务模式与传输层以及网络层、数据链路层的组合关系如下表所示。

**表 7-16**  事务层和下层配合关系（针对无执行序要求的事务）

---

# 事务完成序

事务完成序是指事务在执行完成后产生完成通知的顺序，包含发送完成序和接收完成序。仅应用于需要产生完成通知CQE的事务中。

注1：事务服务模式划分只与事务执行序有关，与事务完成序无关，但上层仍可指定事务完成序实现完成通知的保序。

注2：Initiator是否产生CQE由用户下发事务请求时指定；Target消耗RQE时应产生CQE。

发送完成序是在Initiator产生完成通知的顺序，支持两种：

1. 保序完成：Initiator事务完成通知产生顺序与事务下发顺序保持一致，即先下发的事务一定先产生完成通知。
2. 乱序完成：Initiator事务完成通知产生顺序与事务下发顺序可以不一致，即后下发的事务可能先产生完成通知。

接收完成序是在Target产生完成通知的顺序，也支持两种：

1. 保序完成：Target事务完成通知产生顺序与事务发送顺序保持一致，先发送的事务一定先产生完成通知。

2. 乱序完成：Target事务完成通知产生顺序与事务发送顺序可以不一致，先处理完成的事务先产生完成通知。

当Initiator要求Target按序产生完成通知时，需要将事务完成序标记携带在事务层包头中，发送到Target。

---

# 事务执行序

事务执行序是指事务请求在Target的执行顺序，通过事务执行序标记标识。可分为几类：

1. NO: No Order，表示该事务与其它事务之间没有保序要求，可任意顺序执行。
2. RO: Relaxed Order，表示该事务的执行不依赖于其它事务，可乱序执行，并且会在执行完成之前阻塞后续标记为SO的事务，即标记为RO和SO的事务有保序要求，标记为SO的事务不能在标记为RO的前序事务之前执行。
3. SO: Strong Order，表示该事务须保序执行，须等它前序有RO或SO标记的事务执行完成后才能执行。

事务执行序可以在Initiator、Target或依赖于其它方式实现，事务层提供多种保序机制实现事务间保序，见7.3节。

Initiator除可利用这些保序标记在事务层实现保序外，也可通过其它功能实现保序，如Fence、Barrier等，协议不做规定。两种保序方式可配合使用。

事务层保序案例：

[表7-14](#_Toc240325274)4是一个事务队列，序号从0到4，其中事务0标识为RO，事务1标识为SO，事务2标识为NO，事务3标识为NO（FENCE），事务4标识为NO。Initiator从事务0开始发送事务。

注：Fence为应用或处理器实现的保序机制，当一个事务使能了Fence，表示该事务必须等待其前面所有Read和Atomic 类型的事务都执行完成并且收到响应，才能发送出去，否则该事务需一直在队列内等待。

**表 7-14**  事务执行序示例

1. 事务0标识了RO，直接发送至Target。

2. 事务1标识了SO，按照SO的规则，事务1必须等事务0完成后才能执行。这时根据不同的保序模式有两种情况：
   1. Initiator保序，Initiator不能直接发送事务1对应的包。由于存在乱序可能，事务1虽然是后发送，却有可能比事务0的包先到达，因此需要等到收齐事务0执行完成的事务响应包后才能发送事务1。
   2. 非Initiator保序，Initiator可直接发送事务1对应的包。当Target收到带有SO标记的事务1的包时，需等待事务0执行完毕后才执行。

3. 事务2标识了NO，没有执行序的要求，也不会被 SO 阻塞，可以超越事务1执行。

4. 事务3标识了NO（FENCE），应用需等待前序Read都执行完毕才可以发送该事务。

5. 事务4标识了NO，没有执行序的要求。事务4可能会先于事务3完成。

---

# 事务序概念

事务序是指同一事务队列中事务间的顺序关系，分为事务执行序和事务完成序。同一事务队列（如SQ）的不同事务可以指定不同的事务序关系，如无顺序要求、有顺序要求等，不同队列间的事务没有事务序关系。

注：是否需要保序由上层指定，事务层只提供保序的机制。

---

# 可靠事务

可靠事务服务下，Initiator发送事务请求后，Target需要针对该事务请求返回事务响应，包含成功、异常或者其它执行状态。

可靠事务服务交互流程如下图所示：

![](../../../figures/zh-cn_image_0000002754346048.png)

**图 7-18** 可靠事务服务交互流程

1. 当传输层采用RTP模式时，每个事务切片可分散到不同的TP Channel上，防止大事务占据TP Channel时间过长形成阻塞，切片粒度可配置。比如，一个1MB的写内存事务，可以切分成多个64KB的事务切片。是否支持事务切片见具体事务处理，见7.4节。
2. 当传输层采用CTP或TP Bypass模式时，一个事务切片对应一个包，即每个包都需要一个单独的TASSN。

事务响应包括TAACK、Read Response以及Atomic Response。当需要返回正常TAACK，且事务层采用完整包格式时，事务层支持一对Initiator和Target之间连续TASSN的TAACK后向聚合，即多个TAACK通过一个TAACK返回给发送端，当Initiator收到一个聚合的TAACK时可认为之后已经聚合的TAACK均收到。例如TAACKTASSN为N，且ATAH.RSPST为3'b000或3'b101， ATAH. RSPINFO为9，Initiator收到TAACK时，认为收到了N~N+9，共10个事务响应。针对异常TAACK，事务层不支持TAACK聚合。

通常情况下，Target需要返回事务响应，但存在如下特殊情况：

1. Target在一些场景下可以通过传输层应答包随路携带事务响应状态，包括：
   1. 当传输层采用RTP，事务服务模式为ROL（见7.3.3.4节）时，可通过传输层应答携带事务执行状态，无单独的TAACK。该场景TAACK不支持聚合。
   2. 当传输层采用RTP，事务服务模式为ROI、ROT以及ROL（见7.3.3.2-7.3.3.4）时，如果事务层资源不足无法返回事务响应（包括TAACK、Read Response以及Atomic Response），可通过传输层应答携带事务层执行状态。该场景事务响应不支持聚合。

2. 当传输层采用CTP时，并且事务服务模式为ROL（见7.3.3.4节）时，用户可通过在请求包中设定BTAH.No\_TAACK域段为1，使Target不返回TAACK，以降低响应包数量。
   注：此方式只适用于网络可靠状态极佳的场景。

事务层应支持采用如下两种机制实现可靠事务服务：

1. 下层协议应保证事务层包传输的可靠性，即保证事务层包在Initiator和Target之间的无损传输。

2. 事务层及上层保证事务执行的可靠性，包括：

   1. 事务层针对可处理的异常应进行事务重传，包括RNR以及Page Fault （异常状态通过ATAH携带）。事务重传的流程图如下图所示：

   ![](../../../figures/zh-cn_image_0000002783865001.png)
   **图7-19** 可靠事务服务重传流程

值得注意的是，如果事务层重传可能导致数据不一致，事务层不应重传异常事务。例如，针对Atomic事务，如果处理Atomic Response时出现RNR或Page Fault，不能重传Atomic事务，事务出现异常后直接上报异常。但处理Atomic Request时如果出现RNR或Page Fault，重传Atomic Request不会出现数据不一致，可以重传。

示例：Initiator发送Atomic\_fetch\_add request，Target收到后将内存地址内的数据X更新为1，同时将X初始值0返回给Initiator，Target返回的atomic response更新到Initiator内存出现Page Fault异常。如果Initiator重传request，则Target收到重传事务请求后，会将X更新为2，同时将X=1作为响应返回给Initiator，导致业务流程异常。

---

# 不可靠事务

不可靠事务服务下，Initiator发送事务请求后，即认为事务操作完成，上报完成信息，不需要Target返回事务响应。不可靠事务服务传输交互流程如下图所示：

![](../../../figures/zh-cn_image_0000002754505938.png)

**图 7-20** 不可靠事务服务交互流程

---

# 概述

根据事务层是否提供可靠性，以及是否保证事务执行序，事务服务模式可分为ROI、ROT、ROL、UNO四类。当存在多种事务服务模式时，由上层编程模型根据业务需求指定。

四种事务服务模式特点如下：

1. ROI保证事务可靠执行，针对有执行序要求的事务，Initiator需要等待所有有依赖关系的前序事务响应收齐后才能发送新事务。
2. ROT保证事务可靠执行，针对有执行序要求的事务，Target维护事务序，可以节省一个RTT时间，但需要额外的资源保证按序执行。
3. ROL保证事务可靠执行，利用下层协议特点实现事务间保序。
4. UNO不保证事务可靠执行，也无事务序的保证。

当有可靠要求的事务间无保序要求时，所有的事务均可以乱序传输与执行，ROI、ROT、ROL模式无差异。

---

# ROI模式

ROI模式提供可靠的、Initiator针对有执行序要求的事务保证执行顺序的服务模式，该模式下事务层的包在路径上可乱序传输。由于事务层包在传输和执行可能存在乱序，Initiator需要等到有保序关系的事务收到响应且正确执行完成后，才能发送新的事务。

由于ROI模式下允许事务层包乱序，即可以多路径传输。事务层与下层协议配合的关系可采用如下方式：

1. 传输层采用RTP时，事务层应为每个事务指定TPG或者不同的TP Channel，且网络层可设置为逐包或逐流负载均衡。
2. 传输层采用CTP或TP Bypass时，网络层推荐设置为逐包负载均衡。

假如事务1，2，3的保序标记分别为NO、RO、SO，ROI模式下事务交互流程如下图所示。

![](../../../figures/zh-cn_image_0000002783944831.png)

**图 7-21** ROI模式交互流程

---

# ROL模式

ROL模式提供可靠的、Target依赖于下层协议保证事务执行序的服务模式，该模式下事务层的包是否可乱序传输取决于事务层之下是否有保序的能力。相比于ROI和ROT模式，事务保序由事务层之下的协议层完成。

当事务间存在执行序要求时，下层协议为保证按序执行，应保证按顺序接收事务层包，当采用不同的下层协议时，有不同的要求。ROL模式与下层协议配合关系可遵循如下方式：

1. 传输层采用RTP时，需要保序的事务应指定相同的TP Channel，且网络层可采用逐包或逐流负载均衡。当采用逐包负载均衡时，事务层包可乱序传输，由接收端传输层完成事务层包按序向上递交。
2. 传输层采用CTP或TP Bypass传输层时，网络层应采用逐流负载均衡，即采用单路径传输。

除此之外，由于Target片上总线可能存在乱序，为保证按序执行，下层协议需要保证有保序关系的前序事务已经被处理后才能递交新的事务。值得注意的是，如果下层协议不具备该能力，事务层要配合完成该功能。

假如事务1，2，3的保序标记分别为NO、RO、SO，ROL模式下事务交互流程如下图所示。

![](../../../figures/zh-cn_image_0000002754505942.png)

**图 7-24** ROL模式交互流程

---

# ROT模式

ROT模式提供可靠的、Target针对有执行序要求的事务保证执行顺序的服务模式，该模式下事务层的包在路径上可乱序传输。相对于ROI模式，事务保序功能实现在Target，Initiator可将有保序关系的事务都发送到Target，无需等待有保序关系的所有事务响应，可节省等待时间。

假如事务1，2，3的保序标记分别为NO、RO、SO，ROT模式下事务交互流程如下图所示。

![](../../../figures/zh-cn_image_0000002754346050.png)

**图 7-22** ROT模式交互流程

1. Target收到事务后，如果TASSN不是顺序递增的，则丢弃乱序事务，发送异常TAACK，通知Initiator重传。该方法实现简单，但存在大量的重传。
2. 收到带有SO标记的事务后，如果TASSN乱序，则把该事务缓存下来，直到前序带有SO以及RO的事务都执行完，才能执行该事务。该方法重传少，但需要更多的缓存。

为节省资源开销，Initiator需要先申请SC资源，如果申请到，Target可进行保序处理，否则接收端无保序功能，回退到其它保序模式。资源申请分为静态配置以及动态申请两类。

当使用动态申请SC资源方式时，申请流程以及使用流程如下：

![](../../../figures/zh-cn_image_0000002783865003.png)

**图 7-23** ROT模式动态申请资源

1. 申请SC资源时，事务请求包中的BTAH.Alloc应置为1。
2. Target反馈的事务响应中，ATAH.SV字段应设置为0或1。当设置为1时，代表申请到SC资源，ATAH.INI\_TASSN代表申请到的SCID；若设置为0，代表未申请到资源，接收端不提供保序能力。如果申请到资源，Target将会把SCID和Initiator事务发送上下文（RCID）建立映射关系。
3. 如果申请到SCID，再次发送事务操作时，应将BTAH.INI\_RC\_Type设置为SC，且事务层包头中的BTAH.INI\_RC\_ID应设置为申请到SCID。
4. Target再次反馈事务响应时，ATAH.INI\_RC\_ID应设置为与SCID对应的RCID。

注：如果静态分配资源时，步骤1,2可省略。其余步骤相同。

ROT模式允许事务层包在线路上乱序传输，与传输层或网络层的配合关系和ROI模式相同。

---

# UNO模式

UNO模式提供不可靠的、不保序的事务服务模式，该模式下事务层的包允许在网络上乱序传输。

当使用UNO模式时，事务数据应不超过一个传输层MTU大小。

UNO模式下可使用UTP、CTP或TP Bypass模式。

---

# Prefetch\_tgt

Initiator通过Prefetch\_tgt事务对Target数据进行预读，以减少后续Initiator对Target的读操作延时。Prefetch\_tgt事务仅包含一个包，Prefetch\_tgt事务可使用UNO模式。

Prefetch\_tgt事务的处理流程图如下所示：

![](../../../figures/zh-cn_image_0000002783865021.png)

**图 7-36** Prefetch\_tgt事务处理流程

1. Initiator发起Prefetch\_tgt事务到Target。事务层请求包格式如下，详细信息见7.2节。

   ![](../../../figures/zh-cn_image_0000002754505960.png)

   其中：

   1. BTAH.TAOpcode：应设置为0x15；
   2. BTAH.UD\_Flag：可设置为0或1；
   3. MAETAH. Address：Target要Prefetch的内存地址。

2. Target收到Prefetch\_tgt事务后无需返回TAACK，可选是否对数据进行预取。

3. Initiator不会发起Prefetch\_tgt重试，如果通信过程中检测到异常，直接静默丢弃，不需要上报任何异常。

---

# Management

Management事务用于承载管理命令（见10.6.1.2.2节），一般使用UNO模式，无可靠性以及保序的要求。

Management事务的交互流程如下：

![](../../../figures/zh-cn_image_0000002783944851.png)

**图 7-37** Management事务处理流程

![](../../../figures/zh-cn_image_0000002754346070.png)

其中：

* BTAH.TAOpcode：应设置为0x10；
* BTAH.TV\_EN：应设置为0；
* BTAH.INI\_TASSN：代表请求的Message Sequence Number（MSN）；
* BTAH.INI\_RC\_ID：设定为message queue index（上限根据实现决定），当上层管理软件返回响应时，需要携带该字段，用于索引正确的事务发送方。
* MGMTETAH：具体见[7.2.12](../../transaction-headers/management-extended-transaction-header-mgmtetah.md)。

---

# Atomic Request

Initiator发起Atomic Request到Target。Atomic Request包通过Payload域段承载Atomic事务所需的操作数。Atomic请求的Payload连续携带两个操作数，分别为第一操作数Operand1 和第二操作数Operand2。第一操作数与第二操作数长度相同。如果Atomic Request仅需使用第一操作数，则第二操作数为无效域段，但需保留在Atomic Request包中。

事务层请求包格式如下，详细信息见7.2节。

![](../../../../figures/zh-cn_image_0000002783944843.png)

其中，

* BTAH.TAOpcode：根据不同的事务子类型设置，如下表：

  **表 1**  Atomic事务子类型

* BTAH.INI\_TASSN：事务操作编号，Target返回Response时需要携带，Initiator根据该域段识别哪个事务请求得到响应；

* BTAH.UD\_Flag：可设置为0或1，当CFG=9或CFG=7\&NTH.NLP=4时，该域段应设置为1；

* BTAH.TV\_EN：可设置为0或1；

* MAETAH. Address：Target内存地址，Atomic事务时，要求atomic操作数是地址aligned的，例如，4 Bytes Atomic事务的地址必须基于4 Bytes地址对齐；

* MAETAH.Length：Atomic操作数长度，支持1/2/4/8/16/32/64 Bytes；

* MAETAH.SO：可设置为0或1，仅精简包格式下有效；

* 当使用完整头时，包头中应额外包含如下信息：
  1. BTAH.ODR：无保序要求时，应设置为3'b000，有保序要求时，BTAH.ODR应设置为3'b001或3'b010;
  2. BTAH.MT\_EN：应设置为0；
  3. BTAH.INI\_RC\_Type：发起事务请求的context类型，仅当事务服务模式为ROT且申请到SCID后，才可设置为2'b10，否则都应设置为2'b00或2'b01；
  4. BTAH.INI\_RC\_ID：用于标记发起事务请求的上下文信息，返回TAACK时，应携带该字段；

* 可使用TAIDETAH携带Task ID，便于Initiator中查找具体事务，如果Request中包含该扩展头的话，需要在Atomic Response中返回该域段。当CFG为3/4/6或者CFG为7但NTH.NLP不为4时，应携带该域段，其他情况不应携带该域段。

* Payload格式如下（以操作数长度为8 Bytes的Atomic\_compare\_swap Request为例）：

---

# Atomic Response

Target收到Atomic Request后，处理完成后需要返回Atomic Response，若出现事务处理异常，需要将异常信息携带在Atomic Response包头中。如果反馈Response时出现资源不足，且传输层采用RTP时，可通过传输层反馈事务状态。

Atomic Response包格式如下，详细信息见7.2节。

![](../../../../figures/zh-cn_image_0000002754346062.png)

其中，

* ATAH.TAOpcode：应设置为0x13；

* ATAH.INI\_TASSN：应与Atomic Request包中的BTAH.INI\_TASSN保持一致；

* ATAH.Status：携带Target鉴权结果，仅在精简包格式中有效；

* 当使用完整头时，包头中应额外包含如下信息：
  1. ATAH.INI\_RC\_ID：应与Atomic Request包中的BTAH.INI\_RC\_ID字段相同；
  2. ATAH.RSPST：事务层完成状态；

* TAIDETAH：应与Request的TAIDETAH扩展头内容保持一致。

当Target收到的Atomic Request的事务类型不为Atomic\_store时，Atomic Response需要额外携带Payload。Payload携带Atomic事务对应的返回数据，数据长度与Atomic Request的操作数长度一致，长度支持1/2/4/8/16/32/64 Bytes。以8 Bytes的原始数据为例，格式如下：

Initiator收到Atomic Response后，事务操作结束。若返回的Atomic Response中ATAH.Status或ATAH.RSPST显示Atomic事务处理异常，进入异常处理流程，见7.3.1.1节。

---

# Atomic概述

Initiator使用Atomic事务对Target指定内存空间的数据做原子操作，包括读写、运算、交换等。Target完成原子操作后通过Atomic Response返回给Initiator，确认事务已经处理完成，返回Initiator需要的数据，并通告事务处理的状态，如正常处理、出现异常等。Atomic事务执行应保障原子性，并且只执行一次。Atomic事务仅包含一个包，支持ROI、ROT、ROL事务服务模式。

Atomic事务包含多种事务子类型，包括：

* Atomic\_compare\_swap
* Atomic\_swap
* Atomic\_load
* Atomic\_store
* Atomic\_fetch\_add
* Atomic\_fetch\_sub
* Atomic\_fetch\_and
* Atomic\_fetch\_or
* Atomic\_fetch\_xor

Atomic事务的处理流程图如下所示（以Atomic\_load为例，其它Atomic流程相同）：

![](../../../../figures/zh-cn_image_0000002754505952.png)

**图 7-31** Atomic事务处理流程

---

# Atomic\_store\_with\_return\_status

Initiator使用Atomic\_store\_with\_return\_status事务将数据以原子方式写入Target侧内存空间，并将目标内存空间的执行状态返回给Initiator。

可应用的典型场景如下：

Target侧的内存地址空间是位于Non-Cacheable空间上的一种特殊队列空间，或者是映射到内存地址空间的硬件队列，此事务向目标队列添加任务。队列状态包含有满、排队深度、拥塞、流量等信息，这些状态可以跟随事务Response实时返回给Initiator侧。

Atomic\_store\_with\_return\_status事务处理流程如下：

![](../../../../figures/zh-cn_image_0000002783865015.png)

**图 7-32** Atomic\_store\_with\_return\_status事务处理流程

![](../../../../figures/zh-cn_image_0000002754505954.png)

其中：

* BTAH.TAOpcode：应设置为0x1C；
* BTAH.INI\_TASSN：事务请求编号，Target返回TAACK时需要携带，Initiator根据该域段识别哪个事务请求得到响应；
* BTAH.UD\_Flag：可设置为0或1；
* BTAH.TV\_EN：可设置为0或1；
* 当使用完整包格式时，包头中应额外包含如下信息。
  1. BTAH.MT\_EN：应设置为0；
  2. BTAH.ODR：无保序要求时，应设置为3'b000，有保序要求时，BTAH.ODR应设置为3'b001或3'b010；
  3. BTAH.INI\_RC\_Type：发起事务请求的context类型，仅当事务服务模式为ROT且申请到SCID后，才可设置为2'b10，否则都应设置为2'b00或2'b01；
  4. BTAH.INI\_RC\_ID：Requester Context ID，用于标记事务请求发起的上下文信息，返回TAACK时，需要携带该字段。

2. Target收到数据包后，将数据原子写入内存空间，执行完成后返回TAACK，若事务执行过程中出现异常，需要将异常信息携带在TAACK中，返回给Initiator。事务响应包格式如下，详细信息见7.2节。

   ![](../../../../figures/zh-cn_image_0000002783944845.png)

   其中，

   * ATAH.TAOpcode：应设置为0x11；
   * ATAH.INI\_TASSN：应与事务请求包中的BTAH.INI\_TASSN保持一致；
   * ATAH.Status：应设置为Target侧执行状态，仅在精简包格式中有效。
   * 当使用完整包格式时，包头中应包含如下信息：
     1. ATAH.INI\_RC\_ID：应与事务请求包中的BTAH.INI\_RC\_ID字段相同；
     2. ATAH.RSPST：应包含事务执行状态。

3. Initiator收到事务响应后，事务操作结束。若返回的TAACK中ATAH.Status或ATAH.RSPST显示事务处理异常，进入异常处理流程，见7.3.1.1节。

---

# Atomic\_sync

Initiator使用Atomic\_sync事务将数据以原子方式写入Target侧内存空间，并返回执行状态以及数据，可用于两侧任务之间的高效同步。

典型应用场景如下：

在支持内存Cache一致性的空间，建立队列用途的数据结构。此事务操作Target侧队列数据结构，触发SoC内Cache一致性机制实现高效通信同步。

Atomic\_sync事务处理流程如下：

![](../../../../figures/zh-cn_image_0000002754346064.png)

**图 7-33** Atomic\_sync事务处理流程

1. Initiator发起Atomic\_sync，数据包格式如下，详细信息见7.2节。

![](../../../../figures/zh-cn_image_0000002783865017.png)

其中，

* BTAH.TAOpcode：应设置为0x1D；
* BTAH.INI\_TASSN：事务操作编号，Target返回Response时需要携带，Initiator根据该域段识别哪个事务请求得到响应；
* BTAH.UD\_Flag：可设置为0或1；
* BTAH.TV\_EN：可设置为0或1；
* MAETAH.Address：应设置为Target目标内存地址，要求地址aligned。如64 Bytes Atomic\_sync必须基于64 Bytes地址对齐。
* MAETAH.SO：可设置为0或1，仅精简包格式下有效；
* 可使用TAIDETAH携带Task ID，便于Initiator中查找具体事务，如果数据包中包含该扩展头的话，需要在事务响应中返回该域段。当CFG为3/4/6或者CFG为7但NTH.NLP不为4时，应携带该域段，其他情况不应携带该域段；
* 当使用完整包格式时，包头中应额外包含如下信息。
  1. BTAH.MT\_EN：应设置为0；
  2. BTAH.ODR：无保序要求时，应设置为3'b000，有保序要求时，BTAH.ODR应设置为3'b001或3'b010；
  3. BTAH.INI\_RC\_Type：发起事务请求的context类型，仅当事务服务模式为ROT且申请到SCID后，才可设置为2'b10，否则都应设置为2'b00或2'b01；
  4. BTAH.INI\_RC\_ID：Requester Context ID，用于标记事务请求发起的上下文信息，返回TAACK时，需要携带该字段。

2. Target收到数据包后，将数据原子写入内存空间，执行完成后返回事务响应，若事务执行过程中出现异常，需要将异常信息携带在事务响应中，返回给Initiator。同时，事务响应中可携带事务响应数据。事务响应包格式如下，详细信息见7.2节。

![](../../../../figures/zh-cn_image_0000002754505956.png)

其中，

* ATAH.TAOpcode：应设置为0x13；

* ATAH.INI\_TASSN：应与Atomic\_sync请求包中的BTAH.INI\_TASSN保持一致；

* ATAH.Status：应设置为Target侧执行状态，仅在精简包格式中有效。

* 当使用完整包格式时，包头中应包含如下信息：
  1. ATAH.INI\_RC\_ID：应与Atomic\_sync请求包中的BTAH.INI\_RC\_ID字段相同；
  2. ATAH.RSPST：应包含事务执行状态。

* PLD：应设置为事务返回数据，返回数据内容，协议不做约束。

3. Initiator收到事务响应后，事务操作结束。若返回的事务响应中ATAH.Status或ATAH.RSPST显示事务处理异常，进入异常处理流程，见7.3.1.1节。

---

# Read事务

Initiator使用Read事务将Target指定内存空间的数据读取到本地内存空间，Read事务支持ROI、ROT、ROL事务服务模式，并且仅支持针对Request的事务切片。

Read事务的处理流程图如下所示：

![](../../../figures/zh-cn_image_0000002783944841.png)

**图 7-30** Read事务处理流程

![](../../../figures/zh-cn_image_0000002754346060.png)

其中，

* BTAH.TAOpcode：应设置为0x6；

* BTAH.INI\_TASSN：事务操作编号，Target返回Read Response时，需要携带，Initiator根据该域段识别哪个事务请求得到响应；

  注：当传输层采用RTP时，Read事务支持Request切片，该域段为每个Request切片的编号，一个切片对应的响应可超过一个包；当传输层采用CTP或TP Bypass时，Read事务支持Request切片，一个切片对应的响应为一个包。Read事务不支持对Read Response切片，否则存在一个Read Request编号对应多个Read Response编号，出现异常。

* BTAH.TV\_EN：可设置为0或1；

* MAETAH. Address：读取Target内存地址；

* MAETAH.Length：读取Target内存数据长度；

* MAETAH.SO：可设置为0或1，仅精简包格式下有效；

* 当使用完整包格式时，包头中应额外包含如下信息：
  1. BTAH.ODR：无保序要求时，应设置为3'b000，有保序要求时，BTAH.ODR应设置为3'b001或3'b010；
  2. BTAH.MT\_EN：应设置为0；
  3. BTAH.INI\_RC\_Type：发起事务请求的context信息，仅当事务服务模式为ROT且申请到SCID后，才可设置为2'b10，否则都应设置为2'b00或2'b01；
  4. BTAH.INI\_RC\_ID：Target返回Read Response时，需要携带该字段；

* TAIDETAH.TAID：任务ID标识，Target返回Read Response时携带此域段。当CFG为3/4/6或CFG为7但NTH.NLP不为4时，应携带该域段，其他情况不应携带该域段；

* OFSTETAH.Offset：表示请求包在事务层请求内的偏移量，Target返回Read Response时携带此域段，用于Initiator将Read Response数据写入本地内存。当CFG为3/4/6或CFG为7但NTH.NLP不为4时，应携带该域段，其他情况不应携带该域段。

2. Target收到Read请求后，读取内存后返回Read Response。若读取内存时出现异常，需要将异常信息携带在Read Response中返回给Initiator。如果处理事务时出现资源不足，且传输层采用RTP时，可通过传输层反馈事务状态。
   Read Response包格式如下，详细信息见7.2节。

![](../../../figures/zh-cn_image_0000002783865013.png)

其中，

* ATAH.TAOpcode：应设置为0x12；

* ATAH.INI\_TASSN：应与Read包中的BTAH.INI\_TASSN保持一致；

* ATAH.Status：应设置为Target侧执行状态，仅在精简包格式中有效；

* 当使用完整包格式时，包头中应额外包含如下信息：
  1. ATAH.INI\_RC\_Type：应与Read包中的BTAH.INI\_RC\_Type字段相同；
  2. ATAH.INI\_RC\_ID：应与Read包中的BTAH. INI\_RC\_ID字段相同；
  3. ATAH.RSPST：事务完成状态；

* TAIDETAH.TAID：任务ID标识，应与Read包中的TAIDETAH.TAID字段相同，方便Initiator定位哪个Read Request或切片得到响应；

* OFSTETAH. Offset：应与Read包中的OFSTETAH. Offset字段相同。

3. Initiator收到Read Response后，事务操作结束。若返回的Read Response中ATAH.Status或ATAH.RSPST显示Read事务处理异常，进入异常处理流程，见7.3.1.1节。

---

# Write

Initiator使用Write事务将本地数据写入Target的指定内存空间。Write事务支持使用ROI、ROT、ROL事务服务模式。

Write事务流程图如下所示：

![](../../../../figures/zh-cn_image_0000002783944833.png)

**图 7-25** Write事务处理流程

![](../../../../figures/zh-cn_image_0000002754346052.png)

* BTAH.TAOpcode：应设置为0x3；

* BTAH.INI\_TASSN：事务请求编号，Target返回TAACK时需要携带，Initiator根据该域段识别哪个事务请求得到响应；
  注：当传输层采用RTP时，Write事务支持事务切片，事务切片大小可超过一个包；当传输层采用CTP或TP Bypass时，Write事务支持切片，一个切片对应一个包。

* BTAH.UD\_Flag：可设置为0或1；

* BTAH. TV\_EN：可设置为0或1；

* MAETAH.Address：Target被访问的内存地址，当Write事务数据长度超过一个传输层MTU时，每个包的MAETAH. Address应为上一个包的访问地址加传输层MTU；

* MAETAH.Length：Target被访问的内存长度；

* MAETAH.SO：可设置为0或1，仅精简包格式下有效；

* 当使用完整包格式时，包头中应额外包含如下信息：
  1. BTAH.ODR：无保序要求时，应设置为3'b000，有保序要求时，BTAH.ODR应设置为3'b001或3'b010；
  2. BTAH.MT\_EN：应设置为0；
  3. BTAH.INI\_RC\_Type：发起事务请求的context类型，仅当事务服务模式为ROT且申请到SCID后，才可设置为2'b10，否则都应设置为2'b00或2'b01；
  4. BTAH.INI\_RC\_ID：Requester Context ID，用于标记事务请求发起的上下文信息，返回TAACK时，需要携带该字段。

1. Target收到Write包，结合内存管理单元完成事务执行后返回TAACK，若事务执行过程中出现异常，需要将异常信息携带在TAACK中返回给Initiator。特殊情况不需要返回，见7.3.1.1节。

   TAACK包头格式如下，详细信息见7.2节。

![](../../../../figures/zh-cn_image_0000002783865005.png)

其中，

* ATAH.TAOpcode：应设置为0x11；
* ATAH.INI\_TASSN：应与Write包中的INI\_TASSN保持一致；
* ATAH.Status：应设置为Target侧执行状态，仅在精简包格式中有效；
* 当使用完整包格式时，包头中应额外包含如下信息：
  1. ATAH.INI\_RC\_Type：应与Write包中的BTAH.INI\_RC\_Type字段相同；

  2. ATAH. INI\_RC\_ID：应与Write包中的BTAH.INI\_RC\_ID字段相同；

  3. ATAH.RSPST：事务完成状态，包括各种异常信息。

3. Initiator收到TAACK后，如事务响应正常，通知上层处理，若返回的TAACK中ATAH.Status或ATAH.RSPST显示事务处理异常，进入异常处理流程, 见7.3.1.1节。

---

# Write\_with\_atomic\_store\_add

Initiator使用Write\_with\_atomic\_store\_add事务将数据写入Target的指定内存空间，并且在每包中携带统计数据。Target写入数据无异常后，将统计数据原子累加到指定内存空间中。可使用ROI、ROT、ROL事务服务模式。该事务可应用于两种典型场景：

1. 多端口多路径下，以多包方式乱序并发传递大事务数据，统计已完成传输的数据数量，进行通信判断。一种可选的使用方式为，通过查询统计计数是否达到预期，判断是否已经收齐所有的数据，可以节省单独的通知报文。
2. 多端口多路径下，以多包方式乱序并发传递大事务数据，统计已完成通信的任务数量，进行任务调度。

和Write\_with\_notify事务中相比，Write\_with\_atomic\_store\_add在每包中都携带统计数据，无单独的通知数据包，在ROI模式下，可以节省Notify数据的等待时延。

Write\_with\_atomic\_store\_add事务处理流程如下：

![](../../../../figures/zh-cn_image_0000002783865009.png)

**图 7-29** Write\_with\_atomic\_store\_add事务处理流程

![](../../../../figures/zh-cn_image_0000002754505948.png)

其中，

* BTAH.TAOpcode：应设置为0x19；
* BTAH.UD\_Flag：可设置为0或1；
* BTAH.MT\_EN：应设置为0；
* MAETAH.Address：应设置为内存访问数据写入的内存地址，当要写入的数据长度超过一个传输层MTU时，每个包的MAETAH. Address应为上一个包的访问地址加传输层MTU；
* NTFETAH.Address：应设置为统计数据原子写入的内存地址；
* NTFETAH.Notify\_Data：应设置为要原子累加的统计数据。注：该值由Initiator指定，协议不做规定。

2. Target收到事务包后，将数据写入指定的内存空间，正常执行后，将统计数据原子累加到指定的统计数据地址空间。若执行过程中出现异常，需要将异常信息携带在TAACK中返回给Initiator。Target侧可查询统计数据信息，判断是否进行其他动作。

   TAACK包头格式如下，详细信息见7.2节。

   ![](../../../../figures/zh-cn_image_0000002783944839.png)

   其中，

   * ATAH.TAOpcode：应设置为0x11；
   * ATAH.Status或ATAH.RSPST：应设置为事务执行状态，包括各种异常信息。

3. Initiator收到TAACK后，如事务响应正常，通知上层处理，若返回的TAACK中ATAH.Status或ATAH.RSPST显示事务处理异常，进入异常处理流程, 见7.3.1.1节。

---

# Write\_with\_be

Initiator使用Write\_with\_be事务将本地数据写入Target指定内存空间，同时携带Byte Enable（BE）字段，指定Payload中哪些字节是有效位，仅将有效字节写入Target内存。

Write\_with\_be事务仅包含一个包，BE支持64/128/256/512/1024 bits，分别对应write\_with\_be操作的64/128/256/512/1024 Bytes Payload长度。Write\_with\_be事务可使用ROI、ROT、ROL事务服务模式。

Write\_with\_be事务处理流程同Write事务相同（见7.4.2.1.1节）。

Write\_with\_be包格式如下，详细信息见7.2节。

![](../../../../figures/zh-cn_image_0000002754505946.png)

其中，

1. BTAH.TAOpcode：应设置为0x14；
2. BTAH.UD\_Flag：可设置为0或1；
3. BEETAH：应携带BE字段。通常情况，Payload长度不应超过BEETAH字段位宽，但当Payload长度超过BEETAH字段位宽时，默认超过BE范围的Payload均有效。

---

# Write\_with\_notify

Initiator使用Write\_with\_notify事务将本地数据写入Target的指定内存空间，并且在最后一个包中携带Notify数据。Notify数据只有事务中所有的Write包被处理完才能被处理，并且Notify数据需要写入和Write数据不同的指定内存中。Write\_with\_notify事务可使用ROI、ROT、ROL事务服务模式。

由于Notify数据与同一事务的Write数据有保序要求，事务层使用不同事务服务模式时，事务处理流程存在差异。与下层的配合关系见7.3.4节。

当事务服务模式采用ROI时，Write\_with\_notify的处理流程图如下：

![](../../../../figures/zh-cn_image_0000002754505944.png)

**图 7-26** Write\_with\_notify事务处理流程（ROI模式）

1. Initiator发起Write\_with\_notify事务。其中Write部分的包格式以及域段设置同Write，见7.4.2.1.1节。

2. Target收到Write包后，更新内存后需要返回TAACK，如果事务执行过程中出现异常，将异常信息携带在TAACK中。TAACK包格式以及要求同Write事务，见7.4.2.1.1节。

3. Initiator收到所有TAACK后，发送最后一个事务切片，切片中应携带Notify数据。如果收到的TAACK中ATAH.Status或ATAH.RSPST显示事务处理异常，进入异常处理流程，见7.3.1.1节。最后一个包的包格式如下，详细信息见7.2节。

![](../../../../figures/zh-cn_image_0000002783944835.png)

其中，

* BTAH.TAOpcode：应设置为0x5；
* BTAH.UD\_Flag：可设置为0或1；
* BTAH.MT\_EN：应设置为0；
* 应包括NTFETAH头，包头中应包含Notify待写入的首地址、地址段对应的访问凭据以及Notify数据。

4. Target收到Notify数据，返回TAACK，TAACK包格式同步骤2。
5. Initiator收到TAACK后，事务操作结束，若返回的TAACK中ATAH.Status或ATAH.RSPST显示事务处理异常，进入异常处理流程, 见7.3.1.1节。

当事务服务模式采用ROT时，write\_with\_notify的处理流程图如下：

![](../../../../figures/zh-cn_image_0000002754346054.png)

**图 7-27** Write\_with\_notify事务处理流程（ROT模式）

当事务服务模式采用ROL时，write\_with\_notify的处理流程图如下：

![](../../../../figures/zh-cn_image_0000002783865007.png)

**图 7-28** Write\_with\_notify事务处理流程（ROL模式）

1. ROL模式下要求下层协议具备保序能力，Notify数据可和Write数据共同发往Target，保序方式可见7.3.3.4节；
2. Target收到事务层包后，当传输层采用RTP时，可通过传输层应答携带TAACK，当采用CTP时，上层可选择是否需要返回TAACK。

---

# Write\_with\_ remote\_sync

Initiator使用Write\_with\_ remote\_sync事务将数据写入Target的指定内存空间，Target写入数据无异常后将每包要写入的数据量累加到Target的统计计数中。可使用ROI、ROL事务服务模式。

和Write\_with\_atomic\_store\_add事务相比，Write\_with\_remote\_sync未指定单独的用于保存统计计数的内存地址，而是通过相对MAETAH中的地址偏移指定保存统计计数的内存地址。同时，Write\_with\_remote\_sync未在报文格式中指定每包的统计计数，而是直接使用MAETAH中的写数据量，报文格式更加精简。

Write\_with\_ remote\_sync事务处理流程如下：

1. Initiator发起Write\_with\_ remote\_sync事务，包格式如下，详细信息见7.2节。

![](../../../../figures/zh-cn_image_0000002754346058.png)

其中，

* BTAH.TAOpcode：应设置为0x1A；
* BTAH.UD\_Flag：应设置为1；
* MAETAH.Address：应设置为内存访问数据写入的内存地址，当要写入的数据长度超过一个传输层MTU时，每个包的MAETAH. Address应为上一个包的访问地址加传输层MTU；
* UDETAH.UD\_Type：应设置为0x2；
* UDETAH.UD\_Opcode：应设置为0x0；
* UDETAH.Offset：应设置为统计计数保存的位置相对于MAETAH.Address的偏移位置。注意：根据偏移位置计算统计数据内存地址的算法由实现确定，协议不做强制规定。

1. Target收到事务包后，将数据写入指定的内存空间。正常执行后，将统计数据原子累加到指定的统计数据地址空间（根据UDETAH.Offset以及MAETAH.Address信息计算统计数据内存地址，算法可自定义）。若执行过程中出现异常，需要将异常信息携带在TAACK中返回给Initiator。Target侧可查询统计数据信息，判断是否进行其他动作。

2. TAACK包头格式如下，详细信息见7.2节。

   ![](../../../../figures/zh-cn_image_0000002783865011.png)

   其中，

   * ATAH.TAOpcode：应设置为0x11；
   * ATAH.Status或ATAH.RSPST：应设置为事务执行状态，包括各种异常信息。

3. Initiator收到TAACK后，如事务响应正常，通知上层处理，若返回的TAACK中ATAH.Status或ATAH.RSPST显示事务处理异常，进入异常处理流程, 见7.3.1.1节。

---

# Write\_with\_ remote\_sync\_with\_be

Initiator使用Write\_with\_ remote\_sync\_with\_be事务将数据写入Target的指定内存空间，同时携带Byte Enable（BE）字段，指定Payload中哪些字节是有效位，仅将有效字节写入Target内存。并且将要写入的有效数据量累加到Target的统计计数中。可使用ROI、ROL事务服务模式。

Write\_with\_ remote\_sync\_with\_be事务仅包含一个包，BE支持64/128/256/512/1024 bits，分别对应Write\_with\_ remote\_sync\_with\_be事务的64/128/256/512/1024 Bytes Payload长度。

事务处理流程同Write\_with\_ remote\_sync事务处理流程相同。

Write\_with\_ remote\_sync\_with\_be包格式如下，详细信息见7.2节。

![](../../../../figures/zh-cn_image_0000002754505950.png)

其中，

1. BTAH.TAOpcode：应设置为0x1B；
2. BTAH.UD\_Flag：应设置为1，UDETAH中域段设置和Write\_with\_ remote\_sync保持一致；
3. 包格式中应包含BEETAH头，指示有效字节。

---

# Writeback

Initiator 使用Writeback事务将本地Cache内数据写入Target指定内存空间。Writeback事务可使用ROI、ROL事务服务模式。

Writeback事务仅包含一个包，事务处理流程同Write事务相同。Writeback包格式如下，详细信息见7.2节。

![](../../../../figures/zh-cn_image_0000002783944837.png)

其中，

1. BTAH.TAOpcode：应设置为0x17；
2. BTAH.UD\_Flag：可设置为0或1；
3. BTAH.TV\_EN：可设置为0或1。

和Write事务相比，Writeback处理要求无阻塞执行，即不能被普通的读写操作阻塞，否则存在死锁风险。

---

# Writeback\_with\_be

Initiator使用Writeback\_with\_be事务将本地Cache内数据写入Target指定内存空间，同时携带BE字段，指定Payload中哪些字节是有效位，仅将有效字节写入Target内存。

Writeback\_with\_be事务仅包含一个包，BE支持64/128/256/512/1024 bits，分别对应Writeback\_with\_be事务的64/128/256/512/1024 Bytes Payload长度。 Writeback\_with\_be事务可使用ROI、ROL事务服务模式。

事务处理流程同Write事务处理流程相同。

Writeback\_with\_be包格式如下，详细信息见7.2节。

![](../../../../figures/zh-cn_image_0000002754346056.png)

其中，

1. BTAH.TAOpcode：应设置为0x18；
2. BTAH.UD\_Flag：可设置为0或1；
3. BTAH.TV\_EN：可设置为0或1；
4. 包格式中应包含BEETAH头，指示有效字节。

Writeback\_with\_be处理遵循的原则和Writeback相同。

---

# Send

Initiator使用Send事务发送消息到Target，Send事务由Initiator SQ发起，并需要消耗Target RQE，RQE中包含事务操作信息。事务支持ROI、ROT、ROL、UNO事务服务模式。

Send事务长度应满足如下约束：

1. 当传输层采用CTP或TP Bypass时，Send事务只包含一个包；当传输层采用RTP时，Send事务长度无该约束，但仅支持一个事务切片，一个事务切片经过相同TP Channel传输。
2. 当采用UNO模式时，Send事务只包含一个包。

Send事务的处理流程图如下所示：

![](../../../figures/zh-cn_image_0000002783944847.png)

**图 7-34** Send事务处理流程

![](../../../figures/zh-cn_image_0000002754346066.png)

其中：

* BTAH.TAOpcode：应设置为0x0

* BTAH.INI\_TASSN：事务操作编号，Target返回TAACK时，需要携带，Initiator根据该域段识别哪个事务请求得到响应；

  注：当传输层采用RTP时，事务仅包含一个切片，否则Target在等待每个切片全部数据收齐时，可能等待时间过长导致耗费资源过多；当传输层采用CTP或TP Bypass时，Send事务仅支持一个包。

* BTAH.TV\_EN：可设置为0或1；

* BTAH.UD\_Flag：可设置为0或1；

* 当使用完整包格式时，包头中应额外包含如下信息：
  1. BTAH.ODR：无执行序要求时，BTAH.ODR\[1:0]应设置为2'b00，有保序要求时，BTAH.ODR\[1:0]应设置为2'b01或2'b10；无完成序要求时，BTAH.ODR\[2]应设置为0，有完成序要求时，BTAH.ODR\[2]应设置为1；
  2. BTAH.INI\_RC \_Type：仅当事务服务模式为ROT且申请到SCID后，才可设置为2'b10，否则都应设置为2'b00或2'b01；
  3. BTAH.INI\_RC\_ID：Requester Context标识，Target返回TAACK时，需要携带该字段；
  4. BTAH.MT\_EN: 应设置为1'b1；

* MTETAH. TGT\_TC\_Type：可设置为TC，或TC Group；

* MTETAH. TGT\_TC\_ID：Target Context标识；

* OFSTETAH.Offset: 表示Send包在事务层请求内的偏移量，以1KB为粒度，首个包offset为0，第二个及后续包offset按1KB粒度依次递增。使用CTP时，该域段为Reserved。

2. Target收到Send包后，进行消息处理，处理完成后Target返回TAACK, 若处理过程中出现异常，需要将异常信息携带在TAACK中返回给Initiator。当事务服务模式为ROI、ROT、ROL时，TAACK特殊处理可见7.3.1.1；当事务服务模式为UNO，不返回TAACK。

   TAACK包格式如下，详细信息见7.2节。

   ![](../../../figures/zh-cn_image_0000002783865019.png)

   1. ATAH.TAOpcode：应设置为0x11；
   2. ATAH.INI\_TASSN：应与Send包中的BTAH. INI\_TASSN保持一致；
   3. ATAH. INI\_RC\_Type：应与Send包中的BTAH. INI\_RC \_Type保持一致；
   4. ATAH. INI\_RC\_ID：应与Send包的BTAH. INI\_RC\_ID段相同；
   5. ATAH.RSPST：事务层完成状态.

3. Initiator收到TAACK后，事务操作结束，若返回的TAACK中ATAH.Status或ATAH.RSPST显示事务处理异常，进入异常处理流程，见7.3.1.1节。

---

# Send\_with\_immediate

Initiator使用Send\_with\_immediate事务发送消息到Target，并且最后一个包中除携带Send数据外，应携带immediate数据。Immediate数据只有事务中所有的Send包被处理完才能被处理，Immediate数据作为通知信息（CQE）直接通知Target处理。

Send\_with\_immediate事务可使用ROI、ROT、ROL、UNO事务服务模式。

和Send事务相同，当传输层采用CTP时，Send\_with\_immediate事务仅支持一个包；当传输层采用RTP时，不支持事务切片，即所有包采用相同TASSN，经过相同的TP Channel传输，通过TP Channel可实现保序。

Send\_with\_immediate的处理流程图如下：

![](../../../figures/zh-cn_image_0000002754505958.png)

**图 7-35** Send\_with\_immediate事务处理流程

1. Initiator发起Send\_with\_immediate事务。若事务包含多个包，则前面的包为Send包，最后一个包除携带Send数据外，应携带Immediate数据；若事务仅包含一个包，则包中应同时携带Send数据以及Immediate数据。
   Send包格式以及域段设置同Send事务，见7.4.3.1节。
   最后一个包中应携带Immediate数据。包格式如下，详细信息见7.2节。

   ![](../../../figures/zh-cn_image_0000002783944849.png)

   其中，

   1. BTAH.TAOpcode：应设置为0x1；
   2. BTAH.UD\_Flag：可设置为0或1；
   3. 应包括IMMETAH包头，包头中应包含Immediate数据(8B)、TokenValue以及Msg\_length；
   4. BTAH.MT\_EN：应设置为1；
   5. MTETAH. TGT\_TC\_ID：应设置为处理Immediate Data的Target的TCID；

2. Target收到Send数据以及Immediate数据，根据场景要求决定是否返回TAACK（是否返回同Send事务相同）。TAACK包格式同Send操作，见7.4.3.1节。

3. Initiator收到TAACK后，事务操作结束，若返回的TAACK中ATAH.Status或ATAH.RSPST显示事务处理异常，进入异常处理流程，见7.3.1.1节。

---

# Write\_with\_immediate

Initiator使用Write\_with\_immediate事务将本地数据写入Target的指定内存空间，并且最后一个包中除可携带Write数据外，应携带Immediate数据，同Send事务不同，仅携带Immediate数据的包处理需要消耗Target RQE。Immediate数据只有事务中所有包被处理完才能被处理，Immediate数据不需要写入指定内存中，而是作为通知信息（CQE）直接通知Target处理。

Write\_with\_immediate事务可使用ROI、ROT、ROL事务服务模式。

Write\_with\_immediate在不同事务服务模式下的处理流程与Write\_with\_notify（见7.4.2.1.2节）相同。差异点如下：Write\_with\_immediate的Immediate包的包格式同Notify包的包格式不同，Immediate包的包格式如下，详细信息见7.2节。

![](../../../figures/zh-cn_image_0000002754346068.png)

其中，

* BTAH.TAOpcode：应设置为0x4；
* BTAH.ODR：无完成序要求时，BTAH.ODR\[2]应设置为0，有完成序要求时，BTAH.ODR\[2]应设置为1；
* BTAH.UD\_Flag：可设置为0或1；
* BTAH.MT\_EN：应设置为1；
* 应包括IMMETAH包头，包头中应包含Immediate数据，以及地址段对应的访问凭据等。

---

# 概述

根据事务操作功能不同，事务层支持内存事务、消息事务、维护事务以及管理事务四类。

1. Initiator使用内存事务可直接访问对端内存或对端内存队列，如Write、Read、Atomic等，见7.3.1节。
2. Initiator使用消息事务向Target传递消息，由Target进行消息处理，如Send等，见7.3.2节。
3. Initiator通过维护事务更新对端运行过程中的状态，如缓存状态等，见7.3.3节。
4. Initiator通过管理事务实现设备管理、故障上报等，见7.3.3节。

每种事务类型包含多种事务子类型，不同事务子类型的TAOpcode不同，事务层针对每种事务类型定义交互流程以及包格式。事务层使用不同事务服务模式，以及传输层模式时，事务操作的处理流程存在差异化，如是否需要等待响应才能发送事务请求，是否允许事务多路径传输等，详细差异点见7.3.1节-7.3.3节。除已定义的事务类型外，UB支持扩展更多事务子类型，以实现不同场景下更极致通信效率。
