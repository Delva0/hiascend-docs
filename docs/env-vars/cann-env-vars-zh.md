# CANN 8.5.0 Environment Variable Reference (ZH)

> Version: `CANN 8.5.0` | Sections: 15 | Source: CANN 8.5.0 Environment Variable Reference (ZH) (CANN 8.5.0, official PDF)

## Table of Contents

1. 1 环境变量列表
2. 2 安装配置相关
3. 3 图编译
4. 4 算子编译
5. 5 资源配置
6. 6 算子执行
7. 7 图执行
8. 8 TF Adapter
9. 9 集合通信
10. 10 AOE调优
11. 11 AMCT模型压缩
12. 12 性能数据采集
13. 13 日志
14. 14 故障信息收集
15. 15 后续版本废弃环境变量

---

## 1 环境变量列表

1 环境变量列表

本手册描述开发者基于CANN构建AI应用和业务过程中可使用的环境变量。

注意

- 环境变量支持通过命令、接口、配置等方式实现，包括export命令、putenv/getenv/setenv/unsetenv/clearenv函数、os.environ、os.getenv等。建议用户在应用进程拉起前设置环境变量，否则可能引起环境变量访问冲突，导致程序异常。

- 本手册不包含Ascend Extension for PyTorch的环境变量，关于Ascend Extension for PyTorch环境变量的详细介绍请参见《Ascend Extension for PyTorch 环境变量参考》。

安装配置相关

| 环境变量 | 简介 |
| --- | --- |
| ASCEND_CACHE_PATH | 若开发者期望编译运行过程中产生的文件落盘到归一路径，可通过此环境变量设置共享文件的存储路径，各组件编译运行过程中产生的可共享文件会存储到此环境变量定义的路径中。 |
| ASCEND_WORK_PATH | 若开发者期望编译运行过程中产生的文件落盘到归一路径，可通过此环境变量设置单机独享文件的存储路径， 各组件编译运行过程中产生的单机独享文件会存储到此环境变量定义的路径中。 |
| ASCEND_CUSTOM_OPP_PATH | 用户自定义算子包安装路径。开发者编译生成的自定义算子包需要安装到指定路径下时，需要配置该路径。 |

图编译

| 环境变量 | 简介 |
| --- | --- |
| DUMP_GE_GRAPH | 把整个流程中各个阶段的图描述信息打印到文件中，此环境变量控制dump图的内容多少。 |
| DUMP_GRAPH_LEVEL | 把整个图编译流程中各个阶段的图描述信息打印到文件中。 |
| 3.3 DUMP_GRAPH_FORMAT | 控制需要生成的dump文件类型。 |
| DUMP_GRAPH_PATH | 指定DUMP图文件的保存路径，可配置为绝对路径或脚本执行目录的相对路径。 |
| OP_NO_REUSE_MEM | 计算图在昇腾平台编译的过程中默认采用内存复用形式，在问题定位场景中，如果开发者怀疑是内存复用错误导致计算结果异常，可通过此环境变量指定为某算子单独分配内存。 |
| ASCEND_ENGINE_PATH | 单算子json文件转换成离线模型场景，如果希望模型转换时只使用TBE算子（不查找AI CPU算子，找不到TBE算子则报错），则需要使用该环境变量。 |
| MAX_COMPILE_CORE_NUMBER | 此环境变量用于指定图编译时可用的CPU核数。 |
| MULTI_THREAD_COMPILE | 此环境变量用于控制模型转换时是否使用单线程编译。 |
| ENABLE_NETWORK_ANALYSIS_DEBUG | TensorFlow训练场景下，计算图编译失败时默认会终止训练流程，不会继续向Device下发剩余的图。若开发者希望图编译失败时，不终止训练流程，允许TF Adapter 持续向Device下发计算图，可通过设置该环境变量实现。 |

算子编译

| 环境变量 | 简介 |
| --- | --- |
| TE_PARALLEL_COMPILER | 网络模型较大时，可通过配置此环境变量开启算子的并行编译功能。 |
| ASCEND_MAX_OP_CACHE_SIZE | 启用算子编译缓存功能时，可通过此环境变量限制某个昇腾AI处理器下缓存文件夹的磁盘空间的大小。 |
| ASCEND_REMAIN_CACHE_SIZE_RATIO | 启用算子编译缓存功能时，当编译缓存空间大小达到 ASCEND_MAX_OP_CACHE_SIZE而需要删除旧的kernel 文件时，系统需要保留缓存的空间大小比例，默认为 50，单位为百分比。 |
| IGNORE_INFER_ERROR | 算子入图时，跳过算子原型交付件校验的开关。交付件包括shape推导等算子入图适配函数的实现。 |

资源配置

| 环境变量 | 简介 |
| --- | --- |
| ASCEND_DEVICE_ID | 指定当前进程所用的昇腾AI处理器的逻辑ID。 |
| ASCEND_RT_VISIBLE_DEVICES | 指定哪些Device对当前进程可见，支持一次指定一个或多个Device ID。通过该环境变量，可实现不修改应用程序即可调整所用Device的功能。 |
| AUTO_USE_UC_MEMORY | 控制系统是否允许算子搬移数据不经过L2 Cache的功能。 |
| RESOURCE_CONFIG_PATH | 用于设置配置异构资源描述信息文件的存储路径。 |

算子执行

| 环境变量 | 简介 |
| --- | --- |
| ACLNN_CACHE_LIMIT | 此环境变量用于配置aclnn API在Host侧缓存的算子信息条目个数。缓存的算子信息包含workspace大小、算子计算的执行器、Tiling信息等。 |

图执行

| 环境变量 | 简介 |
| --- | --- |
| ENABLE_DYNAMIC_SHAPE_MULTI_STREAM | 计算图执行时，开启多流并发执行功能在一定场景下可提升网络性能。当前多流并发执行功能默认关闭，动态 shape图模式场景下，若开发者想开启多流并发执行功能，可通过此环境变量开启。 |
| MAX_RUNTIME_CORE_NUMBER | 训练与在线推理场景下，针对动态shape图模式执行的网络，可通过设置此环境变量开启图执行器（Host侧） 的多线程任务调度。 |

TFAdapter

| 环境变量 | 简介 |
| --- | --- |
| JOB_ID | TensorFlow训练与在线推理场景下，可通过此环境变量自定义任务ID。 |
| ENABLE_FORCE_V2_CONTROL | TensorFlow 1.15训练场景下，如果输入是动态shape， 由于tf.case/tf.cond/tf.while_loop这些API对应 TensorFlow V1版本的控制流算子（例如Switch、 Merge、Enter、LoopCond、NextIteration、Exit、 ControlTrigger等）不支持动态shape，仅TensorFlow V2版本的控制流算子（例如If、Case、While、For、 PartitionedCall等）支持动态shape，因此，如果用户的训练脚本中使用了这些API，需要将V1版本的控制流算子转换为V2版本，用于支持动态shape功能。另外，如果网络中的分支结构较多，采用V1版本的控制流算子可能导致流数超限，此时也需要将V1版本的控制流算子转换成V2版本算子解决。 |
| ENABLE_HF32_EXECUTION | 针对TensorFlow 1.15网络，是否启用HF32自动代替 FP32数据类型的功能，当前版本此环境变量仅针对Conv 类算子与Matmul类算子生效。 |
| NPU_DEBUG | TensorFlow 2.6.5训练与在线推理场景下，用于开启TF Adapter的Debug级别执行日志。 |
| NPU_DUMP_GRAPH | TensorFlow 2.6.5训练与在线推理场景下，用于开启TF Adapter图Dump功能。 |
| NPU_ENABLE_PERF | TensorFlow 2.6.5训练与在线推理场景下，用于开启TF Adapter图耗时打印功能。 |
| NPU_LOOP_SIZE | TensorFlow 2.6.5训练与在线推理场景下，用于设置 NPU上循环下沉的次数。 |
| STEP_NOW | TensorFlow 1.15训练场景下，若通过 “experimental_accelerate_train_mode”参数或者 “accelerate_train_mode”参数触发了训练加速功能， 可通过此环境变量设置NPU上当前的执行步数。 |
| TOTAL_STEP | TensorFlow 1.15训练场景下，若通过 “experimental_accelerate_train_mode”参数或者 “accelerate_train_mode”参数触发了训练加速功能， 可通过此环境变量设置NPU上总的训练步数。 |
| LOSS_NOW | TensorFlow 1.15训练场景下，若通过 “experimental_accelerate_train_mode”参数或者 “accelerate_train_mode”参数触发了训练加速功能， 可通过此环境变量设置NPU上当前迭代的loss值。 |
| TARGET_LOSS | TensorFlow 1.15训练场景下，若通过 “experimental_accelerate_train_mode”参数或者 “accelerate_train_mode”参数触发了训练加速功能， 可通过此环境变量设置NPU上的目标训练loss值。 |
| RANK_TABLE_FILE | TensorFlow分布式训练或推理场景下，通过此环境变量指定参与集合通信的昇腾AI处理器的rank table资源配置文件，包含rank table文件路径和文件名。 |
| RANK_ID | TensorFlow分布式训练或推理场景下，通过此环境变量指定当前进程在集合通信进程组中对应的rank标识。 |
| RANK_SIZE | TensorFlow分布式训练或推理场景下，通过此环境变量指定当前训练进程对应的Device数量。 |
| CM_CHIEF_IP | TensorFlow分布式训练场景下，用户可以选择不使用 rank table文件，通过组合使用环境变量的方式自动生成资源信息，完成集合通信初始化。 本环境变量用于配置Master节点的监听Host IP。 |
| CM_CHIEF_PORT | 本环境变量用于配置Master节点的监听端口。 |
| CM_CHIEF_DEVICE | 本环境变量用于指定Master节点中统计Server端集群信息的Device逻辑ID。 |
| CM_WORKER_SIZE | 本环境变量用于配置本次业务通信域Device的数量。 |
| CM_WORKER_IP | 本环境变量用于配置当前Device和Master节点进行信息交换时所用的网卡IP。 |

集合通信

| 环境变量 | 简介 |
| --- | --- |
| 功能相关 |  |
| HCCL_CONNECT_TIMEOUT | 分布式训练或推理场景下，用于限制不同设备之间 socket建链过程的超时等待时间。不同设备进程在集合通信初始化之前由于其他因素会导致执行不同步。该环境变量控制设备间的建链超时等待时间，在该配置时间内各设备进程等待其他设备建链同步。 |
| HCCL_EXEC_TIMEOUT | 不同设备进程在分布式训练或推理过程中存在卡间执行任务不一致的场景（如仅特定进程会保存checkpoint数据），通过该环境变量可控制设备间执行时同步等待的时间，在该配置时间内各设备进程等待其他设备执行通信同步。 |
| HCCL_ALGO | 此环境变量用于配置集合通信Server间通信算法以及超节点间通信算法，支持全局配置算法类型与按算子配置算法类型两种配置方式。 |
| HCCL_BUFFSIZE | 此环境变量用于控制通信域所使用的共享数据缓存区大小。需要配置为整数，取值大于等于1，默认值为200， 单位MB。 |
| HCCL_INTRA_PCIE_ENABLE | 用于配置Server内是否使用PCIe链路进行通信。 |
| HCCL_INTRA_ROCE_ENABLE | 用于配置Server内或超节点内是否使用RoCE链路进行通信。 |
| HCCL_INTER_HCCS_DISABLE | 此环境变量用于配置超节点模式组网中超节点内的通信链路类型。 |
| HCCL_OP_EXPANSION_MODE | 此环境变量用于配置通信算法的编排展开位置。 |
| HCCL_DETERMINISTIC | 开启归约算子的确定性计算或保序功能后，算子在相同的硬件和输入下，多次执行将产生相同的输出。 |
| HCCL_LOGIC_SUPERPOD_ID | 针对Atlas A3 训练系列产品/Atlas A3 推理系列产品的超节点模式组网，若不使用rank table文件配置集群资源信息，可通过此环境变量指定当前节点运行进程所属的超节点ID，实现将一个物理超节点划分为多个逻辑超节点的功能。 |
| 性能相关 |  |
| HCCL_RDMA_PCIE_DIRECT_POST_NOSTRICT | 多机通信且Host操作系统小页内存页表大小非4KB的场景，当通信算子下发性能Host Bound时，开发者可设置此环境变量，通过PCIe Direct的方式提交RDMA任务， 提升通信算子下发性能。 |
| HCCL_RDMA_QPS_PER_CONNECTION | 两个rank之间RDMA通信时会默认创建1个QP（Queue Pair）进行数据传输，若开发者想让两个rank之间的 RDMA通信使用多个QP，可通过此环境变量实现。 |
| HCCL_RDMA_QP_PORT_CONFIG_PATH | 两个rank之间RDMA通信时会默认创建1个QP（Queue Pair）进行数据传输，若开发者想让两个rank之间的 RDMA通信使用多个QP，并指定多QP通信时使用的源端口号，可通过此环境变量实现。 |
| HCCL_MULTI_QP_THRESHOLD | rank间RDMA通信使用多QP通信的场景下，开发者可通过本环境变量设置每个QP分担数据量的最小阈值。 |
| 网络相关 |  |
| HCCL_IF_IP | 当通信域的创建方式为“基于root节点信息创建”时， 可通过此环境变量配置HCCL初始化时Host使用的通信IP 地址。此IP地址用于与root节点通信，以完成通信域的创建。 |
| HCCL_IF_BASE_PORT | 当通信域的创建方式为“基于root节点信息创建”时， 可以通过该环境变量指定Host网卡起始端口号，配置后系统默认占用以该端口起始的32个端口进行集群信息收集。 |
| HCCL_HOST_SOCKET_PORT_RANGE | 当通信域的创建方式为“基于root节点信息创建”时， 开发者可通过此环境变量配置HCCL在Host侧使用的通信端口。 |
| HCCL_NPU_SOCKET_PORT_RANGE | 当通信域的创建方式为“基于root节点信息创建”时， 开发者可通过此环境变量配置HCCL在NPU侧使用的通信端口。 |
| HCCL_SOCKET_IFNAME | 配置HCCL初始化时Host使用的通信网卡名，HCCL将通过该网卡名获取Host IP，与root节点通信，以完成通信域的创建。 |
| HCCL_SOCKET_FAMILY | 该环境变量指定通信网卡使用的IP协议。 |
| HCCL_RDMA_TC | 用于配置RDMA网卡的traffic class。 |
| HCCL_RDMA_SL | 用于配置RDMA网卡的service level，该值需要和网卡配置的PFC优先级保持一致，若配置不一致可能导致性能劣化。 |
| HCCL_RDMA_TIMEOUT | RDMA网卡重传超时时间最小值的计算公式为：4.096μs * 2^timeout，其中timeout为该环境变量配置值，且实际重传超时时间与用户网络状况有关。 |
| HCCL_RDMA_RETRY_CNT | 用于配置RDMA网卡的重传次数，需要配置为整数，取值范围为[1,7]，默认值为7。 |
| 调试相关 |  |
| HCCL_DIAGNOSE_ENABLE | 此环境变量用于配置集合通信是否缓存部分任务的详细信息，以便任务执行失败时，打印详细日志，用于问题定位。 |
| HCCL_ENTRY_LOG_ENABLE | 此环境变量用于控制是否实时打印通信算子的调用行为日志。 |
| HCCL_DEBUG_CONFIG | 启用此环境变量后，运行日志（即“$HOME/ascend/log/run”目录下的日志）将包含HCCL特定子模块的详细运行信息。目前支持ALG或alg（算法编排模块）、TASK或task（任务编排模块）、RESOURCE或 resource（资源管理模块，包括资源的申请和释放操作）几个配置项。 |
| HCCL_DFS_CONFIG | HCCL提供了多种故障检测功能的开关设置，包括建链故障探测时间配置、集群心跳监测开关以及进程卡死检测开关等。这些检测功能开启后，能够在业务出现异常时快速定位并显示故障信息，有助于问题及时排查处理。 |
| 可靠性相关 |  |
| HCCL_OP_RETRY_ENABLE | 此环境变量用于配置是否开启HCCL算子的重执行特性。 HCCL算子重执行以通信域为粒度，当通信算子执行报 SDMA或者RDMA CQE类型的错误时，HCCL会尝试重新执行此通信算子。 |
| HCCL_OP_RETRY_PARAMS | 当开发者通过环境变量9.5.1 HCCL_OP_RETRY_ENABLE开启了HCCL的算子重执行特性时，可通过本环境变量配置第一次重执行的等待时间、最大重执行的次数以及两次重执行的间隔时间。 |
| 安全相关 |  |
| HCCL_WHITELIST_DISABLE | 配置在使用HCCL时是否开启通信白名单。 |
| HCCL_WHITELIST_FILE | 当通过HCCL_WHITELIST_DISABLE开启了通信白名单校验功能时，需要通过此环境变量配置指向HCCL通信白名单配置文件的路径，只有在通信白名单中的IP地址才允许进行集合通信。 |

AOE 调优

| 环境变量 | 简介 |
| --- | --- |
| TUNE_BANK_PATH | 可通过此环境变量指定调优后自定义知识库的存储路径。 |
| REPEAT_TUNE | 是否重新发起调优，此环境变量在开启子图调优或算子调优的场景下生效。 |
| AOE_MODE | 在线推理与训练场景下，可通过此环境变量指定AOE调优模式。 |

AMCT 模型压缩

| 环境变量 | 简介 |
| --- | --- |
| AMCT_LOG_FILE_LEVEL | 控制日志文件（PyTorch框架：amct_pytorch.log； Caffe框架：amct_caffe.log；ONNX：amct_onnx.log） 的信息级别以及生成精度仿真模型时，对应量化层生成的日志文件信息级别。 |
| AMCT_LOG_LEVEL | 控制屏幕输出的信息级别。该环境变量仅适用于PyTorch 框架、Caffe框架、ONNX网络模型的量化。 |
| DUMP_AMCT_RECORD | 控制是否生成权重和数据的量化因子。该环境变量仅适用于MindSpore框架的模型压缩。 |
| AMCT_LOG_DUMP | 控制训练后量化过程中日志落盘等信息的环境变量。该环境变量仅适用于调用aclgrphCalibration接口进行的量化。 |

性能数据采集

| 环境变量 | 简介 |
| --- | --- |
| PROFILING_MODE | 该环境变量用于控制是否开启Profiling功能。 |
| PROFILING_OPTIONS | 训练或在线推理场景下，开发者可通过 PROFILING_OPTIONS环境变量配置Profliing配置选项。 |

日志

| 环境变量 | 简介 |
| --- | --- |
| ASCEND_PROCESS_LOG_PATH | 设置日志落盘路径。 |
| ASCEND_SLOG_PRINT_TO_STDOUT | 是否开启日志打印。开启后，日志将不会保存在log文件中，而是将产生的日志直接打印显示。 |
| ASCEND_GLOBAL_LOG_LEVEL | 设置应用类日志的日志级别及各模块日志级别，仅支持调试日志。 |
| ASCEND_MODULE_LOG_LEVEL | 设置应用类日志的各模块日志级别，仅支持调试日志。 |
| ASCEND_GLOBAL_EVENT_ENABLE | 设置应用类日志是否开启Event日志。 |
| ASCEND_LOG_DEVICE_FLUSH_TIMEOUT | 指定Device侧应用类日志回传到Host侧的延时时间。 |
| ASCEND_HOST_LOG_FILE_NUM | Ascend EP场景下，设置应用类日志目录（plog和 device-id）下存储每个进程日志文件的数量。 |
| ASCEND_COREDUMP_SIGNAL | 设置trace处理的core dump信号量。 |
| 13.10 ASCEND_LOG_SYNC_SAVE | 指定日志拥塞处理方式。 |

故障信息收集

| 环境变量 | 简介 |
| --- | --- |
| NPU_COLLECT_PATH | 在复现问题场景下，使用该环境变量指定故障信息（包括dump图、AI Core算子异常数据、算子编译信息等） 的保存路径，可配置为绝对路径或相对路径（此处是相对执行程序或命令的路径），执行用户需对该路径具有读、写、可执行权限，若路径不存在，系统会自动创建该路径中的目录。 |

后续版本废弃环境变量

| 环境变量 | 简介 |
| --- | --- |
| GE_USE_STATIC_MEMORY | 此环境变量用于配置网络运行时使用的内存分配方式。 |
| ENABLE_ACLNN | 图编译时，通过设置该环境变量，可以决定在图执行时是否调用算子注册的host执行函数来实现host执行逻辑及kernel下发。 |

---

## 2 安装配置相关

2 安装配置相关

安装后自动配置环境变量

ASCEND_CACHE_PATH

ASCEND_WORK_PATH

ASCEND_CUSTOM_OPP_PATH

2.1 安装后自动配置环境变量

描述CANN软件安装完成后，系统通过“set_env.sh”脚本默认配置的程序编译、执行相关的基础环境变量，以及后续程序编译执行时，需要手工配置的与安装包相关的环境变量。

CANN软件安装完成后，默认会自动配置程序编译、执行所依赖的基础环境变量，但用户进程结束后相关环境变量自动失效，您也可以通过如下环境变量脚本一键式配置。

\# root用户安装时环境变量配置示例：
\# 安装toolkit包时 source /usr/local/Ascend/cann/set_env.sh
\# 安装nnal包ATB加速库 source /usr/local/Ascend/nnal/atb/set_env.sh
\# 安装nnal包SiP加速库 source /usr/local/Ascend/nnal/asdsip/set_env.sh
\# 非root用户安装时环境变量配置示例：
\# 安装toolkit时 source ${HOME}/Ascend/cann/set_env.sh
\# 安装nnal包时ATB加速库 source ${HOME}/Ascend/nnal/atb/set_env.sh
\# 安装nnal包SiP加速库 source ${HOME}/Ascend/nnal/asdsip/set_env.sh

用户也可以通过修改~/.bashrc文件方式设置永久环境变量，操作如下：

1. 以运行用户在任意目录下执行vi ~/.bashrc命令，打开.bashrc文件，在文件最后一行后面添加上述内容。

2. 执行:wq!命令保存文件并退出。

3. 执行source ~/.bashrc命令使其立即生效。

2.2 ASCEND_CACHE_PATH

功能描述

若开发者期望编译运行过程中产生的文件落盘到统一路径，可通过此环境变量设置共享文件的存储路径，各组件编译运行过程中产生的可共享文件会存储到此环境变量定义的路径中。

-  路径支持大小写字母（a-z，A-Z）、数字（0-9）、下划线（_）、中划线（-）、 句点（.）、中文字符。

-  需要确保指定的路径存在且有效，执行用户具有读、写、执行权限。

${ASCEND_CACHE_PATH}路径下的文件如下表所示。

表2-1 共享文件落盘路径汇总

| 落盘文件 | 文件内容 | 优先级说明 |
| --- | --- | --- |
| ${ASCEND_CACHE_P ATH}/aoe_data | AOE调优知识库文件。 支持多机共享。 | TUNE_BANK_PATH> ASCEND_CACHE_PATH> 默认知识库路径关于默认知识库路径的说明，请参见 TUNE_BANK_PATH中说明。 |

- **${ASCEND_CACHE_P ATH}/kernel_cache**
  - **文件内容**: 算子编译缓存文件。 支持单机多卡共享。
  - **优先级说明**: 以下场景提供了设置算子编译缓存文件存储路径的参数或接口，其优先级高于 ASCEND_CACHE_PATH环境变量，详细描述如下：; • 使用ATC工具进行离线模型编译的场景参数“--op_compiler_cache_dir” > ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data）; • 使用AscendCL接口构建或编译模型的场景 – 构图接口“aclgrphBuildInitialize”中参数“OP_COMPILER_CACHE_DIR”> ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data） – 构图接口“aclgrphBuildModel”中参数 “OP_COMPILER_CACHE_DIR”> ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data） – 应用编译接口“aclCompileOpt”中编译选项 “ACL_OP_COMPILER_CACHE_DIR” > ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data）; • TensorFlow网络训练或在线推理场景 TF Adapter配置参数 “op_compiler_cache_dir”> ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data）。 TF Adapter配置参数 “op_compiler_cache_dir”的详细说明可参见： – 《TensorFlow 1.15模型迁移指南》中的 TF Adapter 1.x接口参考 > session配置 > session配置参数说明。 – 《TensorFlow 2.6.5模型迁移指南》中的 TF Adapter 2.x接口参考 > npu.global_options >
  配置参数说明。

配置示例

export ASCEND_CACHE_PATH=/repo/task001/cache

使用约束

-  共享存储需要支持Linux文件锁（如NFSv4、OceanStor Pacific 9950和OceanStor Pacific 9550 ），对于不支持Linux文件锁的存储（如NFSv3），建议存储到本地目录。

-  多服务器场景下，各机器上的AI处理器型号以及固件驱动与CANN软件版本需要保持一致。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

2.3 ASCEND_WORK_PATH

功能描述

若开发者期望编译运行过程中产生的文件落盘到归一路径，可通过此环境变量设置单机独享文件的存储路径，各组件编译运行过程中产生的单机独享文件会存储到此环境变量定义的路径中。

-  路径支持大小写字母（a-z，A-Z）、数字（0-9）、下划线（_）、中划线（-）、 句点（.）、中文字符。

-  若指定的路径存在且有效，请确保执行用户具有读、写、执行权限；若指定的路径不存在，软件会自动创建。

${ASCEND_WORK_PATH}路径下的文件如下表所示。

表2-2 单机独享文件落盘路径汇总

| 落盘文件 | 文件内容 | 优先级说明 |
| --- | --- | --- |
| ${ASCEND_WORK_PATH}/aoe_data/ | 记录AOE调优过程中的相关信息，包括调优任务名称、调优耗时、调优前后的模型执行时间/算子执行时间、知识库命中信息等。 | ASCEND_WORK_PATH > AOE默认调优工作目录 AOE默认调优工作目录为： ${install_path}/latest/tools/aoe/conf/aoe.ini中“WORK_PATH”参数的取值。 |
| ${ASCEND_WORK_PATH}/log/ | 日志文件。 | ASCEND_PROCESS_LOG_PATH > ASCEND_WORK_PATH > 日志默认存储路径（$HOME/ascend/log） |
| ${ASCEND_WORK_PATH}/atrace/ | trace日志文件。 | ASCEND_WORK_PATH > trace日志默认存储路径（$HOME/ascend/atrace） |
| ${ASCEND_WORK_PATH}/profiling_data/ | Profiling工具收集到的性能数据的存放路径。 | 离线推理场景：; • 若通过msprof命令采集性能数据，优先级如下： --output参数 > ASCEND_WORK_PATH > 默认路径（推理执行的模型文件存储路径）; • 若通过“acl.json”配置文件方式采集性能数据，优先级如下： 配置参数“output” > ASCEND_WORK_PATH > 默认路径 （应用工程可执行文件所在目录） TensorFlow训练/在线推理场景： PROFILING_OPTIONS环境变量中的 “output”参数、训练脚本 “profiling_options”配置中的 “output”参数、训练脚本调用Proflier类配置的“output_path”参数，优先级大于 ASCEND_WORK_PATH。 需要注意：训练/在线推理场景下， output/output_path参数与环境变量 ASCEND_WORK_PATH二者需要配置一个，否则profliing性能数据采集功能报错。 PyTorch训练/在线推理场景： on_trace_ready=tensorboard_trace_handl er函数指定的性能数据路径 > ASCEND_WORK_PATH > 默认路径若配置tensorboard_trace_handler函数后未指定具体路径，可以通过环境变量 ASCEND_WORK_PATH设置，此时落盘的性能数据会自动解析；若代码中未使用 on_trace_ready=torch_npu.proflier.tensor board_trace_handler函数，那么通过环境变量ASCEND_WORK_PATH设置并落盘的性能数据为原始数据。 |

