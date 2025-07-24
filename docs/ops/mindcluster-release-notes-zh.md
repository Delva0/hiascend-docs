# MindCluster 7.1.RC1 Release Notes (ZH)

1 版本配套说明

1.1 产品版本信息

1.2 相关产品版本配套说明

1.3 病毒扫描结果

1.1 产品版本信息

| 产品名称 | MindCluster |
| --- | --- |
| 产品版本 | 7.1.RC1 |
| 版本类型 | 候选版本 |
| 维护周期 | 3个月 |

说明

MindCluster 7.0版本规划：MindCluster 7.0.RC1（候选版本）、MindCluster 7.1.RC1（候选版本）、MindCluster 7.2.RC1（候选版本）和MindCluster 7.3.0（正式版本）。

1.2 相关产品版本配套说明

| 产品名称 | 版本 |
| --- | --- |
| Ascend HDK | 25.2.0 |
| CANN | 8.2.RC1 |

1.3 病毒扫描结果

请参见MindX 7.1.RC1 virus scan report.docx。

2 版本兼容性说明

MindCluster各组件需要配套使用，请勿跨版本混用各组件。

表2-1 软件版本兼容性说明

| MindCluster软件版本 | MindCluster待升级版本 | CANN版本兼容性 | Ascend HDK版本兼容性 |
| --- | --- | --- | --- |
| MindCluster 7.1.RC1 | • MindCluster; 5.0.1及5.0.1.x; • MindCluster 6.0.RC1及 6.0.RC1.x; • MindCluster 6.0.RC2及 6.0.RC2.x; • MindCluster 6.0.RC3及 6.0.RC3.x; • MindCluster 6.0.0及6.0.0.x; • MindCluster 7.0.RC1及 7.0.RC1.x | • CANN 8.0.RC1 及8.0.RC1.x; • CANN 8.0.RC2 及8.0.RC2.x; • CANN 8.0.RC3; • CANN 8.0.0; • CANN 8.1.RC1 | • Ascend HDK 24.1.RC1及 24.1.RC1.x; • Ascend HDK 24.1.RC2及 24.1.RC2.x; • Ascend HDK 24.1.RC3; • Ascend HDK 24.1.0; • Ascend HDK 25.0.RC1 |

3 版本使用注意事项

无。

4 7.1.RC1 更新说明

4.1 新增特性

4.2 关键特性变更

4.3 业务接口变更

4.4 已解决的问题

4.5 遗留问题

4.1 新增特性

| 特性名称 | 特性描述 |
| --- | --- |
| MindIO ACP | MindIO Server端支持免部署自动启动。用户获取MindIO的 wheel包，使用pip安装后，通过Python进程导入MindIO后可以直接使用MindIO ACP功能。 |
| MindIO TFT | • 支持MindIO TTP日志不打屏，改为本地存储；支持可配置是否打屏。; • 断点续训进程级恢复支持单进程重启不更换节点。; • 空中加油支持在HCCL AllReduce异常场景进程级在线恢复 Step重计算。 |
| MindClusterToolBox | • 片上内存压测新增地址跳跃压测算法；; • 新增Atlas A3 训练系列产品硬件CPU HCCS眼图诊断；; • 新增mpirun命令启动超节点P2P带宽测试 |
| MindClusterAscend FaultDiag | • 支持LCN、BMC日志清洗分析；; • 支持推理模型/实例级故障诊断；; • 新增首节点信息清洗、故障事件清洗、首节点分析、故障事件分析的SDK接口；; • 新增socket并行建链、卡死/进程异常退出诊断； |
| MindClusterAscend Deployer | • 新增Containerd安装集群调度组件; • 新增容器化部署NPU驱动 |
| MindCluster基础组件 | • 支持训练任务借轨通信任务暂停与回切；; • 支持存储DPC客户端异常故障监测；; • 支持Atlas 800I A3 超节点服务器大集群推理任务部署；; • ClusterD提供故障查询和任务信息查询gRPC接口；; • 支持大集群推理任务弹性扩缩容；; • 支持故障快速上报；; • 断点续训进程级重调度支持单进程恢复；; • Atlas A3系列硬件支持主机故障检测上报；; • NPU Exporter支持片上内存温度信息统计；; • Atlas A3系列硬件支持超节点非亲和性调度； |

4.2 关键特性变更

移除Toolbox ascend-dmi码流测试命令的--pattern、--generator-pattern、--checker-pattern参数。

MindIO ACP特性在MindSpore配套上暂时无法使用。

4.3 业务接口变更

| 特性名称 | 接口变更 |
| --- | --- |
| MindIO ACP | • 修改 – initialize接口：删除TLS认证相关参数，增加自动启动 Server进程时需要的配置参数server_info。 – open_flie接口：调整目录结构。 – create_file接口：调整目录结构。; • 新增 flush接口：等待后台异步刷盘任务全部执行成功。 |

| 特性名称 | 接口变更 |
| --- | --- |
| MindIO TFT | • 修改 – tft_notify_controller_stop_train接口：新增入参 stop_type，支持“stop”和“pause”两种类型；新增入参timeout，仅当入参stop_type值为“pause”时生效，用于指定停止训练超时时间。 – tft_notify_controller_on_global_rank接口：新增入参 time，结合环境变量决定与MindCluster的修复策略交互的最大时间。 – tft_notify_controller_change_strategy接口：入参 strategy新增支持策略“continue”。; • 新增 tft_pause_train接口：将训练暂停在某一个step。 |
| MindClusterToolBox | • 删除 ascend-dmi --pc命令的--pattern、--generator-pattern、--checker-pattern参数。; • 新增 ascend-dmi --sq命令新增-m参数，指定CPU眼图。 |
| MindCluster Ascend FaultDiag | • 新增 – 业务流清洗接口：parse_fault_type(input_log_list: list) – 根因节点清洗接口： parse_root_cluster(input_log_list: list) – 根因节点诊断接口：diag_root_cluster(input_log_list: list) – 故障事件清洗接口： parse_knowledge_graph(input_log_list: list) – 故障事件诊断接口： diag_knowledge_graph(input_log_list: list) – ascend-fd parse命令新增--bmc_log、lcne_log参数 – ascend-fd diag命令新增--scene参数 |
| MindCluster Ascend Deployer | - |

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

6 7.1.RC1 版本配套文档

| 文档名称 | 内容简介 | 更新说明 |
| --- | --- | --- |
| 《MindCluster 集群调度用户指南》 | 提供集群调度组件说明、特性原理和使用参考，包括各组件的安装部署、集成适配示例和API参考，以及部分调度方案的原理介绍参考。 | 调整了《断点续训特性指南》的目录结构，其余变更详见《MindCluster 集群调度用户指南》。 |
| 《MindCluster ToolBox用户指南》 | 提供带宽测试、算力测试、功耗测试、 日志收集和软件包签名校验等功能的使用指导。 | 新增CPU HCCS眼图诊断、mpirun命令启动超节点P2P 带宽测试，其余变更详见 《MindCluster ToolBox用户指南》。 |
| 《MindCluster 故障诊断用户指南》 | 提供日志采集、日志清洗与转储、故障诊断等功能的使用指导。 | 新增LCN、BMC日志清洗分析、推理模型/实例级分析、 清洗/诊断SDK接口等，其余变更详见 《MindCluster 故障诊断用户指南》。 |

7 漏洞修补列表

请参见MindX 7.1.RC1 漏洞修补列表.xlsx。
