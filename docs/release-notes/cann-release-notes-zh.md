# CANN 8.2.RC1 Release Notes (ZH)

1 CANN 版本兼容性

| CANN版本 | 配套Ascend HDK 版本 | 配套昇腾组件版本 | 支持的操作系统 |
| --- | --- | --- | --- |
| CANN 8.2.RC1 | Ascend HDK 25.2.X Ascend HDK 25.0.RC1 Ascend HDK 24.1.0 Ascend HDK 24.1.RC3 Ascend HDK 24.1.RC2 | PyTorchTensorFlowMindSpore 昇思 MindSpeed 训练加速库 MindIE 推理引擎 MindCluster 集群使能 MindSDK AI应用软件开发套件 MindStudio 全流程工具链 | 详见兼容性查询助手 |

2 新增特性

2.1 软件安装

2.2 应用开发

2.3 算子开发

2.4 图开发

2.5 领域加速库

2.6 HCCL集合通信库

2.7 AOL算子加速库

2.8 开发工具

2.9 维测能力

2.1 软件安装

-  支持Yum和Conda包管理器方式安装CANN，详见《CANN软件安装指南》。

-  新增适配如下产品和操作系统，详见兼容性查询助手。

– A200I A2 Box 异构组件适配Ubuntu 22.04、openEuler 22.03 LTS。

– Atlas 300I Pro和Atlas 300I Duo推理卡适配CTYunOS 23.01。

– Atlas 800I A2 推理服务器适配openEuler 24.03 LTS SP1、openEuler 22.03 LTS SP4、CTYunOS 23.01。

– Atlas 800T A2 训练服务器适配Ubuntu 22.04.4（6.5内核）、CTYunOS 23.01。

– Atlas 900 A2 Pod 集群基础单元适配CTYunOS 23.01。

– Atlas 800T A3 超节点服务器适配openEuler 24.03 LTS SP1、veLinux 1.4。

– Atlas 900 A3 SuperPod超节点适配CentOS 7.5（6.6内核）。

2.2 应用开发

AscendCL 应用开发

AscendCL应用开发 (Python)新增14个接口，接口详情和支持的芯片详见《AscendCL API（Python）》。

-  系统配置：get_cann_version

-  运行时管理/Stream管理：stream_get_id

-  运行时管理/内存管理

– malloc_with_cfg

– malloc_for_task_scheduler

– malloc_host_with_cfg

– memcpy_async_with_desc

– get_memcpy_desc_size

– set_memcpy_desc

– pointer_get_attributes

– host_register

– host_unregister

-  运行时管理/Event管理：event_get_timestamp

-  运行时管理/执行控制：get_thread_last_task_id

-  媒体数据处理V1/内存申请与释放：dvpp_malloc_with_cfg

推荐模型性能优化

-  优化离散H2D批量搬运。

-  支持多流和分核。

-  新增融合pass开关。

– IR构图：ge.optimizationSwitch。

– TorchAir：config.ge_config.optimization_switch。

-  算子自动融合能力。

2.3 算子开发

AscendC 算子开发

AscendC 高阶API新增Conv API。

AscendNPU IR

本版本新增提供AscendNPU IR（AscendNPU Intermediate Representation）， AscendNPU IR是基于MLIR构建的，面向昇腾亲和算子编译时使用的中间表示，提供昇腾完备表达能力，通过编译优化提升昇腾AI处理器计算效率，支持通过生态框架使能昇腾AI处理器与深度调优，详见《AscendNPU IR用户指南》。

2.4 图开发

Ascend Graph 开发

-  支持aclgraph能力：补齐通信算子适配ACLGraph。

-  PyTorch图模式能力增强：

– 针对大模型场景支持O1编译模式。

– 新增optimization_switch、标定SuperKernel范围、AI Core和Vector Core核数配置功能。

– 新增图模式下精度比对和性能分析指导。

-  支持AscendC自定义算子入图。

2.5 领域加速库

ATB 加速库

须知

若使用非MindIE的推理引擎直接调用ATB加速库，在需要升级或者回退CANN版本（涉及8.0.RC2及以后版本）时，请基于目标CANN版本重新编译调用程序，才能正常使用 ATB加速库。

-  新增特性

– ATB加速库支持输出为空tensor。

– ATB图算子支持整图下沉。

– ATB加速库支持Execute并行，Execute拆分成两阶段，用户可以通过多线程并行实现更快的算子下发。

– 新增OP：
-  GmmDeqSwigluQuantGmmDeqOperation
-  MmDeqSwigluQuantMmDeqOperation
-  PagedCacheLoadOperation
-  RazorFusionAttentionOperation
-  RingMLAOperation
-  ScatterElementsV2Operation

SiP 加速库

本版本新增提供昇腾信号处理加速库（AscendSiPBoost），主要面向AI模型场景（支持PyTorch调用）、和信号处理场景（支持C++直调），提供一系列信号处理领域相关的高性能算子，包括BLAS、FFT、复数基础计算以及信号领域融合算子。