| 落盘文件 | 文件内容 | 优先级说明 |
| --- | --- | --- |
| ${ASCEND_WORK_PATH}/kernel_meta/ | 算子编译生成的调试相关的过程文件，包括但不限于算子.o（算子二进制文件）、.json（算子描述文件）、.cce等文件。 | 以下场景提供了设置算子编译生成的调试过程文件存储路径的参数或接口，其优先级高于ASCEND_WORK_PATH环境变量， 详细描述如下：; • 使用ATC工具进行离线模型编译的场景参数“--debug_dir” > ASCEND_WORK_PATH > 默认路径（./当前执行路径）; • 使用AscendCL接口构建或编译模型的场景 – 构图接口"aclgrphBuildInitialize"中参数“DEBUG_DIR” > ASCEND_WORK_PATH > 默认路径 （./当前执行路径） – 构图接口"aclgrphBuildModel"中参数“DEBUG_DIR” > ASCEND_WORK_PATH > 默认路径 （./当前执行路径） – 应用编译接口“aclCompileOpt”中参数ACL_DEBUG_DIR > ASCEND_WORK_PATH > 默认路径 （./当前执行路径）; • TensorFlow网络训练或在线推理场景 TF Adapter配置参数“debug_dir” > ASCEND_WORK_PATH > 默认路径（./当前执行路径）。 TF Adapter配置参数“debug_dir”的详细说明可参见： – 《TensorFlow 1.15模型迁移指南》 中的TF Adapter 1.x接口参考 > session配置 > session配置参数说明。 – 《TensorFlow 2.6.5模型迁移指南》中的TF Adapter 2.x接口参考 > npu.global_options > 配置参数说明。 |
| ${ASCEND_WORK_PATH}/${pid}_${device_id}/ | 开启DUMP图描述信息打印的场景下（即配置环境变量 DUMP_GE_GRA PH的场景），会落盘相应的 DUMP图文件。 | 环境变量“DUMP_GRAPH_PATH” > ASCEND_WORK_PATH > 默认路径（./当前执行路径） |
| ${ASCEND_WORK_PATH}/extra-info/data-dump/ | exception dump 文件、异常算子编译信息。 | 环境变量“NPU_COLLECT_PATH” > ASCEND_WORK_PATH > 默认存储路径 （当前执行路径）。 |
| ${ASCEND_WORK_PATH}/tmp_weight_${pid}_${session_id} | 开启权重外置的场景下，此目录下存储Const、 Constant节点的权重文件。 不同场景下开启权重外置的方法不同，具体可参考对应场景的用户指南或开发指南。 | ASCEND_WORK_PATH > 默认路径（./当前执行路径） |
| ${ASCEND_WORK_PATH}/FE/${pid}/fusion_result.json | 除去 “fusion_switch.c fg”文件中已关闭的融合规则后，仍然在使用的融合规则。 | ASCEND_WORK_PATH > 默认路径（./当前执行路径） |
| ${ASCEND_WORK_PATH}/check_result.json | 模型预检结果文件。 使用ATC工具进行离线模型编译时，当atc命令中的--mode=0且模型解析失败时， 或者--mode=3仅做模型预检时， 通过该环境变量可指定预检结果文件的保存路径。 | 参数“--check_report”> ASCEND_WORK_PATH > 默认路径（./当前执行路径） |

配置示例

export ASCEND_WORK_PATH=/repo/task001/172.16.1.12_01_03

配置的路径需要为已存在目录，且执行用户具有读、写、执行权限，该路径的最后一段字段需要可唯一标识当前机器。

建议此唯一标识通过machineID、vmID与dockerID拼接组成，如： “machineID_vmID_dockerID”。

-  machineID：当前机器的IP地址。

-  vmID：虚拟机ID。

-  dockerID：Docker容器ID。

如果您是物理机环境，仅通过IP地址标识即可。

使用约束

多服务器场景下，各机器上的AI处理器型号以及固件驱动与CANN软件版本需要保持一致。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

2.4 ASCEND_CUSTOM_OPP_PATH

功能描述

用户自定义算子安装路径。配置该路径后，算子入图场景下，GE框架在图编译和执行时根据该环境变量搜索算子二进制并使用。支持配置多个路径，以英文冒号分隔。

支持的自定义算子编译方式及路径配置：

-  自定义算子包：编译成自定义算子包，且算子包安装到指定路径下（默认路径无需配置该环境变量），配置该环境变量为算子包的安装路径。

-  动态库：编译成动态库时，需配置动态库的安装路径。此时也可以通过动态库链接的方式使用动态库，动态库链接优先级高于环境变量配置的方式。

动态库编译和自定义算子包编译功能同时使用时，前者生成的动态库优先级更高。

配置示例

如下示例中，<path1>和<path3>为开发者指定的算子包安装目录，<path2>和 <path4>是动态库编译产物的存放目录，编译产物的优先级为2>4>1>3。

```
export ASCEND_CUSTOM_OPP_PATH=<path1>/vendors/vendor_name1:<path2>/op_api/lib/:<path3>/
vendors/vendor_name3:<path4>/op_api/lib/
```

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

---

## 3 图编译

3 图编译

DUMP_GE_GRAPH

DUMP_GRAPH_LEVEL

DUMP_GRAPH_FORMAT

DUMP_GRAPH_PATH

OP_NO_REUSE_MEM

ASCEND_ENGINE_PATH

MAX_COMPILE_CORE_NUMBER

MULTI_THREAD_COMPILE

ENABLE_NETWORK_ANALYSIS_DEBUG

3.1 DUMP_GE_GRAPH

功能描述

把整个流程中各个阶段的图描述信息打印到文件中，此环境变量控制dump图的内容多少。

支持的取值包括：

-  1：包含连边关系和数据信息的完整版dump。

-  2：不含有权重等数据的基本版dump。

-  3：只显示节点关系的精简版dump。

设置该环境变量后，在当前路径会生成如下文件：

-  ge_onnx*.pbtxt：基于ONNX的模型描述结构，可以使用Netron等可视化软件打开。

-  ge_proto*.txt：protobuf格式存储的文本文件，该文件可以转成JSON格式文件方便用户定位问题。该文件与ge_onnx*.pbtxt一般成对出现，但是ge_proto*.txt比 ge_onnx*.pbtxt文件会多string类型的属性信息，因此ge_proto*.txt显示得更完整，用户选择其中一种文件打开。

由于ge_proto*.txt文件结构相比ge_onnx*.pbtxt已经做了文件大小的优化，因此 DUMP_GE_GRAPH环境变量设置为2或3，对ge_proto*.txt文件效果相同，都显示为不含有权重等数据的基本版dump。

-  ge_readable*.txt：（可选）类似Dynamo fx图风格的高可读性文本文件。该类型的文件只在设置了DUMP_GRAPH_FORMAT环境变量，且取值中包括 “readable”才会生成。

配置示例

export DUMP_GE_GRAPH=1

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.2 DUMP_GRAPH_LEVEL

功能描述

把整个图编译流程中各个阶段的图描述信息打印到文件中。

此环境变量支持如下两种配置方式，两种方式均是控制图落盘的个数，用户可以按需使用，注意两种配置方式不支持混合使用：

-  配置数值，取值如下：

– 1：dump所有阶段的图。

– 2：dump白名单阶段的图。具体白名单图请参见表3-1中的“是否白名单” 列。

– 3：dump最后的生成图，即经过GE（Graph Engine，图引擎）优化、编译后的图。

– 4：dump最早的生成图，即经过GE解析映射算子后，给到软件栈的编译入口图，此时图结构尚未经过GE的编译优化。

-  配置按照“|”分隔的字符串，配置如下：

例如配置为"aa|bb"，则表示dump出名称包含aa和bb的图，aa和bb需要指定为图编译流程中的合法字符串，合法字符串的获取可以从全量的dump图得到。

DUMP_GRAPH_LEVEL环境变量只有在DUMP_GE_GRAPH开启时才生效，默认值为 2。

配置示例

-  配置为数值： export DUMP_GRAPH_LEVEL=1

-  配置为按照|分隔的字符串： export DUMP_GRAPH_LEVEL="PreRunBegin|AfterInfershape"

使用约束

-  如果此环境变量设置了其他非法值，可能会导致未定义的行为发生。

-  如果开启了采集算子dump数据功能，可以参考《图模式开发指南》>“接口参考 > GE图引擎接口 > 图基础数据结构和接口 > options参数说明 > ge.exec.enableDump”参数，即使不配置DUMP_GRAPH_LEVEL环境变量，或者配置export DUMP_GRAPH_LEVEL="PreRunBegin|AfterInfershape"但不包括 “Build”字符串，最终都会dump子图ge_proto_xxxx_Build.txt。

-  此环境变量需要配合DUMP_GE_GRAPH使用，即开启DUMP_GE_GRAPH的场景下，可通过DUMP_GRAPH_LEVEL控制生成的dump图信息。全量dump图信息请参见表3-1。

表3-1 dump 图详细信息说明

| 子图名称 | 所处阶段描述 | 是否白名单 |
| --- | --- | --- |
| ge_proto_xxxx_GraphPreRunB egin.txt | Graph编译前的图 | - |
| ge_proto_xxxx_AfterFlowGrap hPartition.txt | Flow切分后的图（flow切分是应用于 DataFlow中的切分方式） | - |
| ge_proto_xxxx_AfterParallelP artitioner.txt | pipeline并行切分后的图（这里的 pipeline指后端推理场景的PP） | - |
| ge_proto_xxxx_PreRunBegin.t xt | 原始图结构 | 白名单 |
| ge_proto_xxxx_RunCustomPa ssBeforeInfershape.txt | 在InferShape之前用户自定义Pass的出口图 | 白名单 |
| ge_proto_xxxx_PreRunAfterIni tPreparation.txt | 经历了图准备阶段所有初始化处理之后的图结构 | - |
| ge_proto_xxxx_PreRunAfterH andleSummaryOp.txt | 对Summary节点做处理之后的图结构 | - |
| ge_proto_xxxx_PrepareAfterC heckAndUpdateInput.txt | 校验并更新图输入数据处理之后的图结构 | - |
| ge_proto_xxxx_PrepareAfterGraphEquivalentTransformatio n.txt | 将For循环图结构同等替换成While循环图结构处理之后的图结构 | - |
| ge_proto_xxxx_PrepareAfterPr ocessOutput.txt | 对图数据进行相关处理之后的图结构 | - |
| ge_proto_xxxx_PrepareAfterOptimizeAfterGraphNormalizat ion.txt | 图标准化后图优化操作出口图 | - |
| ge_proto_xxxx_PrepareAfterIn sertAipp.txt | 在配置了AIPP参数下，对图进行AIPP相关处理之后的图结构 | - |
| ge_proto_xxxx_PrepareAfterPr ocessAippNodesDataFormat.t xt | AIPP节点格式刷新出口图 | - |
| ge_proto_xxxx_PreRunAfterN ormalizeGraph.txt | 图标准化出口图 | 白名单 |
| ge_proto_xxxx_PreRunAfterO ptimizeGraphInit.txt | 图优化初始化出口图 | - |
| ge_proto_xxxx_OptimizeGrap h_TagNoConstFoldingAfter.txt | 量化场景使用，FE会给算子打上不做常量折叠标签，GE在执行常量折叠时会判断此标签，如果存在，则不执行常量折叠 | - |
| ge_proto_xxxx_HcclAfterOpti mizeGraphPrepare.txt | HCCL图准备阶段优化后的图 | - |
| ge_proto_xxxx_PreRunAfterO ptimizeGraphPrepare.txt | 经过各算子信息库原图准备处理 （OptimizeGraphPrepare接口调用） 之后的图结构 | - |
| ge_proto_xxxx_PrepareAfterPr ocessBeforeInfershape.txt | 对条件算子进行死边消除处理之后的图结构 | - |
| ge_proto_xxxx_AfterFirstInferf ormat.txt | 经过全图inferformat处理之后的图结构 | - |
| ge_proto_xxxx_AfterInfershap e.txt | 经过全图infershape处理之后的图结构，会伴随常量折叠 | 白名单 |
| ge_proto_xxxx_PrepareAfterIn ferFormatAndShape.txt | 经历完所有InferFormat与InferShape处理之后的图结构，与上图间经历了第二次全图InferFormat | - |
| ge_proto_xxxx_RunCustomPa ss_AfterInferShape.txt | 在InferShape之后用户自定义Pass的出口图 | 白名单 |
| ge_proto_xxxx_AfterSecondIn ferformat.txt | 第二次格式推导之后的图 | - |
| ge_proto_xxxx_PrepareAfterC trlFlowPreProcess.txt | 对条件算子做预处理之后的图结构 | - |
| ge_proto_xxxx_PrepareAfterG etDynamicOutputShape.txt | 动态档位下，对图输出做处理之后的图结构 | - |
| ge_proto_xxxx_PrepareAfterPr ocessAippStage2.txt | 在AIPP模式下，对图输入节点做相关处理之后的图结构 | - |
| ge_proto_xxxx_PrepareAfterPr epareOptimize.txt | 在图准备阶段，做相关优化处理之后的图结构 | - |
| ge_proto_xxxx_PreRunAfterPr epare.txt | 目前和上张图相同，经历过所有图准备处理之后的图结构 | 白名单 |
| ge_proto_xxxx_OptimizeQuan tGraph_FeGraphFusionAfter.t xt | 图优化阶段的量化流程结束后的图结构 | - |
| ge_proto_xxxx_OptimizeOriginalGraph_FeGraphFusionAfte r.txt | 图融合流程结束后的图结构 | - |
| ge_proto_xxxx_OptimizeOriginalGraph_FeTopoSortingAfter .txt | 图融合后进行拓扑排序，排查融合后是否成环的图结构 | - |
| ge_proto_xxxx_OptimizeOriginalGraph_DSAFeOpJudgeAfte r.txt | 经过动态shape分析后的格式DataType 和Format选择的图 | - |
| ge_proto_xxxx_HcclBeforeOpt imizeOriginalGraph.txt | HCCL原图优化之前的图 | - |
| ge_proto_xxxx_HcclAfterOpti mizeOriginalGraph.txt | HCCL原图优化之后的图 | - |
| ge_proto_xxxx_RunCustomPa ssAfterBuiltinFusionPass.txt | 内部Pass之后用户自定义Pass的出口图 | 白名单 |
| ge_proto_xxxx_PreRunAfterO ptimizeOriginalGraph.txt | 经过各算子信息库原图优化处理 （OptimizeOriginalGraph接口调用） 之后的图结构 | 白名单 |
| ge_proto_xxxx_PrepareAfterUpdateInputOutputByUserOpti ons.txt | 根据用户参数，对图输入输出做相关处理之后的图结构 | - |
| ge_proto_xxxx_PrepareAfterU pdateVariableFormats.txt | 对变量的Format进行相关处理之后的图结构 | - |
| ge_proto_xxxx_PreRunAfterPr epareRunningFormatRefiner.t xt | 与上图相同 | - |
| ge_proto_xxxx_BeforeOptimiz eOriginalGraphJudgeInsert.tx t | op_judge流程的入口图 | - |
| ge_proto_xxxx_OptimizeOriginalGraph_FeOpDtypeJudgeAf ter.txt | 精度模式选择后的图 | - |
| ge_proto_xxxx_PreRunAfterRef ineRunningPrecision.txt | 精度选择之后的图 | - |
| ge_proto_xxxx_OptimizeOriginalGraph_FeOpFormatJudge After.txt | 格式选择后完整op_judge的图 | - |
| ge_proto_xxxx_OptimizeOriginalGraph_FeDistHeavyForma tAfter.txt | 重型算子扩散后的图结构 | - |
| ge_proto_xxxx_OptimizeOriginalGraph_FeInsertTransNode After.txt | 插入转换算子后的图结构 | - |
| ge_proto_xxxx_PreRunAfterRef ineRunningFormat.txt | 经过各算子信息库优化处理 （OptimizeOriginalGraphJudgeInsert 接口调用）之后的图结构 | - |
| ge_proto_xxxx_PreRunAfterSu bexpressionMigration.txt | 动态分档场景下公共子表达式提取之后的图结构 | - |
| ge_proto_xxxx_before_SameT ransdataBreadthFusionPass.tx t | SameTransdataBreadthFusionPass入口图 | - |
| ge_proto_xxxx_after_SameTra nsdataBreadthFusionPass.txt | SameTransdataBreadthFusionPass出口图 | - |
| ge_proto_xxxx_OptimizeStag e1_1.txt | 图优化1_1阶段处理之后的图结构 | - |
| ge_proto_xxxx_OptimizeStag e1_2.txt | 图优化1_2阶段处理之后的图结构 | - |
| ge_proto_xxxx_PreRunAfterO ptimize1.txt | 所有图优化1阶段处理之后的图结构 | - |
| ge_proto_xxxx_PreRunAfterO ptimizeAfterStage1.txt | 经过各算子信息库优化处理 （OptimizeAfterStage1接口调用）之后的图结构 | 白名单 |
| ge_proto_xxxx_PreRunAfterIn ferShape2.txt | 第二次InferShape处理之后的图结构 | - |
| ge_proto_xxxx_BeforeStagePa rtition.txt | Stage切分前的图 | - |
| ge_proto_xxxx_AfterStagePart ition.txt | Stage切分后的图 | - |
| ge_proto_xxxx_AfterEnginePl acer.txt | 引擎选择完成后的图 | - |
| ge_proto_xxxx_Before_DSP.txt | 动静模型拆分前的图 | - |
| ge_proto_xxxx_After_DSP.txt | 动静模型拆分后的图 | - |
| ge_proto_xxxx_AfterDynamic ShapePartition.txt | 动态shape图拆分之后的图结构 | - |
| ge_proto_xxxx_MergedComputeGraphAfterCompositeEngi nePartition.txt | 经历对立子图拆分与子图优化处理之后的合并图结构 | - |
| ge_proto_xxxx_partition0_rank0_inputNodeGraph_AtomicE nginePartitioning.txt | 原子引擎规则图拆分后，输入节点子图的图结构 | - |
| ge_proto_xxxx_partition0_rank1_new_sub_graph1_AtomicE nginePartitioning.txt | 原子引擎规则图拆分后，子图1的图结构 | - |
| ge_proto_xxxx_partition0_rank2_new_sub_graph110_Atomi cEnginePartitioning.txt | 原子引擎规则图拆分后，子图110的图结构 | - |
| ge_proto_xxxx_OptimizeSubg raphPreProc.txt | 子图优化预处理出口图 | - |
| ge_proto_xxxx_DNN_VM_RTS_OptimizeSubGraphBefore.txt | - | - |
| ge_proto_xxxx_DNN_VM_RTS_OptimizeSubGraphAfter.txt | - | - |
| ge_proto_xxxx_AIcoreEngine_OptimizeSubGraphBefore.txt | AI Core子图优化入口图 | - |
| ge_proto_xxxx_OptimizeSubG raphBefore.txt | 子图优化操作前的子图结构，每张子图都有一份，同名不同序号，总个数根据子图个数确定 | - |
| ge_proto_xxxx_OptimizeSubG raphAfter.txt | 子图优化操作后的子图结构，每张子图都有一份，同名不同序号，总个数根据子图个数确定 | - |
| ge_proto_xxxx_partition0_rank1_new_sub_graph1_lxfusion_input.txt | ATC场景和AOE baseline场景的sgat输入图 | - |
| ge_proto_xxxx_partition0_rank1_new_sub_graph1_after_re build.txt | AOE sgat内部流程UB融合图 | - |
| ge_proto_xxxx_AIcoreEngine_OptimizeSubGraphAfter.txt | AI Core子图优化出口图 | - |
| ge_proto_xxxx_OptimizeSubg raphPostProc.txt | 子图优化后处理出口图 | - |
| ge_proto_xxxx_mergedComp uteGraph.txt | 图合并之后的图结构，与上图相同 | - |
| ge_proto_xxxx_MergedComputeGraphAfterAtomicEngineP artition.txt | 经历对立原子引擎拆分与子图优化处理之后的合并图结构 | - |
| ge_proto_xxxx_PreRunAfterO ptimizeSubgraph.txt | 子图优化处理之后的图结构 | 白名单 |
| ge_proto_xxxx_OptimizeWhol eGraphaicpu_tf_optimizer.txt | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| ge_proto_xxxx_OptimizeWholeGraphaicpu_ascend_optimiz er.txt | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| ge_proto_xxxx_OptimizeWholeGraphdvpp_graph_optimizer.txt | 整图优化DVPP优化后出口图 | - |
| ge_proto_xxxx_OptimizeWholeGraphhccl_alltoallvc_fusion_optimizer.txt | HCCL原图优化阶段融合优化后的图 | - |
| ge_proto_xxxx_OptimizeWhol eGraphAIcoreEngine.txt | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| ge_proto_xxxx_OptimizeWhol eGraphDSAEngine.txt | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| ge_proto_xxxx_OptimizeWhol eGraphhccl_graph_optimizer.t xt | HCCL原图优化阶段优化的图 | - |
| ge_proto_xxxx_OptimizeWholeGraphDNN_VM_RTS_GRAPH_OPTIMIZER_STORE.txt | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| ge_proto_xxxx_OptimizeWholeGraphDNN_VM_RTS_FFTS_PLUS_GRAPH_OPTIMIZER_STO RE.txt | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| ge_proto_xxxx_OptimizeWholeGraphDNN_VM_HOST_CPU_OPTIMIZER.txt | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| ge_proto_xxxx_OptimizeWholeGraphge_local_graph_optimi zer.txt | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| ge_proto_xxxx_OptimizeWhol eGraphffts_plus.txt | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| ge_proto_xxxx_PreRunAfterO ptimizeWholeGraph.txt | 经过各算子信息库优化处理 （OptimizeWholeGraph接口调用）之后的图结构 | - |
| ge_proto_xxxx_PreRunAfterO ptimize2.txt | 所有图优化2阶段处理之后的图结构 | - |
| ge_proto_xxxx_PreRunAfterO ptimizeGraphBeforeBuild.txt | 模型编译入口图 | 白名单 |
| ge_proto_xxxx_BeforeHandle MemConflict.txt | 处理内存冲突之前的图 | - |
| ge_proto_xxxx_AfterHandleM emConfilct.txt | 处理内存冲突之后的图 | - |
| ge_proto_xxxx_BeforeHandle MemoryLayoutConflict.txt | 解决内存排布冲突入口图 | - |
| ge_proto_xxxx_PreRunAfterM emConfilctProc.txt | 解决内存读写冲突出口图 | - |
| ge_proto_xxxx_partition0_rank0_inputNodeGraph_SecondP artitioning.txt | 二拆操作后，输入节点子图的图结构 | - |
| ge_proto_xxxx_partition0_rank1_new_sub_graph1_SecondP artitioning.txt | 二拆操作后，子图1的图结构 | - |
| ge_proto_xxxx_partition0_rank2_new_sub_graph110_Secon dPartitioning.txt | 二拆操作后，子图110的图结构 | - |
| ge_proto_xxxx_BeforeUnfoldS ubgraphs.txt | 动态shape图展开之前的图 | - |
| ge_proto_xxxx_AfterUnfoldSu bgraphs.txt | 动态shape图展开之后的图 | - |
| ge_proto_xxxx_RunCustomPa ss_BeforeAssignLogicStream*. txt | 用户自定义流分配Pass处理之前的图，* 代表具体Pass名称 | 白名单 |
| ge_proto_xxxx_RunCustomPa ss_AfterAssignLogicStream*.t xt | 用户自定义流分配Pass处理之后的图，* 代表具体Pass名称 | 白名单 |
| ge_proto_xxxx_AfterAssignRe source.txt | 流分配、内存分配、GenTask之后的图 | - |
| ge_proto_xxxx_Build.txt | 模型编译出口图 | 白名单 |
| ge_proto_xxxx_PreRunAfterBu ild.txt | 与上图相同 | - |
| ge_proto_xxxx_BeforeAttrsCo mpress.txt | 离线模型压缩前的图 | - |
| ge_proto_xxxx_AfterAttrsCom press.txt | 离线模型压缩后的图 | - |
| ge_proto_xxxx_BeforeAttrsDe compress.txt | 离线模型解压前的图 | - |
| ge_proto_xxxx_AfterAttrsDec ompress.txt | 离线模型解压后的图 | - |
| ge_proto_xxxx_ComputeGrap hBeforeLowering.txt | lowering前的计算图 | 白名单 |
| ge_proto_xxxx_Before_MultiStream_LoweringFirstLastEven tSync.txt | 多流插入Event之前的执行图 | - |
| ge_proto_xxxx_ExeGraphBefo reOptimize.txt | 执行图优化前的执行图 | 白名单 |
| ge_proto_xxxx_AfterZeroCopy .txt | 零拷贝优化之后的执行图 | - |
| ge_proto_xxxx_AfterCEM.txt | CEM优化之后的执行图 | - |
| ge_proto_xxxx_AfterCopyFlow Launch.txt | 随路拷贝优化后的执行图 | - |
| ge_proto_xxxx_TrustOutTenso rAfter.txt | TrustOutTensor优化之后的执行图 | - |
| ge_proto_xxxx_AfterAicpuFus eHostInputs.txt | AicpuFuseHostInputs优化之后的图 | - |
| ge_proto_xxxx_ExecuteGraph AfterSplit.txt | 动态shape最终的执行图 | 白名单 |

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.3 DUMP_GRAPH_FORMAT

功能描述

控制需要生成的dump文件类型。

支持的取值包括：

-  onnx：基于ONNX的模型描述结构，可以使用Netron等可视化软件打开，生成文件名为ge_onnx*.pbtxt。

-  ge_proto：protobuf格式存储的文本文件，生成文件名为ge_proto*.txt。

-  readable：类似Dynamo fx图风格的高可读性文本文件，生成文件名为 ge_readable*.txt。文件内容解析请参见readable文件解析。

使用方式：

配置按照“|”分隔的字符串，类型全部为小写，支持组合配置，例如“ge_proto| onnx|readable”，表示dump全量类型的文件；也支持单独配置，例如 “ge_proto”，表示只dump ge_proto类型的文件ge_proto*.txt。

DUMP_GRAPH_FORMAT环境变量只有在DUMP_GE_GRAPH开启时才生效，默认为 “ge_proto|onnx”。

配置示例

export DUMP_GRAPH_FORMAT="ge_proto|onnx"

使用约束

-  如果此环境变量设置了其他非法值，可能会导致未定义的行为发生。

-  如果开启了采集算子dump数据功能，可以参考《图模式开发指南》>“接口参考 > GE图引擎接口 > 图基础数据结构和接口 > options参数说明 > ge.exec.enableDump”参数，

即使DUMP_GRAPH_FORMAT环境变量取值不包括“ge_proto”，最终都会 dump子图ge_proto_xxxx_Build.txt。

readable 文件解析

如下为一个完整的ge_readable*.txt文件：

