# MindCluster 7.2.RC1 Release Notes (ZH)

1 版本配套说明

1.1 产品版本信息

1.2 相关产品版本配套说明

1.3 病毒扫描结果

1.1 产品版本信息

| 产品名称 | MindCluster |
| --- | --- |
| 产品版本 | 7.2.RC1 |
| 版本类型 | 候选版本 |
| 维护周期 | 3个月 |

说明

MindCluster 7.0版本规划：MindCluster 7.0.RC1（候选版本）、MindCluster 7.1.RC1（候选版本）、MindCluster 7.2.RC1（候选版本）和MindCluster 7.3.0（正式版本）。

1.2 相关产品版本配套说明

| 产品名称 | 版本 |
| --- | --- |
| Ascend HDK | 25.3.RC1 |
| CANN | 8.3.RC1 |

1.3 病毒扫描结果

请参见MindX 7.2.RC1 virus scan report.docx。

2 版本兼容性说明

MindCluster各组件需要配套使用，请勿跨版本混用各组件。

表2-1 软件版本兼容性说明

| MindCluster软件版本 | MindCluster待升级版本 | CANN版本兼容性 | Ascend HDK版本兼容性 |
| --- | --- | --- | --- |
| MindCluster 7.2.RC1 | • MindCluster 6.0.RC3及补丁版本; • MindCluster 6.0.0及补丁版本; • MindCluster 7.0.RC1及补丁版本; • MindCluster 7.1.RC1及补丁版本 | • CANN 8.0.0及补丁版本; • CANN 8.1.RC1 及补丁版本; • CANN 8.2.RC1 及补丁版本; • CANN 8.3.RC1 及补丁版本 | • Ascend HDK 24.1.0及补丁版本; • Ascend HDK 25.0.RC1及补丁版本; • Ascend HDK 25.2.0及补丁版本; • Ascend HDK 25.3.RC1及补丁版本 |

3 版本使用注意事项

无。

4 7.2.RC1 更新说明

4.1 新增特性

4.2 关键特性变更

4.3 业务接口变更

4.4 已解决的问题

4.5 遗留问题

4.1 新增特性

| 特性名称 | 特性描述 |
| --- | --- |
| MindIO ACP | MindIO ACP支撑MindSpeed-LLM的版本升级。 |
| MindIO TFT | • MindIO TFT支撑MindSpeed-LLM的版本升级。; • MindIO TFT配套MindCluster支持亚健康故障迁移热切换。; • MindIO TFT配套MindCluster支持AIC在线压测。; • MindIO TFT配套MindCluster支持DP弹性降级训练。 |
| MindClusterToolBox | 眼图诊断支持指定诊断类型。 |
| MindClusterAscend FaultDiag | • 清洗SDK接口支持输入DL/OS/DEVICE/AMCT/LCNE/BMC 故障事件。; • 清洗支持自定义日志类型。 |
| MindClusterAscend Deployer | • 支持大EP MindIE推理服务一键式部署。; • 支持DeepSeek一体机推理服务一键式部署。; • 支持多实例并行部署。 |
| MindCluster基础组件 | • 支持压测故障断点续训。; • 支持亚健康故障热迁移。; • 支持10W卡5分钟调度。; • 支持DP弹性扩缩容训练。; • 支持强化学习断点续训。; • 支持通算故障重调度。; • 支持推理场景下的NPU热复位。; • 支持容器内挂载DVPP。; • 支持推理业务可自愈故障上报与处理。; • 适配新版本MindSpeed-LLM。; • 片上内存故障注入不依赖debug CANN和驱动。; • 支持慢节点、慢网络检测。 |

4.2 关键特性变更

MindCluster ToolBox：片上内存高危地址压测：6.6.x高版本内核，hbmtester可识别的扫描地址范围从14G增大到约30G。ascend-dmi -dg -i hbm --qs 0 -s命令执行全量地址压测，耗时会增加。对正常使用（--qs指定非0参数）无影响。

MindCluster基础组件：MindSpeed-LLM适配v0.12.1版本Megatron。

4.3 业务接口变更

| 特性名称 | 接口变更 |
| --- | --- |
| MindIO ACP | 删除rename接口。 |

| 特性名称 | 接口变更 |
| --- | --- |
| MindIO TFT | • 修改 – tft_init_controller：增加ZIT特性相关的enable_zit参数。 – tft_init_processor：增加ZIT特性相关的enable_zit参数。 – tft_notify_controller_change_strategy：增加strategy 取值，增加降级训练参数params。 – ReportState：增加训练状态枚举值 RS_UCE_CORRUPTED、RS_INIT_FINISH和 RS_STEP_FINISH。; • 新增 – tft_register_zit_upgrade_rollback_handler：训练框架向Processor注册升级回滚回调函数。 – tft_register_zit_upgrade_repair_handler：训练框架向 Processor注册升级修复回调函数。 – tft_register_zit_upgrade_rebuild_handler：训练框架向Processor注册升级重建组回调函数。 – tft_register_zit_downgrade_rebuild_handler：训练框架向Processor注册降级重建修复回调函数。 – tft_set_dp_group_info：训练框架向Processor注册dp 组信息。 – tft_notify_controller_prepare_action：提供给 MindCluster调用，通知MindIO TFT要执行的修复策略。 |
| MindClusterToolBox | ascend-dmi --dg -i signalQuality命令新增--link-type，指定测试链路类型。 |
| MindCluster Ascend FaultDiag | • ascend-fd parse命令新增--custom_log参数，指定自定义日志类型目录，新增--bmc_log指定bmc日志目录，新增--lcne_log指定lcne日志目录。; • 新增ascend-fd config命令，配置自定义日志类型。 |
| MindCluster Ascend Deployer | • bash install.sh --install=<安装包选项>新增 deepseek_pd、deepseek_cntr选项，支持安装MindIE大 EP推理服务、MindIE一体机推理服务。; • 新增多实例并行部署bash large_scale_install.sh --install=<安装包选项>。 |
| MindCluster基础组件 | • 故障订阅接口支持订阅所有任务故障。; • 故障订阅接口支持上报推理可自愈故障。 |

4.4 已解决的问题

无。

4.5 遗留问题

无。

5 升级影响

5.1 升级过程对现行系统的影响

5.2 升级后对现行系统的影响

5.1 升级过程对现行系统的影响

无。

5.2 升级后对现行系统的影响

无。

6 7.2.RC1 版本配套文档

| 文档名称 | 内容简介 | 更新说明 |
| --- | --- | --- |
| 《MindCluster 集群调度用户指南》 | 提供集群调度组件说明、特性原理和使用参考，包括各组件的安装部署、集成适配示例和API参考，以及部分调度方案的原理介绍参考。 | 新增了强化学习断点续训、亚健康热切、任务压测等章节，其余变更详见 《MindCluster 集群调度用户指南》。 |
| 《MindCluster ToolBox用户指南》 | 提供带宽测试、算力测试、功耗测试、 日志收集和软件包签名校验等功能的使用指导。 | 新增CPU HCCS眼图诊断、mpirun命令启动超节点P2P 带宽测试，其余变更详见 《MindCluster ToolBox用户指南》。 |
| 《MindCluster 故障诊断用户指南》 | 提供日志采集、日志清洗与转储、故障诊断等功能的使用指导。 | 新增LCN、BMC日志清洗分析、推理模型/实例级分析、 清洗/诊断SDK接口等，其余变更详见 《MindCluster 故障诊断用户指南》。 |

7 漏洞修补列表

请参见MindX 7.2.RC1 漏洞修补列表.xlsx。