信号处理加速库开发流程请参考《SiP加速库开发指南》，新增接口请参考《SiP加速库接口参考》。

2.6 HCCL 集合通信库

-  新增HcclCommWorkingDevNicSet接口，用于切换通信网卡。

-  针对Atlas A2 训练系列产品，AllReduce、ReduceScatter和AllGather算子在图模式下支持pipeline算法。

-  针对Atlas A3 训练系列产品/Atlas A3 推理系列产品，多机场景且通信算法编排展开位置在API CPU的场景下，AllGather、ReduceScatter、Broadcast、AllReduce 算子支持节点内零拷贝。

-  支持NSLB-DP Host与device通信能力。

-  确定性计算特性增强：

– ReduceScatter和AllReduce算子在AIV展开模式下可支持确定性计算。

– ReduceScatter和AllReduce算子在HOST展开模式下可支持多batch一致性。

2.7 AOL 算子加速库

aclnn 接口

-  新增aclnn接口：

– NN算子接口

aclnnAlltoAllvGroupedMatMul

aclnnAddRmsNormCast

aclnnApplyTopKTopP

aclnnDeformableConv2d

aclnnDistributeBarrier

aclnnExpSegsum

aclnnGatherV3

aclnnGroupedMatMulAlltoAllv

aclnnGroupedMatmulFinalizeRoutingV2

aclnnGroupedMatmulSwigluQuantWeightNZ

aclnnGroupedMatmulV5

aclnnHeaviside

aclnnMlaPrologV2WeightNz

aclnnMoeDistributeCombineAddRmsNorm

aclnnMoeDistributeCombineV2

aclnnMoeDistributeDispatchV2

aclnnMoeGatingTopK

aclnnMoeInitRoutingV3

aclnnMoeTokenPermuteWithRoutingMap

aclnnMoeTokenPermuteWithRoutingMapGrad

aclnnMoeTokenPermuteWithEp

aclnnMoeTokenPermuteWithEpGrad

aclnnMoeTokenUnpermuteWithEp

aclnnMoeTokenUnpermuteWithEpGrad

aclnnMoeTokenUnpermuteWithRoutingMapGrad

aclnnMoeTokenUnpermuteWithRoutingMap

aclnnObfuscationCalculate

aclnnObfuscationSetup

aclnnQuantizedBatchNorm

aclnnSquaredRelu

aclnnSwiGluQuantV2

aclnnTransformBiasRescaleQKV

aclnnTransposeBatchMatMul

aclnnTransQuantParamV3

aclnnUnfoldGrad

– 融合算子接口

aclnnGroupedMatmulWeightNz

aclnnFlashAttentionUnpaddingScoreGradV3

aclnnFlashAttentionVarLenScoreV3

aclnnNsaCompress

aclnnNsaCompressAttention

aclnnNsaCompressAttentionInfer

aclnnNsaCompressGrad

aclnnNsaCompressWithCache

aclnnNsaSelectedAttention

aclnnNsaSelectedAttentionGrad

aclnnNsaSelectedAttentionInfer

-  如下aclnn接口特性增强：

– aclnnAdaptiveMaxPool2d接口支持bf16数据类型

– aclnnIndexAdd性能提升

– aclnnGather接口显存优化提升

– aclnnWeightQuantBatchMatmul支持pergroup量化模式

– aclnnWeightQuantBatchMatmul支持batch维度

算子特性

-  新增融合算子

– MLAProlog

– AddRmsnormCast/Quant

– KvRmsNormRopeCache

– InterleaveRope

– DequangSwigluQuant

– PromptFlashAttention

– IncreFlashAttention

-  新增算子特性：

– MoeDistributeDispatch/MoeDistributeCombine算子新增支持如下特性：支持vector直连RoCe，支持静态图模式、BS参数支持到256、K参数支持到16

– Conv3d算子支持量化场景

– GroupedMatmul算子新增支持如下特性：A8W8小K性能优化；A8W4性能优化；切K场景下，支持weight多tensor，输出多tensor；A8W4的weight支持 ND格式。

– GroupedMatmulSwigluQuant算子新增支持如下特性：该算子矩阵乘的结果需要使用额外workspace，导致矩阵乘结果占用过大显存，对该部分显存使用时间片切分+复服的方式降低显存占用率。

– ppmatmul算子支持pertoken量化模式

– MaxPoolGradWithArgmaxV1算子支持Atlas 300I Pro和Atlas 300I Duo

– AvgPool3D算子适配Atlas 300I Pro和Atlas 300I Duo

– AvgPool3d算子支持NCDHW格式

– AvgPool3dGrad算子支持NCDHW格式

– cast算子aicore支持bf16到int64的转换

– 单算子多实例场景，支持进程级算子控核

– 新增MC2算子：MoeDistributeDispatch和MoeDistributeCombine

-  算子特性优化：

– Conv1d部分场景走fasttiling进行性能优化

– matmul算子多核切K搬入搬出优化，tiling优化

