# CANN 8.1.RC1 Release Notes (ZH)

1 CANN 版本兼容性

| CANN版本 | 配套Ascend HDK版本 | 支持的操作系统 |
| --- | --- | --- |
| CANN 8.1.RC1 | Ascend HDK 25.0.RC1 Ascend HDK 24.1.0 Ascend HDK 24.1.RC3 Ascend HDK 24.1.RC2 Ascend HDK 24.1.RC1 Ascend HDK 23.0.X | 详见兼容性查询助手 |

2 新增特性

软件安装

应用开发

图开发

算子开发

AOL算子加速库

领域加速库

HCCL集合通信库

开发工具

维测能力

2.1 软件安装

新增适配如下产品和操作系统，详见兼容性查询助手。

-  A200I A2 Box异构组件适配velinux 1.0(X86)。

-  Atlas 900 A3 SuperPod超节点适配BClinux 21.10 U4。

-  Atlas 800T A3 超节点服务器适配Tlinux 3.1-内核版本5.4。

-  Atlas 800T A2 训练服务器和Atlas 900 A2 Podc集群基础单元适配openEuler
22.03 LTS SP4。

-  Atlas 800T A3/Atlas 800I A3 超节点服务器适配openEuler 22.03 LTS SP4。

-  Atlas 900 A3 SuperPod 超节点适配MTOS。

openEuler 22.03 LTS SP4场景下，CANN软件包支持离线安装，详见《CANN软件安装指南》。

2.2 应用开发

-  TFA支持aicore_num参数可配，支持控制编译AI Core数目。

-  AscendCL应用开发 (Python)新增5个接口，接口详情和支持的芯片详见 《AscendCL API（Python）》。

| 接口类型 | 接口名称 |
| --- | --- |
| 运行时管理/运行时配置 | set_sys_param_opt |
|  | get_sys_param_opt |
| 运行时管理/Device管理 | reset_device_force |
| 运行时管理/Stream管理 | stream_abort |
| 运行时管理/内存管理 | memcpy_async_with_condition |

2.3 图开发

Ascend Graph 开发

-  torch 2.3版本图模式支持将通信算子入图。

-  tensorflow图模式混合计算性能优化。

-  GraphEngine支持关闭常量折叠配置。

-  GraphEngine支持单进程管理多卡。

-  图模式动静态shape调度性能优化。

-  GraphEngine自定义融合PASS支持shape推导能力。

2.4 算子开发

AscendC 算子开发

-  AscendC基础框架支持基本块编程。

-  AscendC高阶API提升Matmul自定义扩展能力和泛化性能。

2.5 AOL 算子加速库

aclnn 接口

-  新增aclnn接口：

– aclnnMlaProlog

– aclnnFusedInferAttentionScoreV3

– aclnnDequantSwigluQuant

– aclnnSwiGluQuant

– aclnnAddRmsNormQuant

– aclnnAddRmsNormDynamicQuant

– aclnnAdaptiveMaxPool3d

– aclnnAdaptiveMaxPool3dBackward

– aclnnAddRelu&aclnnInplaceAddRelu

– aclnnBinaryCrossEntropyWithLogitsTargetBackward

– aclnnMoeDistributeCombine

– aclnnMoeDistributeDispatch

– aclnnGroupedMatmulSwigluQuant

– aclnnGroupedMatmulAdd

– aclnnIou

– aclnnRopeWithSinCosCache

– aclnnDequantRopeQuantKVcache

– aclnnCrossEntropyLoss

– aclnnCrossEntropyLossGrad

– aclnnScaledMaskedSoftmax

– aclnnScaledMaskedSoftmaxBackward

– aclnnCumprod&aclnnInplaceCumprod

– aclnnSignBitsPack

– aclnnSignBitsUnpack

– aclnnGroupNormSwishGrad

– aclnnRoiAlignV2Backward

– aclnnRoiAlignV2

– aclnnAddLora

– aclnnGemmaRmsNorm

– aclnnUpsampleBilinear2dBackwardV2

– aclnnDequantBias

– aclnnAdvanceStep

– aclnnLogitGrad

– aclnnFlatQuant

– aclnnLogit

– aclnnFatreluMul

– aclnnGeluMul

– aclnnUpsampleNearest1dV2

– aclnnUpsampleNearest2dV2

