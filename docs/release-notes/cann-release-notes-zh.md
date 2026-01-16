# CANN 8.5.0 Release Notes (ZH)

1 CANN 版本配套关系

CANN 与驱动版本配套关系

| CANN版本 | 配套Ascend HDK版本 |
| --- | --- |
| CANN 8.5.0 | Ascend HDK 25.5.X Ascend HDK 25.3.X Ascend HDK 25.2.X Ascend HDK 25.0.X |

须知

CANN 8.5.0开源开放版本与昇腾组件版本需要配套使用，升级至CANN 8.5.0时需同步升级其他昇腾组件，详见昇腾组件配套关系。

CANN 子包配套关系

CANN 8.5.0为首次开源开放架构升级的版本，其中算子包（ops-math、ops-nn、ops-cv、ops-transformer）和通信库（hccl、hixl）已完成解耦支持独立升级，子包版本号及配套关系如下：

| CANN组合包 | 子包名称 | 子包版本号 | 架构 |
| --- | --- | --- | --- |
| Toolkit | ascendnpu-ir | 1.0.0 | arm/x86 |
|  | cann-acl-extend | 8.5.0 | arm/x86 |
|  | cann-aoe | 8.5.0 | arm/x86 |
|  | cann-asc-devkit | 8.5.0 | arm/x86 |
|  | cann-asc-tools | 8.5.0 | arm/x86 |
|  | cann-bisheng-compiler cann-dflow-executor cann-ge-compiler cann-ge-executor cann-graph-autofusion cann-hcomm cann-metadef cann-ncs cann-npu-runtime cann-oam-tools cann-opbase cann-tbe-tik cann-pto-isa mindstudio-toolkit pyACL test-ops | 8.5.0 8.5.0 8.5.0 8.5.0 8.5.0 8.5.0 8.5.0 8.5.0 8.5.0 8.5.0 8.5.0 8.5.0 8.5.0 8.3.0 8.5.0 8.5.0 | arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 |
| 算子包 （ops） | cann-dvpp cann-opbase ops-legacy cann-hccl（支持独立升级） cann-hixl（支持独立升级） ops-cv（支持独立升级） ops-math（支持独立升级） ops-nn（支持独立升级） ops-transformer（支持独立升级） | 8.5.0 8.5.0 8.5.0 8.5.X 8.5.X 8.5.X 8.5.X 8.5.X 8.5.X | arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 arm/x86 |

2 开源开放变更说明

CANN 8.5.0版本已完成架构升级，实现全面开源开放，此次版本升级的核心能力包括以下两方面：

-  开源开放：CANN 8.5.0开放底层能力，开源Atlas A2和A3系列产品配套的算子库、通信库、图引擎、算子编程接口、运行时、驱动及工具链等模块。用户可以基于开源代码仓库进行深度定制与自主创新，针对自身业务场景实现极致性能优化

-  独立升级：算子库（ops-math、ops-nn、ops-cv、ops-transformer）与通信库 （HCCL、HIXL）支持独立升级和独立发布，在升级时，用户可以根据实际需求灵活选择所需组件包，以减少安装冗余的组件，具体详见图2-1。

图2-1 CANN 子包架构图

此次架构升级也产生了软件包命名、数量、安装方案及目录的一系列变更，主要包括以下几方面：

1.软件包命名、数量及安装方案变更：

-  CANN开源开放架构升级后，算子包命名由kernels更改为ops。

-  安装CANN 8.5.0时，必选安装Toolkit+ops。

-  此版本不发布nnae和nnrt包，由Toolkit包统一收编。

请参见下表以了解软件包的变更详情：

表2-1 CANN 软件包变更详情

| 历史版本 | 8.5.0 |
| --- | --- |
| Ascend-cann-kernels-310b_8.3.RC1_linux-* | Ascend-cann-310b-ops_8.5.0_linux-* |
| Ascend-cann-kernels-310p_8.3.RC1_linux-* | Ascend-cann-310p-ops_8.5.0_linux-* |
| Ascend-cann-kernels-910_8.3.RC1_linux-* | Ascend-cann-910-ops_8.5.0_linux-* |
| Ascend-cann-kernels-910b_8.3.RC1_linux-* | Ascend-cann-910b-ops_8.5.0_linux-* |
| Atlas-A3-cann-kernels_8.3.RC1_linux-* | Ascend-cann-A3-ops_8.5.0_linux-* |
| Ascend-cann-nnae_8.3.RC1_linux-* | / |
| Ascend-cann-nnrt_8.3.RC1_linux-* | / |

2.软件包回退方式变更：

