# 访问安全

Initiator在发送事务请求前应获取Target Jetty或内存段的访问凭据，可采用三种方式查找：

1. 从Initiator SQE中获取Target Jetty的TCID和TokenValue。
2. 从Initiator SQE中获取内存段的TokenID和TokenValue。
3. 通过UB Decoder的转换结果获取到TokenID和TokenValue。

依据访问凭据进行权限校验的具体机制参见安全章节。

---

# 通信管理

Initiator和Target需要交换信息，包括内存段以及Jetty的信息，可采用如下方式完成信息交换，也可扩展其它交换方式。不管哪种方式，信息交互前应已建立物理节点之间的传输通道。

1. 通过UBFM完成信息交换。
2. Initiator使用公知Jetty的通信操作与Target交互，获取Target的内存段信息或Jetty 信息，流程如下图所示：

![](../../figures/zh-cn_image_0000002754505964.png)

**图 8-5** 公知Jetty通信交互流程

公知Jetty是指Initiator通过约定或配置的方式获取到的Target Jetty。Target在创建公知Jetty时，可指定公知Jetty号，Initiator使用本地Jetty与Target的公知Jetty交互。公知Jetty只能被某个进程独占，如果有多个Target进程，则创建公知Jetty时应指定不同的Jetty号。预留的公知Jetty编号如下表所示。

**表 8-1**  公知Jetty编号

3. Initiator使用TCP/IP连接来交换通信信息，获取Target的内存段信息或Jetty信息，流程如下图所示：

![](../../figures/zh-cn_image_0000002783944855.png)

**图 8-6** TCP/IP通信交互流程

---

# 内存访问中的死锁避免

UB在单一物理端口上，提供多种应用场景的内存和IO访问功能。这些功能在访问内存对象（即内存段）时，可能会产生次生内存相关操作。原生操作和次生操作在执行过程中，如果形成流程依赖或者电路资源依赖，会导致系统死锁。

注：原生内存操作指处理器/加速器通过指令直接发起的内存操作，如Load指令而引起的总线读操作；次生内存操作指原生内存操作实现内存访问而触发的必要操作，如Page Fault处理，内存借用的UMMU处理等。

下面是三种典型死锁场景，供UB实现者参考。

* 内存池化借用

多UBPU平等工作时，UBPU具有“内存使用方”和“内存提供方”双重角色，互为对方资源。Initiator对Target的内存访问（下图中Pooled Physical Memory Access），在Target转变为本地内存访问（下图中Local Physical Memory Access）。两侧UBPU互相操作时，在UB实施的电路上，可能形成死锁依赖。

示例：节点A借用节点B的内存，节点B借用节点A的内存。当A和B同时通过Writeback更新对端内存，并且都需要等待对应的TAACK返回Writeback事务才认为操作结束。如果TAACK被反向的Writeback阻塞，则可能出现TAACK无法返回造成Initiator资源耗尽出现死锁问题。

* 页表访问

当内存访问中需要UMMU完成地址转换时，如果UMMU表项放到借用的内存上时，读取页表的操作也需要经过跟原始的Memory访问相同的端口，此时可能会产生死锁。并且，如果UMMU表项放到本节点的内存上时，读取页表的操作可能触发次生对原始Memory访问相同的端口，此时也可能会产生死锁。

示例：节点A节点借用节点B的内存，节点A向节点B发起内存操作时，节点B的UMMU页表在本节点内存上，节点B读取页表的响应如果触发对节点A的内存回写访问，而节点A正在等待节点B的内存访问，此时会导致双方都不能完成，形成死锁。

* Page Fault处理

UB内存访问支持内存动态管理。如果系统使能了内存动态管理，那么在访存路径上，可能产生Page Fault。UBPU需要完成Page Fault处理，才能继续完成Memory访问。Page Fault的处理，可能产生对外部存储的次生访问（下图中Memory Hierarchy Swap），也可能产生对其它UBPU内存的次生访问（下图中Pooled Physical Memory Access），这些次生操作跟原始访存操作，经过共同电路，可能会导致系统死锁。

