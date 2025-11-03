# CANN 8.3.RC1 Release Notes (ZH)

1 CANN 版本兼容性

| CANN版本 | 配套Ascend HDK 版本 | 配套昇腾组件版本 | 支持的操作系统 |
| --- | --- | --- | --- |
| CANN 8.3.RCX | Ascend HDK 25.3.X Ascend HDK 25.2.X Ascend HDK 25.0.X Ascend HDK 24.1.X Ascend HDK 24.1.RC3 | • AI框架： PyTorchTensorFlow 昇思 MindSpore; • 应用使能： MindSpeedMindIEMindClusterMindEdgeMindSDK; • 全流程开发工具链： MindStudio | 详见兼容性查询助手 |

2 8.3.RC1 更新说明

新增特性

删除特性

已知问题和已修复问题

2.1 新增特性

2.1.1 软件安装

新增适配如下产品和操作系统，详见兼容性查询助手。

-  Atlas 800T A2/Atlas 800I A2适配AliOS3、Kylin V10 SP3 24.03。

-  Atlas 200T A2 Box16适配TLinux 4.0。

-  Atlas 800I A2支持openEuler22.03 SP4。

-  Atlas 800T A2/Atlas 800I A2适配Ubuntu 24.04 LTS、BClinux-for-Euler-21.10 U4、openEuler 24.03 LTS SP1。

-  Atlas 800T A3/Atlas 800I A3适配veLinux 2.0、CuLinux 3.0、openEuler 24.03 SP1、openEuler 22.03 LTS SP1+openEuler 24.03 LTS SP1内核、Kylin V10 SP3 24.03。

-  Atlas 300I Duo、Atlas 300I/V Pro适配openEuler 24.03 LTS SP1。

-  Atlas 300I Pro适配Ubuntu 24.04（X86）。

2.1.2 应用开发

AscendCL 应用开发

pyACL新增50个接口：

-  aclrtCreateNotify

-  aclrtDestroyNotify

-  aclrtRecordNotify

-  aclrtWaitAndResetNotify

-  aclrtGetNotifyId

-  aclrtNotifyBatchReset等

推荐模型性能优化

-  PyTorch模型推理支持多流和分核。

-  MOE网络同时支持GE单流特性和通信AIV特性。

2.1.3 算子开发

AscendC 算子开发

-  Kernel直调工程支持异构编译。

-  自定义算子工程提供完整CMake编译接口，简化用户界面，隐藏内部复杂度。

-  SuperKernel支持自定义算子融合。

2.1.4 图开发

图模式开发

-  输入为air文件时ATC支持bs分档，详见--dynamic_batch_size。

-  支持图模式的Session级别控核，详见ge.aicoreNum参数。

2.1.5 领域加速库

ATB 加速库

-  MLA PO算子泛化功能增强。补充滑动窗口、量化叠加Lse输出， headnum[16~128]16倍数功能支持。

-  ATB支持单算子编译调试，支持单算子kernel printf和dump tensor。

-  ATB支持通过增加IF NODE走入不同的构图，提升易用性。

-  ATB Python API功能增强，支持设置显存空间大小。

2.1.6 HCCL 集合通信库

-  ReduceScatterV算子性能增强：

– Atlas A2 训练系列产品上，支持多机场景和确定性计算。

– 在Atlas A3 系列产品上支持AICPU展开模式。

-  AllGatherV算子性能增强：Atlas A2 训练系列产品上，AllGatherV支持多机场景。

-  AllReduce算子性能增强：Atlas A3系列产品上，AllReduce在AIV展开模式下支持确定性计算。

-  ReduceScatter算子性能增强：Atlas A3系列产品上，ReduceScatter在AIV展开模式下支持确定性计算。

-  Atlas A3 系列产品上，KV Cache传输支持借轨通信。

-  新增单算子接口HcclAlltoAllVC。

-  单边通信在Atlas A3 系列产品上支持ROCE协议。

-  AIV展开模式支持超时时间可配置。

2.1.7 算子库

aclnn 接口

-  新增aclnn接口：