-  如下aclnn接口特性增强：

– aclnnConvolution在fearmap=kernel场景下性能优化提升

– aclnnConvolutionBackward在fearmap=kernel场景下性能优化提升

– aclnnReflectionPad2dBackward接口性能优化提升

– aclnnReplicationPad2dBackward接口性能优化提升

– aclnnCtcLoss接口性能优化提升

– aclnnCtcLossBackward接口性能优化提升

– aclnnEmbeddingDenseBackward接口性能优化提升

– aclnnMedianDim接口性能优化，显存优化提升

– aclnnHistc接口支持Atlas 推理系列产品

算子特性

-  新增算子特性：新增池化类AdaptiveMaxPool3dGrad算子。

-  算子特性优化：

– Cast算子在Atlas 800I A2 推理产品/Atlas A2 训练系列产品/Atlas A3 训练系列产品/Atlas A3 推理系列产品上支持数据类型FP16 转换为INT64。

– 支持高性能alltoallv MC2融合算子。

– Atlas A3 训练系列产品和Atlas A3 推理系列产品上支持MC2算子api （allgather和reducescatter）。

2.6 领域加速库

ATB 加速库

须知

若使用非MindIE的推理引擎直接调用ATB加速库，在需要升级或者回退CANN版本（涉及8.0.RC2及以后版本）时，请基于目标CANN版本重新编译调用程序，才能正常使用 ATB加速库。

-  新增特性

| 类名/API原型 | 变更说明 |
| --- | --- |
| AllGatherVOperation | 新增OP。 |
| AllToAllVV2Operation | 新增OP。 |
| CohereLayerNormOperation | 新增OP。 |
| FaUpdateOperation | 新增OP。 |
| FusedAddTopkDivOperation | 新增OP。 |
| GatherPreRmsNormOperation | 新增OP。 |
| LayerNormWithStrideOperation | 新增OP。 |
| MlaPreprocessOperation | 新增OP。 |
| MultiLatentAttentionOperation | 新增OP。 |
| NormRopeReshapeOperation | 新增OP。 |
| ReduceScatterVOperation | 新增OP。 |
| RelayAttentionOperation | 新增OP。 |
| ReshapeAndCacheOmniOperation | 新增OP。 |
| ReshapeAndCacheWithStrideOperation | 新增OP。 |
| RmsNormWithStrideOperation | 新增OP。 |
| RopeQConcatOperation | 新增OP。 |
| SwigluQuantOperation | 新增OP。 |
| atb/operation.h; • SetExecuteStreamId; • GetExecuteStreamId atb/operation_infra.h | 新增图内多流并行特性。 |
| atb/comm.h | 支持创建和删除通信域。 |
| atb/common_op_params.h | 新增图间同步特性。 |
| ATB Python API使用说明 | 新增python使用说明。 |

-  修改特性

| 类名/API原型 | 变更说明 |
| --- | --- |
| atb/infer_op_params.h/QuantType | 枚举项QUANT_UNDEFINED变更为 QUANT_UNQUANT，QUANT_UNDEFINED将在后续版本删除。 |
| AllReduceOperation | 其内部枚举类QuantType中枚举项 QUANT_TYPE_UNDEFINED变更为 QUANT_TYPE_UNQUANT， QUANT_TYPE_UNDEFINED将在后续版本删除。 |
| LinearParallelOperation | 其内部枚举类QuantType中枚举项 QUANT_TYPE_UNDEFINED变更为 QUANT_TYPE_UNQUANT， QUANT_TYPE_UNDEFINED将在后续版本删除。 |
| PagedAttentionOperation | 其内部枚举类QuantType中枚举项 TYPE_QUANT_UNDEFINED变更为 TYPE_QUANT_UNQUANT， TYPE_QUANT_UNDEFINED将在后续版本删除。 |
| SelfAttentionOperation | 其内部枚举类QuantType中枚举项 TYPE_QUANT_UNDEFINED变更为 TYPE_QUANT_UNQUANT， TYPE_QUANT_UNDEFINED将在后续版本删除。 |

2.7 HCCL 集合通信库

-  针对Atlas A2 训练系列产品、Atlas A3 训练系列产品与Atlas A3 推理系列产品， HCCL支持单卡多进程的业务场景，详细使用约束可参见系统约束与限制。

