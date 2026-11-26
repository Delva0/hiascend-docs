# Home-User访问模型

Home-User访问模型如[图 9-1](#_Toc226627800)所示：

1. User向Home发起内存访问请求，该请求应包含UBMD。User发给Home的UBMD可来自于：

   由UB Decoder基于PA查表得到，见8.3节。

   由用户通过User侧编程接口提供，见8.4节。

2. Home接收并处理内存访问请求。Home侧使用UMMU将UBMD转换为目标内存的Physical Address（PA），并进行权限校验。

![](../figures/zh-cn_image_0000002783865031.png)

**图 9-1** Home-User访问模型

---

# 概述

为支持UB总线上UBPU间内存资源的共享，以及确保对内存的合法访问，UB系统中的内存资源需要被高效的管理起来（分配、授权和回收），从而支持用户安全、动态、高效的使用UB内存资源。为达成上述目标，本章所述内存管理设计了如下关键特性：

1. 定义全局统一的UB内存描述符（UB Memory Descriptor，UBMD），用于描述UB系统中的内存段。支持多方通过前文功能层所述同步/异步的方式基于UBMD使用内存段。
2. 基于内存管理者和内存使用者定义Home-User访问模型。Home是内存物理资源的拥有者， User是内存的访问者。User基于UBMD访问Home的内存/数据。
3. 设计UB Memory Management Unit（UMMU）作为UB系统中的内存访问控制组件，在Home侧提供内存资源的地址映射和访问权限校验。UB基于Home侧UMMU进行访问控制，UMMU可将权限校验安全下放到非特权级软件。
4. 设计UB Decoder 作为UB系统中User侧UBPU对UBMD访问的入口。在User侧按需将UBPU侧本地地址转换为UBMD发送给Home。

---

# PA-UBMD转换流程

PA是UB Decoder的输入，经过UB Decoder后可获得标识远端内存的UBMD。

UB Decoder通过查找UB Decoder Page Table（本小节中简称为Page Table）来完成PA-UBMD转换。Page Table包括两级数据结构：Level 0 Page Table（L0 Page Table）和Level 1 Page Table（L1 Page Table）。

L0 Page Table中可能包含的表项类型有：

* L0 Page Table Entry（L0 PTE）。
* L0 Page Table Range Entry（L0 PTRE）。

本章节以44 bits位宽PA、8B大小L0 PTE和64B大小L0 PTRE为例描述查表过程。当UB Decoder对L0 Page Table进行查找时，使用PA\[43:35]作为索引，获取一个大小为64B的大块表项（Bulk Entry），随后根据Bulk Entry的Type域段判断其实际类型，分别执行相应操作：

* 若该Bulk Entry由8个L0 PTE组成，需要进一步使用PA\[34:32]作为索引从中选取1个L0 PTE（如[图9-27](#_Ref204951258)所示）。
* 该Bulk Entry是一个L0 PTRE（如[图 9-28](#_Ref204951263)所示），则需要使用L0 PTRE中包含的地址范围与PA进行比较：若Mem\_Base<= PA\[34:20]<=Mem\_Limit，那么说明PA落入该L0 PTRE对应的地址范围。

![](../../figures/zh-cn_image_0000002783944875.png)

**图 9-27**  L0 Page Table 查找结果为 L0 PTE 时，UB Decoder整体转换流程

![](../../figures/L0-Page-Table-查找结果为-L0-PTE-时-UB-Decoder整体转换流程.png "L0-Page-Table-查找结果为-L0-PTE-时-UB-Decoder整体转换流程")

**图 9-28** L0 Page Table 查找结果为 L0 PTRE 时，UB Decoder转换流程

L0 PTE和L0 PTRE均包含L1 Page Table的基地址。对于以下场景，UB Decoder需要继续查找 L1 Page Table。

* L0 Page Table查找结果为L0 PTE时，需要使用PA\[31:20]查找L1 Page Table。
* L0 Page Table查找结果为L0 PTRE但未落入对应地址范围时，需要使用PA\[34:20]查找L1 Page Table。

---

# UBA计算

以PA为索引所命中的L0 PTRE或L1 PTE中，均包含了发起内存访问所需的信息，其中UBA需要结合UBA\_BASE域段和PA计算得出。其计算规则如下：

UBA=UBA\_BASE:12'b0+29'b0:PA\[34:0]

---

# UB内存描述符

UBMD包括EID、TokenID和UB Address（UBA），用于索引Home侧的PA。EID标识目标内存所在的Entity。TokenID标识目标内存所属的UBA空间和UBA空间的权限集合。UBA是Home提供给User的虚拟地址，用于访问Home侧的内存资源，位宽为64 bits。

UBA空间是UBA的集合，可映射至Home侧PA空间，UBA和PA的映射关系存放于内存地址转换表（Memory Address Translation Table，MATT）中。UBA空间和权限集合的映射关系存放于内存地址权限表（Memory Address Permission Table，MAPT）中。地址转换和权限校验均使用UBA作为索引，分别对MATT和MAPT进行查找，最终获得PA和权限信息，如[图 9-2](#_Ref204950433)所示。

![](../figures/zh-cn_image_0000002754505970.jpg)

**图 9-2** 以UBA作为索引查找MATT和MAPT

---

# 配置查找

UMMU以Home侧Entity为粒度进行配置。配置信息存放在TECT中，包含如下内容：

1. 后续流程启用情况：是否启用权限校验、两阶段地址转换、事件上报合并。
2. 内存访问属性：内存属性、内存属性选择机制。
3. 上下文查找和地址转换流程信息。
4. 流量监控标识。

在处理内存访问的流程中，UMMU根据EID查询TECT，从TECT中找到对应表项（即 Target Entity Configuration Table Entry，TECTE），以获取配置信息。配置查找如[图 9-4](#_Toc204955354)所示。

![](../../../figures/zh-cn_image_0000002754346080.png)

**图 9-4** 配置查找示意

TECTE的数据结构格式如[图 9-5](#_Toc240325019)所示。下文中标记为IMPL\_DEF的位域（段）为协议开放给具体的实现可自行定义的部分。

![](../../../figures/zh-cn_image_0000002783865033.png)

**图 9-5** 目标实例配置表表项

TECTE数据结构格式中的各域段含义见[表9-1](#_Ref204950554)。

**表 9-1**  目标实例配置表表项域段描述

---

# 一般要求

UMMU经过配置查找获得TECTE后，通过其中的ST\_MODE域段获得对应Entity的Stage 1地址转换启用情况。

当Entity启用Stage 1地址转换时，UMMU根据TokenID查询TCT，获取所访问内存段的上下文信息，包括Stage 1地址转换流程相关信息、权限校验启用情况等。TCT的基地址记录在TECTE.TCT\_PTR域段。TCT包含线性TCT和两级TCT两种形式，由TECTE.TCT\_FMT域段决定。

当Entity未启用Stage 1地址转换时，UMMU不执行上下文查找。

---

# 线性 TCT

线性TCT由若干个连续的TCTE组成，使用TokenID直接进行索引（如[图 9-6](#_Toc204709521)所示）。

![](../../../../figures/zh-cn_image_0000002754505972.png)

**图 9-6** 线性TCT结构和查找流程示意

TCTE的数据结构格式如[图 9-7](#_Toc226627806)所示。

![](../../../../figures/zh-cn_image_0000002783944865.png)

**图 9-7** 目标上下文表表项

TCTE数据结构中各域段含义见[表9-2](#_Toc240325281)。

**表 9-2**  目标上下文表表项域段描述

---

# 两级 TCT

当采用两级TCT时，依照UMMU查找的先后顺序，应将相关数据结构分为Level 1 Target Context Table（L1 TCT）和Level 2 Target Context Table（L2 TCT）。L1 TCT由若干个指向L2 TCT的指针组成。

使用两级TCT的UMMU上下文查找流程如[图 9-8](#_Toc204709523)所示：

1. 首先使用TokenID\[TCT\_NUM-1:6] 作为索引对L1 TCT进行查找，从命中的表项（即L1 TCT Descriptor）中获得L2 TCT的基地址；
2. 再使用TokenID\[5:0]作为索引对L2 TCT进行查找，从命中的表项（即L2 TCTE）中获得上下文信息。

![](../../../../figures/zh-cn_image_0000002754346082.png)

**图 9-8** 两级 TCT 结构和查找流程示意

L1 TCT Descriptor数据结构格式如[图 9-9](#_Ref204950738)所示。

![](../../../../figures/zh-cn_image_0000002783865035.png)

**图 9-9** Level 1目标上下文表表项

L1 TCT Descriptor数据结构格式中各域段含义见[表9-3](#_Ref208061041)。

**表 9-3**  L1目标上下文表表项域段描述

L2 TCTE的数据结构格式和域段含义与线性TCTE相同。

---

# 一般要求

内存访问的处理流程中，UMMU将访问请求携带的UBMD作为输入，获得内存PA和权限信息。

UMMU对内存访问的处理流程如[图 9-3](#_Ref204950520)所示：

1. 配置查找：UMMU根据EID查询Target Entity Configuration Table （TECT），获取Target Context Table（TCT）基地址。
2. 上下文查找：UMMU根据TokenID查询TCT，获取MATT基地址和MAPT基地址。
3. 地址转换：UMMU根据UBA查询MATT，获取目标内存PA。
4. 权限校验：UMMU根据UBA查询MAPT，获取目标内存的权限信息，判断此次内存访问是否合法。

![](../../figures/zh-cn_image_0000002783944863.png)

**图 9-3** 访问处理流程示意

---

# UMMU地址转换

UMMU经过配置查找和上下文查找后，获得了UBA空间的上下文信息。UMMU通过地址转换流程，将UBA转换为PA。UMMU支持虚拟化场景下的两阶段地址转换，整体功能流程如[图 9-10](#_Toc204955360)所示。

![](../../figures/zh-cn_image_0000002754505974.png)

**图 9-10** 虚拟化场景下UMMU整体功能流程示意

1. Stage 1地址转换：将UBA转换为IPA，该流程相关信息存放在TCTE中。

2. Stage 2地址转换：将IPA转换为PA，该流程相关信息存放在TECTE中。

![](../../figures/zh-cn_image_0000002783944867.png)

**图 9-11** Stage 1 和 Stage 2 地址转换

两阶段地址转换流程如[图 9-12](#_Toc204955362)所示，主要步骤为：

1. 通过配置查找，从TECTE中获取Stage 2 MATT基地址以及TCT基地址。如果Stage 1和Stage 2均启用，UMMU应对TCT基地址进行Stage 2地址转换，将IPA转换为PA；如果Stage 1 Only，则跳过TCT的Stage 2地址转换；如果Stage 2 Only，则跳过上下文查找。

2. 通过上下文查找，从TCTE中获取Stage 1 MATT基地址。

3. 对 UBA 进行Stage 1地址转换，可能包括多级查找。

   第x级查找开始前，需要对Level x MATT基地址进行Stage 2地址转换。

   第x级查找完成后，获得Level x MATT基地址。

4. 完成最后一级Stage 1地址转换后，UMMU可获得UBA对应的IPA；完成最后一级Stage 2地址转换后，UMMU可获得UBA对应的PA。

![](../../figures/zh-cn_image_0000002754346084.png)

**图 9-12** 两阶段地址转换流程示意

---

# 一般要求

UMMU在进行地址转换时，可同步执行权限校验流程。经过配置查找和上下文查找后，若当前被访问的Entity启用了权限校验（见TECTE.MAPT\_EN），则UMMU可获得权限空间的上下文信息。UMMU根据UBA在MAPT中查找对应内存的权限信息，并与内存访问请求携带的权限进行比对，最终得出此次内存访问是否通过校验。

MAPT分为单表项MAPT和多级MAPT，由TCTE.MAPT\_MODE决定。具体存放形式等其它相关信息可以在TCTE中获得。

UMMU的权限表可以提供给非特权级软件直接操作，用户可以操作的MAPT空间被限定在一个MAPT Base Block内部，特权级软件创建TCT表项时会分配MAPT Base Block Address，可以确保权限表的隔离性。

---

# 访问类型校验

访问类型包括读、写、原子操作三种类型。被访问内存的访问类型权限信息由MAPTE.Permission域段提供。若当前内存访问的类型在该域段中的对应位启用，则校验通过；否则此次访问未通过权限校验。

---

# 排他性校验

被访问位置的排他性指示位（E\_Bit）存放于TCTE和MAPTE中，分别在上下文查找阶段和权限校验阶段时与此次内存访问携带的E\_Bit（记作Input.E\_Bit）进行比对。

UMMU经过上下文查找获得TCTE后，应根据以下规则对Input.E\_Bit进行校验（如[表9-7](#_Ref204951206)所示）：

1. 若Input.E\_Bit取值为1'b1，或Input.E\_Bit与TCTE.E\_Bit取值均为1'b0，则此次访问通过当前校验，UMMU可继续执行后续的地址转换和权限校验；
2. 若Input.E\_Bit取值为1'b0且TCTE.E\_Bit取值为1'b1，则此次访问未通过权限校验，需上报E\_EBIT\_DENY事件。

   **表 9-7**  TCTE排他性校验规则

UMMU经过权限查找获得MAPTE后，应根据以下规则对Input.E\_Bit进行校验（如[表9-8](#_Toc226627973)所示）：

1. 若Input.E\_Bit取值为1'b1，或Input.E\_Bit与MAPTE.E\_Bit取值均为1'b0，则此次访问通过排他性校验；

2. 若Input.E\_Bit取值为1'b0且MAPTE.E\_Bit取值为1'b1，则此次访问未通过权限校验，需上报E\_EBIT\_DENY事件。

   **表 9-8**  MAPTE排他性校验规则

---

# 一般要求

对于由UMMU处理的内存访问，权限比对具体内容包括：

* 访问凭据
* 排他性指示位
* 访问类型

除了上述内容外，UMMU还应结合地址转换流程随附的权限校验，得出此次内存访问的权限校验结果。在本小节中，如未特殊说明，MAPTE默认指代UMMU根据当前处理的内存访问请求进行权限查找后获得的表项。

---

# 结合地址转换的权限校验结果

UMMU处理地址转换会通过MATT获得地址转换随附的访问权限，在此基础上叠加权限校验的信息。综合两方面结果，权限校验的最终结果如下：

1. 当与MAPTE相关的权限校验未通过时，内存访问终止，并上报权限校验相关事件。
2. 当地址转换随附的权限校验未通过时，内存访问终止，并上报地址转换相关事件。
3. 当两方面的校验均通过时，本次内存访问通过权限校验。

---

# 访问凭据校验

访问凭据校验的启用情况由MAPTE.TOKEN\_CHK决定。MAPTE中包含主TokenValue和备TokenValue。当内存访问所携带的TokenValue与其中任意一个TokenValue相等时，则此次访问通过访问凭据校验；否则此次访问未通过权限校验（如[图 9-26](#_Toc226627825)所示）。

![](../../../../figures/zh-cn_image_0000002754505982.png)

**图 9-26** TokenValue校验

注：在一般场景下，当MAPTE中的TokenValue发生修改时，需要由软件对UMMU下发无效化命令，避免过期Permission Lookaside Buffer（PLB）表项影响权限校验流程的正确性。Positive PLB特性要求UMMU在基于PLB表项进行TokenValue校验不通过时，追加权限查找流程以保证正确性。这一特性允许MAPTE中的TokenValue发生修改时，软件无需下发无效化命令。相关流程的伪代码如下所示：

```
    if(PLB命中){
        得到TokenValue;
        if(TokenValue匹配)
            通过TokenValue校验;
        else{
            无效对应PLB;
            通过权限查找获取MAPTE;
            if(TokenValue匹配)
                通过TokenValue校验;
            else
                权限校验未通过;
        }
    }
    else{
        通过权限查找获取MAPTE;
        if(TokenValue匹配)
            通过TokenValue校验;
        else
            权限校验未通过;
    }
```

---

# MAPT存放形式

MAPT采用一个或多个连续内存块（MAPT Block）进行存放。TCTE中提供了存放L0 MAPT的MAPT Block（MAPT Base Block）的基地址等信息。L0 MAPT的基地址即为MAPT Base Block的基地址。

若后续各级的MAPT均存放于MAPT Base Block中，则需要通过偏移进行定位，规则如下：Lx MAPT基地址 = TCTE.MAPT\_BBA:5'b0 + L(x-1) MAPTE.Next\_Level\_Offset。

仅使用MAPT Base Block存放时，各级MAPT索引方式如[图9-13](#_Toc240325027)所示，对应的权限查找如[图 9-14](#_Ref207269306)所示。

![](../../../../figures/zh-cn_image_0000002783865037.png)

**图 9-13** 仅使用 MAPT Base Block 时，各级 MAPT 索引方式示意

![](../../../../figures/仅使用-MAPT-Base-Block-时-各级-MAPT-索引方式示意.png "仅使用-MAPT-Base-Block-时-各级-MAPT-索引方式示意")

**图 9-14** 仅使用 MAPT Base Block 时权限查找流程示意

若各级MAPT需要多个内存块进行存放，则需要使用MAPT Block Table记录所用内存块信息。TCTE中提供了MAPT Block Table的基地址等信息。此时，L0 MAPT的基地址仍为MAPT Base Block 的基地址。后续各级的MAPT则需要通过所在内存基地址及对应偏移进行定位，流程如下：

* 若L(x-1) MAPTE.N取值为1'b0，则：

  Lx MAPT基地址 = L(x-1)\_Block\_BA + L(x-1) MAPTE.Next\_Level\_Offset，其中 L(x-1)\_Block\_BA为L(x-1) MAPT所在内存块基地址。

* 若 L(x-1) MAPTE.N取值为1'b1，则：

  Lx MAPT基地址= Next\_Block\_BA + L(x-1) MAPTE.Next\_Level\_Offset，其中Next\_Block\_BA为Lx MAPT所在内存块基地址，可以L(x-1) MAPTE.Next\_Level\_Index为索引从MAPT Block Table中获得。

MAPT Block Table Entry数据结构格式如[图 9-15](#_Toc226627814)所示。

![](../../../../figures/zh-cn_image_0000002783944869.png)

**图 9-15** 内存访问权限表 Block Table 表项

**表 9-4**  内存访问权限表 Block Table 表项域段描述

用多个MAPT Block时，各级MAPT索引方式如[图9-16](#_Toc226627815)所示，对应的权限查找如[图 9-17](#_Toc226627816)所示。

![](../../../../figures/zh-cn_image_0000002754346086.png)

**图 9-16**  使用多个 MAPT Block 时，各级 MAPT 索引方式示意

![](../../../../figures/使用多个-MAPT-Block-时-各级-MAPT-索引方式示意.png "使用多个-MAPT-Block-时-各级-MAPT-索引方式示意")

**图 9-17** 使用多个 MAPT Block 时权限查找流程示意

MAPT可由非特权级软件直接管理。为确保权限表的隔离性，MAPT Block的物理内存应由特权级软件分配，与非特权级软件的虚拟地址建立映射。该段内存不会被换出，非特权级软件对MAPT进行访问不会触发缺页异常。此外，应确保非特权级软件对MAPT Block的访问不超过MAPT Block大小。

---

# 多级 MAPT

多级MAPT支持4KB和2MB两种粒度（由TCTE.RTGS决定）。4KB粒度下，多级MAPT最多支持4级MAPT；2MB粒度下，多级MAPT最多支持3级MAPT。UMMU应以UBA为索引逐级进行权限查找，各级表项均包含一个UBA范围。通过比对该范围以及内存访问所携带的UBA，UMMU将决定进行其它权限信息校验、继续对下一级MAPT进行查找或终止当前的内存访问。

采用多级MAPT时，各级MAPT存放于一个或多个连续内存块中。Level 0 Memory Address Permission Table（L0 MAPT）基地址可在TCTE中获得。其余各级MAPT的基地址由上一级MAPTE中提供的内存块信息以及当前MAPT在该内存块中的偏移计算获得。

以4KB粒度为例，权限查找流程如[图 9-20](#_Ref204950935)所示，具体如下：

1. 从TCTE中获得L0 MAPT基地址（见TCTE.MAPT\_BBA），以UBA\[47:39]为索引，获得对应的L0 MAPTE，执行以下步骤：

   * 若UBA落入当前L0 MAPTE的UBA范围，则UMMU将获取表项中其它权限信息，继续进行校验。

   * 若UBA未落入L0 MAPTE的UBA范围，且当前L0 MAPTE包含L1 MAPT基地址相关信息（由L0 MAPTE.T决定），则UMMU将对L1 MAPT进行查找。

   * 若 UBA 未落入L0 MAPTE的UBA范围，且当前L0 MAPTE不包含L1 MAPT基地址相关信息（由L0 MAPTE.T决定），则此次内存访问未通过权限校验，UMMU将终止当前的内存访问。

2. 根据L0 MAPTE提供的信息获得L1 MAPT基地址，以UBA\[38:30]为索引，获得对应的L1 MAPTE，执行以下步骤：

   * 若UBA落入当前L1 MAPTE的UBA范围，则UMMU将获取表项中其它权限信息，继续进行校验。

   * 若UBA未落入L1 MAPTE的UBA范围，且当前L1 MAPTE包含L2 MAPT基地址相关信息（由L1 MAPTE.T决定），则UMMU将对L2 MAPT进行查找。

   * 若UBA未落入L1 MAPTE的UBA范围，且当前L1 MAPTE不包含L2 MAPT基地址相关信息（由L1 MAPTE.T决定），则此次内存访问未通过权限校验，UMMU将终止当前的内存访问。

3. 根据L1 MAPTE提供的信息获得L2 MAPT基地址，以UBA\[29:21]为索引，获得对应的L2 MAPTE，执行以下步骤：

   * 若UBA落入当前L2 MAPTE的UBA范围，则UMMU将获取表项中其它权限信息，继续进行校验。

   * 若UBA未落入L2 MAPTE的UBA范围，且当前L2 MAPTE包含L3 MAPT基地址相关信息（由L2 MAPTE.T决定），则UMMU将对L3 MAPT进行查找。

   * 若UBA未落入L2 MAPTE的UBA范围，且当前L2 MAPTE不包含L3 MAPT基地址相关信息（由L2 MAPTE.T决定），则此次内存访问未通过权限校验，UMMU将终止当前的内存访问。

4. 根据L2 MAPTE提供的信息获得L3 MAPT基地址，以UBA\[20:12]为索引，获得对应的L3 MAPTE，执行以下步骤：

   * 若UBA落入当前L3 MAPTE的UBA范围，则UMMU将获取表项中其它权限信息，继续进行校验。

   * 若UBA未落入L3 MAPTE的UBA范围，则此次内存访问未通过权限校验，UMMU将终止当前的内存访问。

![](../../../../figures/zh-cn_image_0000002754346088.png)

**图 9-20** 4KB 粒度下的多级 MAPT 权限查找流程示意

各级MAPTE的数据结构格式如[图9-21](#_Toc226627820)到[图 9-25](#_Toc226627824)所示。其中，4KB粒度和2MB粒度的L2 MAPTE格式相同。

![](../../../../figures/zh-cn_image_0000002783865041.png)

**图 9-21**  Level 0内存访问权限表表项

![](../../../../figures/Level-0内存访问权限表表项.png "Level-0内存访问权限表表项")

**图 9-22**  Level 1内存访问权限表表项

![](../../../../figures/Level-1内存访问权限表表项.png "Level-1内存访问权限表表项")

**图 9-23**  4KB 粒度下的Level 2内存访问权限表表项

![](../../../../figures/4KB-粒度下的Level-2内存访问权限表表项.png "4KB-粒度下的Level-2内存访问权限表表项")

**图 9-24**  2MB 粒度下的Level 2 内存访问权限表表项

![](../../../../figures/2MB-粒度下的Level-2-内存访问权限表表项.png "2MB-粒度下的Level-2-内存访问权限表表项")

**图 9-25** Level 3 内存访问权限表表项

MAPTE数据结构格式中各域段含义见[表9-6](#_Toc240325285)。

**表 9-6**  多级MAPT下各级MAPTE域段描述

---

# 单表项 MAPT

对于单表项MAPT，UMMU可直接通过TCTE.MAPT\_BBA获得唯一表项Unique Memory Address Permission Table Entry（UMAPTE）。该表项中包含了一个UBA范围（通过Base和Limit域段表示）。UMMU应判断内存访问所携带的UBA是否落入该范围，以决定继续进行其它权限信息的校验或终止当前的内存访问（见节[9.4.4.3.2](../permission-comparison/tokenvalue-check.md)）。单表项MAPT下的权限查找流程如[图 9-18](#_Toc240325032)所示。

![](../../../../figures/zh-cn_image_0000002754505978.png)

**图 9-18** 单表项MAPT权限查找流程示意

UMAPTE数据结构格式如[图 9-19](#_Toc204709529)所示。

![](../../../../figures/zh-cn_image_0000002783944871.png)

**图 9-19** 唯一内存访问权限表表项

UMAPTE数据结构格式中各域段含义见[表9-5](#_Toc240325284)。

**表 9-5**  唯一内存访问权限表表项域段描述