```
graph("MakeTransformerSubGraph"):
  %input_0 : [#users=1] = Node[type=Data] (attrs = {index: 0})
  %input_1 : [#users=1] = Node[type=Data] (attrs = {index: 1})
  %input_2 : [#users=1] = Node[type=Data] (attrs = {index: 2})
  %Const_0 : [#users=1] = Node[type=Const] (attrs = {value: [-1 7168]})
  %Reshape_1 : [#users=1] = Node[type=Reshape] (inputs = (%input_0, %Const_0), attrs = {axis: 0,
num_axes: -1})
  %Cast_2 : [#users=1] = Node[type=Cast] (inputs = (%Reshape_1), attrs = {dst_type: 0})
  %Cast_3 : [#users=1] = Node[type=Cast] (inputs = (%input_1), attrs = {dst_type: 0})
  %Const_4 : [#users=1] = Node[type=Const] (attrs = {value: [1 0]})
%Transpose_5 : [#users=1] = Node[type=Transpose] (inputs = (%Cast_3, %Const_4))
  %MatMul_6 : [#users=1] = Node[type=MatMul] (inputs = (%Cast_2, %Transpose_5), attrs =
{transpose_x1: false, transpose_x2: false})
  %Sigmoid_7 : [#users=1] = Node[type=Sigmoid] (inputs = (%MatMul_6))
  %Const_8 : [#users=1] = Node[type=Const] (attrs = {value: [-1 256]})
  %Reshape_9 : [#users=1] = Node[type=Reshape] (inputs = (%Sigmoid_7, %Const_8), attrs = {axis: 0,
num_axes: -1})
  %Unsqueeze_10 : [#users=1] = Node[type=Unsqueeze] (inputs = (%input_2), attrs = {axes: {0}})
  %Cast_11 : [#users=1] = Node[type=Cast] (inputs = (%Unsqueeze_10), attrs = {dst_type: 0})
  %Add_12 : [#users=1] = Node[type=Add] (inputs = (%Reshape_9, %Cast_11))
  %Const_13 : [#users=1] = Node[type=Const] (attrs = {value: [2]})
  %TopKV2_14 : [#users=2] = Node[type=TopKV2] (inputs = (%Add_12, %Const_13), attrs = {sorted: true,
dim: -1, largest: true, indices_dtype: 3})
  %ret : [#users=1] = get_element[node=%TopKV2_14](0)
  %ret_1 : [#users=0] = get_element[node=%TopKV2_14](1)
  %Const_15 : [#users=1] = Node[type=Const] (attrs = {value: [-1]})
  %ReduceSum_16 : [#users=1] = Node[type=ReduceSum] (inputs = (%ret, %Const_15), attrs = {keep_dims:
false, noop_with_empty_axes: true})
  %Const_17 : [#users=1] = Node[type=Const] (attrs = {value: [4]})
  %TopKV2_18 : [#users=2] = Node[type=TopKV2] (inputs = (%ReduceSum_16, %Const_17), attrs = {sorted:
false, dim: -1, largest: true, indices_dtype: 3})
  %ret_2 : [#users=0] = get_element[node=%TopKV2_18](0)
  %ret_3 : [#users=1] = get_element[node=%TopKV2_18](1)
  %Cast_19 : [#users=1] = Node[type=Cast] (inputs = (%ret_3), attrs = {dst_type: 9})
  %ZerosLike_20 : [#users=1] = Node[type=ZerosLike] (inputs = (%ReduceSum_16))
  %Shape_21 : [#users=1] = Node[type=Shape] (inputs = (%Cast_19), attrs = {dtype: 3})
  %Const_22 : [#users=1] = Node[type=Const] (attrs = {value: [1.000000]})
  %Cast_23 : [#users=1] = Node[type=Cast] (inputs = (%Const_22), attrs = {dst_type: 0})
  %Fill_24 : [#users=1] = Node[type=Fill] (inputs = (%Shape_21, %Cast_23))
  %ScatterElements_25 : [#users=1] = Node[type=ScatterElements] (inputs = (%ZerosLike_20, %Cast_19,
%Fill_24), attrs = {axis: 0, reduction: "none"})
  %Unsqueeze_26 : [#users=1] = Node[type=Unsqueeze] (inputs = (%ScatterElements_25), attrs = {axes:
{-1}})
  %Const_27 : [#users=1] = Node[type=Const] (attrs = {value: [256 256]})
  %BroadcastTo_28 : [#users=1] = Node[type=BroadcastTo] (inputs = (%Unsqueeze_26, %Const_27))
  %Identity_29 : [#users=1] = Node[type=Identity] (inputs = (%BroadcastTo_28))
  %Const_30 : [#users=1] = Node[type=Const] (attrs = {value: [256 256]})
  %Reshape_31 : [#users=1] = Node[type=Reshape] (inputs = (%Identity_29, %Const_30), attrs = {axis: 0,
num_axes: -1})
  %Cast_32 : [#users=1] = Node[type=Cast] (inputs = (%Reshape_31), attrs = {dst_type: 12})
  %LogicalNot_33 : [#users=1] = Node[type=LogicalNot] (inputs = (%Cast_32))
  %Const_34 : [#users=1] = Node[type=Const] (attrs = {value: [0.000000]})
  %MaskedFill_35 : [#users=1] = Node[type=MaskedFill] (inputs = (%Add_12, %LogicalNot_33, %Const_34))
  %Const_36 : [#users=1] = Node[type=Const] (attrs = {value: [4]})
  %TopKV2_37 : [#users=2] = Node[type=TopKV2] (inputs = (%MaskedFill_35, %Const_36), attrs = {sorted:
false, dim: -1, largest: true, indices_dtype: 3})
  %ret_4 : [#users=0] = get_element[node=%TopKV2_37](0)
  %ret_5 : [#users=1] = get_element[node=%TopKV2_37](1)
  %Cast_38 : [#users=1] = Node[type=Cast] (inputs = (%ret_5), attrs = {dst_type: 9})
  %GatherElements_39 : [#users=1] = Node[type=GatherElements] (inputs = (%Sigmoid_7, %Cast_38), attrs
= {dim: 1})
  %Const_40 : [#users=1] = Node[type=Const] (attrs = {value: [0.000001]})
  %RealDiv_41 : [#users=1] = Node[type=RealDiv] (inputs = (%GatherElements_39, %Const_40))
  %Const_42 : [#users=1] = Node[type=Const] (attrs = {value: [2.500000]})
  %Mul_43 : [#users=1] = Node[type=Mul] (inputs = (%RealDiv_41, %Const_42))
  %Cast_44 : [#users=1] = Node[type=Cast] (inputs = (%Mul_43), attrs = {dst_type: 0})
  return (%Cast_38, %Cast_44)
```

字段解释如下：

-  图名称：graph("<图名称>")。