-  针对Atlas A2 训练系列产品与Atlas 300I Duo推理卡，新增适配ReduceScatterV 和AllGatherV算子，详细可参见HcclAllGatherV与HcclReduceScatterV。

-  针对Atlas A2 训练系列产品，支持按通信域粒度配置通信算法编排展开位置，可参见HcclCommConfig定义。

2.8 开发工具

分析迁移工具

-  PyTorch迁移分析工具支持PyTorch 2.4.0，2.3.1，2.5.1版本。

-  transfer_to_npu支持init_device_mesh接口迁移。

性能调优工具

-  支持算子访存的统计和分析。

-  MSPTI支持通信、算子和打点的在线采集能力，详见《MSPTI》。

-  支持并行策略信息获取与展示。

-  支持降频检测。

-  支持轻量化快慢卡分析和慢链路分析。

-  支持MOE负载不均检测。

算子开发工具

-  msProf工具支持MC2算子通算流水分析。

-  msProf工具支持在板的热点函数分析。

-  msSanitizer工具支持免编译的算子越界检测。

-  msSanitizer工具支持自定义扩展接口实现用户自定义能力。

-  msDebug工具支持coredump解析。

-  msKPP工具支持模板库调用、自动寻优。

msleaks 内存泄漏检测工具

新增msleaks内存泄漏检测工具，详见《CANN msleaks内存泄漏检测工具用户指南》。

2.9 维测能力

-  MC2场景下支持进程级重调度。

-  PD分离可靠性加固及易用性提升。

3 删除特性

AOL算子加速库废弃aclnnGroupedMatMulAllReduce接口

4 已知问题和已修复问题

已知问题

已修复问题

4.1 已知问题

问题一

| 问题描述 | ScaledMaskedSoftmaxGrad算子部分float16用例精度失败 |
| --- | --- |
| 严重级别 | 一般 |
| 根因分析 | 随路指令在某个随机数转换触发概率问题 |
| 缺陷影响 | 模型场景无该shape，且模型调用方式不存在该问题 |
| 规避方案 | 已转为需求 |

问题二

| 问题描述 | MMV3_多核切K特性泛化用例在走进多核切K的场景下，相比 MMV2，部分性能劣化超过10%-25%，包括多和且K带bias场景 |
| --- | --- |
| 严重级别 | 一般 |
| 根因分析 | 切换到多核切K新特性场景时无法准确区分边界条件，导致部分shape 从mmv2切换到多核切K模板后性能劣化 |
| 缺陷影响 | 该特性交付后，未有客户面网络中反馈出现性能劣化，影响小 |
| 规避方案 | 修改知识库中的配置文件，将matmul多核切K的切分方式调整回之前的切分方式 |

问题三

| 问题描述 | QuantMatmulV3全量化A8W8性能优化，泛化用例性能劣化超过 10% |
| --- | --- |
| 严重级别 | 一般 |
| 根因分析 | 从老tiling切换到新tiling和模板时无法准确区分边界条件，导致部分 shape切换后性能下降 |
| 缺陷影响 | 此类场景自2024/9月该特性交付后，未有客户网络中反馈出现性能劣化问题，影响小。 |
| 规避方案 | 修改知识库中的配置文件，将新tiling的切分方式调整回老tiling的切分方式 |

4.2 已修复问题

问题一

| 问题描述 | ReshapeAndCacheOperation NZ非压缩场景head_size非32字节对齐的用例运行失败 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | reshapeAndCache支持Atlas A2训练系列产品的新特性开发过程中与反向算子沟通对于head_size有对齐要求 |
| 解决方案 | 修改约束 |
| 修改影响 | 修复问题 |

问题二

| 问题描述 | aclnnRopeWithSinCosCache算子mrope场景部分泛化用例运行报错，且部分用例精度失败 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | Broadcast指令与datacopy指令之间缺少同步 |
| 解决方案 | Broadcast指令与datacopy指令之间新增同步控制语句 |
| 修改影响 | 修复问题 |

问题三

| 问题描述 | conv2d，float16场景下出现精度问题 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | 代码中相关芯片型号匹配有误 |
| 解决方案 | 修改匹配规则 |
| 修改影响 | 修复问题 |

5 漏洞修补列表

版本开源及第三方软件漏洞修复情况详见《CANN 8.1.RC1 漏洞修补列表.xlsx》。