示例：节点A访问节点B的内存，如果节点B内存访问时出现Page Fault，节点B需要处理Page Fault，否则节点A的内存操作无法进行。当节点B迁移Page处理Page Fault时，可能造成Page Fault流量被节点A的内存访问流量阻塞，形成死锁。

UB提供了请求重试、虚通道隔离、不同事务类型区分的机制，供实现者选择使用以处理此类场景问题。UB实现者也可以通过保证页表本地化，且不依赖任何UB事务的无条件完成，来应对页表访问等死锁场景。

![](../../../figures/zh-cn_image_0000002783944857.png)

**图 8-10** 内存操作死锁避免

---

# 消息通信中的死锁避免

消息通信以队列的方式工作，当队列资源不足时，消息通信无法进行。不同UBPU上的消息队列，首尾相连，可能构成系统死锁的条件。场景如[图 8-11](#_Toc226627796)所示。

例如：节点A和节点B互相发送Send事务，由于可能有很多节点向节点A和B发起请求，导致RQ资源不足（Jetty的多对多通信），此时节点A和B均会产生带有RNR的TAACK。如果TAACK均被阻塞住（如节点A发送B的TAACK被Send阻塞，节点B发往节点A的TAACK被Send阻塞），导致异常TAACK无法被处理，形成死锁。

UB系统实现者可以通过资源预留规划、设定消息处理专属资源等方式，从系统维度消除死锁条件。同时，UB也提供三种基础机制，帮助避免消息通信死锁。UB实现者可综合选择利用。

* 传输层和事务层分离机制

消息事务处理过程中在功能层资源不足时，不会阻塞传输层以及之下协议层次的执行，避免单点的功能层资源不足，在电路上产生大范围的扩散反压。

* 事务层将资源状态返回事务响应，由发起侧重试

事务层返回不同响应状态，供发起侧重试或者采取其它策略，以此避免在电路上产生死锁等待。当UB事务层资源不足无法反馈响应时，支持通过传输层应答携带异常事务响应。

* 设置超时机制，允许消息通信失败，以释放资源

利用超时机制判定消息通信失败，并告知应用，由应用做进一步处理。UB电路仍保持畅通。

![](../../../figures/zh-cn_image_0000002754346076.png)

**图 8-11** 消息操作死锁避免

---

# 概述

计算系统中存在语义依赖和资源依赖，如果处理不当，会导致出现死锁，系统停止工作。由于UB可支持多种组合场景，UB芯片、软件设计以及开发人员应更加关注功能之间的耦合依赖，识别死锁的可能性。UB提供了死锁避免的系统原则和机制，供设计人员使用，同时UB也支持设计人员自定义死锁避免机制。

内存访问以及消息通信是UB两种基础事务行为，两种行为中可能产生死锁的原因以及避免行为存在差异。本章节针对两种死锁避免行为展开描述。

---

# Jetty通信关系

根据Initiator和Target通信时的通信关系，Jetty可以分为多对多通信以及一对一通信两种类型。无论采用哪种类型，Initiator和Target均需要交互Jetty类型以及Jetty ID等信息。

* **类型1：多对多通信模型**

  Initiator的Jetty与Target Jetty无一对一绑定关系，Initiator Jetty可以和任意的Target Jetty通信，Target Jetty也可以接收来自任意Initiator Jetty的事务请求。多对多通信模型也可称为M2N通信模型。使用多对多通信模型，可大幅减少Jetty数量，避免Jetty资源浪费。由于Initiator Jetty可与任意Target Jetty通信，因此当Initiator发起事务请求时，需要指定Target Jetty。当Target Jetty返回响应时，需要将Initiator Jetty信息携带在事务响应中。

  标准Jetty以及单边Jetty均可使用多对多通信模型，模型如下：

![](../../../figures/zh-cn_image_0000002783944853.png)

**图 8-2** Jetty多对多通信模型

当Initiator发起异步访问时，过程可参考如下。

1. Initiator获取Target的Jetty信息并申请使用，包含Jetty类型以及Jetty ID。Jetty信息交互流程见8.2.4节。
2. Initiator事务请求发送支持任意Target，事务请求中应指定Target Jetty信息；
3. Target支持接收来自任意Initiator的事务，事务响应中应携带Initiator Jetty信息，方便Initiator处理。

* **类型2：一对一通信模型**

  Initiator的Jetty与Target Jetty有一对一绑定关系，Initiator Jetty仅能和绑定的Target Jetty通信，Target Jetty也仅能接收绑定的Initiator Jetty的事务请求。

  仅标准Jetty可以使用一对一通信模型，模型如下：

![](../../../figures/zh-cn_image_0000002754346072.png)

**图 8-3** Jetty一对一通信模型

---

# Jetty概述

Jetty是URMA基本通信单元，位于事务层之上，开发者可通过Jetty发起事务操作。使用Jetty调用事务操作时，需要调用接口创建，并导入Target Jetty和内存段。通过Jetty可以发起内存事务以及消息事务等。同时，应绑定事务队列用于承载Jetty事务，详细使用方式见8.2.3节。

根据Jetty的组成不同，用于事务发送/接收的Jetty可分为三种类型：

* **Type 1：标准Jetty**

  Jetty既可以用于发送事务请求，也可以用于接收事务响应，由唯一的Jetty ID标识。使用标准Jetty时，需要将Jetty绑定SQ以及RQ，用于完成事务操作。

* **Type 2：单边Jetty**

  单边Jetty是标准Jetty的一种简化版，用于仅需要单向访问的场景中，与标准Jetty相比，可以只绑定到SQ或RQ中，以减少资源的占用。单边Jetty包括JFS （Jetty For Sending）、JFR （Jetty For Receiving）。在使用单边Jetty访问时，Initiator仅发送事务，Target仅接收事务或处理事务请求。JFS仅绑定SQ，JFR仅绑定RQ。注：当Initiator使用JFS访问Target内存段时，无需Target创建JFR。

* **Type 3：Jetty Group**

  Jetty Group是一种特殊的Jetty类型，仅存在于Target。Jetty Group中包含多个Jetty，并分配唯一的Jetty Group ID。Jetty Group中包含的Jetty可选择使用标准Jetty或者JFR，Jetty Group需要绑定多个RQ，即RQ Group。Initiator发送事务请求时，不需要指定单独的Jetty，仅需要指定Jetty Group即可。Target收到事务请求后，会根据策略将事务请求分发至不同的Jetty。Jetty Group的分发处理不需要CPU参与。

  使用Jetty Group有如下两个优点：

  1. 从Jetty收到的事务请求分发到不同的线程去处理时，可以免CPU参与请求分发，避免独立CPU完成线程分发时的资源浪费；
  2. 分发时选择和线程NUMA亲和的Jetty处理，避免跨NUMA访问。

  当Target多个Jetty满足要求时，Target支持根据多种策略选择Target Jetty（具体使用的策略在创建Jetty Group时指定），即选择Target Jetty或JFR，包括：

  1. Initiator指定Hint并携带在包头中，Target根据Hint域段进行哈希；
  2. 按照Round Robin方式选择Jetty；
  3. 按照RQ深度动态做负载均衡，选择空闲RQ对应的Jetty处理。

  Jetty Group模型如下所示。

![](../../../figures/zh-cn_image_0000002754505962.png)

**图 8-1** Jetty Group模型

JFC用于接收某一Jetty的事务完成通知，需要绑定一个唯一的CQ。当事务操作完成后，事务层会按需向JFC中提交一个CQE，用于通知事务完成并携带事务执行结果或状态信息。UB支持多个Jetty共享一个JFC，即CQ中可存储多个Jetty的完成通知。用户可通过轮询JFC的方式获取事务操作的完成状态。

JFCE用于通过中断的方式通知用户事务完成状态，与某一个JFC绑定，同时JFCE需要绑定一个唯一的EQ，用于承载Event事件。当采用中断方式向上通知时，可以在事务请求中下发FCE标记，事务完成后立即产生一个Event事件，也可以通过定时器或完成通知数量超过阈值等机制产生Event事件。

JFAE用于接收异步事件上报，用户可通过JFAE获取各种异常事件，包括Jetty异常或者驱动硬件异常等。JFAE需要绑定一个EQ。

---

# Jetty状态机

Jetty状态机包含Reset、Ready、Suspend和Error四种状态。应用可以通过调用Jetty销毁接口从任何状态退出Jetty状态机。Jetty状态机下图所示：

![](../../../figures/zh-cn_image_0000002783865025.png)

**图 8-4** Jetty状态机

1. Reset状态

   新创建的Jetty应置于Reset状态。Reset状态下会为Jetty分配相应的资源空间。当Jetty跳转到Reset状态时，Jetty的属性将被初始化。

   Jetty可以从任何状态跳转至Reset状态。应用通过调用Jetty修改接口从Reset状态跳转至Ready状态。

   处于Reset状态下的Jetty接收到Target的事务层包时，该事务层包将被静默丢弃；处于Reset状态下的Jetty接收到Work Request时，Jetty会返回错误信息。

2. Ready状态

   在转换到Ready状态之前，必须完成Jetty的建链协商。

   处于Ready状态下的Jetty接收到Target的事务层请求时，Jetty应正常执行该事务层请求；处于Ready状态下的Jetty接收到Work Request时，Jetty应正常执行该Work Request。

   当发送过程中出现可恢复的故障，如传输通道出现故障，Jetty将由Ready状态跳转至Suspend状态。当发送过程中出现严重错误，如Jetty上下文遭到篡改，Jetty将由Ready状态跳转至Error状态。

3. Suspend状态

   Jetty支持配置Exception Mode。Exception Mode分为Exception continue和Exception suspend两种。Exception continue表示Jetty出现错误后，不需要用户任何处理，Jetty还可继续工作；Exception suspend表示Jetty出现错误后，需要被用户处理后才可恢复继续工作。

   如果Exception mode配置为Exception continue，当检测到Send Queue Element（SQE）异常或接收到错误应答时Jetty状态将不受影响，并基于SQE粒度上报异常CQE，后续SQE可继续正常执行。该模式下Jetty状态机不存在Suspend状态，即Jetty不会进入Suspend状态，出现上述错误时Jetty仍处于Ready状态。

   如果Exception mode配置为Exception suspend，当检测到SQE异常或接收到错误应答时应上报相应的异常CQE或异步错误，Jetty将由Ready状态跳转至Suspend状态。处于Suspend状态下的Jetty会暂停处理新的Work Request，停止调度新的SQE进入传输通道，并等待已经分发的SQE的执行结果，上报完CQE后对SQ进行排空处理。处于Suspend状态下的Jetty仍可继续接收Target的事务层包。如果状态跳转时SQ未完全排空，则Jetty会上报错误。

   应用处理故障完成后，会将Jetty恢复。此时Jetty将由Suspend状态跳转至Ready状态，继续正常的收发工作。

   当Jetty无法恢复或应用主动置错时，Jetty将由Suspend状态跳转至Error状态，此时Jetty将无法工作。

4. Error状态

   处于Error状态的Jetty将停止SQE的调度分发和事务层包的接收。处于Error状态下的Jetty接收到Target的事务层包时，该事务层包将被静默丢弃；处于Error状态下的Jetty接收到Work Request时，Jetty会返回错误信息。

   应用会通过调用Jetty修改接口从Error状态跳转至Reset状态。在状态跳转前，所有SQE需完成错误CQE的上报。

---

# 内存借用与共享

开发者可基于UB事务层以及功能层编程模型构建内存池，可提升单节点可用内存容量以及可用内存带宽。基于UB平等架构，构成内存池的每个UBPU节点既可以作为内存借用方，访问其它节点提供的内存，也可以作为内存借出方，为其它节点提供内存。并且内存访问关系是动态的，即根据业务需要灵活申请、释放，以提升内存使用效率。

![](../../figures/zh-cn_image_0000002754346074.png)

**图 8-7** 内存动态申请释放

1. 内存借用方式，内存借用方可借用其它节点内存作为本地内存使用，且内存借出方某一内存段仅可被唯一的内存借用方访问；

2. 内存共享方式，内存提供方某一内存段可以被多个内存使用方共享访问。

Initiator使用Target的内存时，可采用两种使用方式：

1. Cacheable方式，即Initiator访问Target内存时，Cache一致性能力和本地内存能力相同。

2. Non-Cacheable方式，即Initiator访问Target内存时，避免Cache一致性管理问题，简化访问通路。

![](../../figures/zh-cn_image_0000002783865027.png)

**图 8-8** 内存池化使用方式

通常情况下，内存借用场景下使用Cacheable方式，内存段仅由唯一的Initiator访问，不存在Cache不一致问题。内存共享场景可选用Cacheable或Non-Cacheable方式，但对于内存共享方式下的Cacheable方式，由于内存段被多个节点使用，需要保证多节点的Cache一致性。UB提供Ownership机制，提供对共享内存的读写控制访问权限，保证跨节点数据一致性。Ownership管理机制可以基于硬件机制也可以采用软件实现，UB协议对具体机制协议不做规定。

Cacheable模式下，多节点共享内存场景的软硬件协同缓存一致性的一种参考实现如下：

软件定义Ownership概念，用来管理任意粒度内存段的持有状态。每个节点对于一个内存段均有独立的本地Ownership状态，分为三类：

* Invalid：本节点不能对内存进行读写操作；
* Write：本节点可以对内存进行读操作或者写操作；
* Read：本节点可以对内存进行读操作；

注意，同一时刻当有一个节点为Write Ownership状态时，其它所有节点必须为Invalid Ownership状态。

用户需要根据内存读写的诉求主动转换Ownership状态，保证软件对于内存的读写符合上述Ownership状态的定义。Ownership状态转移操作说明：

* Write->Invalid: Clean\&Invalidate，即确保修改的数据写回内存，并且对应的Cache数据已经失效。
* Write->Read: Clean，即确保修改的数据写回内存，同时保留对应的Cache数据，用于加速后续的Read操作。
* Read->Invalid: Invalidate，即确保对应的Cache数据已经失效，且不影响内存数据。
* 其它：不作处理。

![](../../figures/zh-cn_image_0000002754505966.png)

**图 8-9** Ownership状态转移图

---

# 内存段创建与删除

内存段是一段连续地址的内存。内存段提供方应用通过调用OS的内存分配接口，创建一个内存段对象，生成访问此内存段所需要的EID、TokenID、UBA，以及内存段对象的大小。在创建内存段对象时，UB内存管理单元（UMMU）为内存段分配物理内存，但内存管理系统也可能采用延迟分配策略，即并不在创建内存段时分配物理内存，而是在内存段真正被访问到时才分配。多个内存段可共享同一个TokenID，也可以为一个内存段对象生成不同的TokenID。

内存段访问时，内存访问发起方（User）为Initiator，向事务层提交事务请求，内存段提供方（Home）为Target，接收并处理Initiator发起的内存事务。

Home 侧在内存段创建过程中，UMMU为该内存段配置地址转换表MATT和权限校验表MAPT的过程具体可见内存管理章节（见9.4节）。

Home侧删除内存段时，要保证UB网络中残留的与该内存段相关的事务层包不会导致数据不一致。因此，在清理UMMU内表项之前，需要注意与该内存段相关的所有内存访问事务都已经被处理完成。

---

# 内存段访问方式

支持通过两种方式访问Target内存段：

1. 内存首地址以及长度

   当Initiator要访问内存段的某段连续地址时，可以指定访问的首地址以及访问长度信息。是否需要地址对齐，见具体事务要求（见7.4节节），如4 Bytes Atomic事务中，要求4 Bytes地址对齐。

2. ByteEnable

   当Initiator要访问内存段的某些字节时，如仅更新某个字节时，为提高访存效率，事务层支持通过ByteEnable方式指定要更新的具体字节，只有标记为有效的字节才更新，无效字节不更新，如Write\_with\_be事务。

---

# 内存段使用

Initiator访问Target内存段前，需要先从Target获取内存段信息，获取方式见8.2.4节。

Initiator 获取到内存段信息后，有两种使用方式：

1. Initiator将内存段的地址信息映射到本地进程的VA空间中，得到MVA（Mapped Virtual Address）。Initiator可使用同步或异步访存方式访问该内存空间，见7.4节；
2. Initiator只申请使用，不做映射。Initiator可使用异步访问模型访问该内存空间，见7.4节。

Initiator访问内存段时，应向事务层传递内存段信息（含EID、TokenID、UBA等），并封装在事务层包中，便于Target内存地址访问。如果Target对于内存段开启安全保护，Initiator应附加TokenValue信息作为内存段信息发送给Target用于在Target做安全校验。访问安全机制见8.2.4节。

---

# 事务队列

事务队列是承载异步访问编程模型的载体之一，是软硬件操作媒介。当事务队列承载URMA异步访问编程模型时，需要将Jetty、JFC以及JFCE与事务队列绑定，用户通过Jetty即可使用事务队列。事务队列采用先入先出（First In First Out，FIFO）工作模式，因此处于相同队列的事务可以做事务序要求，即相同队列的事务可以有保序要求，不同队列的事务无保序要求。

事务队列分为发送队列（Send Queue，SQ），接收队列（Receive Queue，RQ），完成队列（Complete Queue，CQ），事件队列（Event Queue，EQ）四种。四种队列是否使用根据事务请求决定，如当执行内存事务时，可直接指定内存，而不需要绑定接收队列RQ。

1. 发送队列SQ用于保存用户提交的事务请求，可包含一个或多个事务请求，即SQE，每个SQ对应单独的RCID（Requester Context ID）；
2. 接收队列RQ用于保存待处理的事务请求，可包含一个或多个RQE，每个RQE中保存事务接收后处理的上下文信息，每个RQ对应单独的TCID（Target Context ID）。多个RQ可以绑定成一个RQ Group，每个RQ Group对应单独的TC Group ID；
3. 完成队列CQ用于保存已经处理完成的事务，可包含一个或多个CQE，每个CQE中包含事务执行的状态，和SQ以及RQ搭配使用，用户通过轮询CQ获得事务的执行状态；
4. 事件队列EQ用于保存事件通知，可以中断方式通知用户处理。

当事务队列调用事务层能力时，需要按需将RCID以及TCID下发给事务层，供事务层包封装使用，该信息用于标识事务发起单元，或者用于将事务传递到对应的Jetty上处理。

---

# Entity管理

UBPU是Entity资源的使用者，除了实现对Entity所声明的功能或服务的调用，还应实现对Entity的相关管理，包括本地Entity发现、池化Entity注册、配置管理、中断与消息通知、通信与远端内存注册控制、虚拟化等管理功能，详见资源管理章节。

---

# Load/Store同步访问

本规范的Load/Store同步访问，泛指处理器指令集直接发出的各类操作行为。指令集操作本身以及它在工作中产生的次生事务，通过片上总线传递到UB Controller，UB Controller转换成UB事务层的各类事务操作。UB不限定指令集架构，不同的指令集Load/Store行为，通过映射的UB事务层基础操作可实现互通。

UB协议支持跨层协同优化以获得系统最优，所以，针对不同的端到端部署环境特征，UB Controller可以采用适宜的事务层以及下层的特性组合完成工作。比如，针对服务器内、机架内、小范围集群等网络质量好的场景，Load/Store指令的事务操作使用TP Bypass的工作模式，依赖数据链路层重传保障事务可靠传输，无需消耗传输层资源，优化时延以及带宽利用率。UB Controller也支持将Load/Store指令扩展到数据中心范围，此时，传输层的TP Channel为Load/Store同步访问的事务提供端到端独立工作的可靠管道。

UB也支持各指令集将UB事务作为原生组件，比如多对多消息发送、消息接收、事件通知、Order信息传递、全局同步操作等，以支持多UBPU更加高效的协同工作。

另外，使用Load/Store同步访问调用事务层时，可使用事务层的ROI，ROL等事务服务模式（见7.3节节）。

---

# 多Entity协同

UB 在事务类型、访问控制、传输方式和资源访问等方面实现了多UBPU之间的统一，显著提升了多UBPU协同完成任务的效率。UB芯片与软件的实施者能够灵活组合事务层机制，定义符合场景需求的多Entity协同。协同操作通过单次功能调用发起，由UB体系将其分解并映射为多个底层UB事务，最终在一个或多个UBPU上协同执行。

以下为几种典型的协同操作场景示例：

1. 融合操作

   通过将多个离散的事务组合并定义为统一的融合操作。该操作单次可处理更多操作数或实现更复杂的操作逻辑，有效缓解软件同步开销和单线程性能瓶颈。典型的融合操作包括多UBPU的广播操作、组播操作、任务均衡操作、任务调度操作、数据与同步复合操作等。

2. 集合通信操作

   集合通信是并行计算中的经典范式。通过定义协同操作，一次集合通信操作可被抽象为单一的功能调用。该调用可根据实现被分解为多个UB事务，并在多UBPU并行环境中，将分解后的事务动态映射至各UBPU协同执行，从而有效减少数据移动次数，提升系统同步效率。

3. 全局维护操作

   通过单次功能调用，可实现跨多个UBPU上的Memory一致性维护、UMMU变更同步、通信状态管理等系统级维护功能。

UB功能层定义了模块化协同操作功能的框架，允许将新的场景化设计集成至UB体系中，提升UB系统整体性能。

---

# 概述

功能层位于事务层之上，通过调用事务层能力实现各种功能。

UB功能层包含两类内容：编程模型以及基于编程模型构建的高级功能。开发者可通过编程模型直接调用事务层能力，完成各种事务操作；UB功能层也提供了一些高级功能，简化用户开发，提升使用效率。UB支持用户自定义编程模型以及高级功能，用户也可选使用UB功能层已定义内容。

针对编程模型，UB功能层支持Load/Store同步访问以及URMA异步访问两种编程模型。使用两种模型均可调用事务层事务操作，包括内存事务、消息事务、维护事务、管理事务。对于Load/Store同步访问，UB Controller配合片上总线将Load/Store指令转换为事务操作（如Read、Write、Atomic等）；对于URMA异步访问，应用可调用Jetty提供的接口，完成通信对关系建立、事务操作提交与查询响应等功能。URMA编程模型需要绑定事务队列或其它载体用于承载Jetty事务请求。

UB功能层也提供了三种高级功能，包括统一远程过程调用（URPC）、多Entity协同以及Entity管理。URPC基于Load/Store或URMA编程模型提供的编程能力，支持UBPU之间通过统一的函数接口平等互访；多Entity协同通过灵活组合事务层机制实现更高效的通信任务，如融合操作、集合通信操作以及全局维护等；Entity管理从单UBPU角度调用事务层能力完成Entity管理配置，包括本地Entity发现、池化Entity注册、配置管理、中断与消息通知、通信与远端内存注册控制、虚拟化等管理功能。

---

# URMA异步访问

开发者可使用URMA异步访问编程模型发起对Target的事务操作。Jetty作为URMA基本通信单元，开发者可通过Jetty发起事务操作。

URMA编程模型可采用事务队列方式接收并处理Jetty提交的事务请求，事务队列方式见8.2.3节。注意：事务队列是实现URMA异步访问的一种实现方式，也可使用更高效的交互方式。

开发者使用Jetty完成事务功能时，主要流程如下：

1. 获取EID，并创建URMA上下文；
2. 基于URMA上下文，创建Jetty、JFC以及JFCE等，并建立通信关系，包括导入远端Jetty以及内存段等，创建过程中应绑定事务队列，并且指定选用的事务服务模式；
3. 开发者通过Jetty接口下发事务请求到SQ中。下发完事务请求后，可异步等待响应；
4. UB Controller调度事务请求并转换为一次到多次的事务操作。用户下发的事务请求中应包含事务操作要求、Target信息（内存段或Target RQ等）、保序要求、是否产生完成通知等；
5. 事务层根据事务操作类型以及要求完成事务操作；
6. 事务操作完成后，将完成信息上报到CQ中，如果完成后或者事务处理过程中出现异常等，需要产生事件通知，并需要上送到EQ中；
7. 开发者通过查询CQ绑定的JFC或者通过Event中断获得事务完成状态。如果出现异常，开发者根据需要进行异常处理。

UB Controller根据事务请求调用事务层事务操作：

* 当调用内存事务时，UB Controller依次调度SQ元素转换为内存事务（见7.3.1节），事务请求中应指定事务操作类型（读、写等）、要访问的内存地址、地址长度、和前序事务是否保证执行序等。
* 当调用消息事务时，UB Controller依次调度SQ元素并完成发起消息操作（见7.3.2节），事务请求中应指定事务类型（Send等）、要处理消息事务的Target RQ信息，执行序、完成序要求等。
* 当调用维护事务时，如果待更新的状态可通过直接修改内存更新，事务操作中需要指定内存信息；如果待更新的状态需要Target处理，需要指定要处理维护事务的Target RQ信息。

使用URMA异步访问调用事务层时，可使用事务层的ROI，ROT，ROL，UNO等事务服务。并不是每种请求都可使用上述四种服务模式，具体支持情况见事务操作处理流程（见7.4节）。

---

# 引用传参

URPC支持如下三种参数传递方式：

![](../../figures/zh-cn_image_0000002783944861.jpg)

**图 8-14** URPC参数传递方式

* 值传递（内联）：参数数据和URPC协议头合并到一条URPC Request消息，由Client发送给Server；
* 值传递（外联）：参数数据地址和URPC协议头合并到一条URPC Request消息，由Client发送给Server，Server在收到参数数据地址后通过Read或者Load语义向Client拉取完整的参数数据；
* 引用传递：参数数据地址和URPC协议头合并到一条URPC Request消息，由Client发送给Server，Server将参数数据地址传递给Worker，由Worker通过Read或者Load语义向Client拉取完整的参数数据；

相较于值传递的方式，引用传递将参数传递的时机开放给Worker控制，从而让其有更大的灵活性协调参数传递和函数执行时机。

更多URPC参数传递方式的特点以及适用场景如下：

**表 8-2**  URPC参数传递方式适用场景

注：RTT（Round-Trip Time）表示往返时间

---

# 概述

URPC是统一远程过程调用协议，其基于UB事务层提供的能力，支持任意UBPU之间直接发起平等函数调用。URPC职能角色和协议流程如下：

![](../../figures/zh-cn_image_0000002783865029.png)

**图 8-12** URPC职能角色

* Client：URPC的发起端和调用者，负责向Server发起指定类型的远程函数调用；
* Server：URPC的接收端和分配者，负责接收Client发起的远程函数调用并将其分配给某一Worker执行；
* Worker：URPC的执行者，触发执行函数，在函数执行完毕后将结果返回Server，再由Server返回Client；

注1：Caller：基于URPC协议发起远程过程调用的用户；
注2：Callee：URPC函数的具体实现方，根据诉求可与Worker合并；
在Client和Server之间通过URPC Message交互信息，分为以下类型：

* URPC Request：由Client发送给Server，发起函数调用行为；
* URPC Ack：从Server返回Client，代表参数传递完成，触发Client释放参数的内存空间；
* URPC Response：从Server返回Client，代表函数执行完成并返回结果；

URPC Request中携带标识用于在Server/Worker范围内唯一确定某一函数，URPC Message和Function的详细格式定义见H.3节。

基于以上URPC角色和消息格式，URPC协议流程如下：

* 用户Caller触发Client发起远程函数调用；
* Client向Sevrer发送URPC Request消息，携带函数唯一标识和参数信息；
* Server接收到函数唯一标识和参数信息，向Client回复URPC Ack通知其参数传递完成；
* Server将函数分配给某一Worker执行；
* Worker基于函数唯一标识触发Callee执行对应函数，在函数执行完毕后将结果通过URPC Response返回给Client；
* Client收到URPC Response，将远程函数调用结果返回给用户Caller；

注1：URPC Ack是否需要由Client决定；

注2：URPC Ack与URPC Response是否合并由Server决定。如果合并，函数执行完毕后Server将结果通过URPC Ack\&Resonse合并消息返回Client，通知其参数传递完毕，同时一并将结果返回；

同时，URPC协议支持以下创新特性：

* 平等函数调用：任意UBPU之间可以直接发起函数调用；
* 引用传参：支持Worker基于参数引用（参数数据地址）发起参数数据搬移；

---

# 平等函数调用

![](../../figures/zh-cn_image_0000002754505968.png)

**图 8-13** URPC平等协议架构