-  节点实例：%<节点实例名称> : [#users=<出度>] = Node[type=<节点类型>] (inputs = (%<节点输入实例1>, %<节点输入实例2>, ...), attrs = {<属性名称1>: < 属性值>, <属性名称2>: <属性值>, ...})。

– <节点实例名称>：节点实例名称。

– #users=<出度> ：节点输出个数。

– Node[type=<节点类型>]：节点对应OP算子类型，比如算子MatMul对应 Node[type=MatMul]。

– inputs = (<input节点输入实例#num>, ...) ：节点的输入节点实例，不区分可选与必选输入，如果为空则缺省。

– attrs = {<属性名称1>: <属性值>, ...}：节点对应的属性名称与属性值，不区分可选与必选属性，如果为空则缺省。

-  包含多输出的节点：%ret/ret_#cnt : [#users=<消费者个数>] = get_element[node=%<节点实例名称>](<输出index>)。

– %ret/ret_#cnt：统一用ret来表示多输出情况，按照ret、ret_1、ret_2的格式递增。

– #users=<出度>：此输出有几个消费者。

– get_element[node=%<节点实例名称>]：该输出对应的节点名称，以 get_element表示输出，通过node=%<节点实例名称>表示这是哪个节点实例的输出。

– <输出index>：输出对应的index。

-  图输出：return (%<图输出1>, %<图输出2>, ...)

表示图的输出，对应图NetOutput的输入。

3.4 DUMP_GRAPH_PATH

功能描述

指定DUMP图文件的保存路径，可配置为绝对路径或脚本执行目录的相对路径。

指定的路径支持大小写字母（a-z，A-Z）、数字（0-9）、下划线（_）、中划线 （-）、句点（.）、中文字符，执行用户需具有读、写、执行权限。

-  如果指定的路径不存在，则会自动创建相应目录。

-  如果指定的路径执行用户权限不足，则会在当前执行目录下生成DUMP图文件。

说明

1. 设置“DUMP_GRAPH_PATH”环境变量的场景下，程序会在指定路径下创建“pid_${pid}_deviceid_${deviceid}”子文件夹，存储DUMP图文件。其中${pid}为进程ID，${deviceid}为设备ID。

2. 若不设置“DUMP_GRAPH_PATH”环境变量，DUMP图文件直接存储在当前脚本执行路径，不会创建“pid_${pid}_deviceid_${deviceid}”子文件夹。

DUMP图文件存储路径优先级为：

环境变量“14.1 NPU_COLLECT_PATH” > 环境变量“DUMP_GRAPH_PATH” > 环境变量“ASCEND_WORK_PATH” > 默认存储路径（当前脚本执行路径）。

配置示例

export DUMP_GRAPH_PATH=/home/dumpgraph

则DUMP图文件存储在/home/dumpgraph/pid_${pid}_deviceid_${deviceid}路径下， 例如/home/dumpgraph/pid_53343_deviceid_0。

使用约束

此环境变量需要配合DUMP_GE_GRAPH使用，即开启DUMP_GE_GRAPH的场景下， 可通过DUMP_GRAPH_PATH指定DUMP图文件的存储路径。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.5 OP_NO_REUSE_MEM

功能描述

计算图在昇腾平台编译的过程中默认采用内存复用形式，在问题定位场景中，如果开发者怀疑是内存复用错误导致计算结果异常，可通过此环境变量指定为某算子单独分配内存。

该环境变量可配置为网络节点的名称或者算子的类型（可混合配置），支持一个或多个的配置，配置多个节点时，中间通过英文逗号隔开。

配置示例

-  基于节点名称配置

节点名称需要配置为转换为CANN平台网络后的节点名称，节点名称可以通过设置DUMP_GE_GRAPH环境变量，然后在导出的ge_onnx_xxx_Build.pbtxt最终图中查看“name”字段获取。 export OP_NO_REUSE_MEM=gradients/logits/semantic/kernel/Regularizer/l2_regularizer_grad/Mul_1,resnet_v1_50/conv1_1/BatchNorm/AssignMovingAvg2

-  基于算子类型配置 export OP_NO_REUSE_MEM=FusedMulAddN,BatchNorm

-  混合配置 export OP_NO_REUSE_MEM=FusedMulAddN,resnet_v1_50/conv1_1/BatchNorm/AssignMovingAvg

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.6 ASCEND_ENGINE_PATH

功能描述

单算子json文件转换成离线模型场景，如果希望模型转换时只使用TBE算子（不查找AI CPU算子，找不到TBE算子则报错），则需要使用该环境变量。

设置该环境变量后，如果用户想要执行其他操作，需要删除上述环境变量：执行unset ASCEND_ENGINE_PATH命令，使其失效。

配置示例

```
export ASCEND_ENGINE_PATH=${INSTALL_DIR}/lib64/plugin/opskernel/libfe.so:${INSTALL_DIR}/lib64/
plugin/opskernel/libge_local_engine.so:${INSTALL_DIR}/lib64/plugin/opskernel/librts_engine.so
```

其中${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。以root用户安装为例，则安装后文件存储路径为：/usr/local/Ascend/cann。

使用约束

该环境变量仅适用于将算子json文件转换为离线om模型的场景。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.7 MAX_COMPILE_CORE_NUMBER

功能描述

此环境变量用于指定图编译时可用的CPU核数。

该环境变量需要配置为整数，表示图编译时开启多线程，多线程数量与配置的CPU核数相同。

取值范围：1~CPU核数，默认为1，不开启多线程；取值小于等于0时，按照默认值1处理。

建议此环境变量取值不超过当前环境的CPU核数，否则会造成性能劣化。

配置示例

export MAX_COMPILE_CORE_NUMBER=5

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.8 MULTI_THREAD_COMPILE

功能描述

此环境变量用于控制模型转换时是否使用单线程编译。

-  0：开启单线程编译

-  1：（默认值）开启多线程编译

配置示例

export MULTI_THREAD_COMPILE=1

使用约束

-  该环境变量仅适用于使用ATC工具进行模型转换，生成离线om文件的场景。

-  如果此环境变量设置了其他非法值，可能会导致未定义的行为发生。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.9 ENABLE_NETWORK_ANALYSIS_DEBUG

功能描述

TensorFlow训练场景下，计算图编译失败时默认会终止训练流程，不会继续向Device 下发剩余的图。若开发者希望图编译失败时，不终止训练流程，允许TF Adapter持续向Device下发计算图，可通过设置该环境变量实现。

说明

当前版本该环境变量取值无限制，只要环境中存在该环境变量，图编译失败时就不会终止训练流程。

配置示例

export ENABLE_NETWORK_ANALYSIS_DEBUG=1

使用约束

当前此环境变量仅支持TensorFlow训练场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

---

## 4 算子编译

4 算子编译

TE_PARALLEL_COMPILER

ASCEND_MAX_OP_CACHE_SIZE

ASCEND_REMAIN_CACHE_SIZE_RATIO

IGNORE_INFER_ERROR

4.1 TE_PARALLEL_COMPILER

功能描述

算子最大并行编译进程数，当该参数大于1时，系统将开启并行编译功能。

网络模型较大时，可通过配置此环境变量开启算子的并行编译功能。

配置示例

export TE_PARALLEL_COMPILER=8

使用约束

最大不超过CPU核数*80%/昇腾AI处理器个数，取值范围1~32，默认值是8。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

4.2 ASCEND_MAX_OP_CACHE_SIZE

功能描述

启用算子编译缓存功能时，可通过此环境变量限制某个昇腾AI处理器下缓存文件夹的磁盘空间的大小。默认为500，单位为MB。

-  当编译缓存文件的大小超过此环境变量的设置值，且超过半小时缓存文件未被访问时，缓存文件就会老化。

-  若需要关闭编译缓存老化功能，可将环境变量 “ASCEND_MAX_OP_CACHE_SIZE”设置为“-1”，此时访问算子缓存时不会更新访问时间，算子编译缓存不会老化，磁盘空间使用默认大小500MB。

说明

算子编译时，不会因为编译缓存文件大小超过设置值而中断，所以当此环境变量的值设置过小时，会出现实际编译缓存文件大小超过此设置值的情况。

配置示例

export ASCEND_MAX_OP_CACHE_SIZE=500

使用约束

系统读取缓存磁盘空间大小配置的优先级如下：

算子编译磁盘缓存的目录下的“op_cache.ini”配置文件 > ASCEND_MAX_OP_CACHE_SIZE环境变量 > 默认值。

即若开发者同时配置了op_cache.ini文件和环境变量，则优先读取op_cache.ini文件中的配置项，若op_cache.ini文件和环境变量都未设置，则读取系统默认值：默认磁盘空间大小为500MB。

关于“op_cache.ini”配置文件的详细说明可参见op_cache.ini文件说明。

op_cache.ini 文件说明

业务开启算子编译缓存功能后，会在指定的算子编译磁盘缓存的目录下自动生成 op_cache.ini文件，开发者可通过该配置文件进行缓存磁盘空间大小的配置。若 op_cache.ini文件不存在，可在该路径下手动创建。

不同场景下指定算子编译磁盘缓存目录的方法不同，例如：

-  基于AscendCL接口开发AI应用场景下，可在“aclCompileOpt”接口中通过编译选项ACL_OP_COMPILER_CACHE_DIR设置。

-  Ascend Graph构图场景下，可通过配置参数“ge.op_compiler_cache_dir”设置。

-  ATC模型转换场景下，可通过参数“--op_compiler_cache_dir”设置。

-  PyTorch框架场景下，可通过环境变量“ACL_OP_COMPILER_CACHE_DIR”设置，关于“ACL_OP_COMPILER_CACHE_DIR”的介绍可参见《Ascend Extension for PyTorch 环境变量参考》。

-  TensorFlow框架场景下，可通过配置参数“op_compiler_cache_dir”设置。

TF Adapter配置参数“op_compiler_cache_dir”的详细说明可参见：

– 《TensorFlow 1.15模型迁移指南》中的TF Adapter 1.x接口参考 > session 配置 > session配置参数说明。

– 《TensorFlow 2.6.5模型迁移指南》中的TF Adapter 2.x接口参考 > npu.global_options > 配置参数说明。

说明

以上列举场景仅为示例，若无法覆盖您所使用的场景，请查看对应场景的用户手册。

在“op_cache.ini”文件中，增加如下信息：

```
#配置文件格式，必须包含，自动生成的文件中默认包括如下信息，手动创建时，需要输入
[op_compiler_cache]
#限制某个昇腾AI处理器下缓存文件的磁盘空间的大小，整数，单位为MB
max_op_cache_size=500
#当磁盘空间不足时，设置需要保留的缓存文件比例，取值范围：[1,100]，单位为百分比；例如80表示磁盘空间
不足时，会保留80%的缓存空间中的文件，其余删除
remain_cache_size_ratio=80
```

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

4.3 ASCEND_REMAIN_CACHE_SIZE_RATIO

功能描述

启用算子编译缓存功能时，当编译缓存空间大小达到ASCEND_MAX_OP_CACHE_SIZE 而需要删除旧的kernel文件时，系统需要保留缓存的空间大小比例，默认为50，单位为百分比。

配置示例

export ASCEND_REMAIN_CACHE_SIZE_RATIO=50

使用约束

系统读取保留缓存空间大小比例配置的优先级如下：

算子编译磁盘缓存的目录下的“op_cache.ini”配置文件 > ASCEND_REMAIN_CACHE_SIZE_RATIO环境变量 > 默认值

即若开发者同时配置了op_cache.ini文件和环境变量，则优先读取op_cache.ini文件中的配置项，若op_cache.ini文件和环境变量都未设置，则读取系统默认值：默认保留缓存空间的50%。

关于“op_cache.ini”配置文件的说明可参见op_cache.ini文件说明。

op_cache.ini 文件说明

业务开启算子编译缓存功能后，会在指定的算子编译磁盘缓存的目录下自动生成 op_cache.ini文件，开发者可通过该配置文件进行缓存磁盘空间大小的配置。若 op_cache.ini文件不存在，可在该路径下手动创建。

不同场景下指定算子编译磁盘缓存目录的方法不同，例如：

-  基于AscendCL接口开发AI应用场景下，可在“aclCompileOpt”接口中通过编译选项ACL_OP_COMPILER_CACHE_DIR设置。

-  Ascend Graph构图场景下，可通过配置参数“ge.op_compiler_cache_dir”设置。

-  ATC模型转换场景下，可通过参数“--op_compiler_cache_dir”设置。

-  PyTorch框架场景下，可通过环境变量“ACL_OP_COMPILER_CACHE_DIR”设置，关于“ACL_OP_COMPILER_CACHE_DIR”的介绍可参见《Ascend Extension for PyTorch 环境变量参考》。

-  TensorFlow框架场景下，可通过配置参数“op_compiler_cache_dir”设置。

TF Adapter配置参数“op_compiler_cache_dir”的详细说明可参见：

– 《TensorFlow 1.15模型迁移指南》中的TF Adapter 1.x接口参考 > session 配置 > session配置参数说明。

– 《TensorFlow 2.6.5模型迁移指南》中的TF Adapter 2.x接口参考 > npu.global_options > 配置参数说明。

说明

以上列举场景仅为示例，若无法覆盖您所使用的场景，请查看对应场景的用户手册。

在“op_cache.ini”文件中，增加如下信息：

```
#配置文件格式，必须包含，自动生成的文件中默认包括如下信息，手动创建时，需要输入
[op_compiler_cache]
#限制某个昇腾AI处理器下缓存文件的磁盘空间的大小，整数，单位为MB
max_op_cache_size=500
#当磁盘空间不足时，设置需要保留的缓存文件比例，取值范围：[1,100]，单位为百分比；例如80表示磁盘空间
不足时，会保留80%的缓存空间中的文件，其余删除
remain_cache_size_ratio=80
```

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

4.4 IGNORE_INFER_ERROR

功能描述

该环境变量为试验特性，后续版本可能会存在变更。

算子入图时，跳过算子原型交付件校验的开关。交付件包括shape推导等算子入图适配函数的实现。

-  非空：算子入图交付件缺失场景下，算子编译时跳过校验报错，快速恢复用例。

-  不配置：（默认值）算子入图交付件缺失时，算子编译报错。

配置示例

如下示例中的取值“1”仅为参考样例，可以设置为其他非空字符串。

export IGNORE_INFER_ERROR=1

使用约束

该环境变量不推荐使用，仅用于用户自定义算子入图交付件缺失且编译报错时，希望快速恢复用例的场景。

如果自定义算子入图交付件缺失（比如缺少InferDataType实现），有可能导致编译失败或者精度问题，建议参考《Ascend C算子开发指南》手册的“编程指南 > 附录 > 算子入图（GE图）开发”章节进行补齐。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

---

## 5 资源配置

5 资源配置

ASCEND_DEVICE_ID

ASCEND_RT_VISIBLE_DEVICES

AUTO_USE_UC_MEMORY

RESOURCE_CONFIG_PATH

5.1 ASCEND_DEVICE_ID

功能描述

指定当前进程所用的昇腾AI处理器的逻辑ID。

取值范围[0,N-1]，默认为0。其中N为当前物理机/虚拟机/容器内的设备总数。

该环境变量使用场景：

TensorFlow框架网络在昇腾平台执行训练或在线推理的场景。

推理场景下使用AOE工具进行调优的场景。

训练场景下使用AOE工具进行调优的场景。

配置示例

export ASCEND_DEVICE_ID=0

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 200I/500 A2 推理产品

Atlas 推理系列产品

Atlas 训练系列产品

5.2 ASCEND_RT_VISIBLE_DEVICES

功能描述

指定哪些Device对当前进程可见，支持一次指定一个或多个Device ID。通过该环境变量，可实现不修改应用程序即可调整所用Device的功能。

其中Device ID为昇腾AI处理器的逻辑ID，例如可用Device数量为8，Device ID分别为：0、1、2、3、4、5、6、7，使用场景说明如下：

-  设置“export ASCEND_RT_VISIBLE_DEVICES=1”，则表示当前进程仅可使用 Device ID为1的Device，获取到的Device数量为1，此时Device的索引值为0，后续在指定Device计算设备时，需使用该索引值。

-  设置“export ASCEND_RT_VISIBLE_DEVICES=1,2,3”，则表示当前进程仅可使用 Device ID为1、2、3的三个Device，获取到的Device数量为3，此时各Device的索引值分别为0、1、2，后续在指定Device计算设备时，需使用该索引值。

多个Device ID之间以英文逗号分隔，不能包含其它字符或无效的Device ID，若包含其它字符或无效的Device ID，则只读取其它字符或无效Device ID之前的Device ID。例如，若设置“export ASCEND_RT_VISIBLE_DEVICES=1, 2,3”环境变量设置命令中，2前面有一个空格，则这时只读取空格之前的Device ID，也就是1；若设置“export ASCEND_RT_VISIBLE_DEVICES=1,3,8”环境变量设置命令中，8是无效的Device ID，则这时只读取8之前的Device ID，也就是1和3。

须知

- 该环境变量为试用环境变量，后续版本可能存在变更，不支持应用于商用产品中。

- 仅支持指定的Device ID按照升序配置。

- 不支持使用DCMI接口时使用该环境变量。DCMI接口说明请参见《DCMI API参考》。

- 不支持使用HCCN Tool接口时使用该环境变量。HCCN Tool接口说明请参见 《HCCN Tool 接口参考》。

- 不支持使用Profiling功能时使用该环境变量。

该环境变量使用场景：

离线推理程序执行场景。

TensorFlow/PyTorch等框架网络在昇腾平台执行训练或在线推理的场景。

配置示例

-  指定一个Device ID： export ASCEND_RT_VISIBLE_DEVICES=1

-  指定多个Device ID： export ASCEND_RT_VISIBLE_DEVICES=1,2,3

使用约束

针对TensorFlow框架网络在昇腾平台执行训练或在线推理的场景， ASCEND_RT_VISIBLE_DEVICES环境变量的优先级高于ASCEND_DEVICE_ID。若同时使用两个环境变量，ASCEND_DEVICE_ID环境变量只能设置为 ASCEND_RT_VISIBLE_DEVICES环境变量中的Device索引值，否则会导致训练或推理应用程序运行异常。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 200I/500 A2 推理产品

Atlas 推理系列产品

Atlas 训练系列产品

5.3 AUTO_USE_UC_MEMORY

功能描述

控制系统是否允许算子搬移数据不经过L2 Cache的功能。

取值为：

-  0或其他值：否，表示所有算子搬移数据都必须经过L2 Cache。

-  1：是，表示允许算子搬移数据可以不经过L2 Cache，具体是否经过L2 Cache， 由算子kernel代码中的逻辑决定。默认值为1。

配置为1后，部分算子性能可得到提升，但可能存在AI Core Error风险。

须知

本环境变量为试验特性，后续版本可能会存在变更，不支持应用于商用产品中。

配置示例

export AUTO_USE_UC_MEMORY=0

使用约束

在调用aclInit接口初始化时，会触发读取该环境变量。

支持的型号

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

5.4 RESOURCE_CONFIG_PATH

功能描述

用于设置配置异构资源描述信息文件的存储路径。

异构资源描述信息文件是json文件，包含单节点以及集群的描述信息，配置示例以及字段含义可参见《DataFlow开发指南 (C++)》手册中的“附录 > numa_config.json配置”章节。

配置示例

export RESOURCE_CONFIG_PATH=/home/test/numa_config.json

使用约束

无

支持的型号

Atlas A2 训练系列产品/Atlas A2 推理系列产品

---

## 6 算子执行

6 算子执行

ACLNN_CACHE_LIMIT

6.1 ACLNN_CACHE_LIMIT

功能描述

此环境变量用于配置aclnn API在Host侧缓存的算子信息条目个数。缓存的算子信息包含workspace大小、算子计算的执行器、Tiling信息等。

单位：个，取值范围：[1,10000000]，默认值为10000。

一般不建议设置ACLNN_CACHE_LIMIT环境变量，保持默认值即可。针对动态shape 场景，若算子的shape范围较大，开发者可结合业务需求适当增加此环境变量取值，以增加算子缓存条目，从而提升调度性能。但需要注意，增加算子信息缓存条目会增加 Host内存开销，具体请参见使用约束。

配置示例

export ACLNN_CACHE_LIMIT=10000

使用约束

-  单算子的缓存按线程管理，线程之间使用不同的缓存，互不影响。 ACLNN_CACHE_LIMIT配置的是每个线程的算子缓存条目个数。因此线程越多， 算子缓存条目越多。

每个算子缓存条目大约占2KB左右的Host内存，单算子cache的总内存占用大小为：ACLNN_CACHE_LIMIT * 线程数 * 2KB。

以10个线程，ACLNN_CACHE_LIMIT=100000为例，这种情况下单算子cache的总内存占用为：10*100000*2KB=2GB。

-  融合算子（大kernel算子）的缓存在进程级单独的内存池管理，单条cache占约 20KB左右的Host内存，融合算子cache的总内存占用是：ACLNN_CACHE_LIMIT * 20KB。

-  使用者应结合Host的内存总大小、线程数以及每一个算子缓存条目的大小合理地设置ACLNN_CACHE_LIMIT，设置过大可能导致Host内存占用过多，造成调度性能下降。

支持的型号

Atlas 推理系列产品

Atlas 训练系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

---

## 7 图执行

7 图执行

ENABLE_DYNAMIC_SHAPE_MULTI_STREAM

MAX_RUNTIME_CORE_NUMBER

7.1 ENABLE_DYNAMIC_SHAPE_MULTI_STREAM

功能描述

计算图执行时，开启多流并发执行功能在一定场景下可提升网络性能。当前多流并发执行功能默认关闭，动态shape图模式场景下，若开发者想开启多流并发执行功能，可通过此环境变量开启。

-  0：关闭多流并发执行功能，默认值。

-  1：开启多流并发执行功能。

配置示例

多流并发执行功能默认关闭，如果需要开启，请设置此环境变量的值为“1”。

export ENABLE_DYNAMIC_SHAPE_MULTI_STREAM=1

使用约束

当动态shape图里存在静态子图，图编译config中single stream的配置优先级高于 ENABLE_DYNAMIC_SHAPE_MULTI_STREAM环境变量。

换言之，若PyTorch图模式（TorchAir）的config开启了单流执行，同时使能了多流执行的环境变量，以前者为准，图模式配置示例如下：

config.ge_config.enable_single_stream = True

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

7.2 MAX_RUNTIME_CORE_NUMBER

功能描述

训练与在线推理场景下，针对动态shape图模式执行的网络，可通过设置此环境变量开启图执行器（Host侧）的多线程任务调度。

该环境变量需要配置为整数，当取值大于等于2时，表示Host侧图执行调度任务开启多线程，多线程数量与此环境变量取值相同。

若使用该环境变量，建议配置为3，以获得较优性能。

配置示例

export MAX_RUNTIME_CORE_NUMBER=3

使用约束

1. 此环境变量仅用于图模式场景。

2. 配置此环境变量时，Host侧可用于执行的CPU核数需要大于等于2。

3. 图执行时，需要在执行第一次迭代前将Host进程绑定到指定的CPU核上，以获得更优性能。

下面给出PyTorch图模式场景下的绑核示例，假设Host侧共有192个CPU核，8个进程，每个进程绑定24个CPU核，代码片段如下：

```
import psutil
# 绑核
cpu_ids_array = [range(i*24, (i+1)*24) for i in range(0,8)]
rank_os_par_array = [f"kernel_bond_rank{i}" for i in range(0,8)]
rank_no = int(torch.distributed.get_rank())
kernel_bond_os_par = int(os.getenv(rank_os_par_array[rank_no], "0"))
if kernel_bond_os_par == 0:
   logging.info(f"rank{rank_no} is about to bound cpu kernels")
   pid = os.getpid()
   process = psutil.Process(pid)
   process.cpu_affinity(cpu_ids_array[rank_no])
   os.environ[rank_os_par_array[rank_no]] = str(kernel_bond_os_par + 1)
```

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 推理系列产品

Atlas 训练系列产品

---

## 8 TF Adapter

8 TF Adapter

JOB_ID

ENABLE_FORCE_V2_CONTROL

ENABLE_HF32_EXECUTION

NPU_DEBUG

NPU_DUMP_GRAPH

NPU_ENABLE_PERF

NPU_LOOP_SIZE

STEP_NOW

TOTAL_STEP

LOSS_NOW

TARGET_LOSS

RANK_TABLE_FILE

RANK_ID

RANK_SIZE

CM_CHIEF_IP

CM_CHIEF_PORT

CM_CHIEF_DEVICE

CM_WORKER_SIZE

CM_WORKER_IP

8.1 JOB_ID

功能描述

TensorFlow训练与在线推理场景下，可通过此环境变量自定义任务ID。

建议配置的字符串中仅包含大小写字母、数字、中划线或下划线，不建议使用以0开头的纯数字作为JOB_ID。

配置示例

export JOB_ID=10087

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 训练系列产品

8.2 ENABLE_FORCE_V2_CONTROL

功能描述

TensorFlow 1.15训练场景下，如果输入是动态shape，由于tf.case/tf.cond/tf.while_loop这些API对应TensorFlow V1版本的控制流算子（例如Switch、Merge、 Enter、LoopCond、NextIteration、Exit、ControlTrigger等）不支持动态shape，仅 TensorFlow V2版本的控制流算子（例如If、Case、While、For、PartitionedCall等） 支持动态shape，因此，如果用户的训练脚本中使用了这些API，需要将V1版本的控制流算子转换为V2版本，用于支持动态shape功能。另外，如果网络中的分支结构较多，采用V1版本的控制流算子可能导致流数超限，此时也需要将V1版本的控制流算子转换成V2版本算子解决。

此环境变量设置为“1”时，代表开启V1版本的控制流算子转换成V2版本算子的功能，设置为其他值时不会开启此功能。

配置示例

export ENABLE_FORCE_V2_CONTROL=1

使用约束

-  该环境变量仅适用于TensorFlow 1.15训练场景。

-  使用该环境变量，可能会出现V1版本控制流算子到V2版本控制流算子转换失败的情况，例如网络脚本中带ref控制算子的场景。

为避免V1到V2控制流算子转换失败，建议通过修改网络脚本的方式，实现V1版本控制流算子到V2版本控制流算子的转换。

```
在import tensorflow as tf后增加如下两条指令：
tf.enable_control_flow_v2()
tf.enable_resource_variables()
```

-  此环境变量不支持通过底层ops调用控制类算子场景的转换，例如 tf.raw_ops.Merge 、tf.raw_ops.Switch，请手工修改网络脚本。

-  使用该环境变量将V1版本控制流算子转换到V2版本控制流算子后，可能存在性能下降的情况。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 训练系列产品

8.3 ENABLE_HF32_EXECUTION

功能描述

针对TensorFlow 1.15网络，是否启用HF32自动代替FP32数据类型的功能，当前版本此环境变量仅针对Conv类算子与Matmul类算子生效。

-  "1"：启用FP32数据类型自动转换为HF32数据类型的功能。

-  "0"：关闭FP32数据类型自动转换为HF32数据类型的功能。

-  若不配置此环境变量，针对Conv类算子，默认使能FP32转换为HF32，针对 Matmul类算子，默认不使能FP32转换为HF32。

HF32是昇腾推出的专门用于算子内部计算的单精度浮点类型，与其他常用数据类型的比较如下图所示。可见，HF32与FP32支持相同的数值范围，但尾数位精度（11位）却接近FP16（10位）。通过降低精度让HF32单精度数据类型代替原有的FP32单精度数据类型，可大大降低数据所占空间大小，实现性能的提升。

图8-1 HF32 与其他数据类型比较

配置示例

export ENABLE_HF32_EXECUTION=1

使用约束

-  该环境变量仅适用于TensorFlow 1.15网络在昇腾平台执行训练或在线推理的场景。

-  针对同一个算子，如果通过参数op_precision_mode配置了 enable_float_32_execution或enable_hi_float_32_execution（当前版本暂不支持此配置），则不能再与此环境变量同时使用，若同时使用，优先级如下：

op_precision_mode(ByNodeName，按节点名称设置精度模式) > ENABLE_HF32_EXECUTION > op_precision_mode(ByOpType，按算子类型设置精度模式)

-  启用FP32数据类型自动转换为HF32数据类型的功能时，需要确保算子输入或者输出类型为float32。在线推理场景下，由于TF Adapter精度模式配置参数 “precision_mode”与“precision_mode_v2”的默认值分别为“force_fp16”与 “fp16”，即网络模型中的算子如果既支持float16又支持float32数据类型，会强制使用float16，这种场景下环境变量“ENABLE_HF32_EXECUTION”无法生效， 所以建议修改精度配置参数“precision_mode”与“precision_mode_v2”的值分别为“must_keep_origin_dtype”与“origin”。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

8.4 NPU_DEBUG

功能描述

TensorFlow 2.6.5训练与在线推理场景下，用于开启TF Adapter的Debug级别执行日志。

-  "1"或"true"：开启Debug级别执行日志

-  "0"或"false"：关闭Debug级别执行日志

配置示例

export NPU_DEBUG=1

使用约束

-  该变量需要在import npu_device前设置。

-  该环境变量仅适用于TensorFlow 2.6.5网络在昇腾平台执行训练或在线推理的场景。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 训练系列产品

8.5 NPU_DUMP_GRAPH

功能描述

TensorFlow 2.6.5训练与在线推理场景下，用于开启TF Adapter图Dump功能。

-  "1"或"true"：开启图Dump功能

-  "0"或"false"：关闭图Dump功能

配置示例

export NPU_DUMP_GRAPH=1

使用约束

-  该环境变量需要在import npu_device前设置。

-  该环境变量仅适用于TensorFlow 2.6.5网络在昇腾平台执行训练或在线推理的场景。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 训练系列产品

8.6 NPU_ENABLE_PERF

功能描述

TensorFlow 2.6.5训练与在线推理场景下，用于开启TF Adapter图耗时打印功能。

-  "1"或"true"：开启图耗时打印功能

-  "0"或"false"：关闭图耗时打印功能

开启TF Adapter图耗时打印功能后，开发者可搜索日志中的“Graph engine run”与 “cost”关键字查询相关耗时，例如：

Graph engine run 1 times for graph 0 cost 11257 ms

配置示例

export NPU_ENABLE_PERF=1

使用约束

-  该环境变量仅在开启TF Adapter的Debug级别日志的前提下才会生效，即环境变量NPU_DEBUG取值为"1"或"true"，开启方法如下： export NPU_DEBUG=1

-  该环境变量需要在import npu_device前设置。

-  该环境变量仅适用于TensorFlow 2.6.5网络在昇腾平台执行训练或在线推理的场景。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 训练系列产品

8.7 NPU_LOOP_SIZE

功能描述

TensorFlow 2.6.5训练与在线推理场景下，用于设置NPU上循环下沉的次数。

配置示例

export NPU_LOOP_SIZE=32

使用约束

-  该变量需要在import npu_device前设置。

-  该环境变量仅适用于TensorFlow 2.6.5网络在昇腾平台执行训练或在线推理的场景。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 训练系列产品

8.8 STEP_NOW

功能描述

TensorFlow 1.15训练场景下，若通过“experimental_accelerate_train_mode”参数或者“accelerate_train_mode”参数触发了训练加速功能，可通过此环境变量设置 NPU上当前的执行步数。

-  若训练脚本中使用session配置，关于该环境变量使用场景的详细介绍可参见 《TensorFlow 1.15模型迁移指南》中“TF Adapter 1.x接口参考 > session配置 > session配置参数说明”中的“experimental_accelerate_train_mode”参数的介绍。

-  若训练脚本中使用NPURunConfig配置，关于该环境变量使用场景的详细介绍可参见《TensorFlow 1.15模型迁移指南》中“TF Adapter 1.x接口参考 > npu_bridge.estimator.npu.npu_config > ExperimentalConfig构造函数”中的 “accelerate_train_mode”参数的介绍。

该环境变量取值为int类型，无默认值。

配置示例

export STEP_NOW=100

使用约束

该环境变量仅适用于TensorFlow 1.15网络在昇腾平台执行训练的场景。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 训练系列产品

8.9 TOTAL_STEP

功能描述

TensorFlow 1.15训练场景下，若通过“experimental_accelerate_train_mode”参数或者“accelerate_train_mode”参数触发了训练加速功能，可通过此环境变量设置 NPU上总的训练步数。

-  若训练脚本中使用session配置，关于该环境变量使用场景的详细介绍可参见 《TensorFlow 1.15模型迁移指南》中“TF Adapter 1.x接口参考 > session配置 > session配置参数说明”中的“experimental_accelerate_train_mode”参数的介绍。

-  若训练脚本中使用NPURunConfig配置，关于该环境变量使用场景的详细介绍可参见《TensorFlow 1.15模型迁移指南》中“TF Adapter 1.x接口参考 > npu_bridge.estimator.npu.npu_config > ExperimentalConfig构造函数”中的 “accelerate_train_mode”参数的介绍。

该环境变量取值为int类型，无默认值。

配置示例

export TOTAL_STEP=10000

使用约束

该环境变量仅适用于TensorFlow 1.15网络在昇腾平台执行训练的场景。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 训练系列产品

8.10 LOSS_NOW

功能描述

TensorFlow 1.15训练场景下，若通过“experimental_accelerate_train_mode”参数或者“accelerate_train_mode”参数触发了训练加速功能，可通过此环境变量设置 NPU上当前迭代的loss值。

-  若训练脚本中使用session配置，关于该环境变量使用场景的详细介绍可参见 《TensorFlow 1.15模型迁移指南》中“TF Adapter 1.x接口参考 > session配置 > session配置参数说明”中的“experimental_accelerate_train_mode”参数的介绍。

-  若训练脚本中使用NPURunConfig配置，关于该环境变量使用场景的详细介绍可参见《TensorFlow 1.15模型迁移指南》中“TF Adapter 1.x接口参考 > npu_bridge.estimator.npu.npu_config > ExperimentalConfig构造函数”中的 “accelerate_train_mode”参数的介绍。

该环境变量取值为浮点类型，无默认值。

配置示例

export LOSS_NOW=7.0

使用约束

该环境变量仅适用于TensorFlow 1.15网络在昇腾平台执行训练的场景。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 训练系列产品

8.11 TARGET_LOSS

功能描述

TensorFlow 1.15训练场景下，若通过“experimental_accelerate_train_mode”参数或者“accelerate_train_mode”参数触发了训练加速功能，可通过此环境变量设置 NPU上的目标训练loss值。

-  若训练脚本中使用session配置，关于该环境变量使用场景的详细介绍可参见 《TensorFlow 1.15模型迁移指南》中“TF Adapter 1.x接口参考 > session配置 > session配置参数说明”中的“experimental_accelerate_train_mode”参数的介绍。

-  若训练脚本中使用NPURunConfig配置，关于该环境变量使用场景的详细介绍可参见《TensorFlow 1.15模型迁移指南》中“TF Adapter 1.x接口参考 > npu_bridge.estimator.npu.npu_config > ExperimentalConfig构造函数”中的 “accelerate_train_mode”参数的介绍。

该环境变量取值为浮点类型，无默认值。

配置示例

export TARGET_LOSS=3.0

使用约束

该环境变量仅适用于TensorFlow 1.15网络在昇腾平台执行训练的场景。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 训练系列产品

8.12 RANK_TABLE_FILE

功能描述

TensorFlow分布式训练或推理场景下，通过此环境变量指定参与集合通信的昇腾AI处理器的rank table资源配置文件，包含rank table文件路径和文件名。

关于rank table配置文件的说明可参见《HCCL集合通信库用户指南》中的“集群信息配置”章节。

配置示例

export RANK_TABLE_FILE=/home/test/ranktable.json

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 训练系列产品

Atlas 300I Duo 推理卡

8.13 RANK_ID

功能描述

TensorFlow分布式训练或推理场景下，通过此环境变量指定当前进程在集合通信进程组中对应的rank标识。

配置示例

export RANK_ID=0

使用约束

该环境变量的取值需要与rank table文件中的rank_id字段保持一致，关于rank table配置文件的说明可参见《HCCL集合通信库用户指南》中的“集群信息配置”章节。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 训练系列产品

Atlas 300I Duo 推理卡

8.14 RANK_SIZE

功能描述

TensorFlow分布式训练或推理场景下，通过此环境变量指定当前训练进程对应的 Device数量。

配置示例

export RANK_SIZE=2

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 训练系列产品

Atlas 300I Duo 推理卡

8.15 CM_CHIEF_IP

功能描述

TensorFlow分布式训练或推理场景下，用户可以选择不使用rank table文件，通过组合使用环境变量8.15 CM_CHIEF_IP、8.16 CM_CHIEF_PORT、8.17 CM_CHIEF_DEVICE、8.18 CM_WORKER_SIZE、8.19 CM_WORKER_IP的方式自动生成资源信息，完成集合通信组件初始化。

本环境变量“CM_CHIEF_IP”用于配置Master节点的监听Host IP。

格式为字符串，要求为常规IPv4或IPv6格式。

配置示例

export CM_CHIEF_IP=192.168.1.1

使用约束

此环境变量不能与8.12 RANK_TABLE_FILE、8.13 RANK_ID、8.14 RANK_SIZE混合使用。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

8.16 CM_CHIEF_PORT

功能描述

TensorFlow分布式训练或推理场景下，用户可以选择不使用rank table文件，通过组合使用环境变量8.15 CM_CHIEF_IP、8.16 CM_CHIEF_PORT、8.17 CM_CHIEF_DEVICE、8.18 CM_WORKER_SIZE、8.19 CM_WORKER_IP的方式自动生成资源信息，完成集合通信组件初始化。

本环境变量“CM_CHIEF_PORT”用于配置Master节点的监听端口。

该环境变量需要配置为整数，取值范围“0~65520”，请确保端口未被其他进程占用。

配置示例

export CM_CHIEF_PORT=6000

使用约束

此环境变量不能与8.12 RANK_TABLE_FILE、8.13 RANK_ID、8.14 RANK_SIZE混合使用。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

8.17 CM_CHIEF_DEVICE

功能描述

TensorFlow分布式训练或推理场景下，用户可以选择不使用rank table文件，通过组合使用环境变量8.15 CM_CHIEF_IP、8.16 CM_CHIEF_PORT、8.17

CM_CHIEF_DEVICE、8.18 CM_WORKER_SIZE、8.19 CM_WORKER_IP的方式自动生成资源信息，完成集合通信组件初始化。

本环境变量“CM_CHIEF_DEVICE”用于指定Master节点中统计Server端集群信息的 Device逻辑ID。

该环境变量需要配置为整数，取值范围：[0, Server内的最大Device数量-1]。

配置示例

export CM_CHIEF_DEVICE=0

使用约束

此环境变量不能与8.12 RANK_TABLE_FILE、8.13 RANK_ID、8.14 RANK_SIZE混合使用。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

8.18 CM_WORKER_SIZE

功能描述

TensorFlow分布式训练或推理场景下，用户可以选择不使用rank table文件，通过组合使用环境变量8.15 CM_CHIEF_IP、8.16 CM_CHIEF_PORT、8.17 CM_CHIEF_DEVICE、8.18 CM_WORKER_SIZE、8.19 CM_WORKER_IP的方式自动生成资源信息，完成集合通信组件初始化。

本环境变量“CM_WORKER_SIZE”用于配置本次业务通信域内Device的总数量。

该环境变量需要配置为整数，取值范围“0~32768”。

配置示例

export CM_WORKER_SIZE=8

使用约束

此环境变量不能与8.12 RANK_TABLE_FILE、8.13 RANK_ID、8.14 RANK_SIZE混合使用。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

8.19 CM_WORKER_IP

功能描述

TensorFlow分布式训练或推理场景下，用户可以选择不使用rank table文件，通过组合使用环境变量8.15 CM_CHIEF_IP、8.16 CM_CHIEF_PORT、8.17 CM_CHIEF_DEVICE、8.18 CM_WORKER_SIZE、8.19 CM_WORKER_IP的方式自动生成资源信息，完成集合通信组件初始化。

本环境变量“CM_WORKER_IP”，用于配置当前Device和Master节点进行信息交换时所用的网卡IP。

格式为字符串，要求为常规IPv4或IPv6格式。

配置示例

export CM_WORKER_IP=192.168.0.1

使用约束

此环境变量不能与8.12 RANK_TABLE_FILE、8.13 RANK_ID、8.14 RANK_SIZE混合使用。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

---

## 9 集合通信

9 集合通信

功能相关

性能相关

网络相关

调试相关

可靠性相关

安全相关

参考

9.1 功能相关

9.1.1 HCCL_CONNECT_TIMEOUT

功能描述

分布式训练或推理场景下，用于限制不同设备之间socket建链过程的超时等待时间。 不同设备进程在集合通信初始化之前由于其他因素会导致执行不同步。该环境变量控制设备间的建链超时等待时间，在该配置时间内各设备进程等待其他设备建链同步。

该环境变量需要配置为整数，取值范围[120,7200]，默认值为120，单位s。

需要注意的是：实际的建链超时等待时间是该环境变量的值加上20秒。例如，如果该环境变量设置为150秒，则实际的超时等待时间为170秒。额外的20秒用于通知各个节点通信域初始化失败的原因。

须知

此环境变量的值会影响链路故障场景的异常上报时间。

配置示例

export HCCL_CONNECT_TIMEOUT=200

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas 训练系列产品

Atlas 推理系列产品（针对Atlas 推理系列产品，仅支持Atlas 300I Duo 推理卡。）

9.1.2 HCCL_EXEC_TIMEOUT

功能描述

不同设备进程在分布式训练或推理过程中存在卡间执行任务不一致的场景（如仅特定进程会保存checkpoint数据），通过该环境变量可控制设备间执行时同步等待的时间，在该配置时间内各设备进程等待其他设备执行通信同步。

-  针对Atlas A3 训练系列产品/Atlas A3 推理系列产品，单位为s，取值范围为：[0, 2147483647]，默认值为1836，当配置为0时代表永不超时。

若算法的编排展开位置设置为了“AIV”（详情请参见9.1.8 HCCL_OP_EXPANSION_MODE），此环境变量的取值范围为[0, 1091]，默认值为1091，若设置为0或超出最大值1091，将按照1091处理。

-  针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，单位为s，取值范围为：[0, 2147483647]，默认值为1836，当配置为0时代表永不超时。

若算法的编排展开位置设置为了“AIV”（详情请参见9.1.8 HCCL_OP_EXPANSION_MODE），此环境变量的取值范围为[0, 1091]，默认值为1091，若设置为0或超出最大值1091，将按照1091处理。

-  针对Atlas 训练系列产品，单位为s，取值范围为：(0, 17340]，默认值为1836。

需要注意：针对Atlas 训练系列产品，系统实际设置的超时时间 = 环境变量的取值先整除“68”，然后再乘以“68”，单位s。如果环境变量的取值小于68，则默认按照68s进行处理。

例如，假设HCCL_EXEC_TIMEOUT=600，则系统实际设置的超时时间为：600整除68乘以68 = 8*68 = 544s。

-  针对Atlas 推理系列产品，单位为s，取值范围为：(0, 17340]，默认值为1836。

需要注意：针对Atlas 推理系列产品，系统实际设置的超时时间 = 环境变量的取值先整除“68”，然后再乘以“68”，单位s。如果环境变量的取值小于68，则默认按照68s进行处理。

例如，假设HCCL_EXEC_TIMEOUT=600，则系统实际设置的超时时间为：600整除68乘以68 = 8*68 = 544s。

说明

一般情况下，用户保持默认值即可。当默认值无法满足设备间执行通信同步的需求时，可通过此环境变量适当增大设备间的同步等待时间。

配置示例

export HCCL_EXEC_TIMEOUT=1800

使用约束

若您调用HCCL C接口初始化具有特定配置的通信域时，通过“HcclCommConfig”的 “hcclExecTimeOut”参数配置了设备间执行时的同步等待时间，则以通信域粒度的配置为准。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas 训练系列产品

Atlas 推理系列产品（针对Atlas 推理系列产品，仅支持Atlas 300I Duo 推理卡。）

9.1.3 HCCL_ALGO

功能描述

此环境变量用于配置集合通信Server间通信算法以及超节点间通信算法，支持全局配置算法类型与按算子配置算法类型两种配置方式。

须知

- HCCL提供自适应算法选择功能，默认会根据产品形态、数据量和Server个数选择合适的算法，一般情况下用户无需手工指定。若通过此环境变量指定了Server间或超节点间通信算法，则自适应算法选择功能不再生效。

- 在某些通信算子中，当使用特定类型的AI处理器且数据量较小时，通信算法会由 HCCL自适应选择，不受此环境变量的控制。

-  全局配置算法类型，配置方式如下：

export HCCL_ALGO="level0:NA;level1:<algo>;level2:<algo>"

– level0代表Server内通信算法，当前仅支持配置为NA。

– level1代表Server间通信算法，支持如下取值：
-  ring：基于环结构的通信算法，通信步数多（线性复杂度），时延相对较高，但通信关系简单，受网络拥塞影响较小。适合通信域内Server个数较少、通信数据量较小、网络存在明显拥塞、且pipeline算法不适用的场景。

-  H-D_R：递归二分和倍增算法（Recursive Halving-Doubling：RHD）， 通信步数少（对数复杂度），时延相对较低，但在非2的整数次幂节点规模下会引入额外的通信量。适合通信域内Server个数是2的整数次幂且 pipeline算法不适用的场景，或Server个数不是2的整数次幂但通信数据量较小的场景。
-  NHR：非均衡的层次环算法（Nonuniform Hierarchical Ring），通信步数少（对数复杂度），时延相对较低。适合通信域内Server个数较多且 pipeline算法不适用的场景。
-  NHR_V1：对应历史版本的NHR算法，通信步数少（根复杂度），时延相对较低，适合通信域内Server数为非2的整数次幂且pipeline算法不适用的场景。NHR_V1算法理论性能低于新版NHR算法，该配置项未来会逐步停用，建议开发者使用NHR算法。
-  NB：非均匀的数据块通信算法（Nonuniform Bruck），通信步数少 （对数复杂度），时延相对较低。适合通信域内Server个数较多且 pipeline算法不适用的场景。
-  AHC：层次化集合通信算法（Asymmetric Hierarchical Concatenate），适用于通信域内NPU分布存在多个层次、多个层次间 NPU对称或者非对称分布（即卡数非对称）的场景，当通信域内层次间存在带宽收敛时相对收益会更好。

注意：当level1（Server间通信算法）配置为“AHC”时，level2（超节点间通信算法）将自动采用“AHC”算法，无需另行配置，即使 level2设置了其他算法，这些设置也不会生效。
-  pipeline：流水线并行算法，可并发使用Server内与Server间的链路，适合通信数据量较大且通信域内每机包含多卡的场景。
-  pairwise：逐对通信算法，仅用于AlltoAll、AlltoAllV与AlltoAllVC算子， 通信步数较多（线性复杂度），时延相对较高，且需要额外申请内存， 内存大小与数据量成正比，但可以避免网络中出现一打多现象，适合通信数据量较大、需要规避网络一打多的场景。

Server间每种通信算法支持的通信算子、数据类型、网络运行模式、产品等说明可参见Server间通信算法支持度。

不设置level1时：
-  针对Atlas A3 训练系列产品/Atlas A3 推理系列产品，内部会根据产品形态、节点数以及数据量自动选择算法。
-  针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，内部会根据产品形态、节点数以及数据量自动选择算法。
-  针对Atlas 训练系列产品，当通信域内Server的个数为非2的整数次幂时，默认使用ring算法；其他场景默认使用H-D_R算法。

– level2代表超节点间通信算法，支持如下取值：
-  ring：基于环结构的通信算法，通信步数多（线性复杂度），时延相对较高，但通信关系简单，受网络拥塞影响较小。适合通信域内超节点个数较少且不是2的整数次幂的场景。
-  H-D_R：递归二分和倍增算法（Recursive Halving-Doubling：RHD）， 通信步数少（对数复杂度），时延相对较低，但在非2次幂节点规模下会

引入额外的通信量。适合通信域内超节点个数是2的整数次幂的场景，或超节点个数不是2的整数次幂但通信数据量较小的场景。
-  NHR：非均衡的层次环算法（Nonuniform Hierarchical Ring），通信步数少（对数复杂度），时延相对较低。适合通信域内超节点个数较多的场景。
-  NB：非均匀的数据块通信算法（Nonuniform Bruck），通信步数少 （对数复杂度），时延相对较低。适合通信域内超节点个数较多的场景。
-  pipeline：流水线并行算法，可并发使用超节点内与超节点间的链路，适合通信数据量较大且通信域内每个超节点包含多卡的场景。

超节点间每种通信算法支持的通信算子、数据类型、网络运行模式等说明可参见超节点间通信算法支持度。

不设置level2时，当通信域内超节点个数小于8且不是2的整数次幂时，采用 ring算法；其他场景采用H-D_R算法。

level2配置当前仅适用于如下场景：
-  仅支持Atlas A3 训练系列产品/Atlas A3 推理系列产品。
-  仅支持通信算法的编排展开位置为AI_CPU的场景，通信算法的编排展开位置可通过环境变量9.1.8 HCCL_OP_EXPANSION_MODE配置。

-  按算子类型配置通信算法，配置方式如下：

export HCCL_ALGO="<op0>=level0:NA;level1:<algo0>;level2:<algo1>/<op1>=level0:NA;level1:<algo3>;level2:<algo4>"

其中：

– <op>为通信算子的类型，支持如下配置：
-  allgather：对应通信算子AllGather和AllGatherV。
-  reducescatter：对应通信算子ReduceScatter和ReduceScatterV。
-  allreduce：对应通信算子AllReduce。
-  broadcast：对应通信算子Broadcast。
-  reduce：对应通信算子Reduce。
-  scatter：对应通信算子Scatter。
-  alltoall：对应通信算子AlltoAll、AlltoAllV和AlltoAllVC。

– <algo>为指定的通信算子采用的通信算法，支持的配置同全局配置方法中的 level1取值与level2取值，请确保指定的通信算法为通信算子支持的算法类型，每种算法支持的通信算子可参见Server间通信算法支持度与超节点间通信算法支持度，未指定通信算法的通信算子会根据产品形态、节点数以及数据量自动选择通信算法。

– 多个算子之间的配置使用“/”分隔。

配置示例

-  全局配置算法类型 export HCCL_ALGO="level0:NA;level1:H-D_R"

```
●
按算子配置算法类型
# AllReduce算子使用Ring算法，AllGather算子使用RHD算法，其他算子根据产品形态、节点数以及数据量
自动选择通信算法。
export HCCL_ALGO="allreduce=level0:NA;level1:ring/allgather=level0:NA;level1:H-D_R"
```

使用约束

-  当前版本Server内通信算法仅支持配置为“NA”。

-  针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，在严格确定性计算的保序场景下，不建议配置HCCL_ALGO环境变量。

-  若您调用HCCL C接口初始化具有特定配置的通信域时，通过 “HcclCommConfig”的“hcclAlgo”参数指定了通信算法，则以通信域粒度的配置优先。

Server 间通信算法支持度

表9-1 Server 间通信算法支持度列表

- **ring**
  - **集合通信算子**: ReduceSca tter、 AllGather 、 AllReduce 、Reduce
  - **数据类型**: int8、 int16、 int32、 int64、 float16、 float32、 bfp16
  - **网络运行模式**: • 单算子模式; • 图模式 （Asce nd IR）
  - **是否支持确定性计算**: 是
  - **支持的产品**: Atlas 训练系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品
  - **不支持算子处理方法**: 自动选择为 NHR或者H-D_R算法
- **算法类型**
  - **集合通信算子**: ReduceScatterV Scatter AllGatherV
  - **数据类型**: int8、 int16、 int32、 int64（仅 Atlas A3 训练系列产品/Atlas A3 推理系列产品的单算子模式支持此数据类型）、 float16、 float32、 bfp16 int8、 int16、 int32、 int64、 float16、 float32、 bfp16 int8、 int16、 int32、 int64、 fol at16、 float32、 bfp16
  - **网络运行模式**: • 单算子模式; • 仅在 Atlas A2 训练系列产品/Atlas A2 推理系列产品支持图模式 （Asce nd IR） • 单算子模式 • 单算子模式; • 仅在 Atlas A2 训练系列产品/Atlas A2 推理系列产品支持图模式 （Asce nd IR）
  - **是否支持确定性计算**: 是 是 是
  - **支持的产品**: Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品
  - **不支持算子处理方法**: 自动选择为 NHR或者H-D_R算法 自动选择为 NHR或者H-D_R算法 自动选择为 NHR或者H-D_R算法
- **H-D_R**
  - **集合通信算子**: ReduceSca tter、 AllGather 、 AllReduce 、 Broadcast 、Reduce
  - **数据类型**: int8、 int16、 int32、 int64、 float16、 fol at32、 bfp16
  - **网络运行模式**: • 单算子模式; • 图模式 （Asce nd IR）
  - **是否支持确定性计算**: 是
  - **支持的产品**: Atlas 训练系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品
  - **不支持算子处理方法**: 自动选择为 NHR或者ring算法
- **NH R**
  - **集合通信算子**: ReduceSca tter、 AllGather 、 AllReduce 、 Broadcast ReduceScatterV Scatter AllGatherV
  - **数据类型**: int8、 int16、 int32、 int64、 float16、 float32、 bfp16 int8、 int16、 int32、 int64（仅 Atlas A3 训练系列产品/Atlas A3 推理系列产品的单算子模式支持）、 float16、 float32、 bfp16 int8、 int16、 int32、 int64、 float16、 float32、 bfp16 int8、 int16、 int32、 int64、 float16、 float32、 bfp16
  - **网络运行模式**: • 单算子模式; • 图模式 （Asce nd IR） • 单算子模式; • 仅在 Atlas A2 训练系列产品/Atlas A2 推理系列产品支持图模式 （Asce nd IR） • 单算子模式 • 单算子模式; • 仅在 Atlas A2 训练系列产品/Atlas A2 推理系列产品支持图模式 （Asce nd IR）
  - **是否支持确定性计算**: 是 是 是 是
  - **支持的产品**: Atlas 训练系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品
  - **不支持算子处理方法**: 自动选择为H-D_R或者 ring算法 自动选择为H-D_R或者 ring算法 自动选择为H-D_R或者 ring算法 自动选择为H-D_R或者 ring算法
- **NH R_V1**
  - **集合通信算子**: ReduceSca tter、 AllGather 、 AllReduce 、 Broadcast
  - **数据类型**: int8、 int16、 int32、 int64、 float16、 float32、 bfp16
  - **网络运行模式**: • 单算子模式; • 图模式 （Asce nd IR）
  - **是否支持确定性计算**: 是
  - **支持的产品**: Atlas 训练系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品
  - **不支持算子处理方法**: 自动选择为 NHR、 H-D_R 或者ring 算法
- **NB**
  - **集合通信算子**: ReduceSca tter、 AllGather 、 AllReduce 、 Broadcast ReduceScatterV
  - **数据类型**: int8、 int16、 int32、 int64、 fol at16、 float32、 bfp16 int8、 int16、 int32、 int64（仅 Atlas A3 训练系列产品/Atlas A3 推理系列产品的单算子模式支持）、 fol at16、 float32、 bfp16
  - **网络运行模式**: • 单算子模式; • 图模式 （Asce nd IR） • 单算子模式; • 仅在 Atlas A2 训练系列产品/Atlas A2 推理系列产品支持图模式 （Asce nd IR）
  - **是否支持确定性计算**: 是 是
  - **支持的产品**: Atlas 训练系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 Atlas 训练系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品
  - **不支持算子处理方法**: 自动选择为 NHR、 H-D_R 或者ring 算法 自动选择为 NHR、 H-D_R 或者ring 算法

| 算法类型 | 集合通信算子 | 数据类型 | 网络运行模式 | 是否支持确定性计算 | 支持的产品 | 不支持算子处理方法 |
| --- | --- | --- | --- | --- | --- | --- |
|  | AllGatherV | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | • 单算子模式; • 仅在 Atlas A2 训练系列产品/Atlas A2 推理系列产品支持图模式 （Asce nd IR） | 是 | Atlas 训练系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 NHR、 H-D_R 或者ring 算法 |
|  | Scatter | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | • 单算子模式 | 是 | Atlas 训练系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 NHR、 H-D_R 或者ring 算法 |
| AH C | ReduceSca tter、 AllGather 、 AllReduce | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | • 单算子模式; • 图模式 （Asce nd IR） | 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 NHR、 H-D_R 或者ring 算法 |

| 算法类型 | 集合通信算子 | 数据类型 | 网络运行模式 | 是否支持确定性计算 | 支持的产品 | 不支持算子处理方法 |
| --- | --- | --- | --- | --- | --- | --- |
| pip elin e | AllReduce | int8、 int16、 int32、 float16、 float32、 bfp16 | • 单算子模式; • 图模式 （Asce nd IR）： 针对浮点计算的溢出模式， 不支持饱和模式，仅支持 INF/Na N模式。 | 否 | Atlas A2 训练系列产品/Atlas A2 推理系列产品 | 自动选择为 NHR、 H-D_R 或者ring 算法 |
|  | AllGather | int8、 int16、 int32、 int64、 fol at16、 float32、 bfp16 | • 单算子模式; • 图模式 （Asce nd IR） | - | Atlas A2 训练系列产品/Atlas A2 推理系列产品 | 自动选择为 NHR、 H-D_R 或者ring 算法 |
|  | AllGatherV | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | • 单算子模式; • 图模式 （Asce nd IR） | 是 | Atlas A2 训练系列产品/Atlas A2 推理系列产品 | 自动选择为 NHR、 H-D_R 或者ring 算法 |
|  | ReduceScatter AlltoAll AlltoAllV AlltoAllVC | int8、 int16、 int32、 fol at16、 fol at32、 bfp16 int8、 int16、 int32、 int64、 float16、 float32、 bfp16 int8、 int16、 int32、 int64、 float16、 float32、 bfp16 int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | • 单算子模式; • 图模式 （Asce nd IR） • 单算子模式; • 图模式 （Asce nd IR） 的动态 shape 场景 • 单算子模式; • 图模式 （Asce nd IR） 的动态 shape 场景 图模式 （Ascend IR）的动态shape场景 | 否 - - - | Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas A2 训练系列产品/Atlas A2 推理系列产品 | 自动选择为 NHR、 H-D_R 或者ring 算法 自动选择为 pairwise 算法 自动选择为 pairwise 算法 自动选择为 pairwise 算法 |
| pair wis e | AlltoAll、 AlltoAllV、 AlltoAllVC | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | • 单算子模式; • 图模式 （Asce nd IR） | - | Atlas A2 训练系列产品/Atlas A2 推理系列产品 | 自动选择为 NHR、 H-D_R 或者ring 算法 |

超节点间通信算法支持度

表9-2 超节点间通信算法支持度列表

| 算法类型 | 集合通信算子 | 数据类型 | 网络运行模式 | 是否支持确定性计算 | 支持的产品 | 不支持算子处理方法 |
| --- | --- | --- | --- | --- | --- | --- |
| ring | ReduceScatt er、 AllGather、 AllReduce、 Reduce | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | • 单算子模式; • 图模式 （Asce nd IR） | 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 NHR或者 H-D_R算法 |
|  | ReduceScatterV | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | • 单算子模式 | 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 NHR或者 H-D_R算法 |
|  | Scatter、 AllGatherV | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | • 单算子模式 | 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 NHR或者 H-D_R算法 |
| H-D_R | AllReduce、 Broadcast、 Reduce | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | • 单算子模式; • 图模式 （Asce nd IR） | 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 NHR或者 ring算法 |
| NH R | ReduceScatt er、 AllGather、 AllReduce、 Broadcast ReduceScatterV Scatter、 AllGatherV | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 int8、 int16、 int32、 int64、 float16、 float32、 bfp16 int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | • 单算子模式; • 图模式 （Asce nd IR） • 单算子模式 • 单算子模式 | 是 是 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 H-D_R或者 ring算法 自动选择为 H-D_R或者 ring算法 自动选择为 H-D_R或者 ring算法 |
| NB | ReduceScatt er、 AllGather、 AllReduce、 Broadcast ReduceScatterV Scatter、 AllGatherV | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 int8、 int16、 int32、 int64、 float16、 float32、 bfp16 int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | • 单算子模式; • 图模式 （Asce nd IR） • 单算子模式 • 单算子模式 | 是 是 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 NHR、H-D_R或者 ring算法 自动选择为 NHR、H-D_R或者 ring算法 自动选择为 NHR、H-D_R或者 ring算法 |
| pipe line | AllGather ReduceScatter | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 int8、 int16、 int32、 float16、 float32、 bfp16 | • 单算子模式 （仅开启零拷贝的场景下生效） • 单算子模式 （仅开启零拷贝的场景下生效） | 是 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 NHR、H-D_R或者 ring算法 自动选择为 NHR、H-D_R或者 ring算法 |

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

9.1.4 HCCL_BUFFSIZE

功能描述

此环境变量用于控制通信域所使用的共享数据缓存区大小。需要配置为整数，取值大于等于1，默认值为200，单位MB。

集合通信中，每个通信域都会占用HCCL_BUFFSIZE大小的缓存区。若集群中存在较多的通信域，整体缓存占用会增加，可能影响模型数据的正常存储。此种场景下，可通过调小该环境变量的值以降低通信域占用的缓存空间；若业务的模型数据量较小，但通信数据量较大，可适当调大该环境变量的值以增大通信域占用的缓存空间，以提升数据通信效率。

大语言模型中的建议配置值如下：

(MicrobatchSize * SequenceLength * hiddenSize * sizeof (DataType) )/(1024*1024)，向上取整。

此环境变量一般用于以下场景：

-  动态shape网络场景。

-  开发人员调用集合通信库HCCL的C语言接口进行框架对接的场景。

需要注意：

-  该环境变量申请的内存为HCCL独占，不可与其他业务内存复用。

-  每个通信域占用“2*HCCL_BUFFSIZE”大小的内存，分别用于收发内存。

-  该资源按通信域粒度管理，每个通信域独占一组“2*HCCL_BUFFSIZE”大小的内存，保证多通信域并发算子互不影响。

-  针对集合通信算子，当数据量超过HCCL_BUFFSIZE的取值时，可能会出现性能下降的情况，建议HCCL_BUFFSIZE的取值大于数据量。

配置示例

export HCCL_BUFFSIZE=200

使用约束

若您调用HCCL C接口初始化具有特定配置的通信域时，通过“HcclCommConfig”的 “hcclBufferSize”参数配置了共享数据的缓存区大小，则以通信域粒度的配置优先。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas 训练系列产品

Atlas 推理系列产品（针对Atlas 推理系列产品，仅支持Atlas 300I Duo 推理卡。）

9.1.5 HCCL_INTRA_PCIE_ENABLE

功能描述

用于配置Server内是否使用PCIe链路进行通信。

该环境变量默认值为1，可以单独配置，也可以与环境变量 HCCL_INTRA_ROCE_ENABLE同时使用。不同配置组合下，Server内使用的通信链路如下表所示：

表9-3 HCCL_INTRA_PCIE_ENABLE 与HCCL_INTRA_ROCE_ENABLE 支持的配置组合

| HCCL_INTRA_PCIE_ENABLE | HCCL_INTRA_ROCE_ENABLE | Server内通信链路 |
| --- | --- | --- |
| 1 | 不配置 | PCIe |
| 1 | 0 | PCIe |
| 0 | 1 | RoCE |
| 不配置 | 1 | RoCE |
| 0 | 0 | PCIe |
| 不配置 | 不配置 | PCIe |

说明

不支持HCCL_INTRA_PCIE_ENABLE和HCCL_INTRA_ROCE_ENABLE同时配置为1。

配置示例

export HCCL_INTRA_PCIE_ENABLE=1

使用约束

Atlas 200T A2 Box16 异构子框存在左右两个模组，分别为0~7卡和8~15卡，针对此产品：

单机场景下，当Server内采用PCIe链路通信时，若需要同时使用两个模组的卡，两个模组需使用相同的卡数且在同一平面，即0卡和8卡、1卡和9卡（以此类推）需要同时使用；当Server内采用RoCE链路通信时，无此限制。

支持的型号

Atlas 训练系列产品：仅支持此处理器型号下的Atlas 300T Pro 训练卡。

Atlas A2 训练系列产品/Atlas A2 推理系列产品：仅支持此处理器型号下的Atlas 200T A2 Box16 异构子框。

9.1.6 HCCL_INTRA_ROCE_ENABLE

功能描述

用于配置Server内或超节点内是否使用RoCE链路进行通信。

-  针对Atlas 训练系列产品与Atlas A2 训练系列产品/Atlas A2 推理系列产品，该环境变量用于配置Server内是否使用RoCE链路进行通信，默认值0，可以单独配置， 也可以与环境变量HCCL_INTRA_PCIE_ENABLE同时使用，不同配置组合下， Server内使用的通信链路如下表所示：

表9-4 HCCL_INTRA_PCIE_ENABLE 与HCCL_INTRA_ROCE_ENABLE 支持的配置组合

| HCCL_INTRA_PCIE_ENABLE | HCCL_INTRA_ROCE_ENABLE | Server内通信链路 |
| --- | --- | --- |
| 1 | 不配置 | PCIe |
| 1 | 0 | PCIe |
| 0 | 1 | RoCE |
| 不配置 | 1 | RoCE |
| 0 | 0 | PCIe |
| 不配置 | 不配置 | PCIe |

说明

不支持HCCL_INTRA_PCIE_ENABLE和HCCL_INTRA_ROCE_ENABLE同时配置为1。

-  针对Atlas A3 训练系列产品/Atlas A3 推理系列产品，该环境变量仅在使用LLM-DataDist作为集群管理组件的场景下生效，用于配置超节点内是否使用RoCE链路进行通信，默认值0，配置说明如下：

– 0：超节点内采用默认的HCCS链路或PCIe链路进行通信（包括LLM-DataDist 通信与HCCL通信）。

– 1：针对Atlas 800T A3 超节点、Atlas 800I A3 超节点与Atlas 900 A3 SuperPoD 超节点，超节点内LLM-DataDist通信采用RoCE链路，HCCL通信不受影响；针对A200T A3 Box8 超节点，LLM-DataDist与HCCL通信都采用 RoCE链路。

配置示例

export HCCL_INTRA_ROCE_ENABLE=1

使用约束

Atlas 200T A2 Box16 异构子框存在左右两个模组，分别为0~7卡和8~15卡，针对此产品：

单机场景下，当Server内采用PCIe链路通信时，若需要同时使用两个模组的卡，两个模组需使用相同的卡数且在同一平面，即0卡和8卡、1卡和9卡（以此类推）需要同时使用；当Server内采用RoCE链路通信时，无此限制。

支持的型号

Atlas 训练系列产品：仅支持此处理器型号下的Atlas 300T Pro 训练卡。

Atlas A2 训练系列产品/Atlas A2 推理系列产品：仅支持此处理器型号下的Atlas 200T A2 Box16 异构子框。

Atlas A3 训练系列产品/Atlas A3 推理系列产品：仅在使用LLM-DataDist作为集群管理组件的场景下生效。

9.1.7 HCCL_INTER_HCCS_DISABLE

功能描述

此环境变量用于配置超节点模式组网中超节点内的通信链路类型，支持如下取值：

-  TRUE：代表超节点内的AI节点间使用RoCE进行RDMA通信。

-  FALSE：代表超节点内的AI节点间使用HCCS通信链路进行SDMA通信。

默认值为“FALSE”。

配置示例

export HCCL_INTER_HCCS_DISABLE=FALSE

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

9.1.8 HCCL_OP_EXPANSION_MODE

功能描述

该环境变量用于配置通信算法的编排展开位置，支持如下取值：

-  AI_CPU：代表通信算法的编排展开位置在Device侧的AI CPU，Device侧根据硬件型号自动选择相应的调度器。

-  AIV：代表通信算法的编排展开位置在Device侧的Vector Core，执行也在Vector Core。

-  HOST：代表通信算法的编排展开位置为Host侧CPU，Device侧根据硬件型号自动选择相应的调度器。

-  HOST_TS：代表通信算法的编排展开位置为Host侧CPU，Host向Device的Task Scheduler下发任务，Device的Task Scheduler进行任务调度执行。

下表所示为不同产品支持的配置以及相关场景说明，此表中未列出的产品不支持此环境变量设置，若设置了不支持的环境变量，会使用默认值。

表9-5 HCCL_OP_EXPANSION_MODE 环境变量支持范围表

| 产品 | 支持的配置 | 约束说明 | 默认值 |
| --- | --- | --- | --- |
| Atlas 300I Duo 推理卡 | AI_CPU | • 仅支持单机单通信域场景。; • 仅支持AllReduce算子，AllReduce算子支持的数据类型可参见HcclAllReduce接口。; • 配置为“AI_CPU”后，通信算子不再支持profliing 性能数据采集与分析功能。; • 对于静态shape图，不支持此配置项，即不支持指定通信算法编排展开位置为AI CPU。 | HOS T |
|  | HOS T | 无 |  |

- **Atlas A2 训练系列产品/Atlas A2 推理系列产品 （针对 Atlas A2 训练系列产品/Atlas A2 推理系列产品， 仅支持 Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）**
  - **支持的配置**: AIV HOS T HOS T_TS
  - **约束说明**: • 该配置项仅支持对称组网、推理特性。; • 该配置项不支持多通信域并行的场景（因为不支持多个通信域同时配置为“AIV”模式），否则可能导致不可预期行为。您可以在初始化具有特定配置的通信域时，通过“HcclCommConfgi ”将某个通信域的算法编排展开位置设置为“AIV”。; • 该配置项仅支持Broadcast、AllReduce、AlltoAll、 AlltoAllV、AlltoAllVC、AllGather、 ReduceScatter、AllGatherV、ReduceScatterV算子。 – 针对Broadcast算子，数据类型支持int8、uint8、 int16、uint16、int32、uint32、float16、 float32、bfp16，仅支持单机场景8卡以内的单算子模式。 – 针对AllReduce算子，数据类型支持int8、int16、 int32、float16、float32、bfp16，reduce的操作类型仅支持sum、max、min。 – 针对AlltoAll、AlltoAllV、AlltoAllVC算子，数据类型支持int8、uint8、int16、uint16、int32、 uint32、float16、float32、bfp16。针对 AlltoAllV、AlltoAllVC算子，仅支持单机场景；针对AlltoAll算子的图模式运行方式，仅支持单机场景。 – 针对AllGather算子，数据类型支持int8、uint8、 int16、uint16、int32、uint32、float16、 float32、bfp16。针对该算子的图模式运行方式，仅支持单机场景。 – 针对ReduceScatter算子，数据类型支持int8、 int16、int32、float16、float32、bfp16，
  reduce的操作类型仅支持sum、max、min。针对该算子的图模式运行方式，仅支持单机场景。 – 针对AllGatherV算子，数据类型支持int8、 uint8、int16、uint16、int32、uint32、 float16、float32、bfp16，仅支持单算子模式。 – 针对ReduceScatterV算子，数据类型支持int8、 int16、int32、float16、float32、bfp16， reduce的操作类型仅支持sum、max、min。; • 该配置项下，集合通信支持控核能力，建议业务根据实际使用场景中计算算子与通信算子的并发情况进行Vector Core核数的配置。 – 针对AllReduce、ReduceScatter、 ReduceScatterV算子，建议最少分配24个核。 – 针对Broadcast、AlltoAll、AlltoAllV、 AlltoAllVC、AllGather、AllGatherV算子，建议最少分配16个核。 注意：; • 若HCCL_DETERMINISTIC环境变量配置为“true” 时，在单机的单算子和图模式场景下，且数据量 ≤8MB时，支持AllReduce和ReduceScatter算子同时开启确定性计算和AIV，其他场景和其他算子此配置项不再生效，以HCCL_DETERMINISTIC配置为准。; • 若HCCL_DETERMINISTIC配置为“strict”，此配置项不再生效，以HCCL_DETERMINISTIC配置为准。; • 对于Atlas 200T A2 Box16异构子框，不支持跨框通信场景。 无 无
  - **默认值**: HOS T
- **Atlas A3 训练系列产品/Atlas A3 推理系列产品**
  - **支持的配置**: AI_CPU
  - **约束说明**: 在超节点内与超节点间支持全量通信算子。 针对Reduce、ReduceScatter、ReduceScatterV、 AllReduce算子，数据类型仅支持int8、int16、int32、 float16、float32、bfp16，且reduce的操作类型仅支持 sum、max、min。 其他通信算子支持的数据类型可参见对应的集合通信接口参考。 注意：; • 图模式（Ascend IR）或者图捕获（aclgraph）场景，当通信算法采用默认的AI CPU模式时，单卡上的并发图数量不能超过6个，否则可能会因AI CPU核被占满而导致通信阻塞。; • 此模式下通信功能依赖开放AI CPU用户态下发调度任务，存在一定的安全风险，需要用户自行确保自定义算子的安全可靠，防止恶意攻击行为。
  - **默认值**: AI_CPU

- **产品**
  - **支持的配置**: AIV
  - **约束说明**: • 该配置项仅支持对称组网、推理特性。; • 该配置项不支持多通信域并行的场景（因为不支持多个通信域同时配置为“AIV”模式），否则可能会导致不可预期行为。您可以在初始化具有特定配置的通信域时，通过“HcclCommConfgi ”将某个通信域的算法编排展开位置设置为“AIV”。; • 该配置项仅支持Broadcast、AllReduce、 ReduceScatter、AllGather、AlltoAll、AlltoAllV、 AlltoAllVC算子。 – 针对Broadcast算子，数据类型支持int8、uint8、 int16、uint16、int32、uint32、float16、 float32、bfp16，仅支持单机场景8卡以内的单算子模式。 – 针对AllReduce算子，数据类型支持int8、int16、 int32、float16、float32、bfp16，reduce的操作类型仅支持sum、max、min，仅支持超节点内的单机/多机通信，不支持跨超节点间通信。 – 针对ReduceScatter算子，数据类型支持int8、 int16、int32、float16、float32、bfp16， reduce的操作类型仅支持sum、max、min，仅支持超节点内的单机/多机通信，不支持跨超节点间通信。 – 针对AllGather、AlltoAll、AlltoAllV、AlltoAllVC 算子，数据类型支持int8、uint8、int16、 uint16、int32、uint32、float16、float32、 bfp16，仅支持超节点内的单机/多机通信，不支持跨超节点间通信。; • 针对AllReduce、ReduceScatter、AllGather、
  AlltoAll（单机通信场景）算子，当数据量超过一定值时，为防止性能下降，系统会自动切换为AI_CPU 模式（该阈值并非固定，会根据算子运行模式、是否启动确定性计算及网络规模等因素有所调整）； 针对AlltoAllV、AlltoAllVC、AlltoAll（多机通信场景）算子，当配置为AIV模式时，系统不会自动切换为AI_CPU模式，为避免性能劣化，当任意两个rank 之间的最大通信数据量不超过1MB时，建议配置为 AIV模式，否则请采用AI_CPU模式。; • 该配置项下，集合通信支持控核能力，建议业务根据实际使用场景中计算算子与通信算子的并发情况进行Vector Core核数的配置。 – 针对Broadcast算子，建议至少分配ranksize个 vector核。 – 针对AllReduce、ReduceScatter、AllGather、 AlltoAll、AlltoAllV、AlltoAllVC算子，建议最少分配max(2, ranksize/20 + 1)个vector核。 注意： 算法编排展开位置设置为“AIV”时，若同时设置了 HCCL_DETERMINISTIC环境变量为“true”或 “strict”，当数据量＜8MB时，仅AllReduce和 ReduceScatter算子的确定性计算生效，其他场景和算子则以HCCL_DETERMINISTIC配置为准。

配置示例

export HCCL_OP_EXPANSION_MODE="HOST"

使用约束

-  若您调用HCCL C接口初始化具有特定配置的通信域时，通过 “HcclCommConfig”的“hcclOpExpansionMode”参数配置了通信算法的编排展开位置，则以通信域粒度的配置优先。

-  针对Atlas A2 训练系列产品/Atlas A2 推理系列产品的推理特性：

```
配置为“AIV”的场景下，若通过“CTRL+C”方式强制结束进程，在
msnpureport工具导出的Device侧日志文件中可能会出现Device访问非法地址的
错误，日志关键词为“devmm_page_fault_d2h_query_flag”、
“devmm_svm_device_fault”或“ipc_fault_msg_para_check”，如下所示，此
种场景不会影响Device上卡的状态，不会影响后续新起任务的执行。
[ERROR] KERNEL(5044,sklogd):2024-07-29-10:33:22.646.254 [klogd.c:247][257382.266115] [ascend]
[ERROR] [devmm] [devmm_page_fault_d2h_query_flag 810] <kworker/u16:2:14887,14887> Host
page fault send message fail.(hostpid=2131021; devid=0; vfid=0; ret=-22; va=0x12c700300000;
hostpid=2131021; devid=0; vfid=0)
[ERROR] KERNEL(5044,sklogd):2024-07-29-10:33:22.646.284 [klogd.c:247][257382.266124] [ascend]
[ERROR] [devmm] [devmm_svm_device_fault 468] <kworker/u16:2:14887,14887> Vm fault failed.
(hostpid=2131021; devid=0; vfid=0; ret=64; fault_addr=0x12c700300000; start=0x12c700300000)
[ERROR] KERNEL(5044,sklogd):2024-07-29-10:33:22.659.429 [klogd.c:247][257382.282181] [ascend]
[ERROR] [tsdrv] [ipc_fault_msg_para_check 309] <swapper/3:0> Invalid node id. (devid=0;
node_type=100; node_id=40; node_num=25)
................
[ERROR] KERNEL(5044,sklogd):2024-07-29-10:33:24.874.211 [klogd.c:247][257384.473533] [ascend]
[ERROR] [tsdrv] [tsdrv_hb_cq_callback 332] <kworker/0:0:20353> receive ts exception msg, call
excep_code=0xb4060006, time=1722249204.850014098s, devid=0 tsid=0
```

9.1.9 HCCL_DETERMINISTIC

功能描述

此环境变量用于配置是否开启归约类通信算子的确定性计算或保序功能，其中归约类通信算子包括AllReduce、ReduceScatter、ReduceScatterV、Reduce，归约保序是指严格的确定性计算，在确定性的基础上保证归约顺序一致。

开启归约算子的确定性计算或保序功能后，算子在相同的硬件和输入下，多次执行将产生相同的输出。

HCCL_DETERMINISTIC支持的取值如下：

-  false：默认值，关闭确定性计算。

-  true：开启归约类通信算子的确定性计算。

– 针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，支持通信算子 AllReduce、ReduceScatter、ReduceScatterV、Reduce。

– 针对Atlas A3 训练系列产品/Atlas A3 推理系列产品，若算法的编排展开位置为AI CPU，所有归约类算子都为确定性计算，且不受此环境变量影响；若算法的编排展开位置为Vector Core，仅通信算子AllReduce和ReduceScatter涉及非确定性计算，配置为“true”后支持切换为确定性计算。

-  strict：开启归约类通信算子的严格确定性计算，即保序功能（在确定性的基础上保证所有bit位的归约顺序均一致），配置为该参数时需满足以下条件：

– 仅支持Atlas A2 训练系列产品/Atlas A2 推理系列产品，且仅支持多机对称分布场景，不支持非对称分布（即卡数非对称）的场景。

– 针对Atlas A3 训练系列产品/Atlas A3 推理系列产品，单算子模式下配置为 “strict”时与配置为“true”的功能保持一致；静态图模式暂不支持配置为 “strict”。

– 支持通信算子AllReduce和ReduceScatter、ReduceScatterV。

– 开启保序时，不支持饱和模式，仅支持INF/NaN模式。

– 相较于确定性计算，开启保序功能后会产生一定的性能下降，建议在推理场景下使用该功能。

一般情况下无需开启归约算子的确定性计算或保序功能，当模型多次执行结果不同或者精度调优时，可通过此环境变量开启确定性计算或保序功能进行辅助调试调优，但开启后，算子执行时间会变慢，导致性能下降。

配置示例

export HCCL_DETERMINISTIC=true

使用约束

若您调用HCCL C接口初始化具有特定配置的通信域时，通过“HcclCommConfig”的 “hcclDeterministic”参数配置了确定性计算开关，则以通信域粒度的配置优先。

支持的型号

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas A3 训练系列产品/Atlas A3 推理系列产品

9.1.10 HCCL_LOGIC_SUPERPOD_ID

功能描述

针对Atlas A3 训练系列产品/Atlas A3 推理系列产品的超节点模式组网，若不使用rank table文件配置集群资源信息，可通过此环境变量指定当前节点运行进程所属的超节点 ID，实现将一个物理超节点划分为多个逻辑超节点的功能。

该环境变量取值为string类型，长度需要小于128个字符，默认值为空字符串。

若不配置此环境变量，会获取环境中“Super Pod ID”的值作为超节点ID，“Super Pod ID”的取值可通过“npu-smi info -t spod-info -i id -c chip_id”命令查看。

配置示例

export HCCL_LOGIC_SUPERPOD_ID=super_pod_id_1

使用约束

-  此环境变量仅适用于超节点模式组网下未使用rank table文件配置集群信息的场景，若使用了rank table文件，则优先使用rank table文件中的配置。

-  此环境变量的作用为将一个物理超节点划分为多个逻辑超节点，不支持将归属于不同物理超节点的rank配置到一个逻辑超节点内。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

9.2 性能相关

9.2.1 HCCL_RDMA_PCIE_DIRECT_POST_NOSTRICT

功能描述

多机通信且Host操作系统小页内存页表大小非4KB的场景，当通信算子下发性能Host Bound时，开发者可设置此环境变量，通过PCIe Direct的方式提交RDMA任务，提升通信算子下发性能。

此环境变量支持如下取值：

-  TRUE：代表通过PCIe Direct（Host与Device之间的高速通信接口）的方式提交 RDMA任务。

-  FALSE（默认值）：代表通过HDC（Host Device Communication，主机设备通信）的方式提交RDMA任务。

此环境变量仅对Host侧小页内存页表大小非4KB的场景生效，若Host侧小页内存页表大小是4KB，无论此环境变量取值如何，都采用PCIe Direct的方式提交RDMA任务。

须知

- 此环境变量设置为TRUE时，会额外消耗Device侧的大页内存（每个通信链路会额外多占用1MB的大页内存）。

- 如果开发者既想通过此环境变量提升通信算子下发性能，又想节省Device侧大页内存占用，可通过HCCL_ALGO环境变量将server间通信算法设置为ring，以控制通信链路数量。 export HCCL_ALGO="level0:NA;level1:ring"

配置示例

export HCCL_RDMA_PCIE_DIRECT_POST_NOSTRICT=TRUE

使用约束

使用此环境变量时，需要满足功能描述中所述场景，即：

-  多机通信场景。

-  Host操作系统小页内存页表大小非4KB。

支持的型号

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

9.2.2 HCCL_RDMA_QPS_PER_CONNECTION

功能描述

两个rank之间RDMA通信时会默认创建1个QP（Queue Pair）进行数据传输，若开发者想让两个rank之间的RDMA通信使用多个QP，可通过此环境变量实现。

此环境变量代表两个rank间需要使用的QP个数，需要配置为整数，取值范围： [1,32]，建议配置范围：[1,8]，QP个数超过8时无法确保性能收益，还可能会造成由于内存占用过多导致业务运行失败的情况。默认值：1。

假设HCCL_RDMA_QPS_PER_CONNECTION环境变量配置为N1，则会在每两个rank之间创建N1个QP，两个rank之间通过RDMA传递的业务数据会平均分配到N1个QP上并行收发。

开启多QP传输的功能后，开发者可通过环境变量9.2.4 HCCL_MULTI_QP_THRESHOLD设置每个QP分担数据量的最小阈值；若开发者想指定每个QP使用的源端口号，可通过环境变量9.2.3 HCCL_RDMA_QP_PORT_CONFIG_PATH实现。

配置示例

export HCCL_RDMA_QPS_PER_CONNECTION=4

使用约束

-  该环境变量仅支持单算子调用方式，不支持静态图模式。

-  QP相关配置的优先级如下：

管理面多QP配置（通过hccn_tool工具的“-s multi_qp”参数配置） > NSLB的 QP配置（通过hccn_tool工具的"-t nslb-dp"参数配置）> 环境变量 HCCL_RDMA_QP_PORT_CONFIG_PATH > 环境变量 HCCL_RDMA_QPS_PER_CONNECTION。

支持的型号

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas A3 训练系列产品/Atlas A3 推理系列产品

9.2.3 HCCL_RDMA_QP_PORT_CONFIG_PATH

功能描述

两个rank之间RDMA通信时会默认创建1个QP（Queue Pair）进行数据传输，若开发者想让两个rank之间的RDMA通信使用多个QP，并指定多QP通信时使用的源端口号， 可通过此环境变量实现。

开发者可通过此环境变量指定<srcIP,dstIP>与端口映射关系配置文件的存储路径。当 <srcIP,dstIP>配置多个端口号时，系统将开启多QP通信，且所配置的端口号即为每个 QP使用的源端口。

该环境变量配置示例如下：

export HCCL_RDMA_QP_PORT_CONFIG_PATH=/home/tmp

其中“/home/tmp”为<srcIP,dstIP>与端口映射关系配置文件“MultiQpSrcPort.cfg” 的存储路径，支持配置为绝对路径或相对路径，该路径最大长度需要小于等于4096个字符。

“MultiQpSrcPort.cfg”文件需要用户自定义（注意文件命名需要保持为 “MultiQpSrcPort.cfg”），配置格式如下：

```
srcIP1,dstIP1=srcPort0,srcPort1,...,srcPortN
srcIPN,dstIPN=srcPort0,srcPort1,...,srcPortN
```

-  该文件支持的最大配置行数为128*1024=131072。

-  每个<srcIP,dstIP>地址对最多支持配置32个端口，但建议不超过8个端口。QP个数超过8时，无法确保性能收益，且可能导致内存占用过多从而引发业务运行失败。

-  每个<srcIP,dstIP>地址对在该文件中仅允许出现一次。

-  srcIP、dstIP需要为常规IPv4格式，不支持IPv6格式。

-  srcIP、dstIP支持配置为“0.0.0.0”，代表所有IP地址。

“MultiQpSrcPort.cfg”文件配置示例如下：

```
192.168.100.2,192.168.100.3=61100,61101,61102
192.168.100.4,192.168.100.5=61100,61101,61102,61104
0.0.0.0,192.168.100.122=65515,65516,65513
```

配置示例

export HCCL_RDMA_QP_PORT_CONFIG_PATH=/home/tmp

使用约束

-  该环境变量仅支持单算子调用方式，不支持静态图模式。

-  该环境变量的优先级高于环境变量9.2.2 HCCL_RDMA_QPS_PER_CONNECTION，此环境变量配置后，两个rank间通信时使用的QP个数以“MultiQpSrcPort.cfg”文件中配置的源端口号个数为准。

-  QP相关配置的优先级如下：

管理面多QP配置（通过hccn_tool工具的“-s multi_qp”参数配置） > NSLB的 QP配置（通过hccn_tool工具的"-t nslb-dp"参数配置）> 环境变量 HCCL_RDMA_QP_PORT_CONFIG_PATH > 环境变量 HCCL_RDMA_QPS_PER_CONNECTION。

支持的型号

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas A3 训练系列产品/Atlas A3 推理系列产品

9.2.4 HCCL_MULTI_QP_THRESHOLD

功能描述

rank间RDMA通信使用多QP通信的场景下，开发者可通过本环境变量设置每个QP分担数据量的最小阈值。

该环境变量需要配置为整数，取值范围：[1,8192]，默认值：512，单位：KB。

-  如果“(rank间单次通信数据量 / HCCL_RDMA_QPS_PER_CONNECTION取值) < HCCL_MULTI_QP_THRESHOLD取值”，则HCCL执行时会自动减少QP个数，使得每个QP上分担的数据量大于等于HCCL_MULTI_QP_THRESHOLD的取值，例如：

rank间单次通信数据量为1MB，HCCL_RDMA_QPS_PER_CONNECTION配置为 4，HCCL_MULTI_QP_THRESHOLD配置为512，此时每个QP最少要求分担512KB 的数据量，则HCCL执行时，会减少QP个数为2，仅使用2个QP进行rank间的数据传输。

-  当rank间数据量小于HCCL_MULTI_QP_THRESHOLD时使用单QP传输。

-  当每个QP分担的数据量大于512KB时，使用HCCL Test工具进行RDMA流量测试时 （仅测试跨机流量，不使用HCCS链路），多QP场景的下发调度开销相对于单QP 场景性能劣化小于3%。

说明

可通过环境变量9.2.2 HCCL_RDMA_QPS_PER_CONNECTION或9.2.3 HCCL_RDMA_QP_PORT_CONFIG_PATH开启多QP通信。

配置示例

export HCCL_MULTI_QP_THRESHOLD=512

使用约束

该环境变量仅支持单算子调用方式，不支持静态图模式。

支持的型号

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas A3 训练系列产品/Atlas A3 推理系列产品

9.3 网络相关

9.3.1 HCCL_IF_IP

功能描述

当通信域的创建方式为“基于root节点信息创建”时，可通过此环境变量配置HCCL初始化时Host使用的通信IP地址。此IP地址用于与root节点通信，以完成通信域的创建。

格式为字符串，要求为常规IPv4或IPv6格式，目前只支持Host网卡，且只能配置一个 IP地址。

HCCL按照如下优先级顺序选择Host通信网卡：

环境变量HCCL_IF_IP > 环境变量HCCL_SOCKET_IFNAME > docker/lo以外网卡（网卡名字典序升序） > docker网卡 > lo网卡。

须知

如果不配置HCCL_IF_IP或HCCL_SOCKET_IFNAME，系统将按照优先级自动选择网卡。若当前节点选择的网卡与root节点选择的网卡链路不通，将导致HCCL建链失败。

配置示例

export HCCL_IF_IP=10.10.10.1

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas 训练系列产品

Atlas 推理系列产品（针对Atlas 推理系列产品，仅支持Atlas 300I Duo 推理卡。）

9.3.2 HCCL_IF_BASE_PORT

功能描述

当通信域的创建方式为“基于root节点信息创建”时，可以通过该环境变量指定Host 网卡起始端口号，配置后系统默认占用以该端口起始的32个端口进行集群信息收集。

该环境变量需要配置为整数，取值范围为[1024,65520]，请确保分配的端口未被占用。

配置示例

export HCCL_IF_BASE_PORT=50000

使用约束

分布式场景下，HCCL会使用Host服务器的部分端口进行集群信息收集，需要操作系统预留该部分端口。

-  若不通过HCCL_IF_BASE_PORT环境变量指定端口，默认HCCL使用60000-60031 端口，需要执行如下命令预留此范围的操作系统端口： sysctl -w net.ipv4.ip_local_reserved_ports=60000-60031

-  若通过HCCL_IF_BASE_PORT环境变量指定端口，例如指定端口为50000，则 HCCL使用50000-50031端口，需要执行如下命令预留此范围的操作系统端口： sysctl -w net.ipv4.ip_local_reserved_ports=50000-50031

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas 训练系列产品

Atlas 推理系列产品（针对Atlas 推理系列产品，仅支持Atlas 300I Duo 推理卡。）

9.3.3 HCCL_HOST_SOCKET_PORT_RANGE

功能描述

当通信域的创建方式为“基于root节点信息创建”时，开发者可通过此环境变量配置 HCCL在Host侧使用的通信端口。

该环境变量支持配置为具体的端口、端口范围或者字符串“auto”。

-  若指定具体的端口号或端口范围，规划的端口数量建议不小于单个NPU上的HCCL 进程数，端口号取值范围为[1,65535]，且需要确保指定的端口未被其他进程占用。需要注意，[1,1023]为系统保留端口，应避免使用这些端口。

具体的端口号与端口范围可以组合使用，中间使用英文“,”分隔，但逗号之间的端口号/端口范围不能存在范围重叠，配置方式可参见配置示例。

-  若指定为字符串“auto”，代表HCCL使用的Host通信端口由操作系统动态分配。

配置示例

```
//方式一：配置为端口范围。
export HCCL_HOST_SOCKET_PORT_RANGE="60000-60050"
//方式二：具体的端口号与端口范围配合使用，使用英文“,”分隔。
export HCCL_HOST_SOCKET_PORT_RANGE="60000,60050-60100,60150-60160"
//方式三：指定具体的端口号，使用英文“,”分隔。
export HCCL_HOST_SOCKET_PORT_RANGE="56000,56005,56007,56008,56100,56105,56107,56108"
//方式四：操作系统动态分配端口号
export HCCL_HOST_SOCKET_PORT_RANGE="auto"
```

使用约束

-  若业务为单卡多进程场景（即多个业务进程同时共用一个NPU），建议配置此环境变量，否则业务可能会因为端口冲突运行失败。但需要注意，多进程会对资源开销、通信性能产生影响。

-  此环境变量优先级高于9.3.2 HCCL_IF_BASE_PORT，若配置了此环境变量， HCCL在Host侧使用的通信端口以此环境变量为准。

-  针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，若网络中存在MC²通算融合算子（计算和通信融合的算子，例如AllGatherMatmul、 MatmulReduceScatter、AlltoAllAllGatherBatchMatMul等），不支持配置此环境变量。

支持的型号

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas A3 训练系列产品/Atlas A3 推理系列产品

9.3.4 HCCL_NPU_SOCKET_PORT_RANGE

功能描述

当通信域的创建方式为“基于root节点信息创建”时，开发者可通过此环境变量配置 HCCL在NPU侧使用的通信端口。

该环境变量支持配置为具体的端口、端口范围或者字符串“auto”。

-  若指定具体的端口号或端口范围，规划的端口数量建议不小于单个NPU上的HCCL 进程数，端口号取值范围为[1,65535]，且需要确保指定的端口未被其他进程占用。需要注意，[1,1023]为系统保留端口，应避免使用这些端口。

具体端口号与端口范围可以组合使用，中间使用英文“,”分隔，但逗号之间的端口号/端口范围不能存在范围交叉，配置方式可参见配置示例。

-  若指定为字符串“auto”，代表HCCL使用的NPU端口号由操作系统动态分配。

配置示例

```
//方式一：配置为端口范围。
export HCCL_NPU_SOCKET_PORT_RANGE="61000-61050"
//方式二：具体的端口号与端口范围配合使用，使用英文“,”分隔。
export HCCL_NPU_SOCKET_PORT_RANGE="61000,61050-61100,61200-61210"
//方式三：指定具体的端口号，使用英文“,”分隔。
export HCCL_NPU_SOCKET_PORT_RANGE="57000,57005,57007,58008,58100,58105,58107,58108"
//方式四：操作系统动态分配端口号
export HCCL_NPU_SOCKET_PORT_RANGE="auto"
```

使用约束

-  若业务为单卡多进程场景（即多个业务进程同时共用一个NPU），建议配置此环境变量，否则业务可能会因为端口冲突运行失败。但需要注意，多进程会对资源开销、通信性能产生一定的影响。

-  针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，若网络中存在MC²通算融合算子（计算和通信融合的算子，例如AllGatherMatmul、 MatmulReduceScatter、AlltoAllAllGatherBatchMatMul等），不支持配置此环境变量。

支持的型号

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas A3 训练系列产品/Atlas A3 推理系列产品

9.3.5 HCCL_SOCKET_IFNAME

功能描述

配置HCCL初始化时Host使用的通信网卡名，HCCL将通过该网卡名获取Host IP，与 root节点通信，以完成通信域的创建。

开发者可以选取以下规则中的一种进行配置：

-  eth：使用所有以eth为前缀的网卡。

若指定多个网卡前缀，多个网卡前缀间用英文逗号分隔。

例如：export HCCL_SOCKET_IFNAME=eth,enp，表示使用所有以eth或enp为前缀的网卡。

-  ^eth：不使用以eth为前缀的网卡。

若指定多个网卡前缀，多个网卡前缀间用英文逗号分隔。

例如：export HCCL_SOCKET_IFNAME=^eth,enp，表示不使用任何以eth或enp为前缀的网卡。

-  =eth0：使用指定的eth0网卡。

若指定多个网卡，多个网卡间用英文逗号分隔。

例如：export HCCL_SOCKET_IFNAME==eth0,enp0，表示使用eth0网卡或enp0 网卡。

-  ^=eth0：不使用指定eth0网卡。

若指定多个网卡，多个网卡间用英文逗号分隔。

例如：export HCCL_SOCKET_IFNAME=^=eth0,enp0，表示不使用eth0与enp0网卡。

须知

- HCCL_SOCKET_IFNAME中可配置多个网卡，取最先匹配到的网卡作为通信网卡。

- 环境变量HCCL_IF_IP的优先级高于HCCL_SOCKET_IFNAME。

- 如果用户未指定HCCL_IF_IP和HCCL_SOCKET_IFNAME，按照如下优先级选择：

docker/lo以外网卡（网卡名字典序升序） > docker网卡 > lo网卡

需要注意，如果不配置HCCL_IF_IP或HCCL_SOCKET_IFNAME，系统将按照优先级自动选择网卡。若当前节点选择的网卡与root节点选择的网卡链路不通，将导致 HCCL建链失败。

配置示例

```
# 使用eth0或endvnic的网卡
export HCCL_SOCKET_IFNAME==eth0,endvnic
```

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas 训练系列产品

Atlas 推理系列产品（针对Atlas 推理系列产品，仅支持Atlas 300I Duo 推理卡。）

9.3.6 HCCL_SOCKET_FAMILY

功能描述

该环境变量指定通信网卡使用的IP协议，支持如下两种配置：

-  AF_INET：代表使用IPv4协议。

-  AF_INET6：代表使用IPv6协议

缺省使用IPv4协议。

该环境变量有以下两种使用场景：

-  配置HCCL初始化时，Host侧通信网卡使用的IP协议版本。

此场景下，该环境变量需要与HCCL_SOCKET_IFNAME同时使用，当HCCL通过指定网卡名获取Host IP时，通过该环境变量指定使用网卡的socket通信IP协议。

-  配置HCCL初始化时，Device侧通信网卡使用的IP协议版本。

此场景下，如果该环境变量指定的IP协议与实际获取到的网卡信息不匹配，则以实际环境上的网卡信息为准。

例如，该环境变量指定为IPv6协议，但Device侧只存在IPv4协议的网卡，则实际会使用IPv4协议的网卡。

配置示例

```
export HCCL_SOCKET_FAMILY=AF_INET       #IPv4
export HCCL_SOCKET_FAMILY=AF_INET6      #IPv6
```

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas 训练系列产品

Atlas 推理系列产品（针对Atlas 推理系列产品，仅支持Atlas 300I Duo 推理卡。）

9.3.7 HCCL_RDMA_TC

功能描述

用于配置RDMA网卡的traffic class。

该环境变量的取值范围为[0,255]，且需要配置为4的整数倍，默认值为132。

在RoCE V2协议中，该值对应IP报文头中ToS（Type of Service）域。共8个bit，其中，bit[0,1]固定为0，bit[2,7]为DSCP，因此，该值除以4即为DSCP的值。

配置示例

```
# 该环境变量配置为25*4 = 100，则DSCP为25
export HCCL_RDMA_TC=100
```

使用约束

若您调用HCCL C接口初始化具有特定配置的通信域时，通过“HcclCommConfig”的 “hcclRdmaTrafficClass”参数配置了RDMA网卡的traffic class，则以通信域粒度的配置优先。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas 训练系列产品

Atlas 推理系列产品（针对Atlas 推理系列产品，仅支持Atlas 300I Duo 推理卡。）

9.3.8 HCCL_RDMA_SL

功能描述

用于配置RDMA网卡的service level，该值需要和网卡配置的PFC优先级保持一致，若配置不一致可能导致性能劣化。

该环境变量需要配置为整数，取值范围：[0,7]，默认值：4。

配置示例

```
# 优先级配置为3
export HCCL_RDMA_SL=3
```

使用约束

若您调用HCCL C接口初始化具有特定配置的通信域时，通过“HcclCommConfig”的 “hcclRdmaServiceLevel”参数配置了RDMA网卡的service level，则以通信域粒度的配置优先。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas 训练系列产品

Atlas 推理系列产品（针对Atlas 推理系列产品，仅支持Atlas 300I Duo 推理卡。）

9.3.9 HCCL_RDMA_TIMEOUT

功能描述

用于配置RDMA网卡重传超时时间的系数timeout。

RDMA网卡重传超时时间最小值的计算公式为：4.096μs * 2^timeout，其中timeout为该环境变量配置值，且实际重传超时时间与用户网络状况有关。

-  针对Atlas A3 训练系列产品/Atlas A3 推理系列产品，该环境变量配置为整数，取值范围为[5,20]，默认值为20。

-  针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，该环境变量配置为整数，取值范围为[5,20]，默认值为20。

-  针对Atlas 训练系列产品，该环境变量配置为整数，取值范围为[5,24]，默认值为 20。

-  针对Atlas 推理系列产品，该环境变量配置为整数，取值范围是[5,24]，默认值为 20。

配置示例

```
# RDMA网卡重传超时时间的系数配置为6，则网卡启用RDMA功能时，重传超时时间最小值为：4.096μs * 2^6
export HCCL_RDMA_TIMEOUT=6
```

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas 训练系列产品

Atlas 推理系列产品（针对Atlas 推理系列产品，仅支持Atlas 300I Duo 推理卡。）

9.3.10 HCCL_RDMA_RETRY_CNT

功能描述

用于配置RDMA网卡的重传次数，需要配置为整数，取值范围为[1,7]，默认值为7。

配置示例

```
#重传次数配置为5
export HCCL_RDMA_RETRY_CNT=5
```

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas 训练系列产品

Atlas 推理系列产品（针对Atlas 推理系列产品，仅支持Atlas 300I Duo 推理卡。）

9.4 调试相关

9.4.1 HCCL_DIAGNOSE_ENABLE

功能描述

此环境变量用于配置集合通信是否缓存部分任务的详细信息，以便任务执行失败时， 打印详细日志，用于问题定位。

支持如下取值：

-  1：代表开启集合通信缓存。

-  0：代表不开启集合通信缓存。

默认值为“0”。

需要注意，此环境变量开启后会对性能产生影响。

配置示例

export HCCL_DIAGNOSE_ENABLE=1

使用约束

最多保存最新的2000个算子信息。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

9.4.2 HCCL_ENTRY_LOG_ENABLE

功能描述

此环境变量用于控制是否实时打印通信算子的调用行为日志。

-  1：代表实时打印通信算子的调用行为日志，即调用一次通信算子，打印一条运行日志。

-  0：代表不打印通信算子的调用行为运行日志。

默认值为“0”。

HCCL的默认运行日志存储路径为：$HOME/ascend/log/run/plog/plog-pid_*.log，关于日志的详细说明可参见《日志参考》。

配置示例

export HCCL_ENTRY_LOG_ENABLE=1

使用约束

仅用于集合通信算子的单算子调用场景。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas 训练系列产品

Atlas 推理系列产品（针对Atlas 推理系列产品，仅支持Atlas 300I Duo 推理卡。）

9.4.3 HCCL_DEBUG_CONFIG

功能描述

启用此环境变量后，运行日志（即“$HOME/ascend/log/run”目录下的日志）将包含 HCCL特定子模块的详细运行信息。目前支持ALG或alg（算法编排模块）、TASK或

task（任务编排模块）、RESOURCE或resource（资源管理模块，包括资源的申请和释放操作）几个配置项。

该环境变量支持如下两种形式的配置：

```
●
正向配置：支持配置1个或多个模块，各模块间使用英文逗号分隔，其中TASK
（或task）、ALG（或alg）、RESOURCE（或resource）不区分大小写。
# 运行日志中记录task模块的运行信息。
export HCCL_DEBUG_CONFIG="TASK"
# 运行日志中记录alg、task、resource模块的运行信息。
export HCCL_DEBUG_CONFIG="alg,task,resource"
●
反向配置：在第一个模块名前面加上“^”，表示除了配置的子模块外，运行日志
中会记录其他模块的详细运行信息。
# 运行日志中记录除了task模块之外的其他所有模块的运行信息（当前版本代表仅记录alg、resource模块
的运行信息）。
export HCCL_DEBUG_CONFIG="^task"
# 运行日志中记录除了task与alg模块之外的其他所有模块的运行信息（当前版本代表记录resource模块的
运行信息）。
export HCCL_DEBUG_CONFIG="^task,alg"
```

注意：环境变量配置时，不允许存在多余空格，否则配置无效，例如：export HCCL_DEBUG_CONFIG="alg, task "，task前后存在多余空格，此环境变量配置无效。

配置示例

export HCCL_DEBUG_CONFIG="ALG,TASK,RESOURCE"

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

9.4.4 HCCL_DFS_CONFIG

功能描述

HCCL提供了多种故障检测功能的开关设置，包括建链故障探测时间配置、集群心跳监测开关以及进程卡死检测开关等。这些检测功能开启后，能够在业务出现异常时快速定位并显示故障信息，有助于问题及时排查处理。

该环境变量有以下四个配置项：

-  connection_fault_detection_time：建链故障探测时间。

HCCL会在建链超时时启动建链失败根节点定位能力，并将失败根节点信息传播。 整个过程耗时为：“connection_fault_detection_time”参数取值 + 10s的根节点信息传播时间。

“connection_fault_detection_time”参数支持的取值：0，[20, 7200]。单位s， 默认为20。

该参数配置为“0”时，代表关闭建链故障探测功能，即建链失败时无额外等待时间，建链进程立即退出。

-  cluster_heartbeat：集群心跳监测开关，用于通信操作执行超时的情况下，扩散故障信息，并在运行日志中记录故障根节点信息。

该参数支持两种取值：on（开启心跳监测功能）、off（关闭心跳监测功能），默认值为on。

说明：关闭集群心跳监测开关后，通信操作执行超时的异常情况无法探测，集群故障扩散能力丢失，且根节点故障信息不会记录到运行日志中。

-  stuck_detection：进程卡死检测开关。

该参数支持两种取值：on（开启进程卡死检测能力）、off（关闭进程卡死检测能力），默认值为on。

对于通信性能非常敏感的场景，可通过此参数关闭进程卡死检测能力，但需要注意，关闭进程卡死检测能力后，不会再主动探测上报业务异常卡死故障。

-  inconsistent_check：算子下发不一致检测开关。

该参数支持两种取值：on（开启进程算子下发不一致检测能力）、off（关闭进程算子下发不一致检测能力），默认值为off。

通过此参数可以开启进程算子下发不一致检测能力，但会产生一定的性能劣化。 需要注意的是，默认情况下，关闭此开关后，不再主动检测并记录算子下发不一致的问题。

说明：此功能不支持检测HcclBatchSendRecv算子和图模式场景，且开启后会生成数据缓存，占用HOST侧内存。

须知

本检测功能仅用于辅助定位集群故障点位置，在某些复杂场景下可能不是集群业务失败的根因位置。请基于探测事件的生成时间、被检测节点的具体报错进一步确认故障根节点位置。

配置示例

```
export
HCCL_DFS_CONFIG="connection_fault_detection_time:30,cluster_heartbeat:on,stuck_detection:on,inconsisten
t_check:off"
```

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

9.5 可靠性相关

9.5.1 HCCL_OP_RETRY_ENABLE

功能描述

此环境变量用于配置是否开启HCCL算子的重执行特性。HCCL算子重执行以通信域为粒度，当通信算子执行报SDMA或者RDMA CQE类型的错误时，HCCL会尝试重新执行此通信算子。

在集群环境中，可能会存在硬件闪断的情况，此时通信算子会执行报错，通过此环境变量开启HCCL的重执行特性，可以更好地避免由于硬件闪断造成的通信中断，提升通信稳定性。HCCL算子重执行实际就是提供一个软件层面的尽力而为的故障恢复手段， 执行示意图如下所示：

图9-1 重执行流程示意图

主要步骤有如下三步：

1. 故障发现：AI CPU检测到故障信号，通知Host开始准备进入重执行流程。

2. 集群管理：Host通过Host Socket进行信息交互，并判断当前故障算子是否满足一系列重执行条件，详细可参见重执行使用须知。

3. 重新下发：通知AI CPU Kernel重新下发SQE、WQE，进行HCCL算子重执行。

配置说明

通过此环境变量，开发者可以在Server间、超节点间两个物理层级的通信域中配置是否开启重执行特性，每个层级支持配置两种状态：开启或关闭。

配置方法如下：

export HCCL_OP_RETRY_ENABLE="L1:0,L2:0"

-  L1代表通信域的物理范围为Server间通信域，取值为0表示通信域内Server间通信 task不开启重执行，取值为1表示通信域内Server间通信task开启重执行，默认值为0。

-  L2代表通信域的物理范围为超节点间通信域，取值为0表示通信域内超节点间通信 task不开启重执行，取值为1表示通信域内超节点间通信task开启重执行，默认值为0。

L2配置为“1”时，超节点间通信若某一Device网卡故障，重执行时会使用备用 Device网卡进行通信，称之为“借轨通信”。备用网卡为属于同一NPU中的另一

个Die网卡，借轨通信正常执行的条件以及借轨通信的影响详细可参见借轨通信使用须知。

– 如果通信域的创建方式为“基于rank table创建通信域”，需要开发者在rank table文件中通过“backup_device_ip”参数配置备用网卡。

– 如果通信域的创建方式为“基于root节点信息创建通信域”，会自动将同一 NPU下的两个Die互为备用网卡，无需开发者手工配置。

另外，开发者可以通过环境变量9.5.2 HCCL_OP_RETRY_PARAMS配置第一次重执行的等待时间、最大重执行的次数以及两次重执行的间隔时间。

配置建议：

-  开启重执行特性后会有一定的性能损失，针对Atlas A3 训练系列产品/Atlas A3 推理系列产品，Server间与超节点间，会经过光互联域，稳定性较低，建议开启 HCCL重执行。

-  此环境变量在各个超节点上的配置需要保持一致，否则超节点间建链会超时。

重执行使用须知

开启HCCL重执行特性时，需要满足以下约束条件，约束条件不满足时重执行会失败。

1. 通信算法的编排展开位置在Device的AI CPU计算单元，重执行特性仅在AI CPU调度模式下使能，需要通过环境变量HCCL_OP_EXPANSION_MODE设置，非AI CPU调度模式下会采用无重执行流程。 export HCCL_OP_EXPANSION_MODE="AI_CPU"

2. 基于rank table创建通信域的场景下，rank table中“host_ip”字段必须配置，否则重执行不生效，走无重执行流程。

3. 通信算子的输入内存在执行过程中不能存在被污染的风险。

一个集合通信算子是一系列任务的组合，HCCL重执行以通信算子为粒度，从算子的输入内存开始将一个通信算子的系列任务重新执行一遍。若通信算子的输入内存在执行过程中存在被污染的风险，可能会造成重执行失败、系统报错退出。

输入内存存在被污染风险的场景主要有以下几种：

– 开启零拷贝功能的场景：零拷贝功能开启后，ReduceScatter和AllReduce算子会修改用户的输入内存，因此这两类算子无法支持重执行。

– 包含In-Place操作的场景：此场景下，算子的输入和输出共享同一块内存，例如PyTorch的ReduceScatter/AllGather算子，所以包含In-Place操作的场景也不支持重执行。

– 图模式场景：在图模式下，通信可以直接在算子的输入输出上进行，例如 PyTorch的AllReduce算子，其入参tensor即作为算子的输入，又作为算子的输出，在算子的通信过程中，部分结果写入后，tensor内容就会发生变化， 如果在污染的input上重新执行一遍，会得到错误的计算结果。所以此场景也不支持重执行。

4. 故障发生时通信域内所有rank都停在同一个通信算子。若不同的rank停在不同的通信算子上，则不能重执行。

故障发生的时刻是不可预测的，发生故障时，整个通信域各rank处于什么状态与重执行的成功率相关。以下图的通信域为例，包含三个rank，表9-6分别列举故障发生在不同时刻的重执行情况。

图9-2 通信域故障示意图1

表9-6 通信域故障重执行情况

| 故障发生时刻 | 是否可重执行 | 重执行的算子 |
| --- | --- | --- |
| A | 是 | HCCL OP1。 由于计算算子感知不到链路故障，直到执行到通信算子HCCL OP1时感知到链路故障，此时三个rank都停止在HCCL OP1，满足重执行条件并启动重执行。 |
| B | 是 | HCCL OP1。 rank0与rank2继续执行直到通信算子HCCL OP1， rank1也停止在HCCL OP1，满足重执行条件并启动重执行。 |
| C | 是 | HCCL OP1。 |
| D | 否 | rank0和rank1的HCCL OP1已执行完成，D时刻故障发生时，会继续执行到HCCL OP2，而rank2仍然停在 HCCL OP1，不满足重执行条件。 |
| E | 是 | HCCL OP3。 三个rank都继续执行，最终停止在HCCL OP3，满足重执行条件并启动重执行。 |

下面说明下集合通信为什么不能完全保证故障发生时停止在同一个通信算子，以集合通信常见的算法RHD（Recursive Halving-Doubling）为例。

图9-3 通信域故障示意图2

四个AI Server，每个AI Server一个rank组成四个rank的通信域，假设故障刚好发生在HD算法的第一步数据交换后，则会出现以下情况：

rank2和rank3能正常运行结束，而rank0和rank1无法运行结束。rank2和rank3后续的计算算子或通信算子，都有可能使用任意内存，并且再次执行时在rank2、 rank3上无法找到对应的上下文信息。所以如果故障发生时刻如上图，则不能进行重执行。

5. 判断Host侧socket网络通信是否正常。重执行时会使用Host侧socket通信进行通信域中各卡状态的协商，如果socket网络故障，则无法进行重执行。

6. 确保故障的链路已恢复，例如路由收敛成功，光模块闪断恢复成功或者借用备用网卡通信成功等。如果故障的链路无法恢复，再次执行通信任务仍然会失败，当重执行次数超过设置的最大重传次数后（可参见环境变量 HCCL_OP_RETRY_PARAMS），重执行失败。

说明

-  若Host侧调试日志中出现关键字为“[OpRetry]...timeout”的ERROR错误信息，说明HCCL 重执行过程中Host侧socket通信异常，此时可以搜集通信域内所有节点的日志，进一步定位故障发生位置。

-  若Host侧调试日志中出现关键字为“can not retry”的ERROR错误信息，说明当前场景不满足HCCL重执行条件。

Host侧应用程序产生的调试日志默认存储路径为：$HOME/ascend/log/debug/plog/。

借轨通信使用须知

1. 为了确保借轨通信功能正常执行，需要满足如下条件：

– 备用网卡的通信链路正常。

– 互为主备的Device均需在业务可见范围内。

例如，NPU1中包含Device0与Device1两个Die，互为主备，假设通过环境变量ASCEND_RT_VISIBLE_DEVICES指定了业务可见Device为Device0，Device1 不对业务可见，则借轨功能无法执行。

2. 如果通信过程中发生了借轨（假设某个NPU的Die0网卡故障，启用了备用的Die1 网卡），原Die0的网卡流量也会通过Die1网卡收发，导致Die1的流量增大，总体性能会由于物理带宽减半、端口冲突导致下降。

3. 开启借轨通信场景下，若NPU0的Die0网卡故障，会切换到其备用网卡Die1，由于两个NPU之间的通信要求本端与对端同时切换为备用网卡，因此NPU1也会从 Die0切换为Die1，即“图示二”所示。但如果Die0与Die1之间本身就存在通信任务，此时借轨功能无法执行。

图9-4 借轨通信切换示例

4. 开启借轨通信功能时，建议一个NPU的两个Die分配给同一个训练或推理任务。

如果同一个NPU的两个Die分给两个不同的训练或推理任务，一个任务发生故障， 会借用另一个任务的网卡，两个任务均会发生一定程度的性能下降。

5. 同一NPU仅支持发生一次借轨，且不支持回切。

如图9-5所示，“图示一”中NPU0 -> NPU1间通信链路故障，启用了备用链路， 发生借轨，通信正常进行；若再发生“图示二”所示故障，则不再支持借轨，会报错退出。

图9-5 同一NPU 仅支持一次借轨示例

异常处理

若开启重执行特性后，出现"[OpRetryConnection][RecvAckTag] Recv unmatched ack"的错误，可能是由于HCCL通信时使用的默认端口被占用，导致HCCL连接了错误的Server，解决方法如下：

1. 使用“sysctl -w net.ipv4.ip_local_reserved_ports”命令预留HCCL使用的默认端口60000-60015，避免端口被操作系统随机分配。 sysctl -w net.ipv4.ip_local_reserved_ports=60000-60015

2. 如果前一种方法仍出现该错误，那么建议使用HCCL_IF_BASE_PORT环境变量修改HCCL使用的默认端口，同时使用“sysctl -w net.ipv4.ip_local_reserved_ports”命令预留指定的端口。
\# 例如指定HCCL使用以17777端口开始的连续16个端口 export HCCL_IF_BASE_PORT=17777
\# 预留17777-17792共16个端口 sysctl -w net.ipv4.ip_local_reserved_ports=17777-17792

其他约束

若您调用HCCL C接口初始化具有特定配置的通信域时，通过“HcclCommConfig”的 “hcclRetryEnable”参数配置了是否开启HCCL算子的重执行特性，则以通信域粒度的配置优先。

重执行对整网性能说明

请参见9.7.1 通信算子重执行对整网性能说明。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

9.5.2 HCCL_OP_RETRY_PARAMS

功能描述

当开发者通过环境变量9.5.1 HCCL_OP_RETRY_ENABLE开启了HCCL的算子重执行特性时，可通过本环境变量配置第一次重执行的等待时间、最大重执行的次数以及两次重执行的间隔时间。

配置方法如下：

export HCCL_OP_RETRY_PARAMS="MaxCnt:3,HoldTime:5000,IntervalTime:1000"

-  MaxCnt：最大重传次数，uint32类型，取值范围为[1,10]，默认值为1，单位次。

-  HoldTime：从检测到通信算子执行失败到开始第一次重新执行的等待时间， uint32类型，取值范围[0,60000]，默认值为5000，单位ms。

-  IntervalTime：同一个通信算子两次重执行的间隔时间，uint32类型，取值范围 [0,60000]，默认值为1000，单位ms。

配置示例

export HCCL_OP_RETRY_PARAMS="MaxCnt:5,HoldTime:5000,IntervalTime:5000"

使用约束

-  仅通过环境变量9.5.1 HCCL_OP_RETRY_ENABLE开启了HCCL的重执行特性时 （开启任一层级的重执行特性即可），此环境变量才生效。

-  若您调用HCCL C接口初始化具有特定配置的通信域时，通过 “HcclCommConfig”的“hcclRetryParams”参数配置了第一次重执行的等待时间，则以通信域粒度的配置优先。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

9.6 安全相关

9.6.1 HCCL_WHITELIST_DISABLE

功能描述

配置在使用HCCL时是否开启通信白名单。

-  0：开启白名单，校验HCCL通信白名单，只有在通信白名单中的IP地址才允许进行集合通信。

-  1：关闭白名单，无需校验HCCL通信白名单。

缺省值为1，默认关闭白名单。如果开启了白名单校验，需要通过 HCCL_WHITELIST_FILE指定白名单配置文件路径。

配置示例

export HCCL_WHITELIST_DISABLE=1

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas 训练系列产品

Atlas 推理系列产品（针对Atlas 推理系列产品，仅支持Atlas 300I Duo 推理卡。）

9.6.2 HCCL_WHITELIST_FILE

功能描述

当通过HCCL_WHITELIST_DISABLE开启了通信白名单校验功能时，需要通过此环境变量配置指向HCCL通信白名单配置文件的路径，只有在通信白名单中的IP地址才允许进行集合通信。

HCCL通信白名单配置文件格式为：

{ "host_ip": ["ip1", "ip2"], "device_ip": ["ip1", "ip2"] }

其中：

-  device_ip为预留字段，当前版本暂不支持。

-  IP地址格式为点分十进制。

注意

白名单IP需要指定为集群通信使用的有效IP。

配置示例

export HCCL_WHITELIST_FILE=/home/test/whitelist

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品（针对Atlas A2 训练系列产品/Atlas A2 推理系列产品，仅支持Atlas 800T A2 训练服务器、Atlas 900 A2 PoD 集群基础单元、Atlas 200T A2 Box16 异构子框。）

Atlas 训练系列产品

Atlas 推理系列产品（针对Atlas 推理系列产品，仅支持Atlas 300I Duo 推理卡。）

9.7 参考

9.7.1 通信算子重执行对整网性能说明

开启HCCL通信算子重执行功能后，整网端到端性能的变化与模型的切分部署方式密切相关，本节详细讲述重执行功能与网络性能的关系。

定义“关键通信域”

关键通信域为：该通信域性能的变化将会带来整网端到端性能的较大的变化。意味着该通信域非常重要，是整网的性能瓶颈。

一般而言，整网有多个通信域，多个通信域中往往存在1个关键通信域，本节性能分析就围绕该“关键通信域”展开。

如下图所示：

上述profiling中实际发生通信的有4个通信域。分别是Group_777、Group_1289、 Group_257以及Group_9。

Group_1289中执行的BatchSendRecv算子，是PipelineParallel引入的，一般而言是异步通信，与计算可以异步发生，而且时间占比不大，不是关键通信域。

Group_777和Group_9，算子执行操作较少，对全局的影响较小，也不是关键通信域。

由此能够判断出，Group_257就是“关键通信域”。如果该通信域性能劣化，则会直接影响整网端到端性能。

整网性能劣化与“关键通信域”的关系

-  关注点1：关键通信域是否开了重执行。

一些常见的部署方式，例如张量并行（TP：Tensor Parallelism）叠加数据并行 （Data Parallelism：DP），其中TP是“关键通信域”，如果TP的范围在Server 内（TP<=16），由于Server内不会开启通信算子重执行，所以不会影响端到端性能。

而非关键通信域，对整网的性能影响很小。例如以下为实验室测试模型的数据：

| 模型 | 切分方式 | 劣化比例 | 说明 |
| --- | --- | --- | --- |
| Llama3-8B (运行在64die 规模集群上) | TP=16（关键通信域） DP=4 | 0.03% | 仅非关键通信域DP开启重执行，对端到端性能影响较小。 |
| GPT4_dropLess (运行在128die 规模集群) | TP=8（关键通信域） PP=1 EP=1 CP=16 | 0.99% | 仅非关键通信域CP（Context Parallelism，上下文并行）开启重执行，对端到端性能影响较小。 |
| Qwen3-moe-235B （运行在 128die规模集群） | TP=8（关键通信域） PP=1 EP=64 | -0.1% | 仅非关键通信域EP（Expert Parallelism，专家并行）开启重执行，对端到端性能影响较小。 |

-  关注点2：关键通信域的通信展开和计算能否重叠。

如果关键通信域开了重执行，那么该通信域的性能一定会有劣化；但是该劣化是否会引发整网劣化，还需要看该关键通信域的AI CPU展开是否能够与计算重叠 （overlap）。

单个通信域开了重执行后，最大的差异是由异步展开模式变为同步展开模式，如下图，即从上面的方式变为下面的方式。

图9-6 重执行开启后算子展开方式变化

通信展开时间能否被计算掩盖，是决定该通信域是否对端到端性能有影响的关键因素，具体需要结合计算算子的情况（模型结构）进行分析。

如下图所示，计算算子耗时仅50us，由于AI CPU展开模式带来的前后通信算子之间的空隙有150us，那么“150-50=100us”是重执行引入的开销。这个开销又是在“关键通信域”上，就会引发端到端劣化。

但是，这个劣化到底是多少，需要看关键通信域的算子在整网中的占比（与模型结构及部署方式强相关），以及这个维度的展开是否能与计算overlap。

例如，同样是EP64切分，不同的模型就有不同的劣化效果。

| 模型 | 切分方式 | 劣化比例 | 说明 |
| --- | --- | --- | --- |
| DeepSeekV3 （运行在 64die规模集群） | EP=64 | 0.06% | 关键通信域EP开重执行，但该模型计算时间长，重执行开销能够被计算掩盖，整网端到端性能劣化不严重。 |
| qwen3-moe-30b (运行在 64die规模集群) | EP=64 | 3% | 关键通信域EP开重执行，重执行开销不能被计算掩盖，整网端到端有性能劣化。 |

由此可见，模型端到端影响因素与模型结构强相关，重执行对整网性能的影响需要根据实际情况进行评估。

---

## 10 AOE调优

10 AOE 调优

场景说明

TUNE_BANK_PATH

REPEAT_TUNE

AOE_MODE

10.1 场景说明

本节描述推理与训练场景下，使用AOE工具进行性能调优时，AOE调优工具提供的可用环境变量。另外，调优过程中，您也可以使用编译或执行相关的环境变量。

10.2 TUNE_BANK_PATH

功能描述

可通过此环境变量指定调优后自定义知识库的存储路径。

设置的存储路径必须为绝对路径或相对于执行AOE调优引擎所在路径的相对路径，配置的路径需要为已存在的目录，且执行用户具有读、写、执行权限。若配置的 TUNE_BANK_PATH路径不存在或用户无权限，则调优进程会报错并退出。

-  子图自定义知识库

– 若不配置此环境变量，请使用env命令查询ASCEND_CACHE_PATH是否存在，若存在，自定义知识库存储在：${ASCEND_CACHE_PATH}/aoe_data； 若不存在，自定义知识库默认存储在：${HOME}/Ascend/latest/data/aoe/custom/graph/${soc_version}。

– 若配置了此环境变量，自定义知识库存储在该环境变量路径下。

-  算子自定义知识库

– 若不配置此环境变量，请使用env命令查询ASCEND_CACHE_PATH是否存在，若存在，自定义知识库存储在：${ASCEND_CACHE_PATH}/aoe_data/${soc_version}；若不存在，自定义知识库默认存储在：${HOME}/Ascend/latest/data/aoe/custom/op/${soc_version}。

– 若配置此环境变量，则调优后的最优策略存储在配置路径的${soc_version}目录。

说明

在多用户共享知识库场景下，共享知识库的用户需要设置TUNE_BANK_PATH为同一路径，并且对配置的路径具有读、写权限。

若调优时自定义了知识库路径，后续进行模型转换时，若想直接使用自定义知识库，也需要配置此环境变量。

配置示例

export TUNE_BANK_PATH=/home/HwHiAiUser/custom_tune_bank

调优前设置该环境变量，作用是指定自定义的知识库存储路径。设置后，会在 TUNE_BANK_PATH指定的目录下，生成如下结构的目录和文件。

调优后设置该环境变量，作用是使用已有的自定义知识库，请确保TUNE_BANK_PATH 指定的目录结构如下。

```
├──Ascendxxx  //表示soc_version，以实际生成的名字为准。该文件夹下存放的是算子知识库。
│   ├── cube
│   │   ├── op1.bin //op1，op2，op3表示生成的算子知识库名称，以实际生成的文件名为准。
│   │   ├── op1.json
│   │   ├── op2.bin
│   │   └── op2.json
│   └── unified_bank
│       └── op3.json
└── subgraph.json //subgraph表示生成的子图知识库名称，以实际生成的文件名为准。
```

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 200I/500 A2 推理产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

10.3 REPEAT_TUNE

功能描述

是否重新发起调优，此环境变量在开启子图调优或算子调优的场景下生效。

如果知识库（内置或者自定义）中已经存在网络模型中的调优case（针对某shape的调优策略），则会跳过此case的调优流程，若想重新发起调优，可设置此环境变量为 True。例如某些算子进行了逻辑的变更，如GEMM算子新增了支持ND的输入，该情况下需要设置此环境变量后，重新发起调优。

取值范围：

-  True

-  False

默认值为“False”。

配置示例

export REPEAT_TUNE=False

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 200I/500 A2 推理产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

10.4 AOE_MODE

功能描述

在线推理与训练场景下，可通过此环境变量指定AOE调优模式，支持如下取值：

-  1：子图调优

-  2：算子调优

-  4：梯度切分调优

配置示例

export AOE_MODE=2

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品（AOE_MODE取值仅支持1和2）

Atlas A2 训练系列产品/Atlas A2 推理系列产品（AOE_MODE取值仅支持2和4）

Atlas A3 训练系列产品/Atlas A3 推理系列产品（AOE_MODE取值仅支持2）

---

## 11 AMCT模型压缩

11 AMCT 模型压缩

场景说明

AMCT_LOG_FILE_LEVEL

AMCT_LOG_LEVEL

DUMP_AMCT_RECORD

AMCT_LOG_DUMP

11.1 场景说明

本节描述使用AMCT工具进行模型压缩时，AMCT工具提供的可用环境变量。

11.2 AMCT_LOG_FILE_LEVEL

功能描述

控制日志文件（PyTorch框架：amct_pytorch.log；Caffe框架：amct_caffe.log； ONNX：amct_onnx.log）的信息级别以及生成精度仿真模型时，对应量化层生成的日志文件信息级别。

取值为：

-  DEBUG：输出DEBUG/INFO/WARNING/ERROR级别的运行信息。包括详细的流程信息、量化层及对应的处理阶段（融合，参数量化或者数据量化等）。

-  INFO：（默认值）输出INFO/WARNING/ERROR级别的运行信息。概要的量化处理信息，包含量化的阶段等信息。

-  WARNING：输出WARNING/ERROR级别的运行信息。量化处理过程中的警告信息。

-  ERROR：输出ERROR级别的运行信息。量化处理过程中的错误信息。

配置示例

export AMCT_LOG_FILE_LEVEL=INFO

使用约束

无

支持的型号

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

11.3 AMCT_LOG_LEVEL

功能描述

控制屏幕输出的信息级别。该环境变量仅适用于PyTorch框架、Caffe框架、ONNX网络模型的量化。

取值为：

-  DEBUG：输出DEBUG/INFO/WARNING/ERROR级别的运行信息。详细的流程信息，包括量化层及对应的处理阶段（融合，参数量化或者数据量化等）。

-  INFO：（默认值）输出INFO/WARNING/ERROR级别的运行信息。概要的量化处理信息，包含量化的阶段等信息。

-  WARNING：输出WARNING/ERROR级别的运行信息。量化处理过程中的警告信息。

-  ERROR：输出ERROR级别的运行信息。量化处理过程中的错误信息。

配置示例

export AMCT_LOG_LEVEL=INFO

使用约束

无

支持的型号

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

11.4 DUMP_AMCT_RECORD

功能描述

控制是否生成权重和数据的量化因子。该环境变量仅适用于MindSpore框架的模型压缩。

取值为：

-  1：生成量化因子文件。

-  0：（默认值）不生成。

量化感知训练场景此环境变量必须配置。

配置示例

export DUMP_AMCT_RECORD=1

使用约束

无

支持的型号

Atlas 训练系列产品

11.5 AMCT_LOG_DUMP

功能描述

控制训练后量化过程中日志落盘等信息的环境变量。该环境变量仅适用于调用 aclgrphCalibration接口进行的量化。

取值为：

-  1：（默认值）日志落盘到当前路径的“amct_log_{timestamp}/amct_acl.log” 文件中，不保存量化因子record文件和graph文件。

-  2：日志落盘到当前路径的“amct_log_{timestamp}/amct_acl.log”文件中，同时在“amct_log_{timestamp}”目录下保存量化因子record文件。

-  3：日志落盘到当前路径的“amct_log_{timestamp}/amct_acl.log”文件中，同时在“amct_log_{timestamp}”目录下保存量化因子record文件和包含量化过程中各阶段图描述信息的graph文件。

配置示例

export AMCT_LOG_DUMP=1

使用约束

无

支持的型号

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

---

## 12 性能数据采集

12 性能数据采集

场景说明

PROFILING_MODE

PROFILING_OPTIONS

12.1 场景说明

Profiling性能分析工具可在推理或训练任务执行过程中进行性能数据的采集，辅助定位系统的软、硬件性能瓶颈，提高性能分析的效率。

本节描述Profiling性能分析工具提供的相关环境变量。

12.2 PROFILING_MODE

功能描述

是否开启Profiling采集功能。

-  true：开启Profiling功能，从PROFILING_OPTIONS读取Profiling的采集选项。

-  false或者不配置：关闭Profiling功能。

-  dynamic：动态采集性能数据时（attach方式），需在训练任务执行前配置该参数。

配置示例

export PROFILING_MODE=true

使用约束

-  此环境变量仅适用于TensorFlow训练和在线推理场景。

-  通过AscendCL接口或者TF Adapter接口参数“profiling_mode”使能Profiling功能的优先级高于该环境变量优先级（PROFILING_MODE=dynamic时除外）。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

12.3 PROFILING_OPTIONS

功能描述

训练或在线推理场景下，开发者可通过PROFILING_OPTIONS环境变量配置Profiling配置选项。

-  output：Profiling采集结果文件保存路径。支持配置绝对路径或相对路径（相对执行命令行时的当前路径）。路径中不能包含特殊字符："\n"、"\f"、"\r"、 "\b"、"\t"、"\v"、"\u007F"。

– 绝对路径配置以“/”开头，例如：/home/output。

– 相对路径配置直接以目录名开始，例如：output。

– 该参数优先级高于ASCEND_WORK_PATH。

– 该路径无需用户提前创建，采集过程中会自动创建。

-  storage_limit：指定落盘目录允许存放的最大文件容量。当Profiling数据文件在磁盘中即将占满本参数设置的最大存储空间或剩余磁盘总空间即将被占满时（总空间剩余<=20MB），则将磁盘内最早的文件进行老化删除处理。

范围[200, 4294967295]，单位为MB，设置该参数时必须带单位，例如200MB。

未配置本参数时，默认取值为Profiling数据文件存放目录所在磁盘可用空间的 90%。

-  training_trace：采集迭代轨迹数据开关，即训练任务及AI软件栈的软件信息，实现对训练任务的性能分析，重点关注前后向计算和梯度聚合更新等相关数据。当采集正向和反向算子数据时该参数必须配置为on。

-  task_trace、task_time：控制采集算子下发耗时和算子执行耗时的开关。涉及在 task_time、op_summary、op_statistic等文件中输出相关耗时数据。配置值：

– on：开启，默认值，和配置为l1的效果一样。

– off：关闭。

– l0：采集算子下发耗时、算子执行耗时数据。与l1相比，由于不采集算子基本信息数据，采集时性能开销较小，可更精准统计相关耗时数据。

– l1：采集算子下发耗时、算子执行耗时数据以及算子基本信息数据，提供更全面的性能分析数据。

当训练profiling mode开启即采集训练Profiling数据时，配置task_trace为on的同时training_trace也必须配置为on。

-  ge_api：采集动态shape算子在Host调度阶段的耗时数据。取值：

– off：关闭，默认为off。

– l0：采集动态shape算子在Host调度主要阶段的耗时数据，可更精准统计相关耗时数据。

– l1：采集动态shape算子在Host调度阶段更细粒度的耗时数据，提供更全面的性能分析数据。

-  hccl：控制通信数据采集开关，可选on或off，默认为off。

说明

此开关后续版本会废弃，请使用task_time开关控制相关数据采集。

-  aicpu：采集AICPU算子的详细信息，如：算子执行时间、数据拷贝时间等。取值 on/off，默认为off。

-  fp_point：指定训练网络迭代轨迹正向算子的开始位置，用于记录前向计算开始时间戳。配置值为指定的正向第一个算子名字。用户可以在训练脚本中，通过 tf.io.write_graph将graph保存成.pbtxt文件，并获取文件中的name名称填入；也可直接配置为空，由系统自动识别正向算子的开始位置，例如"fp_point":""。

-  bp_point：指定训练网络迭代轨迹反向算子的结束位置，记录后向计算结束时间戳，bp_point和fp_point可以计算出正反向时间。配置值为指定的反向最后一个算子名字。用户可以在训练脚本中，通过tf.io.write_graph将graph保存成.pbtxt文件，并获取文件中的name名称填入；也可直接配置为空，由系统自动识别反向算子的结束位置，例如"bp_point":""。

-  aic_metrics：AI Core性能指标采集项，取值如下：

– ArithmeticUtilization：各种计算类指标占比统计。

– PipeUtilization：计算单元和搬运单元耗时占比，该项为默认值。

– Memory：外部内存读写类指令占比。

– MemoryL0：内部L0内存读写类指令占比。

– MemoryUB：内部UB内存读写类指令占比。

– ResourceConflictRatio：流水线队列类指令占比。

– L2Cache：读写L2 Cache命中次数和缺失后重新分配次数。

Atlas 推理系列产品不支持该参数。

Atlas 训练系列产品不支持该参数。

– MemoryAccess：算子在核上访存的带宽数据量。

Atlas 推理系列产品不支持该参数。

Atlas 训练系列产品不支持该参数。

说明

支持自定义需要采集的寄存器，例如： "aic_metrics":"Custom:0x49,0x8,0x15,0x1b,0x64,0x10"。

-  Custom字段表示自定义类型，配置为具体的寄存器值，范围[0x1, 0x6E]。

-  配置的寄存器数最多不能超过8个，寄存器通过“,”区分开。

-  寄存器的值支持十六进制或十进制。

-  l2：控制L2 Cache和TLB页表缓存命中率的开关，可选on或off，默认为off。

– Atlas 推理系列产品：支持采集L2 Cache的命中率

– Atlas 训练系列产品：支持采集L2 Cache的命中率

– Atlas A2 训练系列产品/Atlas A2 推理系列产品：支持采集L2 Cache和TLB页表缓存的命中率；分析AI Core命中L2次数推荐使用aic-metrics=L2Cache。

– Atlas A3 训练系列产品/Atlas A3 推理系列产品：支持采集L2 Cache和TLB页表缓存的命中率；分析AI Core命中L2次数推荐使用aic-metrics=L2Cache。

-  msproftx：控制msproftx用户和上层框架程序输出性能数据的开关，可选on或 off，默认值为off。

需要先在应用程序脚本中添加如下mstx API或msproftx API，推荐使用mstx API。

-  runtime_api：控制runtime API性能数据采集开关，可选on或off，默认为off。可采集runtime API性能数据，包括Host与Device之间、Device间的同步异步内存复制时延等。

-  sys_hardware_mem_freq：片上内存、QoS传输带宽、LLC三级缓存带宽、加速器带宽、SoC传输带宽、组件内存占用等的采集开关。不同产品的采集内容略有差异，请以实际结果为准。范围[1,100]，单位Hz。

已知在安装有glibc<2.34的环境上采集memory数据，可能触发glibc的一个已知 Bug 19329，通过升级环境的glibc版本可解决此问题。

说明

对于以下型号，采集任务结束后，不建议用户增大采集频率，否则可能导致SoC传输带宽数据丢失。

Atlas 200I/500 A2 推理产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

-  llc_profiling：LLC Profiling采集事件，可以设置为：

– read：读事件，三级缓存读速率，默认为read。

– write：写事件，三级缓存写速率。

-  sys_io_sampling_freq：NIC、ROCE数据采集频率。范围[1,100]，单位Hz。

Atlas 推理系列产品：不支持该参数。

Atlas A2 训练系列产品/Atlas A2 推理系列产品：支持采集NIC、ROCE

Atlas A3 训练系列产品/Atlas A3 推理系列产品：支持采集NIC、ROCE

-  sys_interconnection_freq：集合通信带宽数据（HCCS）、SIO数据、PCIe数据采集频率以及片间传输带宽信息采集频率。范围[1,50]，单位Hz。

– Atlas 训练系列产品：支持采集HCCS、PCIe数据。

– Atlas A2 训练系列产品/Atlas A2 推理系列产品：支持采集HCCS、PCIe数据、片间传输带宽信息。

– Atlas A3 训练系列产品/Atlas A3 推理系列产品：支持采集HCCS、PCIe数据、片间传输带宽信息、SIO数据。

-  dvpp_freq：DVPP采集频率。范围[1,100]，单位Hz。

-  instr_profiling：AI Core和AI Vector的带宽和延时采集开关。取值on/off，默认为 off。

– Atlas 训练系列产品：不支持该功能。

– Atlas A2 训练系列产品/Atlas A2 推理系列产品：不支持该开关，通过 instr_profiling_freq控制该功能。

– Atlas A3 训练系列产品/Atlas A3 推理系列产品：不支持该开关，通过 instr_profiling_freq控制该功能。

-  instr_profiling_freq：AI Core和AI Vector的带宽和延时采集开关，配置了采集频率即开启相关采集能力。范围[300,30000]，单位Hz。

– Atlas 训练系列产品：不支持该功能。

– Atlas A2 训练系列产品/Atlas A2 推理系列产品：支持，但 instr_profiling_freq与training_trace、task_trace、hccl、aicpu、fp_point、 bp_point、aic_metrics、l2、task_time、runtime_api互斥，无法同时执行。

– Atlas A3 训练系列产品/Atlas A3 推理系列产品：支持，但 instr_profiling_freq与training_trace、task_trace、hccl、aicpu、fp_point、 bp_point、aic_metrics、l2、task_time、runtime_api互斥，无法同时执行。

-  host_sys：Host侧性能数据采集开关。取值如下，可选其中的一项或多项，选多项时用英文逗号隔开，例如"host_sys": "cpu,mem"。

– cpu：进程级别的CPU利用率。

– mem：进程级别的内存利用率。

-  host_sys_usage：采集Host侧系统及所有进程的CPU和内存数据。取值包括cpu和 mem，可选其中的一项或多项，选多项时用英文逗号隔开。

-  host_sys_usage_freq：配置Host侧系统和所有进程CPU、内存数据的采集频率。 范围[1,50]，默认值50，单位Hz。

说明

-  除动态shape场景外的其他场景，fp_point、bp_point为自动配置项，无需用户手动配置。动态shape场景不支持自动配置fp/bp，需要用户手动设置。

-  在线推理支持task_trace和aicpu，不支持training_trace。

配置示例

```
export PROFILING_OPTIONS='{"output":"/tmp/
profiling","training_trace":"on","task_trace":"on","fp_point":"","bp_point":"","aic_metrics":"PipeUtilization"}'
```

使用约束

-  此环境变量仅适用于TensorFlow训练或在线推理场景。

-  使用此环境变量前，请通过12.2 PROFILING_MODE开启Profiling采集功能。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

---

## 13 日志

13 日志

场景说明

ASCEND_PROCESS_LOG_PATH

ASCEND_SLOG_PRINT_TO_STDOUT

ASCEND_GLOBAL_LOG_LEVEL

ASCEND_MODULE_LOG_LEVEL

ASCEND_GLOBAL_EVENT_ENABLE

ASCEND_LOG_DEVICE_FLUSH_TIMEOUT

ASCEND_HOST_LOG_FILE_NUM

ASCEND_COREDUMP_SIGNAL

ASCEND_LOG_SYNC_SAVE

13.1 场景说明

日志主要用于记录系统的运行过程及异常信息，帮助用户快速定位系统运行过程中出现的问题以及开发过程中的程序调试问题。开发者可通过本节描述的环境变量，控制日志的落盘路径以及日志级别等信息。

13.2 ASCEND_PROCESS_LOG_PATH

功能描述

设置日志落盘路径。

日志存储时如果不存在该目录，会自动创建该目录；如果存在则直接存储。

说明

-  通过执行echo $ASCEND_PROCESS_LOG_PATH命令可以查看环境变量设置的路径。

-  日志落盘优先级为：ASCEND_PROCESS_LOG_PATH > ASCEND_WORK_PATH > 日志默认存储路径（$HOME/ascend/log）

配置示例

export ASCEND_PROCESS_LOG_PATH=$HOME/log/

可指定日志落盘路径为任意有读写权限的目录。

使用约束

仅适用于Ascend EP模式

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

13.3 ASCEND_SLOG_PRINT_TO_STDOUT

功能描述

是否开启日志打印。开启后，日志将不会保存在log文件中，而是将产生的日志直接打印显示。

取值为：

-  0：关闭日志打印，即日志采用默认输出方式，将日志保存在log文件中。

-  1：开启日志打印。

-  其他值为非法值。

说明

-  通过执行echo $ASCEND_SLOG_PRINT_TO_STDOUT命令可以查看环境变量设置的值。

-  若环境变量未配置/配置为非法值/配置为空，表示采用日志默认输出方式。

配置示例

export ASCEND_SLOG_PRINT_TO_STDOUT=1

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

13.4 ASCEND_GLOBAL_LOG_LEVEL

功能描述

设置应用类日志的日志级别及各模块日志级别，仅支持调试日志。

取值为：

-  0：对应DEBUG级别。

-  1：对应INFO级别。

-  2：对应WARNING级别。

-  3：对应ERROR级别，默认为ERROR级别。

-  4：对应NULL级别，不输出日志。

-  其他值为非法值。

说明

-  通过执行echo $ASCEND_GLOBAL_LOG_LEVEL命令可以查看环境变量设置的日志级别。

-  若环境变量未配置/配置为非法值/配置为空，采用默认日志级别。

-  设置为DEBUG级别后，可能会因为日志流量过大影响业务性能。

配置示例

export ASCEND_GLOBAL_LOG_LEVEL=1

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

13.5 ASCEND_MODULE_LOG_LEVEL

功能描述

设置应用类日志的各模块日志级别，仅支持调试日志。

格式为：export ASCEND_MODULE_LOG_LEVEL=module_name=module_level

-  module_name：为模块名，支持设置为GE、ASCENDCL、DRV、RUNTIME等， 详细请参见CANN软件安装目录/include/base/log_types.h。

-  module_level：为对应模块的日志级别，支持设置为如下值。

– 0：对应DEBUG级别。

– 1：对应INFO级别。

– 2：对应WARNING级别。

– 3：对应ERROR级别。

– 4：对应NULL级别，不输出日志。

– 其他值为非法值。

说明

-  等号前后无空格，冒号为英文格式且前后无空格；如果同时设置多个模块日志级别，模块间使用冒号间隔。如果命令行格式错误（如存在除等号和冒号以外其他符号）、包括了不支持的模块名称，则命令行整体不生效。

-  通过执行echo $ASCEND_MODULE_LOG_LEVEL命令可以查看环境变量设置的日志级别。

-  若环境变量未配置/配置为非法值/配置为空，表示采用全局日志级别。 ASCEND_MODULE_LOG_LEVEL环境变量优先级高于ASCEND_GLOBAL_LOG_LEVEL，即如果同时设置，则以ASCEND_MODULE_LOG_LEVEL为准。

-  设置为DEBUG级别后，可能会因为日志流量过大影响业务性能。

-  该环境变量只针对调试日志生效，对运行日志、安全日志不生效。

配置示例

export ASCEND_MODULE_LOG_LEVEL=TBE=0:RUNTIME=0

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

13.6 ASCEND_GLOBAL_EVENT_ENABLE

功能描述

设置应用类日志是否开启Event日志。

取值为：

-  0：关闭Event日志。

-  1：开启Event日志，默认值为1。

-  其他值为非法值。

说明

-  通过执行echo $ASCEND_GLOBAL_EVENT_ENABLE命令可以查看环境变量设置的值。

-  若环境变量未配置/配置为非法值/配置为空，采用默认值。

配置示例

export ASCEND_GLOBAL_EVENT_ENABLE=0

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

13.7 ASCEND_LOG_DEVICE_FLUSH_TIMEOUT

功能描述

指定Device侧应用类日志回传到Host侧的延时时间。

业务进程退出前，系统有2000ms的默认延时将Device侧应用类日志回传到Host侧，超时后业务进程退出。未回传到Host侧的日志直接在Device侧落盘（路径为/var/log/npu/slog）。通过该环境变量可以修改该延时时间，取值范围为[0, 180000]，单位为ms，默认值为2000。

说明

-  通过执行echo $ASCEND_LOG_DEVICE_FLUSH_TIMEOUT命令可以查看环境变量设置的值。

-  若环境变量未配置/配置为非法值/配置为空，表示采用日志默认值。

-  如果业务进程不需要等待所有Device侧应用类日志回传到Host侧，可将环境变量设置为0。

-  针对业务进程退出后仍然有Device侧应用类日志未回传到Host侧这种情况，建议设置更大的延时时间，具体调节的大小可以根据device-app-pid的日志内容进行判断。

配置示例

export ASCEND_LOG_DEVICE_FLUSH_TIMEOUT=5000

使用约束

仅适用于Ascend EP标准形态

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

13.8 ASCEND_HOST_LOG_FILE_NUM

功能描述

Ascend EP场景下，设置应用类日志目录（plog和device-id）下存储每个进程日志文件的数量。

环境变量取值范围为[1, 1000]，默认值为10。

说明

-  通过执行echo $ASCEND_HOST_LOG_FILE_NUM命令可以查看环境变量设置的值。

-  若环境变量未配置/配置为非法值/配置为空，表示采用日志默认值。

-  如果plog和device-id日志目录下存储的单个进程的日志文件数量超过设置的值，将会自动删除最早的日志。另外每个plog-pid_*.log或device-pid_*.log日志文件的大小最大固定为 20MB。如果超过该值，会生成新的日志文件。

配置示例

export ASCEND_HOST_LOG_FILE_NUM=20

使用约束

仅适用于Ascend EP形态

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

13.9 ASCEND_COREDUMP_SIGNAL

功能描述

设置trace处理的core dump信号量。

取值如下：

-  none：关闭表13-1中的信号集。

-  非none的其他值：打开表13-1中的信号集。

trace默认开启堆栈功能，进程触发以下异常场景（信号）时，将栈信息记录在 stackcore_tracer_*.txt文件中。

表13-1 信号集

| 信号 | 信号值 |
| --- | --- |
| SIGINT | 2 |
| SIGQUIT | 3 |
| SIGILL | 4 |
| SIGTRAP | 5 |
| SIGABRT | 6 |
| SIGBUS | 7 |
| SIGFPE | 8 |
| SIGSEGV | 11 |
| SIGTERM | 15 |
| SIGXCPU | 24 |
| SIGXFSZ | 25 |
| SIGSYS | 31 |
| SIGRTMIN+1 | 35 |

若业务部署时，使用到了与表13-1中的信号注册有冲突的功能（比如JVM信号捕获， 如图13-1所示）时，需要通过该环境变量关闭信号注册。

图13-1 jvm 与trace 信号捕获冲突时产生的core dump 堆栈

关闭信号注册后，如果业务发生core dump异常，trace不会生成栈信息文件，需要借助其他手段定位异常。

配置示例

export ASCEND_COREDUMP_SIGNAL=none

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

13.10 ASCEND_LOG_SYNC_SAVE

功能描述

指定日志拥塞处理方式。

-  0：默认处理方式，在日志拥塞或IO访问性能差的情况下，为保证业务性能不劣化，系统可能会丢失日志。

-  1：在日志拥塞或IO访问性能差的情况下，不丢失日志。该方式下，为便于问题定位，建议配置为1。

说明

如果用户通过ASCEND_GLOBAL_LOG_LEVEL、ASCEND_MODULE_LOG_LEVEL调整了日志级别，则系统按照不丢失日志处理

配置示例

export ASCEND_LOG_SYNC_SAVE=1

使用约束

仅适用于Ascend EP形态

支持的型号

Atlas 200I/500 A2 推理产品

Atlas 推理系列产品

Atlas 训练系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

---

## 14 故障信息收集

14 故障信息收集

NPU_COLLECT_PATH

14.1 NPU_COLLECT_PATH

功能描述

在复现问题场景下，使用该环境变量指定故障信息（包括dump图、AI Core算子异常数据、算子编译信息等）的保存路径，可配置为绝对路径或相对路径（此处是相对执行程序或命令的路径），执行用户需对该路径具有读、写、可执行权限，若路径不存在，系统会自动创建该路径中的目录。

注意，使用该环境变量需关注以下事项：

-  设置该环境变量，默认自动开启异常算子dump数据采集功能。如果算子输入或输出包含用户的敏感信息，则存在信息泄露风险。

-  设置该环境变量之后转换模型，在编译om模型时会增加调试信息，导致om模型文件增大，若关注内存规划或内存资源有限时，则在调试完成后及时删除该环境变量。

-  设置该环境变量，仅收集L1 exception dump信息，不收集模型Dump信息、单算子Dump信息、溢出算子Dump信息、L0 exception dump信息。

L1 exception dump信息存放目录的优先级从高到低依次为： NPU_COLLECT_PATH -> ASCEND_WORK_PATH -> 默认路径（指执行程序的当前路径的extra-info目录）

L1 exception dump是普通exception dump，L0 exception dump是Lite exception dump（即轻量化的exception dump），两者都会导出算子输入&输出、workspace数据等信息，但相比L0 exception dump，L1 exception dump的信息更多，开启L1 exception dump时，会在Host应用类日志文件（即plog日志）中打印出各tensor的dtype等信息，还会把算子相关的算子名、kernel都打印出来。

-  设置该环境变量，模型编译时会在线编译算子，不再使用已编译好的算子二进制文件。

在线编译的算子信息（.o和.json文件）存放目录的优先级从高到低依次为： NPU_COLLECT_PATH -> ASCEND_CACHE_PATH -> 默认路径（指${HOME}/atc_data目录）

配置示例

export NPU_COLLECT_PATH=$HOME/demo/

使用约束

-  当调用单算子API（例如aclnn类API）时，会使用已编译好的算子二进制文件，不涉及在线编译算子。

-  若配置NPU_COLLECT_PATH环境变量，图模式下，涉及以下算子，在该环境变量指定的路径下无法生成算子编译文件，包括.o和.json文件。

MatMulAllReduce

MatMulAllReduceAddRmsNorm

AllGatherMatMul

MatMulReduceScatter

AlltoAllAllGatherBatchMatMul

BatchMatMulReduceScatterAlltoAll

-  若配置NPU_COLLECT_PATH环境变量，不支持打开“检测Global Memory是否内存越界”的开关，否则编译出来的模型文件或算子kernel包在使用时会报错。打开“检测Global Memory是否内存越界”的开关有以下方式：

– 使用ATC模型转换工具时，在--op_debug_config参数指定的配置文件中配置 oom，详细配置请参见《ATC离线模型编译工具用户指南》。

– 使用op_compiler算子编译工具时，在--op_debug_config参数指定的配置文件中配置oom，详细配置请参见《算子编译工具用户指南》。

– 使用Ascend Graph方式构图时，在op_debug_config或OP_DEBUG_CONFIG 参数指定的配置文件中配置oom，详细配置请参见《图模式开发指南》。

– 基于TensorFlow的Python API开发的训练脚本迁移到昇腾AI处理器上执行训练时，将op_debug_config参数指定的配置文件中配置oom，详细配置请参见《TensorFlow 1.15模型迁移指南》、《TensorFlow 2.6.5模型迁移指南》。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 200I/500 A2 推理产品

Atlas 推理系列产品

Atlas 训练系列产品

---

## 15 后续版本废弃环境变量

15 后续版本废弃环境变量

GE_USE_STATIC_MEMORY

ENABLE_ACLNN

15.1 GE_USE_STATIC_MEMORY

功能描述

网络运行时使用的内存分配方式，支持以下取值：

-  0（默认值）：动态分配内存，即按照实际大小动态分配。

-  2：静态shape支持内存动态扩展。网络运行时，可以通过此取值实现同一session 中多张图之间的内存复用，即以最大图所需内存进行分配。例如，假设当前执行图所需内存超过前一张图的内存时，直接释放前一张图的内存，按照当前图所需内存重新分配。

-  3：动态shape支持内存动态扩展，解决内存动态分配时的碎片问题，降低动态 shape网络内存占用。

-  4：静态shape和动态shape同时支持内存动态扩展。

默认值是0。

说明

-  该环境变量在后续版本会废弃。

-  多张图并发执行时，不支持配置为“2”和“4”。

-  为兼容历史版本配置，配置为“1”的场景下，系统会按照“2”的方式进行处理。

-  配置为“3”和“4”的场景下，将带来内存收益，但可能导致性能损失。

-  针对TensorFlow训练场景与在线推理场景，此环境变量与配置参数 “static_memory_policy”不可同时使用，否则网络运行会冲突。建议开发者优先使用配置参数“static_memory_policy”设置网络运行时的内存分配方式。

-  针对Ascend Graph构图场景，此环境变量与配置参数“ge.exec.staticMemoryPolicy”不可同时使用，否则网络运行会冲突。建议开发者优先使用配置参数 “ge.exec.staticMemoryPolicy”设置网络运行时的内存分配方式。

配置示例

export GE_USE_STATIC_MEMORY=2

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

15.2 ENABLE_ACLNN

功能描述

该环境变量在后续版本会废弃。

图编译时，通过设置该环境变量，可以决定在图执行时是否调用算子注册的host执行函数来实现host执行逻辑及kernel下发。取值如下：

-  true：图执行时调用算子注册的host执行函数实现host执行逻辑以及kernel下发。

-  false：图执行时仍旧使用GE执行器做算子的kernel下发。

算子支持情况如下：

-  若算子仅支持host侧单算子执行调用接口（信息库中aclnnSupport取值配置为 aclnn_only），配置该环境变量不生效，始终调用host执行函数实现host执行逻辑以及kernel下发。

-  若算子不支持host侧单算子执行调用接口（信息库中未配置aclnnSupport字段），则保持原有使用GE执行器做算子的kernel下发。

-  若算子两种方式都支持，则只有环境变量取值为true+信息库标记aclnnSupport （信息库中aclnnSupport取值配置为support_aclnn）+动态shape（图的shape包含-1或者-2）三个条件都满足，才调用host执行函数实现host执行逻辑以及kernel 下发；否则仍旧使用GE执行器做算子的kernel下发。

配置示例

export ENABLE_ACLNN=true

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品