使用“--uninstall” 参数将CANN 8.5.0卸载后，再使用“--install” 参数安装历史版本，完成回退，不支持使用 “--upgrade” 参数回退至历史版本。

3.安装路径、环境变量路径和so/头文件/对外公开目录变更，保持与历史版本路径兼容，但建议用户适配新路径：

| 变更说明 | 历史版本 | 8.5.0 |
| --- | --- | --- |
| 默认安装路径 | /usr/local/Ascend/ascend-toolkit/<version> | /usr/local/Ascend/cann-<version> |
| 环境变量路径 | source /usr/local/Ascend/ascend-toolkit/set_env.sh | source /usr/local/Ascend/cann/set_env.sh |
| so、头文件和对外公开目录 （Runtime、 GE、AscendC和算子库） | /usr/local/Ascend/ascend-toolkit/latest/* | /usr/local/Ascend/cann/* |

4.CANN 8.5.0版本与昇腾组件版本需要配套使用，升级至CANN 8.5.0时需同步升级其他昇腾组件，版本配套关系如下：

-  AI框架：Ascend Extension for PyTorch 7.3.0、昇思 MindSpore 2.7.2、 TensorFlow Adapter For Ascend 8.5.0。

-  应用使能：MindSpeed 2.3.0、MindIE 2.3.0、MindCluster 7.3.0、MindEdge 7.3.0、MindSDK 7.3.0。

-  全流程开发工具链：MindStudio 8.3.0。

3 8.5.0 更新说明

新增特性

删除和废弃特性

已修复问题

已知问题

文档变更说明

3.1 新增特性

3.1.1 公共模块

-  CANN安装部署易用性提升：

– yum、conda在线安装方式优化，支持显示安装进度条，提升用户体验。

– 新增一站式下载页面，开发者站内外搜索可直达CANN一站式页面，通过命令行快速完成安装。

– 新增软件包获取方式，可通过wget命令一键下载CANN软件包。

-  CANN适配不同昇腾硬件产品，新增OS兼容性支持。

– Atlas 900 A3 SuperPoD适配openEuler 22.03 LTS SP4、VesselOS 2.0。

– Atlas 200T A3 Box8适配TLinux 4.0（6.6内核）。

– Atlas 800I A3适配UOS 20 1070e、Kylin V11。

– Atlas 200T A2 Box16适配Debian 12。

– Atlas 800I A2适配Kylin V11、Kylin V10 SP3 2403。

– Atlas 300I/V Pro、300I Duo适配Kylin V11、Euler 2.15、Kylin V10 SP3 24.03。

-  CANN适配Python 3.12.x、3.13.x版本，支持CANN在高版本Python下运行。

3.1.2 运行时

应用开发

-  pyacl新增若干接口，主要涉及的接口示例：

– aclrtGetStreamResLimit：获取指定Stream的Device资源限制。

– aclrtSetStreamResLimit：设置指定Stream的Device资源限制。

– aclrtResetStreamResLimit：重置指定Stream的Device资源限制，恢复默认配置。

– aclrtUseStreamResInCurrentThread：在当前线程中使用指定Stream上的 Device资源限制。

– aclrtUnuseStreamResInCurrentThread：在当前线程中取消使用指定Stream 上的Device资源限制。

– aclrtGetResInCurrentThread：获取当前线程可使用的Device资源。

– aclrtGetPrimaryCtxState：获取默认Context的状态。

– aclFinalizeReference：去初始化函数，用于释放进程内acl接口使用的相关资源。

-  acl新增若干接口，主要涉及的接口示例：

– aclrtGetMemUsageInfo：支持查询各模块占用的内存大小。

– aclrtHostRegisterV2：注册host内存。

– aclrtHostGetDevicePointer：获取由aclrtHostRegisterV2接口注册映射的 Device内存地址。

– aclrtMemGetAccess：根据指定地址和device位置，返回内存的读写权限。

-  支持event跨进程通信功能，可通过以下新增接口实现：

– aclrtIpcGetEventHandle：获取当前event的共享句柄。

– aclrtIpcOpenEventHandle：通过共享句柄获取本进程可以使用的Event指针。

-  aclrtMallocHostWithCfg接口新增ACL_RT_MEM_ATTR_VA_FLAG属性。

-  aclGraph特性增强，Graph中可承载更多的task。

3.1.3 编程语言

AscendC 算子开发

-  融合编译能力增强：

– 全面支持融合编译与<<<>>>直调，通过文件后缀名“.asc”或编译选项“-x asc”使能。

– 融合编译支持通过函数attribute(__vector__, __cube__, __mix__(cube, vec)) 的方式在核函数上设置Kernel Type类型，简化Kernel Type设置方式。

-  算子编译优化：CMake接口标准化，提供CMake module接口，支持不同编译场景。

-  易用性增强：在分离式架构芯片下，提供Async异步调用接口，将AIC和AIV操作统一放到回调函数中，简化MIX融合算子编程逻辑。

-  调试优化：支持CPU&NPU孪生调试的能力一致性，一套代码同时支持CPU和NPU 调试。

3.1.4 图引擎

-  新增ES（Eager Style）极简构图特性，采用类似Torch Eager语法，通过函数直接表达连边与IR信息传递。相比通过算子原型（即IR）构建Graph的方式，代码量更少、易用性显著提升，且具备一定的防呆能力。特性详细介绍请单击Link。

-  新增基于Pattern匹配的自定义Pass改图特性，提供基于图结构的匹配与替换接口，大幅提升自定义融合Pass的开发效率。开发者只需继承GE基类并调用宏，即可将Pass注册到指定阶段。支持两类场景：

– 通用子图融合（1:1或复杂拓扑替换）：继承 PatternFusionPass 类，通过 REG_FUSION_PASS 宏注册。

– 单节点替换（1节点替换为N节点）：继承 DecomposePass 类，通过 REG_DECOMPOSE_PASS 宏注册。

特性详细介绍请单击Link。

3.1.5 领域加速库

Ascend Transformer Boost 加速库

-  ATB 加速库动态 Dump 功能，详细内容请参考日志与调试。

– 应用场景： 在模型推理出现整网精度不达标时，用于对复杂的计算图进行深度调试与质量回溯。

– 功能描述： 新增对动态 Dump 特性的支持。开发者可集成 msit dump 工具，在不改变业务逻辑的情况下，自动捕获 ATB 加速库组图中各个算子执行过程中的输入输出 Tensor、算子属性（Param）等关键数据。

– 解决的问题： 该功能通过将全局问题分解至单算子粒度，支持开发者直接利用 Dump 数据进行单算子独立验证，从而快速锁定导致精度偏差的故障算子，提升精度调优与问题定位的效率。

-  新增支持运行时动态调整日志级别，详细内容请参考日志与调试。

– 场景：生产环境运维与偶发故障排查。

– 功能：无需重启进程，即可实时修改加速库日志输出等级。

– 解决问题：消除因修改日志导致的业务中断，兼顾系统高性能运行与故障现场的可观测性。

-  算子优化：

– SelfAttentionOperation算子量化功能性能优化。

– PagedAttentionOperation算子量化功能性能优化。

Ascend Signal Processing Boost 加速库

-  增强FFT C2C 1D/3D能力：新增对实部、虚部分离格式的信号输入支持，配套推出asdFftExecC2CSeparated专用接口，输出结果同步采用实部、虚部分离形式， 无需额外数据格式转换即可完成复数信号快速变换，提升数据处理灵活性。

3.1.6 通信库

-  功能增强：

– AICPU展开场景下集合通信算子按序下发，解决aicpu核抢占导致的通信卡住问题；

– AIV展开模式下支持配置算子使用的最大AIVector核数，解决多算子并发时的核抢占问题；

– Atlas A3系列产品上支持在SuperKernel中AllReduce、ReduceScatter算子的确定性通信算法；

– Atlas A2系列产品上AllReduce、ReduceScatter支持图模式AIV展开时的确定性计算；

-  性能优化：

– Atlas A3系列产品上AICPU展开模式支持缓存通信task，优化小数据量场景下的kernel执行时间；

– Atlas A3系列产品上ReduceScatter、Allgather算子新增支持pipeline算法， 该算法可以用于提升跨超节点大数据量场景下的通信性能

– Atlas A2系列产品上AllReduce、ReduceScatter在确定性场景下性能提升。通过减少确定性计算小数据量通信场景下的任务数量，减少下发耗时；

-  维测能力增强：

– 关键处理的ERROR/Entry等日志优化，Error Message打印优化，内存不足等场景的报错优化

3.1.7 算子库

ops-nn 库

-  矩阵乘类接口精度提升：

– aclnnMm、aclnnMatMul在FP32类型下新增支持分组累加算法。分组累加通过将矩阵乘法拆分为多个小组进行累加，有效减少浮点运算中的精度损失， 提升计算结果的精度。

– aclnnAddmm、aclnnBaddbmm算子新增支持高精度累加模式。在矩阵乘加运算中，中间累加结果使用更高精度存储，提升计算结果的精度。

-  确定性性能优化：

– 索引类接口aclnnIndexPutImpl、aclnnInplaceScatter、 aclnnEmbeddingDenseBackward，正则类接口aclnnRmsNormGrad，进行了确定性计算性能优化。

– 卷积类接口aclnnConvolutionBackward在输入通道/输出通道<=128，且 groups=1场景下确定性性能优化。

ops-transformer 库

-  FlashAttention算子功能增强：

– aclnnFlashAttentionScoreV3、aclnnFlashAttentionVarLenScoreV5的正反向支持Sink Attention机制。

– aclnnFusedInferAttentionScoreV4算子新增支持滑动窗口注意力（Sliding Window Attention, SWA）和可配置的softmax低精度计算模式。SWA可降低内存占用和计算开销。softmax低精度计算适用于对推理速度要求高、可接受轻微精度损失的场景。

-  稀疏注意力算子全新支持

– SparseFlashAttention算子：新增支持稀疏FlashAttention算子，通过稀疏注意力模式降低计算量和内存占用。

– KvQuantSparseFlashAttention算子：新增支持KV Cache量化稀疏注意力算子，结合稀疏注意力和KV Cache量化技术，实现极致的推理内存优化。

– LightningIndexer算子：与SparseFlashAttention算子配合使用，输出所需要的index。适用于DeepSeekV3.2等模型。

– QuantLightningIndexer算子：新增支持量化版本的LightningIndexer算子。

-  MLA（Multi-Head Latent Attention）算子升级

– 新增MLAPrologV3接口，支持KV Cache的per-tile量化和prefill阶段优化，支持精细化控制query/key尺度的场景。

-  MC2 通算融合Dispatch&Combine能力增强：

– MoeDistributeDispatchV2 、MoeDistributeCombineV2 支持HCCL按通信域粒度设置CCL_BUFFER。

– MoeDistributeDispatchV2 基础场景支持comm_alg 配置 "fullmesh_v2" 使能大bs性能优化模板。

3.1.8 开发工具

性能调优工具

-  性能调优工具的服务化调优工具支持Trace数据监控功能，提供基于 OpenTelemetry Protocol（OTLP）协议的Trace数据转发服务，该服务用于接收、处理和转发分布式Trace数据，帮助用户监控和分析微服务架构的性能表现。

-  aclgraph capture场景下msprof或MSPTI工具采集的性能数据中Stream ID的最大值从2K扩容到32K，解决了无法采集Stream流ID超过2K时的性能数据。

-  msprof支持在aclgraph场景下采集并呈现ACLNN算子的Tensor信息（包含 Shapes、Data Types、Formats）。

算子开发工具

-  为优化算子L2Cache利用率，msopprof工具支持分析算子L2Cache Evict事件发生的次数，辅助算子极致性能调优。

-  msdebug支持调试coreDump文件，回溯异常代码行；支撑算子发生AIC ERROR 时分析异常代码调用栈。

AMCT 模型压缩工具

AMCT新增quantize、convert和algorithm_register接口，方便用户接入自定义量化算法。

ATC 离线模型编译工具

支持离线编译时的自动融合功能，通过配置 --input_hint_shape 参数，可在编译过程中启动自动融合符号化推导功能，提升模型性能。

3.1.9 维测能力

-  优化Error Message描述，用用户语言描述问题现象、可能原因和解决措施，指导用户问题自行解决，具体请参见错误码参考。

-  OOM场景维测增强，新增aclrtGetMemUsageInfo接口，支持查询各模块占用的内存大小。

-  superkernel场景下AI Core Error问题定位维测能力增强，支持superkernel算子出错之后打印出错的子kernel name。

3.2 删除和废弃特性

3.2.1 说明

-  删除特性为当前版本已删除的特性。

-  废弃特性为当前版本标记为废弃特性，未来版本即将下线的特性。

3.2.2 公共模块

删除特性

不再支持使用etc/use_private_python.info文件导入Python环境变量的功能。

3.2.3 运行时

本节中的${install_path}请替换为CANN软件安装路径。如下以安装Ascend-cann-toolkit举例。

废弃特性

下表中所示的目录、文件和接口计划在2026.12.30之后的版本删除。

表3-1 废弃特性及其替换方案

| 废弃的目录、文件和接口 | 替换的目录、文件和接口 |
| --- | --- |
| ${install_path}/ascend-toolkit/latest/runtime/include/acl | ${install_path}/cann/include/acl |
| ${install_path}/ascend-toolkit/latest/runtime/include/aclnn | ${install_path}/cann/include/aclnn |
| ${install_path}/ascend-toolkit/latest/runtime/include/graph | ${install_path}/cann/include/graph |
| ${install_path}/cann/pkg_inc/runtime/runtime目录下的所有头文件将下线 | 后续不提供相关功能 |
| rtGetC2cCtrlAddr接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_ffts.h 中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的aclrtGetHardwareSyncAddr 接口替换 |
| rtFftsTaskLaunch和 rtFftsTaskLaunchWithFlag接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_ffts.h中废弃 | 后续不提供相关功能 |
| rtBindHostPid、rtUnbindHostPid、 rtProfSetProSwitch、 rtQueryProcessHostPid、 rtGetDeviceIdByGeModelIdx、 rtGetExceptionRegInfo、 rtGetMaxModelNum、rtLabelGoto、 rtLabelGotoEx、rtProfilerConfgi 、 rtProfilerInit、rtProfilerTrace、 rtProfilingCommandHandle、 rtProfRegisterCtrlCallback、 rtSetDeviceIdByGeModelIdx、 rtSetExceptCallback、 rtSetMsprofReporterCallback、 rtSetProfDirEx、 rtUnsetDeviceIdByGeModelIdx接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h中废弃 | 后续不提供相关功能 |
| rtGetBinaryDeviceBaseAddr接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的aclrtBinaryGetDevAddress接口替换 |
| rtGetTaskIdAndStreamID接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的aclrtGetThreadLastTaskId和 aclrtStreamGetId接口替换 |
| rtLabelCreate、rtLabelCreateEx、 rtLabelCreateExV2、rtLabelCreateV2接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的aclrtCreateLabel接口替换 |
| rtLabelListCpy接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h 中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的aclrtCreateLabelList和 aclrtDestroyLabelList接口替换 |
| rtLabelSet接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h 中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的aclrtSetLabel接口替换 |
| rtLabelSwitchByIndex接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的aclrtSwitchLabelByIndex接口替换 |
| rtProfilerTraceEx接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h 中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的aclrtProfTrace接口替换 |
| rtRegDeviceStateCallbackEx接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的aclrtRegDeviceStateCallback 接口替换 |
| rtRegTaskFailCallbackByModule接口从 ${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的 aclrtSetExceptionInfoCallback接口替换 |
| rtSetIpcMemorySuperPodPid接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中 aclrtIpcMemImportPidInterServer接口替换 |
| rtSetIpcNotifySuperPodPid接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的 aclrtNotifySetImportPidInterServer接口替换 |
| rtSetTaskAbortCallBack接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的aclrtSetTaskAbortCallBack接口替换 |
| rtSetTaskFailCallback接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的 aclrtSetExceptionInfoCallback接口替换 |
| rtStreamGetMode接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的aclrtGetStreamAttribute接口替换 |
| rtStreamSetMode接口从${install_path}/ascend-toolkit/latest/toolkit/include/experiment/runtime/runtime/rt_base.h中废弃 | 使用${install_path}/cann/include/acl/aclrt.h中的aclrtSetStreamFailureMode 和aclrtSetStreamOverflowSwitch接口替换 |
| aclsysGetCANNVersion接口从${install_path}/ascend-toolkit/latest/include/acl/acl.h中废弃 | 使用${install_path}/cann/include/acl/acl.h中的aclsysGetVersionStr和 aclsysGetVersionNum接口替换 |
| libascendcl.so从${install_path}/ascend-toolkit/latest/lib64中废弃 | 使用${install_path}/cann/lib64中的 libacl_rt.so、libacl_mdl.so、 libacl_op_executor.so库文件替换 |

3.2.4 图引擎

本节中的${install_path}请替换为CANN软件安装路径。如下以安装Ascend-cann-toolkit举例。

删除特性

-  UDF不再提供tprt能力，相关接口下线，删除${install_path}/ascend-toolkit/latest/include/flow_func/udf_tprt.h头文件。

-  DataFlow运行图的部分接口下线，删除${install_path}/ascend-toolkit/latest/include/ge/ge_continuous_tensor_list_api.h头文件以及${install_path}/ascend-toolkit/latest/include/ge/ge_api.h中的如下两个接口：

– Status RunGraph(uint32_t graph_id, const ContinuousTensorList &inputs, std::vector<Tensor> &outputs)。

– Status RunGraphAsync(uint32_t graph_id, const ContinuousTensorList &inputs, RunAsyncCallback callback)。

-  DataFlow大模型切分能力不再提供，如下相关接口下线：

– Status GetModelDistributeDesc(const void *data, const uint64_t length, ModelDistibuteDesc &model_dist_desc)。

– Status LoadGraph(const uint32_t graph_id, const std::map<std::string, std::string> &options, const std::string &om_file_path) const。

– graphStatus aclgrphBuildModel(const std::vector<ge::Graph> &graphs,const std::map<std::string, std::string> &build_options, ModelBufferData &model)。

– graphStatus aclgrphBuildModel(const std::vector<ge::Graph> &graphs, const std::map<AscendString, AscendString> &build_options, ModelBufferData &model)。

废弃特性

下表中所示的目录计划在2026.12.30之后的版本删除。

表3-2 废弃特性及其替换方案

| 废弃的目录 | 替换的目录 |
| --- | --- |
| ${install_path}/ascend-toolkit/latest/runtime/include/graph | ${install_path}/cann/include/graph |
| ${install_path}/ascend-toolkit/latest/compiler/python/func2graph | ${install_path}/cann/x86_64-linux/python目录下的func2graph |

3.2.5 算子库

本节中的${install_path}请替换为CANN软件安装路径。如下以安装Ascend-cann-toolkit举例。

删除特性

-  删除动态库libaclnn_rand.so/libaclnn_train.so/libaclnn_infer.so/libaclnn_math.so，替换为libopapi_${ops_project}.so。

-  删除静态库：libaclnn_infer_static.a/libaclnn_rand_static.a/libaclnn_train_static.a/libaclnn_math_static.a。

废弃特性

下表中所示的目录、文件和接口计划在2026.12.30之后的版本删除。

其中算子被拆分成了组件包，不同的算子独立组件包均包含多个对应的库和头文件， 下表中${ops_project}表示实际的cv、math、nn、transformer和legacy。

表3-3 废弃特性及其替换方案

| 废弃的目录、文件和接口 | 替换的目录、文件和接口 |
| --- | --- |
| ${install_path}/ascend-toolkit/latest/opp/built-in/op_proto/inc/*.h | ${install_path}/cann/opp/built-in/op_graph/inc/${ops_project}_ops_proto.h |
| ${install_path}/ascend-toolkit/latest/lib64/libopapi.so | ${install_path}/cann/lib64/libopapi_${ops_project}.so |
| aclnnGroupedMatMulAllReduce接口 | 无可替换功能 |
| aclnnWeightQuantBatchMatmul接口 | aclnnWeightQuantBatchMatmulV3接口 |
| aclnnQuantMatmul、 aclnnQuantMatmulV2、 aclnnQuantMatmulV3和 aclnnQuantMatmulV4接口 | aclnnQuantMatmulV5接口 |
| aclnnGroupedMatmul、 aclnnGroupedMatmulV2、 aclnnGroupedMatmulV3、 aclnnGroupedMatmulV4接口 | aclnnGroupedMatmulV5接口 |
| aclnnIncreFlashAttentionV2和 aclnnIncreFlashAttentionV3接口 | aclnnIncreFlashAttentionV5接口 |
| aclnnPromptFlashAttentionV2接口 | aclnnPromptFlashAttentionV3接口 |
| aclnnFusedInferAttentionScoreV2和 aclnnFusedInferAttentionScoreV3接口 | aclnnFusedInferAttentionScoreV4接口 |

3.2.6 媒体加速库

本节中的${install_path}请替换为CANN软件安装路径。如下以安装Ascend-cann-toolkit举例。

废弃特性

以下功能、算子计划在2026.12.30之后的版本删除。

-  如下算子IR废弃使用的DVPP加速功能：Crop、CropAndResize、 DecodeAndCropJpeg、DecodeJpeg、PadV3D、Resize、ResizeV2、 ResizeBicubic、ResizeBilinearV2、ResizeNearestNeighborV2、ReverseV2、 WarpPerspective 、WarpAffineV2、AdjustContrast、AdjustHue、 AdjustSaturation。

-  下表所示的通过IR调用的DVPP算子不再演进，替换成DVPP算子接口：

表3-4 废弃特性及其替换方案

| 废弃的目录、文件和接口 | 替换的目录、文件和接口 |
| --- | --- |
| AdjustBrightness算子IR将从${install_path}/ascend-toolkit/latest/opp/built-in/op_proto/inc/image.h中废弃 | acldvppAdjustBrightness接口 |
| AdjustBrightnessV2算子IR将从${install_path}/ascend-toolkit/latest/opp/built-in/op_proto/inc/image.h中废弃 | acldvppAdjustBrightness接口 |
| AdjustContrastWithMean算子IR将从 ${install_path}/ascend-toolkit/latest/opp/built-in/op_proto/inc/image.h中废弃 | acldvppAdjustContrast接口 |
| AdjustSaturationV2算子IR将从${install_path}/ascend-toolkit/latest/opp/built-in/op_proto/inc/image.h中废弃 | acldvppAdjustSaturation接口 |
| GaussianBlur算子IR将从${install_path}/ascend-toolkit/latest/opp/built-in/op_proto/inc/image.h中废弃 | acldvppGaussianBlur接口 |
| ImgCrop算子IR将从${install_path}/ascend-toolkit/latest/opp/built-in/op_proto/inc/image.h中废弃 | acldvppCrop接口 |
| RgbToGrayscale算子IR将从${install_path}/ascend-toolkit/latest/opp/built-in/op_proto/inc/image.h中废弃 | acldvppRgbToGrayscale接口 |
| Rotate算子IR将从${install_path}/ascend-toolkit/latest/opp/built-in/op_proto/inc/image.h中废弃 | acldvppRotate接口 |
| CropAndResizeV2算子IR将从${install_path}/ascend-toolkit/latest/opp/built-in/op_proto/inc/image_ops.h中废弃 | acldvppCropAndResize接口 |
| ImgToTensor算子IR将从${install_path}/ascend-toolkit/latest/opp/built-in/op_proto/inc/image_ops.h中废弃 | acldvppImgToTensor接口 |
| NormalizeV2算子IR将从${install_path}/ascend-toolkit/latest/opp/built-in/op_proto/inc/image_ops.h中废弃 | acldvppNormalize接口 |

3.2.7 开发工具

删除特性

算子及模型速查工具下线。

废弃特性

下表所示目录计划在2026.12.30之后的版本删除。

表3-5 废弃特性及其替换方案

| 废弃的目录 | 替换的目录 |
| --- | --- |
| 将Profiling头文件aprof_pub.h、 prof_api.h、prof_common.h从${install_path}/ascend-toolkit/latest/include/experiment/msprof/toolchain 路径下废弃 | Profiling头文件aprof_pub.h、 prof_api.h、prof_common.h存放路径变更为${install_path}/cann/pkg_inc/profliing |

3.2.8 维测能力

本节中的${install_path}请替换为CANN软件安装路径。如下以安装Ascend-cann-toolkit举例。

废弃特性

下表所示接口和文件计划在2026.12.30之后的版本删除。

| 废弃的目录、文件和接口 | 替换的目录、文件和接口 |
| --- | --- |
| Error Manager头文件${install_path}/ascend-toolkit/latest/include/experiment/metadef/common/util/error_manager/error_manager.h | Error Manager头文件${install_path}/cann/include/base/err_msg.h |
| ${install_path}/ascend-toolkit/latest/include/experiment/metadef/common/util/error_manager/error_manager.h中的REPORT_INNER_ERROR和 REPORT_CALL_ERROR接口 | REPORT_INNER_ERR_MSG接口 |
| REPORT_INPUT_ERROR、 REPORT_ENV_ERROR接口 | REPORT_PREDEFINED_ERR_MSG接口 |
| 日志头文件${install_path}/ascend-toolkit/latest/include/toolchain/slog.h | 日志头文件${install_path}/cann/pkg_inc/base/dlog_pub.h |
| 日志头文件${install_path}/ascend-toolkit/latest/include/base/alog_pub.h | 日志头文件${install_path}/cann/pkg_inc/base/dlog_pub.h |
| ${install_path}/ascend-toolkit/latest/include/base/alog_pub.h中的 AlogCheckDebugLevel接口 | ${install_path}/cann/pkg_inc/base/dlog_pub.h中的CheckLogLevel接口 |
| ${install_path}/ascend-toolkit/latest/include/base/alog_pub.h中的 AlogRecord接口 | ${install_path}/cann/pkg_inc/base/dlog_pub.h中的DlogRecord接口或封装的dlog_error、dlog_warn等宏 |

3.3 已修复问题

问题一

| 问题描述 | msrun方式拉起bert模型，跑精度时，跑到step: 3200报错， Transpose算子执行失败 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | 二阶段算子getNext, 获取到数据一阶段完成后写5b寄存器，head+1 导致aicpu的args 被回收，args地址被释放, 相同地址分给了ffts+ context 算子二阶段执行时修改args里的值，导致ffts+ sdma 任务 context 中 src 异常，执行报错 |
| 解决方案 | 1.所有aicpu任务 回收时不释放args, 等同一条流上的下次回收时再释放; 2.stm 销毁增加args释放, 防止流上最后一个任务是aicpu |

问题二

| 问题描述 | C++算子直调整网编译出现aclnnBatchMatMul报错 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | aclnnMatmul算子头文件位置发生变化，配置文件更新遗漏，导致 include头文件失败 |
| 解决方案 | include路径调整，确保多个层级间索引关系正确 |

问题三

| 问题描述 | 函数 FusedInferAttentionScoreProcessSoftmaxLse调用完成后，函数内局部变量tempTensor被销毁， 但是指向的内存没有释放，导致FIA 算子出现内存泄漏 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | 在FusedInferAttentionScoreProcessSoftmaxLse函数中对tempTensor 开辟空间，但次入参没有引用，外部对此参数进行释放并未实际释放内存 |
| 解决方案 | 1. 外部改为对placeHolder释放空间；; 2. 对tempTensor入参增加引用； |

问题四

| 问题描述 | torch直调FIA接口，mask场景下，attention output偶现NAN值， 存在精度问题 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | splitfuse PA mask场景下，存在P矩阵和mask矩阵数据踩踏问题， attention output偶现NAN值，导致精度问题， |
| 解决方案 | 修改P矩阵和Mask矩阵遍历循环索引，消除踩踏 |

3.4 已知问题

无

3.5 文档变更说明

软件安装

《CANN 软件安装指南》修改以下几方面：

-  将“快速安装CANN”章节整合至《快速开始》中，并提供一个完整的Abs算子编译、运行样例。

-  因CANN开源开放架构升级，“安装场景”章节中不再支持“业务场景”层级的筛选，与软件包关联的文档变更，详见2 开源开放变更说明。

-  删除容器场景下的“自行构建并部署容器镜像”和“手动挂载方式启动容器”章节，后续统一获取昇腾镜像仓库的CANN镜像。

编程语言

优化《Ascend C算子开发指南》文档结构，统一相关文档入口。

该文档修改以下几方面：

-  入门教程：提供快速入门教程，帮助开发者快速上手。

-  编程指南：介绍Ascend C编程模型和编程范式、语言拓展、硬件实现等内容。

-  算子实践参考：整合原有的《Ascend C最佳实践》和典型模式的算子实现介绍为算子实践参考，提供算子开发、调试、性能优化全流程的实践参考。

图引擎

-  新增章节：构建Graph>使用ES极简构图构建Graph。

-  新增推荐网络推理优秀实践。

-  自定义Pass开发：基于Pattern匹配实现自定义Pass修改Graph。

-  接口参考：“构图接口”修改为“GE图引擎接口”。

-  新增GESession API，后续推荐使用该目录下的接口，原有Session接口逐步废弃。

通信库

-  节点变更：“集合通信”变更成“通信库”，并在该节点下新增“HIXL单边通信库”。

-  手册结构变更：根据业务使用场景，将《LLM Datadist开发指南》拆分成《HIXL 单边通信库》和《LLM Datadist开发指南》，《HIXL单边通信库》归属“通信库”节点，《LLM Datadist开发指南》位置保持不变。

-  《HCCL集合通信库用户指南》手册架构优化与内容新增，按照“主流框架集成”、“使用通信库API实现通信功能”、“通信算子开发”三个场景进行内容组织，主要变更点如下：

a. 新增“快速入门”、“主流框架集成”、“通信算子开发”、“性能分析” 章节。

b. 原“常见问题处理”优化为“故障诊断”章节，新增了故障定位思路，并按照“通信域初始化”、“参数面建链”、“任务下发执行”三个阶段给出问题定位流程与常见问题处理方法。

c. 原“通信功能开发”章节修改为“使用通信库API实现通信功能”。

d. 增加“相关参考”章节，包含了原有的“集群信息配置”、“推荐业务配置”、“集合通信算法介绍”与“常用通信算子支持情况”章节，并新增了 “环境变量参考”章节，给出HCCL提供的环境变量。

e. “示例代码”章节修改，相关代码样例跳转到gitcode开源仓。

-  《HCCL集合通信库接口参考》手册架构优化与内容新增，主要变更点如下：

a. 新增“通信算子开发API”。

b. HCCL API按照“通信算子接口”与“通信域管理接口”重新进行分类。其中 “通信算子接口”包括“集合通信接口”与“点对点通信接口”；“通信域管理接口”包括“C语言接口”与“Python语言接口”。

算子库

-  简介：本章内容优化，提供算子库架构图，并刷新算子包相关描述，例如头文件、库文件路径等。

-  算子接口（aclnn）：本章分类调整，aclnn接口按开源ops仓划分，分为Math、 NN、CV、Transformer类。

-  附录：本章为新增，用于承载算子其他的补充介绍文档，实现所有算子类文档聚合，统一资料入口。

例如aclnn开发接口已从《Ascend C API》中“Host API>单算子API执行接口”迁移至本手册。

开发工具

算子及模型速查工具下线，对应文档一并下线。

4 漏洞修补列表

版本开源及第三方软件漏洞修复情况详见《CANN 8.5.0 漏洞修补列表.xlsx》。