– NN算子接口
-  aclnnAdaptiveMaxPool2dBackward
-  aclnnAddmmWeightNz
-  aclnnApplyAdamWQuant
-  aclnnAttentionUpdate
-  aclnnBatchMatMulWeightNz
-  aclnnDropoutGenMaskV2Tensor
-  aclnnFusedCrossEntropyLossWithMaxSum
-  aclnnFusedLinearCrossEntropyLossGrad
-  aclnnFusedLinearOnlineMaxSum
-  aclnnGatherPaKvCache
-  aclnnGroupedMatmulFinalizeRoutingV3
-  aclnnGroupedMatmulFinalizeRoutingWeightNzV2
-  aclnnIndexFill&aclnnInplaceIndexFill
-  aclnnInplaceNormalTensor
-  aclnnInplaceRandomTensor
-  aclnnInplaceUniformTensor
-  aclnnMatmulCompress
-  aclnnMatmulWeightNz
-  aclnnMoeDistributeCombineAddRmsNormV2
-  aclnnMoeDistributeCombineV3
-  aclnnMoeDistributeDispatchV3
-  aclnnMultinomialTensor
-  aclnnNpuFormatCast

-  aclnnObfuscationCalculateV2
-  aclnnObfuscationSetupV2
-  aclnnScatterPaKvCache
-  aclnnTfScatterAdd

– 融合算子接口
-  aclnnAdaLayerNorm
-  aclnnAdaLayerNormQuant
-  aclnnAddRmsNormDynamicQuantV2
-  aclnnAddRmsNormQuantV2
-  aclnnExpandIntoJaggedPermute
-  aclnnExpSegsumBackward
-  aclnnFlashAttentionUnpaddingScoreGradV4
-  aclnnFlashAttentionVarLenScoreV4
-  aclnnFusedInferAttentionScoreV4
-  aclnnMlaPreprocess
-  aclnnMoeFusedTopk
-  aclnnNormRopeConcat
-  aclnnNormRopeConcatBackward
-  aclnnQuantMatmulReduceSumWeightNz
-  aclnnRmsNormQuant
-  aclnnSoftmaxCrossEntropyWithLogits
-  aclnnTopKTopPSample

-  如下aclnn接口特性增强：

– Atlas 300I DUO推理卡支持aclnnMoeInitRoutingV2、 aclnnMoeTokenUnpermute。

– aclnnApplyTopKTopP支持topk/topp可选输入。

– aclnnIndexAddV2支持确定性计算。

– aclnnIndexFill支持index输入为Tensor。

– aclnnFusedInferAttentionScoreV3接口新增支持FP16/BF16 TND GQA能力。

– aclnnFusedInferAttentionScoreV3接口新增支持FP16/BF16 TND GQA prefill/decode混合调用能力。

– aclnnFusedInferAttentionScoreV3接口新增C8场景的MTP能力。

– aclnnNsaCompressAttentionInfer 支持输入格式BSND。

– aclnnNsaSelectedAttentionInfer prefill/decode支持aclgraph入图。

– aclnnNsaCompressAttentionInfer prefill/decode支持aclgraph入图。

– aclnnNsaSelectedAttentionInfer 支持输入格式TND。

– aclnnBatchMatMul、aclnnAddmm接口支持权重使用私有格式 （WeightNz）。

– aclnnWeightQuantBatchMatmulV2/aclnnWeightQuantBatchMatmulV3支持确定性计算。

算子特性

-  新增融合算子

– expand_into_jagged_permute

-  新增算子特性：

– MLAPO算子支持非量化、hiddenSize泛化。

-  算子特性优化：

– RepeatInterLeave算子性能优化。

– GatherElements dim=-1场景性能优化。

– GMM算子新增A4W4场景。

– GMM A8W4 per-channel量化MSD方案性能优化。

– GmmSwigluQuant新增A8W4 MSD场景。

– GmmSwigluQuant A8W8 大M小K性能优化。

– Gmm A8W8 大M小K性能优化。

– Gmm支持A8W4伪量化。

– Conv3d算子支持大w轴场景。