– GroupedMatmulAdd算子：使用Vector核能力辅助Cube核完成部分不适合在 cube核内完成的计算任务，实现性能优化

– batchmatmul算子的多batch搬出优化

– TopK算子性能优化

– gatherV2算子性能优化

– cross算子性能优化

– MOE-Routing类/BMM/QBMM等算子性能优化

2.8 开发工具

性能调优工具

-  框架侧支持系统调用类、存储类、CPU等Host侧信息采集。

-  框架侧支持资源类数据采集能力。

-  支持aclgraph Capture构图能力。

-  支持workspace内存信息采集。

-  支持单Host多Device性能数据采集。

-  支持PP流水图展示与分析。

-  mstx提供精细化domain能力。

-  支持msMonitor轻量化在线采集。

算子开发工具

-  msProf工具支持对LCCL算子性能分析。

-  msProf工具提供内存通路吞吐率波形图。

-  msProf工具支持模板库算子的性能调优。

-  msSanitizer工具支持模板库算子的异常检测。

-  msSanitizer工具支持多种算子接入方式混合调用场景下的异常检测。

-  msDebug工具支持通算融合和多算子场景的在板调试。

-  msDebug工具支持模板库算子的调试。

-  msKPP工具支持msOpGen工程的轻量化调度。

-  msKPP工具支持模板库算子的自动寻优。

msLeaks 内存泄漏检测工具

-  支持显存块监测功能。

-  支持显存全栈分解功能。

-  支持通过Python接口采集trace数据。

2.9 维测能力

-  集合通信支持HBM-UCE故障下快速恢复。

-  动态shape场景aic error保存算子shape信息。

-  集群可定位性与可维护性能力增强：支持AICPU展开模式Profiling、根节点定位。

3 删除特性

无

4 已知问题和已修复问题

4.1 已知问题

4.2 已修复问题

4.1 已知问题

问题一

| 问题描述 | LinearParallelOperation算子部分用例 精度不达标 |
| --- | --- |
| 严重级别 | 一般 |
| 根因分析 | 随路反量化指令在n满足特定条件（16*N+i,i<4）时，gm搬入数据存在限制（32byte对齐），导致部分脏数据被带入，影响量化计算结果，精度异常。 |
| 缺陷影响 | 问题触发场景限制较多，问题触发概率较小，需同时满足n轴n=16*N +i,i<4，并且做量化时才可能触发。同时此为存量算子问题，客户面影响小。 |
| 规避方案 | 切换atb matmul算子为canndev对应算子 |

问题二

| 问题描述 | LinearParallelOperation算子部分用例 精度不达标 |
| --- | --- |
| 严重级别 | 一般 |
| 根因分析 | 切换到多核切K新特性场景时无法准确区分边界条件，导致部分shape 从mmv2切换到多核切K模板后性能劣化 |
| 缺陷影响 | matmul多核切K特性为性能优化特性，在算子中总体呈现正向性能收益（966个泛化shape中90%性能有提升，平均优化40%）。当前测试case主要劣化shape为内轴16以及一些非256对齐的场景（此场景技术评估为泛化边界场景），评估影响较小。 |
| 规避方案 | 修改知识库中的配置文件，将matmul多核切K的切分方式调整回之前的切分方式 |

4.2 已修复问题

问题一

| 问题描述 | LinearParalleOperation支持 all2allv+gmm &gmm+all2allv 算子融合场景 存在算子精度不达标以及算子报EH9999错误 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | 代码逻辑存在错误，tiling校验错误导致部分极端场景存在精度错误 |
| 解决方案 | 修改tiling校验逻辑 |
| 修改影响 | 修复问题 |

问题二

| 问题描述 | MoeDistributedDispatch算子运行期间偶现精度不达标 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | 不同wqe，没有保证4KB间保序，导致小概率情况下开始处理某个 token时，该token数据可能还没收全 |
| 解决方案 | 保证当一个wqe头报文到时，上一个wqe数据全部到达，因此将Flag 位置从wqe尾部移到wqe头部 |
| 修改影响 | 修复问题 |

问题三

| 问题描述 | 运行mpirun执行精度测试，出现精度对比失败报错 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | HCCL执行尾同步操作时，barrier左右边界错误，数据拷贝没有完全同步，出现概率性失败 |
| 解决方案 | 交换barrier的左右link的位置，保证数据收发完成 |
| 修改影响 | 修复问题 |

问题四

| 问题描述 | aclnnMoeTokenUnpermuteWithRoutingMap算子在关闭 paddedMode的场景下，部分用例执行失败，存在功能和精度问题 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | topk计算逻辑存在问题，top小于512的情况被计算成大于512，导致 topk实际小于512的时候被拦截 |
| 解决方案 | 修改topk计算逻辑，保证topk计算正确 |
| 修改影响 | 修复问题 |

5 漏洞修补列表

版本开源及第三方软件漏洞修复情况详见《CANN 8.2.RC1 漏洞修补列表.xlsx》。
