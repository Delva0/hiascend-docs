# MindCluster 7.3.0 Release Notes (ZH)

1 版本配套说明

1.1 产品版本信息

1.2 相关产品版本配套说明

1.3 病毒扫描结果

1.1 产品版本信息

| 产品名称 | MindCluster |
| --- | --- |
| 产品版本 | 7.3.0 |
| 版本类型 | 正式版本 |
| 维护周期 | 1年 |

说明

MindCluster 7.0版本规划：MindCluster 7.0.RC1（候选版本）、MindCluster 7.1.RC1（候选版本）、MindCluster 7.2.RC1（候选版本）和MindCluster 7.3.0（正式版本）。

1.2 相关产品版本配套说明

| 产品名称 | 版本 |
| --- | --- |
| Ascend HDK | 25.5.0 |
| CANN | 8.5.0 |

1.3 病毒扫描结果

病毒扫描通过，详细请参见MindCluster 7.3.0 virus scan report.docx。

2 版本兼容性说明

MindCluster各组件需要配套使用，请勿跨版本混用各组件。

表2-1 软件版本兼容性说明

| MindCluster软件版本 | MindCluster待升级版本 | CANN版本兼容性 | Ascend HDK版本兼容性 |
| --- | --- | --- | --- |
| MindCluster 7.3.0 | • MindCluster 6.0.0及补丁版本; • MindCluster 7.0.RC1及补丁版本; • MindCluster 7.1.RC1及补丁版本; • MindCluster 7.2.RC1及补丁版本; • MindCluster 7.3.0及补丁版本 | • CANN 8.1.RC1 及补丁版本; • CANN 8.2.RC1 及补丁版本; • CANN 8.3.RC1 及补丁版本; • CANN 8.5.0及补丁版本 | • Ascend HDK 25.0.RC1及补丁版本; • Ascend HDK 25.2.0及补丁版本; • Ascend HDK 25.3.RC1及补丁版本; • Ascend HDK 25.5.0及补丁版本 |

3 版本使用注意事项

无。

4 7.3.0 更新说明

4.1 新增特性

4.2 关键特性变更

4.3 业务接口变更

4.4 已解决的问题

4.5 遗留问题

4.1 新增特性

| 特性名称 | 特性描述 |
| --- | --- |
| MindIO ACP | MindIO ACP蓝区开源。 |
| MindIO TFT | • MindIO TFT支持MindSpore场景亚健康热切。; • MindIO TFT蓝区开源。 |
| MindClusterToolBox | • 新增A3 A+X PCIe全眼图测试、HBM压测耗时和算法优化。; • 新增310P功耗压力。; • 新增DSA随机数算子压测。 |
| MindClusterAscend FaultDiag | 新增A3 AI服务器故障事件。 |
| MindClusterAscend Deployer | 无 |

| 特性名称 | 特性描述 |
| --- | --- |
| MindCluster基础组件 | • 关闭算子重执行下支持灵衢L1-L2链路故障的进程级在线恢复。; • 支持基于AIBrix vLLM部署NPU的故障实例流量隔离。; • NPU Exporter支持输出SN序列号。; • 支持基于AIBrix vLLM服务化实例级重调度。; • 基于AIBrix社区CRD定义，支持一键式脚本生成对应 YAML，支持一键式配置和下发。; • 基于社区原生CRD定义，支持一键式脚本生成对应YAML， 支持一键式配置和下发。; • 支持SGLang OME部署与实例级重调度。; • 支持灵衢故障上报可靠性增强。; • Volcano新增适配层，隔离不同任务控制器的差异，支持所有满足格式要求的podGroup下的亲和性调度。; • 调度资源占用优化，未完成调度时，任务经过一定时间后重新入队。; • 公共故障支持预隔离处理级别。; • NPU Exporter支持自定义指标。; • 支持A3推理多实例任务调度。; • 支持A3兼容A2 accelerator-type资源类型。; • 生态组件兼容验证。; • 新增推理任务守护进程参考设计。; • 支持一体机NPU故障检测与恢复。; • Volcano调度支持StatefulSet。; • 支持MindSpore框架下的亚健康热切。; • 训练快恢易用性增强。 |

4.2 关键特性变更

-  MindCluster ToolBox：新增A3 A+X PCIE全眼图测试；新增DSA随机数算子压测。

-  MindCluster基础组件：支持SGLang和vLLM的推理框架部署与重调度，一键式的任务下发；支持一体机NPU故障检测与恢复。

4.3 业务接口变更

| 特性名称 | 接口变更 |
| --- | --- |
| MindIO ACP | 无 |
| MindIO TFT | • 删除 tft_register_set_stream_handler接口。; • 新增 – tft_get_reboot_type接口：提供给MindSpore调用， 在故障重新拉起节点后，训练框架从mindio_ttp获取节点重启场景类型，进程启动后仅支持调用一次。 – tft_report_load_ckpt_step接口：使用周期Checkpoint 修复时，上报从Checkpoint加载的步数。 – tft_register_decrypt_handler接口：用户如果开启TLS 加密，使用该接口注册私钥口令解密函数。 |
| MindClusterToolBox | 新增DSA压测接口ascend-dmi -dg -i random -q。 |
| MindCluster Ascend FaultDiag | 无 |
| MindCluster Ascend Deployer | 无 |
| MindCluster基础组件 | 新增一体机NPU故障检测与恢复操作相关参数，ranktable相关的键值定位遵循HCCL的定义。 |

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

6 7.3.0 版本配套文档

| 文档名称 | 内容简介 | 更新说明 |
| --- | --- | --- |
| 《MindCluster 集群调度用户指南》 | 提供集群调度组件说明、特性原理和使用参考，包括各组件的安装部署、集成适配示例和API参考，以及部分调度方案的原理介绍参考。 | • 新增SGLang推理任务最佳实践、vLLM推理任务最佳实践、 一体机特性指南等章节。; • 删除“使用 > 断点续训特性指南 > 通过平台使用”章节。 其他变更详见 《MindCluster 集群调度用户指南》。 |
| 《MindCluster ToolBox用户指南》 | 提供带宽测试、算力测试、功耗测试、 日志收集和软件包签名校验等功能的使用指导。 | 新增DSA压测命令，其他变更详见 《MindCluster ToolBox用户指南》。 |
| 《MindCluster 故障诊断用户指南》 | 提供日志采集、日志清洗与转储、故障诊断等功能的使用指导。 | 新增LCN、BMC日志清洗分析、推理模型/实例级分析、 清洗/诊断SDK接口等，其他变更详见 《MindCluster 故障诊断用户指南》。 |

7 漏洞修补列表

请参见MindCluster 7.3.0 漏洞修补列表.xlsx。