– MoeDistributeDispatch/MoeDistributeCombine非分层场景支持128/256 卡。

– MatmulReducescatterV2支持AIV通信模式。

– AllgatherMatmulV2支持AIV通信模式。

– Atlas 推理系列产品上，Matmul支持使用FLOAT16进行权重压缩。

– Atlas A2 训练系列产品/Atlas A2 推理系列产品、Atlas A3 推理系列产品/Atlas A3 训练系列产品上，Batchmatmul (B2 B1 1 K) @（1 B1 K N）场景性能优化。

– Quantbatchmatmul 量化功能增强：A4W4支持pergroup非对称量化、 A8W8支持perblock量化。

– MatMul算子性能优化：MixND2NZ场景支持CV并行、SingleCoreSplitK模板流水优化。

2.1.8 开发工具

性能调优工具

-  动态Profiling支持通信数据细粒度拆分统计。

-  MindStudio Profiler支持数据解耦和流程优化。

-  MindStudio Profiler资料规范性易用性加强。

-  MindStudio Profiler支持能力开源开放。

-  MindStudio Profiler框架侧支持其他线程采集和单进程多卡导db和DFX增强。

-  MindStudio Profiler msMonitor支持普罗米修斯和start、stop迭代控制。

-  MindStudio Profiler MSPTI支持图模式和基础能力归一和增强。

-  MindStudio Profiler mstx支持addcount、长度增大、增加mstxRangeEnd参数等功能。

-  MindStudio Profiler设置db文件为默认基础输出格式，db格式内容与text格式内容补齐和保持一致。

-  MindStudio Profiler构筑轻量关键数据（MSPTI+msMonitor+db）落盘能力，支持图模式和RL场景。

算子开发工具

-  算子开发工具支持与正式开放的aclrt接口协同。

-  msSanitizer支持aclGraph场景的算子异常检测。

-  msProf op支持开发者特定场景的调优能力。

msLeaks 内存泄漏检测工具

-  内存工具支持与正式开放的aclrt接口协同。

-  内存工具采集效率提升。

-  内存工具显存比对功能增强。

-  内存工具支持场景扩展。

-  支持开放态部署场景下的内存采集。

-  支持通过Python接口自定义采集内存范围和设置采集项。

-  内存工具支持低效内存识别。

-  支持内存泄漏离线分析和低效内存离线分析。

-  支持通过API接口方式进行内存分析，接口信息请参见API参考。

2.1.9 维测能力

在线压测方案增加HCCS链路精度检测。

2.2 删除特性

CANN Control CPU开放场景下的Ascend-cann-device-sdk软件包下线，对应开放态相关文档一并下线。

2.3 已知问题和已修复问题

2.3.1 已知问题

问题一

| 问题描述 | LinearParallelOperation算子部分用例 精度不达标 |
| --- | --- |
| 严重级别 | 一般 |
| 根因分析 | 暂未定位到根因，偶现问题后续复跑均未出现，怀疑单点环境因素， 在执行此用例时有其他测试造成干扰 |
| 缺陷影响 | LinearParallelOperation泛化用例小值域场景，只有1个用例出现过1 次，压测500次也未复现，风险较小，评估遗留 |
| 规避方案 | 从8.0.0已存在对应的代码，现网未反馈此类问题，遗留此问题继续跟踪压测结果。 |

问题二

| 问题描述 | Atlas A3系列产品上，三机PD分离Qwen 235B分布式dp+adxl，跑精度数据集到第二个数据集（math500），P节点报错 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | aiv broadcast引入的pingpong机制，在计算pingpong值的时候，由于tag值左移了15位，导致每次计算的pingpong值均为0 |
| 缺陷影响 | HCCL展开模式（HCCL_OP_EXPANSION_MODE）配置为AIV且执行 broadcast算子时会偶现超时 |
| 规避方案 | 不开启AIV展开模式。 |

2.3.2 已修复问题

问题一

| 问题描述 | torch_npu.fused_linear_cross_entropy_loss_with_max_sum_grad存在部分用例精度不达标，API确定性一致性结果中存在部分用例50次结果不一致 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | vector同步机制逻辑错误，极小概率出现内存踩踏，造成精度异常和不确定性结果 |
| 解决方案 | 修改vector同步机制，修复内存踩踏问题 |
| 修改影响 | 修复问题 |

问题二

| 问题描述 | 16卡场景以及双机8卡场景，ReduceScatterV图模式进行性能测试时，开启非确定性计算会发生报错 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | RSv算子在多机图模式场景下默认切入确定性计算流程，在静态图下，流的计算在编译阶段进行计算，比单算子模式要早进行计算 |
| 解决方案 | RSv算子 在开启确定性计算&图模式时，需要重新计算streamNum |
| 修改影响 | 修复问题 |

问题三

| 问题描述 | aclnnInplaceNanToNum算子精度测试不通过，当输入tensor为nan 时，输出结果与标杆不符。 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | aclnnInplaceNanToNum的功能为将输入中的NaN、正无穷大和负无穷大值分别替换为nan、posinf、neginf指定的值。但是算子内部实现是按照self->替换nan->替换posinf->替换neginf；导致如果输入为 nan，指定nan替换的值为inf时会被继续替换。 |
| 解决方案 | 修改替换逻辑，保证nan替换的值为inf时不会被继续替换 |
| 修改影响 | 修复问题 |

3 8.3.RC2 更新说明

已修复问题

3.1 已修复问题

问题一

| 问题描述 | torch直调FIA接口，mask场景下，attention output偶现NAN值， 存在精度问题 |
| --- | --- |
| 严重级别 | 提示 |
| 根因分析 | splitfuse PA mask场景下，存在P矩阵和mask矩阵数据踩踏问题， 导致精度问题， attention output偶现NAN值 |
| 解决方案 | 修复P矩阵和mask矩阵数据踩踏问题 |
| 修改影响 | 修复问题 |

问题二

| 问题描述 | 手动执行AllGatherOperation用例，接口返回错误 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | AllGather处理数据量按核划分时有可能变为0，因为数据量过小，导致部分必要flag逻辑跳过 |
| 解决方案 | 当处理数据量为0时，改为1使后续flag相关代码正常执行 |
| 修改影响 | 修复问题 |

4 8.3.RC3 更新说明

已修复问题

4.1 已修复问题

问题一

| 问题描述 | torch.matmul跑[82078, 4]*[4096, 4]的shape，dtype为fp32 时，执行阻塞 |
| --- | --- |
| 严重级别 | 一般 |
| 根因分析 | matmulV3的tiling函数中BL1全载模板中，先将B矩阵整个放在L1 上，根据depthA1, depthB1, baseM, baseN, baseK计算L1上的 loadSize，如果loadSize大于芯片的L1大小，则逐步缩小baseM，直至loadSize满足条件在该case中，loadSize始终大于L1Size，导致无法跳出while循环 |
| 解决方案 | 进入while循环之前判断B+bias+minA的loadSize是否超L1，如果超了就不走全载模板 |
| 修改影响 | 修复问题 |

问题二

| 问题描述 | FAG 算子在BSND layout，D=80场景平均性能劣化 |
| --- | --- |
| 严重级别 | 提示 |
| 根因分析 | D=80场景由于Matmul L1自主管理重写和基础API模板切换导致性能劣化 |
| 解决方案 | 回退L1自主管理重构代码 |
| 修改影响 | 修复问题 |

问题三

| 问题描述 | superkernel多流场景，两个dtpe不同的hccl算子kernel-name相同会重定义导致编译报错 |
| --- | --- |
| 严重级别 | 严重 |
| 根因分析 | 当SuperKernel融合两个相同源语类型但不同数据类型的hccl算子时， 会有符号重定义报错，如融合int8和float32的allgather算子，会有相同的kernel name sk_allgather导致链接时符号重复定义 |
| 解决方案 | 保证不同二进制kernel name符号不重名 |
| 修改影响 | 修复问题 |

5 漏洞修补列表

版本开源及第三方软件漏洞修复情况详见《CANN 8.3.RC1 漏洞修补列表.xlsx》。
