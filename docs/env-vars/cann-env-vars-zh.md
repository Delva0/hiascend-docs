# CANN 8.2.RC1 Environment Variable Reference (ZH)

> Version: `CANN 8.2.RC1` | Sections: 6 | Source: CANN 8.2.RC1 Environment Variable Reference (ZH) (CANN 8.2.RC1, official PDF)

## Table of Contents

1. 1 环境变量列表
2. 2 安装配置相关
3. 3 编译相关
4. 4 执行相关
5. 5 辅助功能
6. 6 后续版本废弃环境变量

---

## 1 环境变量列表

1 环境变量列表

本手册描述开发者基于CANN构建AI应用和业务过程中可使用的环境变量。

注意

- 环境变量支持通过命令、接口、配置等方式实现，包括export命令、putenv/getenv/setenv/unsetenv/clearenv函数、os.environ、os.getenv等。建议用户在应用进程拉起前设置环境变量，否则可能引起环境变量访问冲突，导致程序异常。

- 本手册不包含Ascend Extension for PyTorch的环境变量，关于Ascend Extension for PyTorch环境变量的详细介绍请参见《Ascend Extension for PyTorch 环境变量参考》。

环境变量总览如下表所示：

表1-1 环境变量列表

| 环境变量 | 简介 |
| --- | --- |
| 安装包相关 | 描述CANN软件安装完成后，系统通过“set_env.sh”脚本默认配置的程序编译、执行相关的基础环境变量，以及后续程序编译执行时，需要手工配置的跟安装包相关的环境变量。 |
| 落盘文件配置 |  |
| ASCEND_CACHE_PATH | 若开发者期望编译运行过程中产生的文件落盘到归一路径，可通过此环境变量设置共享文件的存储路径，各组件编译运行过程中产生的可共享文件会存储到此环境变量定义的路径中。 |
| ASCEND_WORK_PATH | 若开发者期望编译运行过程中产生的文件落盘到归一路径，可通过此环境变量设置单机独享文件的存储路径， 各组件编译运行过程中产生的单机独享文件会存储到此环境变量定义的路径中。 |
| 图编译 |  |
| DUMP_GE_GRAPH | 把整个流程中各个阶段的图描述信息打印到文件中，此环境变量控制dump图的内容多少。 |
| DUMP_GRAPH_LEVEL | 把整个图编译流程中各个阶段的图描述信息打印到文件中。 |
| DUMP_GRAPH_PATH | 指定DUMP图文件的保存路径，可配置为绝对路径或脚本执行目录的相对路径。 |
| OP_NO_REUSE_MEM | 计算图在昇腾平台编译的过程中默认采用内存复用形式，在问题定位场景中，如果开发者怀疑是内存复用错误导致计算结果异常，可通过此环境变量指定为某算子单独分配内存。 |
| ASCEND_ENGINE_PATH | 单算子json文件转换成离线模型场景，如果希望模型转换时只使用TBE算子（不查找AI CPU算子，找不到TBE算子则报错），则需要使用该环境变量。 |
| MAX_COMPILE_CORE_NUMBER | 此环境变量用于指定图编译时可用的CPU核数。 |
| MULTI_THREAD_COMPILE | 此环境变量用于控制模型转换时是否使用单线程编译。 |
| ENABLE_NETWORK_ANALYSIS_DEBUG | TensorFlow训练场景下，计算图编译失败时默认会终止训练流程，不会继续向Device下发剩余的图。若开发者希望图编译失败时，不终止训练流程，让TF Adapter可持续向Device下发计算图，可通过设置该环境变量实现。 |
| 算子编译 |  |
| TE_PARALLEL_COMPILER | 网络模型较大时，可通过配置此环境变量开启算子的并行编译功能。 |
| ASCEND_MAX_OP_CACHE_SIZE | 启用算子编译缓存功能时，可通过此环境变量限制某个昇腾AI处理器下缓存文件夹的磁盘空间的大小。 |
| ASCEND_REMAIN_CACHE_SIZE_RATIO | 启用算子编译缓存功能时，当编译缓存空间大小达到 ASCEND_MAX_OP_CACHE_SIZE而需要删除旧的kernel 文件时，需要保留缓存的空间大小比例，默认为50，单位为百分比。 |
| IGNORE_INFER_ERROR | 算子入图时，跳过算子原型交付件校验的开关。交付件包括shape推导等算子入图适配函数的实现。 |
| 资源配置 |  |
| ASCEND_DEVICE_ID | 指定当前进程所用的昇腾AI处理器的逻辑ID。 |
| ASCEND_RT_VISIBLE_DEVICES | 指定哪些Device对当前进程可见，支持一次指定一个或多个Device ID。通过该环境变量，可实现不修改应用程序即可调整所用Device的功能。 |
| AUTO_USE_UC_MEMORY | 控制系统是否允许算子搬移数据不经过L2 Cache的功能。 |
| 算子执行 |  |
| ACLNN_CACHE_LIMIT | 此环境变量用于配置单算子执行API在Host侧缓存的算子信息条目个数。缓存的算子信息包含workspace大小、算子计算的执行器、tiling信息等。 |
| 图执行 |  |
| ENABLE_DYNAMIC_SHAPE_MULTI_STREAM | 计算图执行时，开启多流并发执行功能在一定场景下可提升网络性能。当前多流并发执行功能默认关闭，动态 shape图模式场景下，若开发者想开启多流并发执行功能，可通过此环境变量开启。 |
| MAX_RUNTIME_CORE_NUMBER | 训练与在线推理场景下，针对动态shape图模式执行的网络，可通过设置此环境变量开启图执行器（Host侧） 的多线程任务调度。 |
| TF Adapter |  |
| JOB_ID | TensorFlow训练与在线推理场景下，通过此环境变量指定任务ID，用户自定义。 |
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
| RANK_TABLE_FILE | TensorFlow分布式训练或推理场景下，通过此环境变量指定参与集合通信的昇腾AI处理器的ranktable资源配置文件，包含ranktable文件路径和文件名。 |
| RANK_ID | TensorFlow分布式训练或推理场景下，通过此环境变量指定当前进程在集合通信进程组中对应的rank标识。 |
| RANK_SIZE | TensorFlow分布式训练或推理场景下，通过此环境变量指定当前训练进程对应的Device在本集群大小，即集群 Device的数量。 |
| CM_CHIEF_IP | TensorFlow分布式训练场景下，用户可以选择不使用 ranktable文件，通过组合使用环境变量的方式自动生成资源信息，完成集合通信初始化。 本环境变量用于配置Master节点的监听Host IP。 |
| CM_CHIEF_PORT | 本环境变量用于配置Master节点的监听端口。 |
| CM_CHIEF_DEVICE | 本环境变量用于指定Master节点中统计Server端集群信息的Device逻辑ID。 |
| CM_WORKER_SIZE | 本环境变量用于配置本次业务通信域Device的数量。 |
| CM_WORKER_IP | 本环境变量用于配置当前Device和Master节点进行信息交换时所用的网卡IP。 |
| 集合通信 |  |
| HCCL_IF_IP | 配置HCCL初始化时Host使用的通信IP地址，此IP地址用于与root节点通信，以完成通信域的创建。 |
| HCCL_IF_BASE_PORT | 单算子模式下，使用Host网卡进行HCCL初始化或集合通信计算时（即通信域的创建方式为“基于root节点信息创建”时），可以通过该环境变量指定Host网卡起始端口号，配置后系统默认占用以该端口起始的32个端口进行集群信息收集。 |
| HCCL_HOST_SOCKET_PORT_RANGE | 当通信域的创建方式为“基于root节点信息创建”时， 开发者可通过此环境变量配置HCCL在Host侧使用的通信端口（关于通信域创建方式的详细介绍可参见《HCCL集合通信库用户指南》中的“通信功能开发 > 通信域管理”章节）。 |
| HCCL_NPU_SOCKET_PORT_RANGE | 当通信域的创建方式为“基于root节点信息创建”时， 开发者可通过此环境变量配置HCCL在NPU侧使用的通信端口（关于通信域创建方式的详细介绍可参见《HCCL集合通信库用户指南》中的“通信功能开发 > 通信域管理”章节）。 |
| HCCL_SOCKET_IFNAME | 配置HCCL初始化时Host使用的通信网卡名，HCCL将通过该网卡名获取Host IP，与root节点通信，以完成通信域的创建。 |
| HCCL_SOCKET_FAMILY | 该环境变量指定通信网卡使用的IP协议。 |
| HCCL_CONNECT_TIMEOUT | 分布式训练或推理场景下，用于限制不同设备之间 socket建链过程的超时等待时间。不同设备进程在集合通信初始化之前由于其他因素会导致执行不同步。该环境变量控制设备间的建链超时等待时间，在该配置时间内各设备进程等待其他设备建链同步。 |
| HCCL_EXEC_TIMEOUT | 不同设备进程在分布式训练或推理过程中存在卡间执行任务不一致的场景（如仅特定进程会保存checkpoint数据），通过该环境变量可控制设备间执行时同步等待的时间，在该配置时间内各设备进程等待其他设备执行通信同步。 |
| HCCL_ALGO | 此环境变量用于配置集合通信Server间通信算法以及超节点间通信算法，支持全局配置算法类型与按算子配置算法类型两种配置方式。 |
| HCCL_BUFFSIZE | 此环境变量用于控制两个NPU之间共享数据的缓存区大小。单位为MB，需要配置为整数，取值大于等于1，默认值为200，单位MB。 |
| HCCL_INTRA_PCIE_ENABLE | 用于配置Server内是否使用PCIe环路进行多卡间的通信。 |
| HCCL_INTRA_ROCE_ENABLE | 用于配置Server内是否使用RoCE环路进行多卡间的通信。 |
| HCCL_INTER_HCCS_DISABLE | 此环境变量用于配置超节点模式组网中超节点内的通信链路类型。 |
| HCCL_WHITELIST_DISABLE | 配置在使用HCCL时是否开启通信白名单。 |
| HCCL_WHITELIST_FILE | 当通过HCCL_WHITELIST_DISABLE开启了通信白名单校验功能时，需要通过此环境变量配置指向HCCL通信白名单配置文件的路径，只有在通信白名单中的IP地址才允许进行集合通信。 |
| HCCL_DIAGNOSE_ENABLE | 此环境变量用于配置集合通信是否缓存部分任务的详细信息，以便任务执行失败时，打印详细日志，用于问题定位。 |
| HCCL_ENTRY_LOG_ENABLE | 此环境变量用于控制是否实时打印通信算子的调用行为日志。 |
| HCCL_RDMA_TC | 用于配置RDMA网卡的traffic class。 |
| HCCL_RDMA_SL | 用于配置RDMA网卡的service level，该值需要和网卡配置的PFC优先级保持一致，若配置不一致可能导致性能劣化。 |
| HCCL_RDMA_TIMEOUT | RDMA网卡重传超时时间最小值的计算公式为：4.096μs * 2^timeout，其中timeout为该环境变量配置值，且实际重传超时时间与用户网络状况有关。 |
| HCCL_RDMA_RETRY_CNT | 用于配置RDMA网卡的重传次数，需要配置为整数，取值范围为[1,7]，默认值为7。 |
| HCCL_RDMA_PCIE_DIRECT_POST_NOSTRICT | 多机通信且Host操作系统小页内存页表大小非4KB的场景，当通信算子下发性能Host Bound时，开发者可通过此环境变量设置通过PCIe Direct的方式提交RDMA任务，提升通信算子下发性能。 |
| HCCL_RDMA_QPS_PER_CONNECTION | 两个rank之间RDMA通信时会默认创建1个QP（Queue Pair）进行数据传输，若开发者想让两个rank之间的 RDMA通信使用多个QP，可通过此环境变量实现。 |
| HCCL_RDMA_QP_PORT_CONFIG_PATH | 两个rank之间RDMA通信时会默认创建1个QP（Queue Pair）进行数据传输，若开发者想让两个rank之间的 RDMA通信使用多个QP，并指定多QP通信时使用的源端口号，可通过此环境变量实现。 |
| HCCL_MULTI_QP_THRESHOLD | rank间RDMA通信使用多QP通信的场景下，开发者可通过本环境变量设置每个QP分担数据量的最小阈值。 |
| HCCL_OP_EXPANSION_MODE | 此环境变量用于配置通信算法的编排展开位置。 |
| HCCL_OP_RETRY_ENABLE | 此环境变量用于配置是否开启HCCL算子的重执行特性。 重执行是指当通信算子执行报SDMA或者RDMA CQE类型的错误时，HCCL会尝试重新执行此通信算子。 |
| HCCL_OP_RETRY_PARAMS | 当开发者通过环境变量4.6.27 HCCL_OP_RETRY_ENABLE开启了HCCL的算子重执行特性时，可通过本环境变量配置第一次重执行的等待时间、最大重执行的次数以及两次重执行的间隔时间。 |
| HCCL_DETERMINISTIC | 开启归约算子的确定性计算或保序功能后，算子在相同的硬件和输入下，多次执行将产生相同的输出。 |
| HCCL_LOGIC_SUPERPOD_ID | 针对Atlas A3 训练系列产品/Atlas A3 推理系列产品的超节点模式组网，若不使用ranktable文件配置集群资源信息，可通过此环境变量指定当前节点运行进程所属的超节点ID，实现将一个物理超节点划分为多个逻辑超节点的功能。 |
| HCCL_DEBUG_CONFIG | 启用此环境变量后，运行日志（即“$HOME/ascend/log/run”目录下的日志）将包含HCCL特定子模块的详细运行信息。目前支持ALG或alg（算法编排模块）、TASK或task（任务编排模块）两个模块的配置。 |
| HCCL_DFS_CONFIG | HCCL提供了多种故障检测功能的开关设置，包括建链故障探测时间配置、集群心跳监测开关以及进程卡死检测开关。这些检测功能默认开启，能够在业务出现异常时快速定位并显示故障根节点信息，有助于问题及时排查处理。在某些特定场景下，用户也可以通过该环境变量选择性地关闭这些检测功能。 |
| AOE调优 |  |
| TUNE_BANK_PATH | 可通过此环境变量指定调优后自定义知识库的存储路径。 |
| REPEAT_TUNE | 是否重新发起调优，此环境变量在开启子图调优或算子调优的场景下生效。 |
| AOE_MODE | 在线推理与训练场景下，可通过此环境变量指定AOE调优模式。 |
| AMCT模型压缩 |  |
| AMCT_LOG_FILE_LEVEL | 控制日志文件（PyTorch框架：amct_pytorch.log； Caffe框架：amct_caffe.log，ONNX：amct_onnx.log） 的信息级别以及生成精度仿真模型时，对应量化层生成的日志文件信息级别。 |
| AMCT_LOG_LEVEL | 控制屏幕输出的信息级别。该环境变量仅适用于PyTorch 框架、Caffe框架、ONNX网络模型的量化。 |
| DUMP_AMCT_RECORD | 控制是否生成权重和数据的量化因子。该环境变量仅适用于MindSpore框架的模型压缩。 |
| AMCT_LOG_DUMP | 控制训练后量化过程中日志落盘等信息的环境变量。该环境变量仅适用于调用AscendCL接口 （aclgrphCalibration）进行的量化。 |
| 性能数据采集 |  |
| PROFILING_MODE | 该环境变量用于控制是否开启Profiling功能。 |
| PROFILING_OPTIONS | 训练或在线推理场景下，开发者可通过 PROFILING_OPTIONS环境变量配置Profliing配置选项。 |
| 日志 |  |
| ASCEND_PROCESS_LOG_PATH | 设置日志落盘路径。 |
| ASCEND_SLOG_PRINT_TO_STDOUT | 是否开启日志打屏。开启后，日志将不会保存在log文件中，而是将产生的日志直接打屏显示。 |
| ASCEND_GLOBAL_LOG_LEVEL | 设置应用类日志的日志级别及各模块日志级别，仅支持调试日志。 |
| ASCEND_MODULE_LOG_LEVEL | 设置应用类日志的各模块日志级别，仅支持调试日志。 |
| ASCEND_GLOBAL_EVENT_ENABLE | 设置应用类日志是否开启Event日志。 |
| ASCEND_LOG_DEVICE_FLUSH_TIMEOUT | 指定Device侧应用类日志回传到Host侧的延时时间。 |
| ASCEND_HOST_LOG_FILE_NUM | Ascend EP场景下，设置应用类日志目录（plog和 device-id）下存储每个进程日志文件的数量。 |
| ASCEND_COREDUMP_SIGNAL | 设置trace处理的core dump信号量。 |
| 5.4.10 ASCEND_LOG_SYNC_SAVE | 指定日志拥塞处理方式。 |
| 故障信息收集 |  |
| NPU_COLLECT_PATH | 在复现问题场景下，使用该环境变量指定故障信息（包括dump图、AI Core算子异常数据、算子编译信息等） 的保存路径，可配置为绝对路径或相对路径（此处是相对执行程序或命令的路径），执行用户需对该路径具有读、写、可执行权限，若路径不存在，系统会自动创建该路径中的目录。 |
| 后续版本废弃环境变量 |  |
| GE_USE_STATIC_MEMORY | 此环境变量用于配置网络运行时使用的内存分配方式。 |
| ENABLE_ACLNN | 图编译时，通过设置该环境变量，决定是否在图执行时调用算子注册的host执行函数实现host执行逻辑以及 kernel下发。 |

---

## 2 安装配置相关

2 安装配置相关

安装后自动配置环境变量

落盘文件配置

自定义算子安装

2.1 安装后自动配置环境变量

描述CANN软件安装完成后，系统通过“set_env.sh”脚本默认配置的程序编译、执行相关的基础环境变量，以及后续程序编译执行时，需要手工配置的跟安装包相关的环境变量。

CANN软件安装完成后，默认会自动配置程序编译、执行所依赖的基础环境变量，但用户进程结束后相关环境变量自动失效，您也可以通过如下环境变量脚本一键式配置。

\# root用户安装时环境变量配置示例：
\# 安装toolkit包时 source /usr/local/Ascend/ascend-toolkit/set_env.sh
\# 安装nnrt包时 source /usr/local/Ascend/nnrt/set_env.sh
\# 安装nnae包时 source /usr/local/Ascend/nnae/set_env.sh
\# 安装nnal包ATB加速库 source /usr/local/Ascend/nnal/atb/set_env.sh
\# 安装nnal包SiP加速库 source /usr/local/Ascend/nnal/asdsip/set_env.sh
\# 非root用户安装时环境变量配置示例：
\# 安装toolkit时 source ${HOME}/Ascend/ascend-toolkit/set_env.sh
\# 安装nnrt包时 source ${HOME}/Ascend/nnrt/set_env.sh
\# 安装nnae包时 source ${HOME}/Ascend/nnae/set_env.sh
\# 安装nnal包时ATB加速库 source ${HOME}/Ascend/nnal/atb/set_env.sh
\# 安装nnal包SiP加速库 source ${HOME}/Ascend/nnal/asdsip/set_env.sh

用户也可以通过修改~/.bashrc文件方式设置永久环境变量，操作如下：

1. 以运行用户在任意目录下执行vi ~/.bashrc命令，打开.bashrc文件，在文件最后一行后面添加上述内容。

2. 执行:wq!命令保存文件并退出。

3. 执行source ~/.bashrc命令使其立即生效。

详细环境变量说明如下表所示。

表2-1 环境变量说明

- **开发套件包 （toolkit）**
  - **环境变量名称**: LD_LIBRARY_PATH
  - **环境变量说明**: 动态库的查找路径。
- **软件包**
  - **环境变量名称**: ASCEND_TOOLKIT_HOME
  - **环境变量说明**: CANN-toolkit软件包安装后文件存储路径。
- **软件包**
  - **环境变量名称**: PYTHONPATH
  - **环境变量说明**: Python搜索路径。
- **软件包**
  - **环境变量名称**: PATH
  - **环境变量说明**: 可执行文件查找路径。
- **软件包**
  - **环境变量名称**: ASCEND_AICPU_PATH
  - **环境变量说明**: AI CPU组件的安装路径。
- **软件包**
  - **环境变量名称**: ASCEND_OPP_PATH
  - **环境变量说明**: 算子库根目录。
- **软件包**
  - **环境变量名称**: TOOLCHAIN_HOME
  - **环境变量说明**: 工具链安装路径。
- **软件包**
  - **环境变量名称**: ASCEND_HOME_PATH
  - **环境变量说明**: 同ASCEND_TOOLKIT_HOME，代表CANN-toolkit软件安装后文件存储路径。
- **离线推理引擎包（nnrt）**
  - **环境变量名称**: ASCEND_NNRT_HOME
  - **环境变量说明**: nnrt软件包安装后文件存储路径。
- **软件包**
  - **环境变量名称**: LD_LIBRARY_PATH
  - **环境变量说明**: 动态库的查找路径。
- **软件包**
  - **环境变量名称**: PYTHONPATH
  - **环境变量说明**: Python搜索路径。
- **软件包**
  - **环境变量名称**: ASCEND_AICPU_PATH
  - **环境变量说明**: AI CPU组件的安装路径。
- **软件包**
  - **环境变量名称**: ASCEND_OPP_PATH
  - **环境变量说明**: 算子库根目录。
- **深度学习引擎包（nnae）**
  - **环境变量名称**: ASCEND_NNAE_HOME
  - **环境变量说明**: nnae软件包安装后文件存储路径。
- **软件包**
  - **环境变量名称**: LD_LIBRARY_PATH
  - **环境变量说明**: 动态库的查找路径。
- **软件包**
  - **环境变量名称**: PYTHONPATH
  - **环境变量说明**: Python搜索路径。
- **软件包**
  - **环境变量名称**: PATH
  - **环境变量说明**: 可执行文件查找路径。
- **软件包**
  - **环境变量名称**: ASCEND_AICPU_PATH
  - **环境变量说明**: AI CPU组件的安装路径。
- **软件包**
  - **环境变量名称**: ASCEND_OPP_PATH
  - **环境变量说明**: 算子库根目录。
- **软件包**
  - **环境变量名称**: ASCEND_HOME_PATH
  - **环境变量说明**: 同ASCEND_NNAE_HOME，代表 nnae软件安装后文件存储路径。
- **软件包**
  - **环境变量名称**: BISHENG_INSTALL_PATH
  - **环境变量说明**: 毕昇编译器的安装路径。
- **神经网络加速库（nnal）中 ATB加速库**
  - **环境变量名称**: ATB_HOME_PATH
  - **环境变量说明**: 软件包安装后文件存储路径。
- **软件包**
  - **环境变量名称**: LD_LIBRARY_PATH PATH ATB_STREAM_SYNC_EVERY_KERNEL_ENABLE ATB_STREAM_SYNC_EVERY_RUNNER_ENABLE ATB_STREAM_SYNC_EVERY_OPERATION_ENABLE ATB_OPSRUNNER_SETUP_CACHE_ENABLE ATB_OPSRUNNER_KERNEL_CACHE_LOCAL_COUNT ATB_OPSRUNNER_KERNEL_CACHE_GLOABL_COUNT ATB_WORKSPACE_MEM_ALLOC_ALG_TYPE ATB_WORKSPACE_MEM_ALLOC_GLOBAL ATB_COMPARE_TILING_EVERY_KERNEL ATB_HOST_TILING_BUFFER_BLOCK_NUM ATB_DEVICE_TILING_BUFFER_BLOCK_NUM ATB_SHARE_MEMORY_NAME_SUFFIX ATB_MATMUL_SHUFFLE_K_ENABLE ASDOPS_LOG_LEVEL ASDOPS_LOG_TO_STDOUT ASDOPS_LOG_TO_FILE ASDOPS_LOG_TO_FILE_FLUSH ASDOPS_LOG_TO_BOOST_TYPE ASDOPS_LOG_PATH LCCL_DETERMINISTIC
  - **环境变量说明**: Linux系统中加载动态库时的搜寻路径列表。 将ATB软件包bin目录的路径添加到系统PATH环境变量中，推荐使用默认路径。 用于问题定位，确定报错所在的 kernel。当变量配置为1时，每个 Kernel的Execute结束时就做流同步。 用于问题定位，确定报错所在的 runner。当变量配置为1时，每个 Runner的Execute时就做流同步。 用于问题定位，确定报错所在的 Operation。当变量配置为1时，每个Operation的Execute时就做同步。 是否开启ATB的SetupCache功能。 该功能在检测到operation的输入和输出tensor未发生变化时会跳过 setup的大部分流程，进而提升调度侧性能。 默认开启，以进行性能加速。 本地kernelCache的槽位数。; • 槽位数增加时：增加cache命中率，但降低检索效率。; • 槽位数减少时：提高检索效率，但降低cache命中率。 全局kernelCache的槽位数。; • 槽位数增加：增加cache命中率，但降低检索效率。; • 槽位数减少：提高检索效率， 但降低cache命中率。 workspace内存分配算法选择。根据环境变量配置不同，ATB会选择不同的算法去计算workspace大小与workspace分配，用户可通过选择不同算法自行测试workspace分配情况。 是否使用全局中间tensor内存分配算法。开启后会对中间tensor内存进行大小计算与分配。 每个Kernel运行后，比较运行前和后的NPU上tiling内容是否变化， 一般用于检查是否发生tiling内存踩踏。 Context内部HostTilingBuffer块数，数量与OP并行的最大并行数有关，通常使用默认值，不建议修改。
  Context内部DeviceTilingBuffer块数，数量与OP并行的最大并行数有关，通常使用默认值，不建议修改。 共享内存命名后缀，多用户同时使用通信算子时，需通过设置该值进行共享内存的区分。 Shuffle-K使能，矩阵乘的结果矩阵不同位置计算时的累加序一致/不一致。会影响matmul算子内部累加序。 算子库日志级别。 算子库日志是否输出到控制台。 算子库日志是否输出到文件。 日志写文件是否刷新。 加速库日志目录名称。 算子库日志保存路径。 LCCL确定性AllReduce（保序加） 是否开启。需注意，开启功能在 rankSize<=8时生效。 开启后会有如下影响：; • 影响部分通信算子性能。; • 影响lccl通信算子的累加序。
- **神经网络加速库（nnal）中 SiP加速库**
  - **环境变量名称**: ASCEND_PROCESS_LOG_PATH ASCEND_SLOG_PRINT_TO_STDOUT ASCEND_GLOBAL_LOG_LEVEL
  - **环境变量说明**: 设置日志落盘路径。 是否开启日志打屏。 设置应用类日志的日志级别及各模块日志级别，仅支持调试日志。

2.2 落盘文件配置

2.2.1 场景说明

若开发者期望程序编译运行过程中产生的文件落盘到归一目录，可使用本章提供的
2.2.2 ASCEND_CACHE_PATH与2.2.3 ASCEND_WORK_PATH环境变量，分别设置共享文件的存储路径与单机独享文件的存储路径。

一般有以下使用场景：

-  多服务器或单服务器场景，可通过本章的两个环境变量实现落盘文件的路径归一。

-  多服务器共享同一网络磁盘的场景，可通过共享知识库，加速网络编译。

-  单机多卡场景，可多卡共享算子编译缓存文件，加速网络编译。

2.2.2 ASCEND_CACHE_PATH

功能描述

若开发者期望编译运行过程中产生的文件落盘到归一路径，可通过此环境变量设置共享文件的存储路径，各组件编译运行过程中产生的可共享文件会存储到此环境变量定义的路径中。

-  路径支持大小写字母（a-z，A-Z）、数字（0-9）、下划线（_）、中划线（-）、 句点（.）、中文字符。

-  需要确保指定的路径存在且有效，执行用户具有读、写、可执行权限。

${ASCEND_CACHE_PATH}路径下的文件如下表所示。

表2-2 共享文件落盘路径汇总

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

-  共享存储需要支持Linux文件锁（如NFSv4、OceanStor Pacific 9950和9550 ）， 对于不支持Linux文件锁的存储（如NFSv3），建议优先存储到本地目录。

-  多服务器场景下，各机器上的AI处理器型号以及固件驱动与CANN软件版本需要保持一致。

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

2.2.3 ASCEND_WORK_PATH

功能描述

若开发者期望编译运行过程中产生的文件落盘到归一路径，可通过此环境变量设置单机独享文件的存储路径，各组件编译运行过程中产生的单机独享文件会存储到此环境变量定义的路径中。

-  路径支持大小写字母（a-z，A-Z）、数字（0-9）、下划线（_）、中划线（-）、 句点（.）、中文字符。

-  若指定的路径存在且有效，请确保执行用户具有读、写、可执行权限；若指定的路径不存在，软件会自动创建。

${ASCEND_WORK_PATH}路径下的文件如下表所示。

表2-3 单机独享文件落盘路径汇总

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
| $ASCEND_WORK_PATH/FE/${pid}/fusion_result.json | 除去 “fusion_switch.c fg”文件中已关闭的融合规则后，仍然在使用的融合规则。 | ASCEND_WORK_PATH > 默认路径（./当前执行路径） |
| ${ASCEND_WORK_PATH}/check_result.json | 模型预检结果文件。 使用ATC工具进行离线模型编译时，当atc命令中的--mode=0且模型解析失败时， 或者--mode=3仅做模型预检时， 通过该环境变量可指定预检结果文件的保存路径。 | 参数“--check_report”> ASCEND_WORK_PATH > 默认路径（./当前执行路径） |

配置示例

export ASCEND_WORK_PATH=/repo/task001/172.16.1.12_01_03

配置的路径需要为已存在目录，且执行用户具有读、写、可执行权限，该路径的最后一段字段需要可唯一标识当前机器。

建议此唯一标识通过machineID、vmID与dockerID拼接组成，如： “machineID_vmID_dockerID”。

-  machineID：当前机器的IP地址。

-  vmID：虚拟机ID。

-  dockerID：Docker容器ID。

如果您是物理机环境，仅通过IP地址标识即可。

使用约束

多服务器场景下，各机器上的AI处理器型号以及固件驱动与CANN软件版本需要保持一致。

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

2.3 自定义算子安装

2.3.1 ASCEND_CUSTOM_OPP_PATH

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

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

---

## 3 编译相关

3 编译相关

场景说明

图编译

算子编译

3.1 场景说明

本章节描述图编译与算子编译过程中可用的环境变量。

涉及图编译与算子编译的场景如下：

-  使用ATC工具将原始AI框架模型转换为适配昇腾AI处理器的离线模型，ATC工具的使用可参见《ATC离线模型编译工具用户指南》。

-  将TensorFlow/PyTorch等框架网络脚本迁移到昇腾平台执行训练。

-  将TensorFlow/PyTorch等框架网络脚本迁移到昇腾平台进行在线推理。

-  通过CANN提供的构图接口进行Ascend Graph开发，编译Graph为离线模型或者直接在线编译Graph的过程。

-  使用AOE工具进行网络调优的过程，AOE工具的使用可参见《AOE调优工具用户指南》。

3.2 图编译

3.2.1 DUMP_GE_GRAPH

功能描述

把整个流程中各个阶段的图描述信息打印到文件中，此环境变量控制dump图的内容多少。

支持的取值包括：

-  1：包含连边关系和数据信息的全量dump。

-  2：不含有权重等数据的基本版dump。

-  3：只显示节点关系的精简版dump。

设置该环境变量后，在当前路径会生成如下文件：

-  ge_onnx*.pbtxt：基于ONNX的模型描述结构，可以使用Netron等可视化软件打开。

-  ge_proto*.txt：protobuf格式存储的文本文件，该文件可以转成JSON格式文件方便用户定位问题。该文件与ge_onnx*.pbtxt一般成对出现，但是ge_proto*.txt比 ge_onnx*.pbtxt文件会多string类型的属性信息，因此ge_proto*.txt显示的更完整，用户选择其中一种文件打开即可。

由于ge_proto*.txt文件结构相比ge_onnx*.pbtxt已经做了文件大小的优化，因此 DUMP_GE_GRAPH环境变量设置为2或3，对ge_proto*.txt文件效果相同，都显示为不含有权重等数据的基本版dump。

配置示例

export DUMP_GE_GRAPH=1

使用约束

无

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.2.2 DUMP_GRAPH_LEVEL

功能描述

把整个图编译流程中各个阶段的图描述信息打印到文件中。

此环境变量支持如下两种配置方式，两种方式均是控制图落盘的个数，用户可以按需使用，注意两种配置方式不支持混合使用：

-  配置数值，取值如下：

– 1：dump所有图。

– 2：dump除子图外的所有图。

– 3：dump最后的生成图，即经过GE（Graph Engine，图引擎）优化、编译后的图。

– 4：dump最早的生成图，即经过GE解析映射算子后，给到软件栈的编译入口图，此时图结构尚未经过GE的编译优化。

-  配置按照|分隔的字符串，配置如下：

例如配置为"aa|bb"，则表示dump出名称包含aa和bb的图，aa和bb需要指定为图编译流程中的合法字符串，合法字符串的获取可以从全量的dump图得到。

DUMP_GRAPH_LEVEL环境变量只有在DUMP_GE_GRAPH开启时才生效，默认值为 2。

配置示例

-  配置为数值： export DUMP_GRAPH_LEVEL=1

-  配置为按照|分隔的字符串： export DUMP_GRAPH_LEVEL="PreRunBegin|after_infershape"

使用约束

-  如果此环境变量设置了其他非法值，可能会导致未定义的行为发生。

-  此环境变量需要配合DUMP_GE_GRAPH使用，即开启DUMP_GE_GRAPH的场景下，可通过DUMP_GRAPH_LEVEL控制生成的dump图信息。

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.2.3 DUMP_GRAPH_PATH

功能描述

指定DUMP图文件的保存路径，可配置为绝对路径或脚本执行目录的相对路径。

指定的路径支持大小写字母（a-z，A-Z）、数字（0-9）、下划线（_）、中划线 （-）、句点（.）、中文字符，执行用户需具有读、写、可执行权限。

-  如果指定的路径不存在，则会自动创建相应目录。

-  如果指定的路径执行用户权限不足，则会在当前执行目录下生成DUMP图文件。

说明

1. 设置“DUMP_GRAPH_PATH”环境变量的场景下，程序会在指定路径下创建“${pid}_${deviceid}”子文件夹，存储DUMP图文件。其中pid为进程ID，deviceid为设备ID。

2. 若不设置“DUMP_GRAPH_PATH”环境变量，DUMP图文件直接存储在当前脚本执行路径，不会创建“${pid}_${deviceid}”子文件夹。

DUMP图文件存储路径优先级为：

环境变量“DUMP_GRAPH_PATH” > 环境变量“ASCEND_WORK_PATH” > 默认存储路径（当前脚本执行路径）。

配置示例

export DUMP_GRAPH_PATH=/home/dumpgraph

则Dump图文件存储在/home/dumpgraph/${pid}_${deviceid}路径下，例如/home/dumpgraph/53343_0。

使用约束

此环境变量需要配合DUMP_GE_GRAPH使用，即开启DUMP_GE_GRAPH的场景下， 可通过DUMP_GRAPH_PATH指定DUMP图文件的存储路径。

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.2.4 OP_NO_REUSE_MEM

功能描述

计算图在昇腾平台编译的过程中默认采用内存复用形式，在问题定位场景中，如果开发者怀疑是内存复用错误导致计算结果异常，可通过此环境变量指定为某算子单独分配内存。

该环境变量可配置为网络节点的名称或者算子的类型（可混合配置），支持一个或多个的配置，配置多个节点时，中间通过逗号(“,”)隔开。

配置示例

-  基于节点名称配置

节点名称需要配置为转换为CANN平台网络后的节点名称，节点名称可以通过设置DUMP_GE_GRAPH环境变量，在导出的ge_onnx_xxx_Build.pbtxt最终图中查看 “name”字段获取。 export OP_NO_REUSE_MEM=gradients/logits/semantic/kernel/Regularizer/l2_regularizer_grad/Mul_1,resnet_v1_50/conv1_1/BatchNorm/AssignMovingAvg2

-  基于算子类型配置 export OP_NO_REUSE_MEM=FusedMulAddN,BatchNorm

-  混合配置 export OP_NO_REUSE_MEM=FusedMulAddN,resnet_v1_50/conv1_1/BatchNorm/AssignMovingAvg

使用约束

无

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.2.5 ASCEND_ENGINE_PATH

功能描述

单算子json文件转换成离线模型场景，如果希望模型转换时只使用TBE算子（不查找AI CPU算子，找不到TBE算子则报错），则需要使用该环境变量。

设置该环境变量后，如果用户想要执行其他操作，需要删除上述环境变量：执行unset ASCEND_ENGINE_PATH命令，使其失效。

配置示例

```
export ASCEND_ENGINE_PATH=${INSTALL_DIR}/lib64/plugin/opskernel/libfe.so:${INSTALL_DIR}/lib64/
plugin/opskernel/libge_local_engine.so:${INSTALL_DIR}/lib64/plugin/opskernel/librts_engine.so
```

其中${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。若安装的Ascend-cann-toolkit软件包，以root安装举例，则安装后文件存储路径为：/usr/local/Ascend/ascend-toolkit/latest。

使用约束

该环境变量仅适用于将算子json文件转换为离线om模型的场景。

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.2.6 MAX_COMPILE_CORE_NUMBER

功能描述

此环境变量用于指定图编译时可用的CPU核数。

该环境变量需要配置为整数，表示图编译时开启多线程，多线程数量与配置的CPU核数相同。

取值范围：1~CPU核数，默认为1，不开启多线程；配置其他异常取值时，按照默认值 1处理。

建议此环境变量取值不超过当前环境的CPU核数，否则会造成性能劣化。

配置示例

export MAX_COMPILE_CORE_NUMBER=5

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.2.7 MULTI_THREAD_COMPILE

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

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.2.8 ENABLE_NETWORK_ANALYSIS_DEBUG

功能描述

TensorFlow训练场景下，计算图编译失败时默认会终止训练流程，不会继续向Device 下发剩余的图。若开发者希望图编译失败时，不终止训练流程，让TF Adapter可持续向Device下发计算图，可通过设置该环境变量实现。

说明

当前版本该环境变量取值无限制，只要环境中存在该环境变量，图编译失败时就不会终止训练流程。

配置示例

export ENABLE_NETWORK_ANALYSIS_DEBUG=1

使用约束

当前此环境变量仅支持TensorFlow训练场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

3.3 算子编译

3.3.1 TE_PARALLEL_COMPILER

功能描述

算子最大并行编译进程数，当大于1时开启并行编译。

网络模型较大时，可通过配置此环境变量开启算子的并行编译功能。

配置示例

export TE_PARALLEL_COMPILER=8

使用约束

最大不超过CPU核数*80%/昇腾AI处理器个数，取值范围1~32，默认值是8。

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.3.2 ASCEND_MAX_OP_CACHE_SIZE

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

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.3.3 ASCEND_REMAIN_CACHE_SIZE_RATIO

功能描述

启用算子编译缓存功能时，当编译缓存空间大小达到ASCEND_MAX_OP_CACHE_SIZE 而需要删除旧的kernel文件时，需要保留缓存的空间大小比例，默认为50，单位为百分比。

配置示例

export ASCEND_REMAIN_CACHE_SIZE_RATIO=50

使用约束

系统读取保留缓存空间大小比例配置的优先级如下：

算子编译磁盘缓存的目录下的“op_cache.ini”配置文件 > ASCEND_REMAIN_CACHE_SIZE_RATIO环境变量 > 默认值

即若开发者同时配置了op_cache.ini文件和环境变量，则优先读取op_cache.ini文件中的配置项，若op_cache.ini文件和环境变量都未设置，则读取系统默认值：默认保留缓存的空间50%。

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

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

3.3.4 IGNORE_INFER_ERROR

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

如果自定义算子入图交付件缺失（比如缺少InferDataType实现），有可能导致编译失败或者精度问题，建议参考《Ascend C算子开发指南》手册的“算子入图（GE图）开发”章节进行补齐。

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

---

## 4 执行相关

4 执行相关

场景说明

资源配置

算子执行

图执行

TF Adapter

集合通信

4.1 场景说明

本章节描述程序执行过程中可用的环境变量，例如离线推理、在线推理与训练执行等场景。

4.2 资源配置

4.2.1 ASCEND_DEVICE_ID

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas 200I/500 A2 推理产品

Atlas 推理系列产品

Atlas 训练系列产品

Atlas 200/300/500 推理产品

4.2.2 ASCEND_RT_VISIBLE_DEVICES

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

针对TensorFlow框架网络在昇腾平台执行训练或在线推理的场景， ASCEND_RT_VISIBLE_DEVICES环境变量的优先级高于ASCEND_DEVICE_ID。若同时使用两个环境变量，则ASCEND_DEVICE_ID环境变量只能设置为 ASCEND_RT_VISIBLE_DEVICES环境变量中的Device索引值，否则会导致训练或推理应用程序运行异常。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas 200I/500 A2 推理产品

Atlas 推理系列产品

Atlas 训练系列产品

Atlas 200/300/500 推理产品

4.2.3 AUTO_USE_UC_MEMORY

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

在初始化AscendCL时（即调用aclInit接口），会触发读取该环境变量。

支持的型号

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.3 算子执行

4.3.1 ACLNN_CACHE_LIMIT

功能描述

此环境变量用于配置单算子执行API在Host侧缓存的算子信息条目个数。缓存的算子信息包含workspace大小、算子计算的执行器、tiling信息等。

单位：个，取值范围：[1,10000000]，默认值为10000。

一般场景下不建议设置ACLNN_CACHE_LIMIT环境变量，保持默认值即可。针对动态 shape场景下，若算子shape范围较大，开发者可结合业务场景适当增加此环境变量取值增加算子缓存条目，从而提升调度性能。但需要注意，增加算子信息缓存条目会增加Host内存开销，详细可参见使用约束。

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

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.4 图执行

4.4.1 ENABLE_DYNAMIC_SHAPE_MULTI_STREAM

功能描述

计算图执行时，开启多流并发执行功能在一定场景下可提升网络性能。当前多流并发执行功能默认关闭，动态shape图模式场景下，若开发者想开启多流并发执行功能，可通过此环境变量开启。

-  0：关闭多流并发执行功能，默认值。

-  1：开启多流并发执行功能。

配置示例

多流并发执行功能默认关闭，如果需要开启，请设置此环境变量的值为“1”。

export ENABLE_DYNAMIC_SHAPE_MULTI_STREAM=1

使用约束

当动态shape图里存在静态子图，图编译config中single stream的配置优先级高于 ENABLE_DYNAMIC_SHAPE_MULTI_STREAM环境变量

换言之，若PyTorch图模式的config开启了单流执行，同时使能了多流执行的环境变量，以前者为准，PyTorch图模式配置示例如下：

config.ge_config.enable_single_stream = True

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

4.4.2 MAX_RUNTIME_CORE_NUMBER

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

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.5 TF Adapter

4.5.1 JOB_ID

功能描述

TensorFlow训练与在线推理场景下，通过此环境变量指定任务ID，用户自定义。

建议配置的字符串中仅包含大小写字母、数字、中划线或下划线，不建议使用以0开始的纯数字作为JOB_ID。

配置示例

export JOB_ID=10087

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品

Atlas 训练系列产品

4.5.2 ENABLE_FORCE_V2_CONTROL

功能描述

TensorFlow 1.15训练场景下，如果输入是动态shape，由于tf.case/tf.cond/tf.while_loop这些API对应TensorFlow V1版本的控制流算子（例如Switch、Merge、 Enter、LoopCond、NextIteration、Exit、ControlTrigger等）不支持动态shape，仅 TensorFlow V2版本的控制流算子（例如If、Case、While、For、PartitionedCall等） 支持动态shape，因此，如果用户的训练脚本中使用了这些API，需要将V1版本的控制流算子转换为V2版本，用于支持动态shape功能。另外，如果网络中的分支结构较多，采用V1版本的控制流算子可能导致流数超限，此时也需要将V1版本的控制流算子转换成V2版本算子解决。

此环境变量设置为“1”时，代表开启V1版本的控制流算子转换成V2版本算子的功能，设置为其他值时不会开启此功能。

配置示例

export ENABLE_FORCE_V2_CONTROL=1

使用约束

-  该环境变量仅适用于TensorFlow 1.15训练场景。

-  使用该环境变量，可能会存在V1版本控制流算子到V2版本控制流算子转换失败的场景，例如网络脚本中带ref控制算子的场景。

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

Atlas A2 训练系列产品

Atlas 训练系列产品

4.5.3 ENABLE_HF32_EXECUTION

功能描述

针对TensorFlow 1.15网络，是否启用HF32自动代替FP32数据类型的功能，当前版本此环境变量仅针对Conv类算子与Matmul类算子生效。

-  "1"：启用FP32数据类型自动转换为HF32数据类型的功能。

-  "0"：关闭FP32数据类型自动转换为HF32数据类型的功能。

-  若不配置此环境变量，针对Conv类算子，默认使能FP32转换为HF32，针对 Matmul类算子，默认不使能FP32转换为HF32。

HF32是昇腾推出的专门用于算子内部计算的单精度浮点类型，与其他常用数据类型的比较如下图所示。可见，HF32与FP32支持相同的数值范围，但尾数位精度（11位）却接近FP16（10位）。通过降低精度让HF32单精度数据类型代替原有的FP32单精度数据类型，可大大降低数据所占空间大小，实现性能的提升。

图4-1 HF32 与其他数据类型比较

配置示例

export ENABLE_HF32_EXECUTION=1

使用约束

-  该环境变量仅适用于TensorFlow 1.15网络在昇腾平台执行训练或在线推理的场景。

-  针对同一个算子，如果通过参数op_precision_mode配置了 enable_float_32_execution或enable_hi_float_32_execution（当前版本暂不支持此配置），则不能再与此环境变量同时使用，若同时使用，优先级如下：

op_precision_mode(ByNodeName，按节点名称设置精度模式) > ENABLE_HF32_EXECUTION > op_precision_mode(ByOpType，按算子类型设置精度模式)

-  启用FP32数据类型自动转换为HF32数据类型的功能时，需要确保算子输入或者输出类型为float32。在线推理场景下，由于TF Adapter精度模式配置参数 “precision_mode”与“precision_mode_v2”的默认值分别为“force_fp16”与 “fp16”，即网络模型中的算子如果既支持float16又支持float32数据类型，会强制使用float16，这种场景下环境变量“ENABLE_HF32_EXECUTION”无法生效， 所以建议修改精度配置参数“precision_mode”与“precision_mode_v2”的值分别为“must_keep_origin_dtype”与“origin”。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品

4.5.4 NPU_DEBUG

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

Atlas A2 训练系列产品

Atlas 训练系列产品

4.5.5 NPU_DUMP_GRAPH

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

Atlas A2 训练系列产品

Atlas 训练系列产品

4.5.6 NPU_ENABLE_PERF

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

Atlas A2 训练系列产品

Atlas 训练系列产品

4.5.7 NPU_LOOP_SIZE

功能描述

TensorFlow 2.6.5训练与在线推理场景下，用于设置NPU上循环下沉的次数。

配置示例

export NPU_LOOP_SIZE=32

使用约束

-  该变量需要在import npu_device前设置。

-  该环境变量仅适用于TensorFlow 2.6.5网络在昇腾平台执行训练或在线推理的场景。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品

Atlas 训练系列产品

4.5.8 STEP_NOW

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

Atlas A2 训练系列产品

Atlas 训练系列产品

4.5.9 TOTAL_STEP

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

Atlas A2 训练系列产品

Atlas 训练系列产品

4.5.10 LOSS_NOW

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

Atlas A2 训练系列产品

Atlas 训练系列产品

4.5.11 TARGET_LOSS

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

Atlas A2 训练系列产品

Atlas 训练系列产品

4.5.12 RANK_TABLE_FILE

功能描述

TensorFlow分布式训练或推理场景下，通过此环境变量指定参与集合通信的昇腾AI处理器的ranktable资源配置文件，包含ranktable文件路径和文件名。

关于ranktable配置文件的说明可参见《HCCL集合通信库用户指南》中的“通信功能开发 > 集群信息配置 > ranktable文件配置资源信息”章节。

配置示例

export RANK_TABLE_FILE=/home/test/ranktable.json

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品

Atlas 训练系列产品

Atlas 300I Duo 推理卡

4.5.13 RANK_ID

功能描述

TensorFlow分布式训练或推理场景下，通过此环境变量指定当前进程在集合通信进程组中对应的rank标识。

配置示例

export RANK_ID=0

使用约束

该环境变量的取值需要与ranktable文件中的rank_id字段保持一致，关于ranktable配置文件的说明可参见《HCCL集合通信库用户指南》中的“通信功能开发 > 集群信息配置 > ranktable文件配置资源信息”章节。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品

Atlas 训练系列产品

Atlas 300I Duo 推理卡

4.5.14 RANK_SIZE

功能描述

TensorFlow分布式训练或推理场景下，通过此环境变量指定当前训练进程对应的 Device在本集群大小，即集群Device的数量。

配置示例

export RANK_SIZE=2

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品

Atlas 训练系列产品

Atlas 300I Duo 推理卡

4.5.15 CM_CHIEF_IP

功能描述

TensorFlow分布式训练或推理场景下，用户可以选择不使用ranktable文件，通过组合使用环境变量4.5.15 CM_CHIEF_IP、4.5.16 CM_CHIEF_PORT、4.5.17 CM_CHIEF_DEVICE、4.5.18 CM_WORKER_SIZE、4.5.19 CM_WORKER_IP的方式自动生成资源信息，完成集合通信组件初始化。

本环境变量“CM_CHIEF_IP”用于配置Master节点的监听Host IP。

格式为字符串，要求为常规IPv4或IPv6格式。

配置示例

export CM_CHIEF_IP=192.168.1.1

使用约束

此环境变量不能与4.5.12 RANK_TABLE_FILE、4.5.13 RANK_ID、4.5.14 RANK_SIZE 混合使用。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.5.16 CM_CHIEF_PORT

功能描述

TensorFlow分布式训练或推理场景下，用户可以选择不使用ranktable文件，通过组合使用环境变量4.5.15 CM_CHIEF_IP、4.5.16 CM_CHIEF_PORT、4.5.17 CM_CHIEF_DEVICE、4.5.18 CM_WORKER_SIZE、4.5.19 CM_WORKER_IP的方式自动生成资源信息，完成集合通信组件初始化。

本环境变量“CM_CHIEF_PORT”用于配置Master节点的监听端口。

该环境变量需要配置为整数，取值范围“0~65520”，请确保端口未被其他进程占用。

配置示例

export CM_CHIEF_PORT=6000

使用约束

此环境变量不能与4.5.12 RANK_TABLE_FILE、4.5.13 RANK_ID、4.5.14 RANK_SIZE 混合使用。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.5.17 CM_CHIEF_DEVICE

功能描述

TensorFlow分布式训练或推理场景下，用户可以选择不使用ranktable文件，通过组合使用环境变量4.5.15 CM_CHIEF_IP、4.5.16 CM_CHIEF_PORT、4.5.17 CM_CHIEF_DEVICE、4.5.18 CM_WORKER_SIZE、4.5.19 CM_WORKER_IP的方式自动生成资源信息，完成集合通信组件初始化。

本环境变量“CM_CHIEF_DEVICE”用于指定Master节点中统计Server端集群信息的 Device逻辑ID。

该环境变量需要配置为整数，取值范围：[0，Server内的最大Device数量-1]。

配置示例

export CM_CHIEF_DEVICE=0

使用约束

此环境变量不能与4.5.12 RANK_TABLE_FILE、4.5.13 RANK_ID、4.5.14 RANK_SIZE 混合使用。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.5.18 CM_WORKER_SIZE

功能描述

TensorFlow分布式训练或推理场景下，用户可以选择不使用ranktable文件，通过组合使用环境变量4.5.15 CM_CHIEF_IP、4.5.16 CM_CHIEF_PORT、4.5.17 CM_CHIEF_DEVICE、4.5.18 CM_WORKER_SIZE、4.5.19 CM_WORKER_IP的方式自动生成资源信息，完成集合通信组件初始化。

本环境变量“CM_WORKER_SIZE”用于配置本次业务通信域内Device的总数量。

该环境变量需要配置为整数，取值范围“0~32768”。

配置示例

export CM_WORKER_SIZE=8

使用约束

此环境变量不能与4.5.12 RANK_TABLE_FILE、4.5.13 RANK_ID、4.5.14 RANK_SIZE 混合使用。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.5.19 CM_WORKER_IP

功能描述

TensorFlow分布式训练或推理场景下，用户可以选择不使用ranktable文件，通过组合使用环境变量4.5.15 CM_CHIEF_IP、4.5.16 CM_CHIEF_PORT、4.5.17 CM_CHIEF_DEVICE、4.5.18 CM_WORKER_SIZE、4.5.19 CM_WORKER_IP的方式自动生成资源信息，完成集合通信组件初始化。

本环境变量“CM_WORKER_IP”，用于配置当前Device和Master节点进行信息交换时所用的网卡IP。

格式为字符串，要求为常规IPv4或IPv6格式。

配置示例

export CM_WORKER_IP=192.168.0.1

使用约束

此环境变量不能与4.5.12 RANK_TABLE_FILE、4.5.13 RANK_ID、4.5.14 RANK_SIZE 混合使用。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.6 集合通信

4.6.1 HCCL_IF_IP

功能描述

配置HCCL初始化时Host使用的通信IP地址，此IP地址用于与root节点通信，以完成通信域的创建。

格式为字符串，要求为常规IPv4或IPv6格式，暂只支持Host网卡，且只能配置一个IP 地址。

HCCL按照如下优先级顺序选择Host通信网卡：

环境变量HCCL_IF_IP > 环境变量HCCL_SOCKET_IFNAME > docker/lo以外网卡(网卡名字典序升序) > docker网卡 > lo网卡。

须知

如果不配置HCCL_IF_IP或HCCL_SOCKET_IFNAME，系统将按照优先级自动选择网卡。若当前节点选择的网卡与root节点选择的网卡链路不通，将导致HCCL建链失败。

配置示例

export HCCL_IF_IP=10.10.10.1

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.2 HCCL_IF_BASE_PORT

功能描述

单算子模式下，使用Host网卡进行HCCL初始化或集合通信计算时（即通信域的创建方式为“基于root节点信息创建”时），可以通过该环境变量指定Host网卡起始端口号，配置后系统默认占用以该端口起始的32个端口进行集群信息收集。

关于通信域创建方式的详细介绍可参见《HCCL集合通信库用户指南》中的“通信功能开发 > 通信域管理”章节。

该环境变量需要配置为整数，取值范围为[1024,65520]，请确保分配的端口未被占用。

配置示例

export HCCL_IF_BASE_PORT=50000

使用约束

分布式场景下，HCCL会使用Host服务器的部分端口进行集群信息收集，需要操作系统预留该部分端口。

-  若不通过HCCL_IF_BASE_PORT环境变量指定端口，默认HCCL使用60000-60015 端口，需要执行如下命令预留此范围的操作系统端口： sysctl -w net.ipv4.ip_local_reserved_ports=60000-60015

-  若通过HCCL_IF_BASE_PORT环境变量指定端口，例如指定端口为50000，则 HCCL使用50000-50015端口，需要执行如下命令预留此范围的操作系统端口： sysctl -w net.ipv4.ip_local_reserved_ports=50000-50015

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.3 HCCL_HOST_SOCKET_PORT_RANGE

功能描述

当通信域的创建方式为“基于root节点信息创建”时，开发者可通过此环境变量配置 HCCL在Host侧使用的通信端口（关于通信域创建方式的详细介绍可参见《HCCL集合通信库用户指南》中的“通信功能开发 > 通信域管理”章节）。

该环境变量支持配置为具体的端口、端口范围或者字符串“auto”。

-  若指定具体的端口号或端口范围，规划的端口数量建议不小于单个NPU上的HCCL 进程数，端口号取值范围为[1,65535]，且需要确保指定的端口未被其他进程占用。需要注意，[1,1023]为系统保留端口，应避免使用这些端口。

具体的端口号与端口范围可以组合使用，中间使用英文“,”分隔，但逗号之间的端口号/端口范围不能存在范围交叉，配置方式可参见配置示例。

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

-  若业务为单卡多进程场景（即多个业务进程同时共用一个NPU），建议配置此环境变量，否则业务可能会因为端口冲突运行失败。但需要注意，多进程会对资源开销、通信性能产生一定的影响。

-  此环境变量优先级高于4.6.2 HCCL_IF_BASE_PORT，若配置了此环境变量， HCCL在Host侧使用的通信端口以此环境变量为准。

-  针对Atlas A2 训练系列产品，若网络中存在MC²通算融合算子（计算和通信融合的算子，例如AllGatherMatmul、MatmulReduceScatter、 AlltoAllAllGatherBatchMatMul等），不支持配置此环境变量。

支持的型号

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.4 HCCL_NPU_SOCKET_PORT_RANGE

功能描述

当通信域的创建方式为“基于root节点信息创建”时，开发者可通过此环境变量配置 HCCL在NPU侧使用的通信端口（关于通信域创建方式的详细介绍可参见《HCCL集合通信库用户指南》中的“通信功能开发 > 通信域管理”章节）。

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

-  针对Atlas A2 训练系列产品，若网络中存在MC²通算融合算子（计算和通信融合的算子，例如AllGatherMatmul、MatmulReduceScatter、 AlltoAllAllGatherBatchMatMul等），不支持配置此环境变量。

支持的型号

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.5 HCCL_SOCKET_IFNAME

功能描述

配置HCCL初始化时Host使用的通信网卡名，HCCL将通过该网卡名获取Host IP，与 root节点通信，以完成通信域的创建。

支持以下格式配置：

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

docker/lo以外网卡(网卡名字典序升序) > docker网卡 > lo网卡

需要注意，如果不配置HCCL_IF_IP或HCCL_SOCKET_IFNAME，系统将按照优先级自动选择网卡。若当前节点选择的网卡与root节点选择的网卡链路不通，将导致 HCCL建链失败。

配置示例

```
# 使用eth0或endvnic的网卡
export HCCL_SOCKET_IFNAME==eth0,endvnic
```

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.6 HCCL_SOCKET_FAMILY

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

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.7 HCCL_CONNECT_TIMEOUT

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

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.8 HCCL_EXEC_TIMEOUT

功能描述

不同设备进程在分布式训练或推理过程中存在卡间执行任务不一致的场景（如仅特定进程会保存checkpoint数据），通过该环境变量可控制设备间执行时同步等待的时间，在该配置时间内各设备进程等待其他设备执行通信同步。

-  针对Atlas 训练系列产品，单位为s，取值范围为：(0, 17340]，默认值为1836。

需要注意：针对Atlas 训练系列产品，系统实际设置的超时时间 = 环境变量的取值先整除“68”，然后再乘以“68”，单位s。如果环境变量的取值小于68，则默认按照68s进行处理。

例如，假设HCCL_EXEC_TIMEOUT=600，则系统实际设置的超时时间为：600整除68乘以68 = 8*68 = 544s。

-  针对Atlas 300I Duo 推理卡，单位为s，取值范围为：(0, 17340]，默认值为 1836。

需要注意：针对Atlas 300I Duo 推理卡，系统实际设置的超时时间 = 环境变量的取值先整除“68”，然后再乘以“68”，单位s。如果环境变量的取值小于68， 则默认按照68s进行处理。

例如，假设HCCL_EXEC_TIMEOUT=600，则系统实际设置的超时时间为：600整除68乘以68 = 8*68 = 544s。

-  针对Atlas A2 训练系列产品，单位为s，取值范围为：[0, 2147483647]，默认值为1836，当配置为0时代表永不超时。

-  针对Atlas A3 训练系列产品/Atlas A3 推理系列产品，单位为s，取值范围为：[0, 2147483647]，默认值为1836，当配置为0时代表永不超时。

说明

-  一般情况下，用户保持默认值即可。当默认值无法满足设备间执行通信同步的需求时，可通过此环境变量适当增大设备间的同步等待时间。

-  若算法的编排展开位置设置为了“AIV”（详情请参见4.6.26 HCCL_OP_EXPANSION_MODE），设备间执行同步等待时间将不受此环境变量影响，固定为1091s。

配置示例

export HCCL_EXEC_TIMEOUT=1800

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.9 HCCL_ALGO

功能描述

此环境变量用于配置集合通信Server间通信算法以及超节点间通信算法，支持全局配置算法类型与按算子配置算法类型两种配置方式。

须知

HCCL提供自适应算法选择功能，默认会根据产品形态、数据量和Server个数选择合适的算法，一般情况下用户无需手工指定。若通过此环境变量指定了Server间通信算法，则自适应算法选择功能不再生效。

-  全局配置算法类型，配置方式如下：

export HCCL_ALGO="level0:NA;level1:<algo>;level2:<algo>"

– level0代表Server内通信算法，当前仅支持配置为NA。

– level1代表Server间通信算法，支持如下取值：
-  ring：基于环结构的通信算法，通信步数多（线性复杂度），时延相对较高，但通信关系简单，受网络拥塞影响较小。适合通信域内Server个数较少、通信数据量较小、网络存在明显拥塞、且pipeline算法不适用的场景。
-  H-D_R：递归二分和倍增算法（Recursive Halving-Doubling：RHD）， 通信步数少（对数复杂度），时延相对较低，但在非2次幂节点规模下会引入额外的通信量。适合通信域内Server个数是2的整数次幂且pipeline 算法不适用的场景，或Server个数不是2的整数次幂但通信数据量较小的场景。
-  NHR：非均衡的层次环算法（Nonuniform Hierarchical Ring），通信步数少（对数复杂度），时延相对较低。适合通信域内Server个数较多且 pipeline算法不适用的场景。
-  NHR_V1：对应历史版本的NHR算法，通信步数少（根复杂度），时延相对较低，适合通信域内Server数为非2的整数次幂且pipeline算法不适用的场景。NHR_V1算法理论性能低于新版NHR算法，该配置项未来会逐步下线，建议开发者使用NHR算法。
-  NB：非均匀的数据块通信算法（Nonuniform Bruck），通信步数少 （对数复杂度），时延相对较低。适合通信域内Server个数较多且 pipeline算法不适用的场景。
-  AHC：层次化集合通信算法（Asymmetric Hierarchical Concatenate），适用于通信域内NPU分布存在多个层次、多个层次间 NPU对称或者非对称分布的场景，当通信域内层次间存在带宽收敛时相对收益会更好。

注意：当level1（Server间通信算法）配置为“AHC”时，level2（超节点间通信算法）将自动采用“AHC”算法，无需另行配置，即使 level2设置了其他算法，这些设置也不会生效。
-  pipeline：流水线并行算法，可并发使用Server内与Server间的链路，适合通信数据量较大且通信域内每机包含多卡的场景。

-  pairwise：逐对通信算法，仅用于AlltoAll、AlltoAllV与AlltoAllVC算子， 通信步数较多（线性复杂度），时延相对较高，但可以避免网络中出现一打多现象，适合通信数据量较大、需要规避网络一打多的场景。

Server间每种通信算法支持的通信算子、数据类型、归约类型、网络运行模式、产品型号等说明可参见Server间通信算法支持度。

不设置level1时：
-  针对Atlas 训练系列产品，当通信域内Server的个数为非2的整数次幂时，默认使用ring算法；其他场景默认使用H-D_R算法。
-  针对Atlas A2 训练系列产品，内部会根据产品形态、节点数以及数据量自动选择算法。
-  针对Atlas A3 训练系列产品/Atlas A3 推理系列产品，内部会根据产品形态、节点数以及数据量自动选择算法。

– level2代表超节点间通信算法，支持如下取值：
-  ring：基于环结构的通信算法，通信步数多（线性复杂度），时延相对较高，但通信关系简单，受网络拥塞影响较小。适合通信域内超节点个数较少且不是2的整数次幂的场景。
-  H-D_R：递归二分和倍增算法（Recursive Halving-Doubling：RHD）， 通信步数少（对数复杂度），时延相对较低，但在非2次幂节点规模下会引入额外的通信量。适合通信域内超节点个数是2的整数次幂的场景，或超节点个数不是2的整数次幂但通信数据量较小的场景。
-  NHR：非均衡的层次环算法（Nonuniform Hierarchical Ring），通信步数少（对数复杂度），时延相对较低。适合通信域内超节点个数较多的场景。
-  NB：非均匀的数据块通信算法（Nonuniform Bruck），通信步数少 （对数复杂度），时延相对较低。适合通信域内超节点个数较多的场景。

超节点间每种通信算法支持的通信算子、数据类型、归约类型、网络运行模式等说明可参见超节点间通信算法支持度。

不设置level2时，当通信域内超节点个数小于8且不是2的整数次幂时，采用 ring算法；其他场景采用H-D_R算法。

level2配置当前仅适用于如下场景：
-  仅支持Atlas A3 训练系列产品/Atlas A3 推理系列产品。

-  仅支持通信算法的编排展开位置为AI_CPU的场景，通信算法的编排展开位置可通过环境变量4.6.26 HCCL_OP_EXPANSION_MODE配置。

-  按算子类型配置通信算法，配置方式如下：

export HCCL_ALGO="<op0>=level0:NA;level1:<algo0>;level2:<algo1>/<op1>=level0:NA;level1:<algo3>;level2:<algo4>"

其中：

– <op>为通信算子的类型，支持如下配置为：
-  allgather：对应通信算子AllGather和AllGatherV。

-  reducescatter：对应通信算子ReduceScatter和ReduceScatterV。
-  allreduce：对应通信算子AllReduce。
-  broadcast：对应通信算子Broadcast。
-  reduce：对应通信算子Reduce。
-  scatter：对应通信算子Scatter。
-  alltoall：对应通信算子AlltoAll、AlltoAllV和AlltoAllVC。

– <algo>为指定的通信算子采用的通信算法，支持的配置同全局配置方法中的 level1取值与level2取值，请确保指定的通信算法为通信算子支持的算法类型，每种算法支持的通信算子可参见表4-1与超节点间通信算法支持度，未指定通信算法的通信算子会根据产品形态、节点数以及数据量自动选择通信算法。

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

-  针对Atlas A2 训练系列产品，在严格确定性计算的保序场景下，不建议配置 HCCL_ALGO环境变量。

Server 间通信算法支持度

表4-1 Server 间通信算法支持度列表

| 算法类型 | 集合通信算子 | 数据类型 | 网络运行模式 | 是否支持确定性计算 | 支持的产品型号 | 不支持算子处理方法 |
| --- | --- | --- | --- | --- | --- | --- |
| ring | Redu ceScatter 、 AllGather 、 AllReduce 、 Redu ce | int8、 int16、 int32、 int64、 float16 、 float32 、bfp16 | • 单算子模式; • 图模式 | 是 | Atlas 训练系列产品 Atlas A2 训练系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为H-D_R |
|  | Redu ceScatterV | int8、 int16、 int32、 float16 、 float32 、bfp16 | • 单算子模式 | 是 | Atlas A2 训练系列产品 | 自动选择为H-D_R |
|  | Scatt er、 AllGatherV | int8、 int16、 int32、 int64、 fol at16 、 fol at32 、bfp16 | • 单算子模式 | 是 | Atlas A2 训练系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为H-D_R |

| 算法类型 | 集合通信算子 | 数据类型 | 网络运行模式 | 是否支持确定性计算 | 支持的产品型号 | 不支持算子处理方法 |
| --- | --- | --- | --- | --- | --- | --- |
| H-D_R | Redu ceScatter 、 AllGather 、 AllReduce 、 Broa dcast 、 Redu ce | int8、 int16、 int32、 int64、 float16 、 float32 、bfp16 | • 单算子模式; • 图模式 | 是 | Atlas 训练系列产品 Atlas A2 训练系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为ring 算法 |
| NH R | Redu ceScatter 、 AllGather 、 AllReduce 、 Broa dcast | int8、 int16、 int32、 int64、 fol at16 、 fol at32 、bfp16 | • 单算子模式; • 图模式 | 是 | Atlas 训练系列产品 Atlas A2 训练系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为H-D_R或者 ring算法 |
|  | Redu ceScatterV | int8、 int16、 int32、 float16 、 float32 、bfp16 | • 单算子模式 | 是 | Atlas A2 训练系列产品 | 自动选择为H-D_R或者 ring算法 |

| 算法类型 | 集合通信算子 | 数据类型 | 网络运行模式 | 是否支持确定性计算 | 支持的产品型号 | 不支持算子处理方法 |
| --- | --- | --- | --- | --- | --- | --- |
|  | Scatt er、 AllGatherV | int8、 int16、 int32、 int64、 float16 、 float32 、bfp16 | • 单算子模式 | 是 | Atlas A2 训练系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为H-D_R或者 ring算法 |
| NH R_V1 | Redu ceScatter 、 AllGather 、 AllReduce 、 Broa dcast | int8、 int16、 int32、 int64、 fol at16 、 fol at32 、bfp16 | • 单算子模式; • 图模式 | 是 | Atlas 训练系列产品 Atlas A2 训练系列产品 | 自动选择为H-D_R或者 ring算法 |
| NB | Redu ceScatter 、 AllGather 、 AllReduce 、 Broa dcast | int8、 int16、 int32、 int64、 fol at16 、 fol at32 、bfp16 | • 单算子模式; • 图模式 | 是 | Atlas 训练系列产品 Atlas A2 训练系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为H-D_R或者 ring算法 |
|  | Scatt er | int8、 int16、 int32、 int64、 float16 、 float32 、bfp16 | • 单算子模式 | 是 | Atlas 训练系列产品 Atlas A2 训练系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为H-D_R或者 ring算法 |
| AH C | Redu ceScatter 、 AllGather 、 AllReduce | int8、 int16、 int32、 int64、 float16 、 float32 、bfp16 | • 单算子模式; • 图模式 | 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为H-D_R或者 ring算法 |
| pip elin e | AllReduce AllGather Redu ceScatter | int8、 int16、 int32、 float16 、 float32 、bfp16 int8、 int16、 int32、 int64、 float16 、 float32 、bfp16 int8、 int16、 int32、 float16 、 float32 、bfp16 | • 单算子模式; • 图模式：针对浮点计算的溢出模式， 不支持饱和模式， 仅支持INF/NaN模式。 • 单算子模式; • 图模式 • 单算子模式; • 图模式 | 否 - 否 | Atlas A2 训练系列产品 Atlas A2 训练系列产品 Atlas A2 训练系列产品 | 自动选择为H-D_R或者 ring算法 自动选择为H-D_R或者 ring算法 自动选择为H-D_R或者 ring算法 |
| pip elin e | Allto All Allto AllV Allto AllVC | int8、 int16、 int32、 int64、 fol at16 、 fol at32 、bfp16 int8、 int16、 int32、 int64、 float16 、 float32 、bfp16 int8、 int16、 int32、 int64、 float16 、 float32 、bfp16 | • 单算子模式; • 图模式的动态 shape场景 • 单算子模式; • 图模式的动态 shape场景 图模式的动态shape 场景 | - - - | Atlas A2 训练系列产品 Atlas A2 训练系列产品 Atlas A2 训练系列产品 | 自动选择为 pairwise 算法 自动选择为 pairwise 算法 自动选择为 pairwise 算法 |
| pair wis e | Allto All、 Allto AllV 、 Allto AllVC | int8、 int16、 int32、 int64、 float16 、 float32 、bfp16 | 单算子模式/图模式 | - | Atlas A2 训练系列产品 | 自动选择为H-D_R或者 ring算法 |

超节点间通信算法支持度

表4-2 超节点间通信算法支持度列表

| 算法类型 | 集合通信算子 | 数据类型 | 网络运行模式 | 是否支持确定性计算 | 支持的产品型号 | 不支持算子处理方法 |
| --- | --- | --- | --- | --- | --- | --- |
| ring | ReduceScatt er、 AllGather、 AllReduce、 Reduce | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | 单算子/图模式 | 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 H-D_R |
|  | Scatter、 AllGatherV | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | 单算子模式 | 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 H-D_R |
| H-D_R | ReduceScatt er、 AllGather、 AllReduce、 Broadcast、 Reduce | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | 单算子/图模式 | 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 ring算法 |
| NH R | ReduceScatt er、 AllGather、 AllReduce、 Broadcast | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | 单算子/图模式 | 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 H-D_R或者 ring算法 |
|  | Scatter、 AllGatherV | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | 单算子模式 | 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 H-D_R或者 ring算法 |
| NB | ReduceScatt er、 AllGather、 AllReduce、 Broadcast Scatter | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | 单算子/图模式 单算子模式 | 是 是 | Atlas A3 训练系列产品/Atlas A3 推理系列产品 Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 自动选择为 H-D_R或者 ring算法 自动选择为 H-D_R或者 ring算法 |

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.10 HCCL_BUFFSIZE

功能描述

此环境变量用于控制两个NPU之间共享数据的缓存区大小。单位为MB，需要配置为整数，取值大于等于1，默认值为200，单位MB。

集合通信网络中，每一个HCCL通信域都会占用HCCL_BUFFSIZE大小的缓存区。若集群网络中存在较多的HCCL通信域，此缓存区占用量就会增多，可能存在影响模型数据正常存放的风险，此种场景下，可通过此环境变量减少通信域占用的缓存区大小；若业务的模型数据量较小，但通信数据量较大，则可通过此环境变量增大HCCL通信域占用的缓存区大小，提升数据通信效率。

大语言模型中的建议配置值如下：

(MicrobatchSize * SequenceLength * hiddenSize * sizeof (DataType) )/(1024*1024)，向上取整。

此环境变量一般用于以下场景：

-  动态shape网络场景。

-  开发人员调用集合通信库HCCL的C语言接口进行框架对接的场景，HCCL库的C语言接口可参见《HCCL集合通信库用户指南》。

需要注意：

-  该环境变量申请的内存为HCCL独占，不可与其他业务内存复用。

-  每个通信域占用“2*HCCL_BUFFSIZE”大小的内存，分别用于收发内存。

-  该资源按通信域粒度管理，每个通信域独占一组“2*HCCL_BUFFSIZE”大小的内存，保证多通信域并发算子互不影响。

-  针对集合通信算子，当数据量超过HCCL_BUFFSIZE的取值时，可能会出现性能下降的情况，建议HCCL_BUFFSIZE的取值大于数据量。

配置示例

export HCCL_BUFFSIZE=200

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.11 HCCL_INTRA_PCIE_ENABLE

功能描述

用于配置Server内是否使用PCIe环路进行多卡间的通信。

该环境变量默认值为1，可以单独配置，也可以与环境变量 HCCL_INTRA_ROCE_ENABLE同时使用，配置说明如下：

-  HCCL_INTRA_PCIE_ENABLE为1，HCCL_INTRA_ROCE_ENABLE不配置，Server内采用PCIe环路进行多卡间的通信。

-  HCCL_INTRA_PCIE_ENABLE不配置，HCCL_INTRA_ROCE_ENABLE为1，Server内采用RoCE环路进行多卡间的通信。

-  HCCL_INTRA_PCIE_ENABLE为1，HCCL_INTRA_ROCE_ENABLE为0，Server内采用PCIe环路进行多卡间的通信。

-  HCCL_INTRA_PCIE_ENABLE为0，HCCL_INTRA_ROCE_ENABLE为1，Server内采用RoCE环路进行多卡间的通信。

-  HCCL_INTRA_PCIE_ENABLE为0，HCCL_INTRA_ROCE_ENABLE为0，Server内采用PCIe环路进行多卡间的通信。

说明

-  若HCCL_INTRA_PCIE_ENABLE和HCCL_INTRA_ROCE_ENABLE均未配置，默认Server 内采用PCIe环路进行多卡间的通信。

-  不支持HCCL_INTRA_PCIE_ENABLE和HCCL_INTRA_ROCE_ENABLE同时配置为1。

配置示例

export HCCL_INTRA_PCIE_ENABLE=1

使用约束

Atlas 200T A2 Box16 异构子框存在左右两个模组，分别为0~7卡和8~15卡，针对此产品：

单机场景下，当Server内采用PCIe环路时，若需要同时使用两个模组的卡，两个模组需使用相同的卡数且在同一平面，即0卡和8卡、1卡和9卡（以此类推）需要同时使用；当Server内采用RoCE环路时，无此限制。

支持的型号

Atlas 训练系列产品：仅支持此处理器型号下的Atlas 300T Pro 训练卡。

Atlas A2 训练系列产品：仅支持此处理器型号下的Atlas 200T A2 Box16 异构子框。

4.6.12 HCCL_INTRA_ROCE_ENABLE

功能描述

用于配置Server内是否使用RoCE环路进行多卡间的通信。

该环境变量默认值为0，可以单独配置，也可以与环境变量 HCCL_INTRA_PCIE_ENABLE同时使用，配置说明如下：

-  HCCL_INTRA_PCIE_ENABLE为1，HCCL_INTRA_ROCE_ENABLE不配置，Server内采用PCIe环路进行多卡间的通信。

-  HCCL_INTRA_PCIE_ENABLE不配置，HCCL_INTRA_ROCE_ENABLE为1，Server内采用RoCE环路进行多卡间的通信。

-  HCCL_INTRA_PCIE_ENABLE为1，HCCL_INTRA_ROCE_ENABLE为0，Server内采用PCIe环路进行多卡间的通信。

-  HCCL_INTRA_PCIE_ENABLE为0，HCCL_INTRA_ROCE_ENABLE为1，Server内采用RoCE环路进行多卡间的通信。

-  HCCL_INTRA_PCIE_ENABLE为0，HCCL_INTRA_ROCE_ENABLE为0，Server内采用PCIe环路进行多卡间的通信。

说明

-  若HCCL_INTRA_PCIE_ENABLE和HCCL_INTRA_ROCE_ENABLE均未配置，默认Server 内采用PCIe环路进行多卡间的通信。

-  不支持HCCL_INTRA_PCIE_ENABLE和HCCL_INTRA_ROCE_ENABLE同时配置为1。

配置示例

export HCCL_INTRA_ROCE_ENABLE=1

使用约束

Atlas 200T A2 Box16 异构子框存在左右两个模组，分别为0~7卡和8~15卡，针对此产品：

单机场景下，当Server内采用PCIe环路时，若需要同时使用两个模组的卡，两个模组需使用相同的卡数且在同一平面，即0卡和8卡、1卡和9卡（以此类推）需要同时使用；当Server内采用RoCE环路时，无此限制。

支持的型号

Atlas 训练系列产品：仅支持此处理器型号下的Atlas 300T Pro 训练卡。

Atlas A2 训练系列产品：仅支持此处理器型号下的Atlas 200T A2 Box16 异构子框。

4.6.13 HCCL_INTER_HCCS_DISABLE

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

4.6.14 HCCL_WHITELIST_DISABLE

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

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.15 HCCL_WHITELIST_FILE

功能描述

当通过HCCL_WHITELIST_DISABLE开启了通信白名单校验功能时，需要通过此环境变量配置指向HCCL通信白名单配置文件的路径，只有在通信白名单中的IP地址才允许进行集合通信。

HCCL通信白名单配置文件格式为：

{ "host_ip": ["ip1", "ip2"], "device_ip": ["ip1", "ip2"] }

其中：

-  device_ip为预留字段，当前版本暂不支持。

-  ip格式为点分十进制。

注意

白名单IP需要指定为集群通信使用的有效IP。

配置示例

export HCCL_WHITELIST_FILE=/home/test/whitelist

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.16 HCCL_DIAGNOSE_ENABLE

功能描述

此环境变量用于配置集合通信是否缓存部分任务的详细信息，以便任务执行失败时， 打印详细日志，用于问题定位。

支持如下取值：

-  1：代表开启集合通信缓存。

-  0：代表不开启集合通信缓存。

默认值为“0”。

需要注意，此环境变量开启后会对性能产生一定的影响。

配置示例

export HCCL_DIAGNOSE_ENABLE=1

使用约束

最多保存最新的2000个算子信息。

支持的型号

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.17 HCCL_ENTRY_LOG_ENABLE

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

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.18 HCCL_RDMA_TC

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

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.19 HCCL_RDMA_SL

功能描述

用于配置RDMA网卡的service level，该值需要和网卡配置的PFC优先级保持一致，若配置不一致可能导致性能劣化。

该环境变量需要配置为整数，取值范围：[0,7]，默认值：4。

配置示例

```
# 优先级配置为3
export HCCL_RDMA_SL=3
```

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.20 HCCL_RDMA_TIMEOUT

功能描述

用于配置RDMA网卡重传超时时间的系数timeout。

RDMA网卡重传超时时间最小值的计算公式为：4.096μs * 2^timeout，其中timeout为该环境变量配置值，且实际重传超时时间与用户网络状况有关。

-  针对Atlas 训练系列产品，该环境变量配置为整数，取值范围为[5,24]，默认值为 20。

-  针对Atlas 300I Duo 推理卡，该环境变量配置为整数，取值范围是[5,24]，默认值为20。

-  针对Atlas A2 训练系列产品，该环境变量配置为整数，取值范围为[5,20]，默认值为20。

-  针对Atlas A3 训练系列产品/Atlas A3 推理系列产品，该环境变量配置为整数，取值范围为[5,20]，默认值为20。

配置示例

```
# RDMA网卡重传超时时间的系数配置为6，则网卡启用RDMA功能时，重传超时时间最小值为：4.096μs * 2^6
export HCCL_RDMA_TIMEOUT=6
```

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.21 HCCL_RDMA_RETRY_CNT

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

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.22 HCCL_RDMA_PCIE_DIRECT_POST_NOSTRICT

功能描述

多机通信且Host操作系统小页内存页表大小非4KB的场景，当通信算子下发性能Host Bound时，开发者可通过此环境变量设置通过PCIe Direct的方式提交RDMA任务，提升通信算子下发性能。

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

Atlas A2 训练系列产品

4.6.23 HCCL_RDMA_QPS_PER_CONNECTION

功能描述

两个rank之间RDMA通信时会默认创建1个QP（Queue Pair）进行数据传输，若开发者想让两个rank之间的RDMA通信使用多个QP，可通过此环境变量实现。

此环境变量代表两个rank间需要使用的QP个数，需要配置为整数，取值范围： [1,32]，建议配置范围：[1,8]，QP个数超过8时无法确保性能收益，还可能会造成由于内存占用过多导致业务运行失败的情况。默认值：1。

假设HCCL_RDMA_QPS_PER_CONNECTION环境变量配置为N1，则会在每两个rank之间创建N1个QP，两个rank之间通过RDMA传递的业务数据会平均分配到N1个QP上并行收发。

开启多QP传输的功能后，开发者可通过环境变量4.6.25 HCCL_MULTI_QP_THRESHOLD设置每个QP分担数据量的最小阈值；若开发者想指定每个QP使用的源端口号，可通过环境变量4.6.24 HCCL_RDMA_QP_PORT_CONFIG_PATH实现。

配置示例

export HCCL_RDMA_QPS_PER_CONNECTION=4

使用约束

该环境变量仅支持单算子调用方式，不支持静态图模式。

支持的型号

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.24 HCCL_RDMA_QP_PORT_CONFIG_PATH

功能描述

两个rank之间RDMA通信时会默认创建1个QP（Queue Pair）进行数据传输，若开发者想让两个rank之间的RDMA通信使用多个QP，并指定多QP通信时使用的源端口号， 可通过此环境变量实现。

开发者可通过此环境变量指定<srcIP,dstIP>与端口映射关系配置文件的存储路径，当 <srcIP,dstIP>配置多个端口号时，即开启多QP通信，所配置的端口号即为每个QP使用的源端口。

该环境变量配置示例如下：

export HCCL_RDMA_QP_PORT_CONFIG_PATH=/home/tmp

其中“/home/tmp”为<srcIP,dstIP>与端口映射关系配置文件“MultiQpSrcPort.cfg” 的存储路径，支持配置为绝对路径或相对路径，该路径最大长度需要小于等于4096个字符。

“MultiQpSrcPort.cfg”文件需要用户自定义（注意文件命名需要保持为 “MultiQpSrcPort.cfg”），配置格式如下：

```
srcIP1,dstIP1=srcPort0,srcPort1,...,srcPortN
srcIPN,dstIPN=srcPort0,srcPort1,...,srcPortN
```

-  该文件支持的最大配置行数为128*1024=131072。

-  每个<srcIP,dstIP>地址对最多支持配置32个端口，但建议不超过8个端口，因为QP 个数超过8时无法确保性能收益，还可能会造成由于内存占用过多导致业务运行失败的情况。

-  每个<srcIP,dstIP>地址对在该文件中仅允许出现一次。

-  srcIP、dstIP需要为常规IPv4格式，不支持IPv6格式。

-  srcIP、dstIP支持配置为“0.0.0.0”，代表所有IP地址。

“MultiQpSrcPort.cfg”文件配置示例如下：

```
192.2.100.2,192.2.100.3=61100,61101,61102
192.2.100.4,192.2.100.5=61100,61101,61102,61104
0.0.0.0,192.2.100.122=65515,65516,65513
```

配置示例

export HCCL_RDMA_QP_PORT_CONFIG_PATH=/home/tmp

使用约束

-  该环境变量仅支持单算子调用方式，不支持静态图模式。

-  该环境变量的优先级高于环境变量4.6.23 HCCL_RDMA_QPS_PER_CONNECTION，此环境变量配置后，两个rank间通信时使用的QP个数以“MultiQpSrcPort.cfg”文件中配置的源端口号个数为准。

支持的型号

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.25 HCCL_MULTI_QP_THRESHOLD

功能描述

rank间RDMA通信使用多QP通信的场景下，开发者可通过本环境变量设置每个QP分担数据量的最小阈值。

该环境变量需要配置为整数，取值范围：[1,8192]，默认值：512，单位：KB。

-  如果“(rank间单次通信数据量 / HCCL_RDMA_QPS_PER_CONNECTION取值) < HCCL_MULTI_QP_THRESHOLD取值”，则HCCL执行时会自动减少QP个数，使得每个QP上分担的数据量大于等于HCCL_MULTI_QP_THRESHOLD的取值，例如：

rank间单次通信数据量为1MB，HCCL_RDMA_QPS_PER_CONNECTION配置为 4，HCCL_MULTI_QP_THRESHOLD配置为512，此时每个QP最少要求分担512KB 的数据量，则HCCL执行时，会减少QP个数为2，仅使用2个QP进行rank间的数据传输。

-  当rank间数据量小于HCCL_MULTI_QP_THRESHOLD时使用单QP传输。

-  当每个QP分担的数据量大于512KB时，使用HCCL Test工具进行RDMA流量测试时 （仅测试跨机流量，不使用HCCS链路），多QP场景的下发调度开销相对于单QP 场景性能劣化小于3%。

说明

可通过环境变量4.6.23 HCCL_RDMA_QPS_PER_CONNECTION或4.6.24 HCCL_RDMA_QP_PORT_CONFIG_PATH开启多QP通信。

配置示例

export HCCL_MULTI_QP_THRESHOLD=512

使用约束

该环境变量仅支持单算子调用方式，不支持静态图模式。

支持的型号

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.26 HCCL_OP_EXPANSION_MODE

功能描述

该环境变量用于配置通信算法的编排展开位置，支持如下取值：

-  AI_CPU：代表通信算法的编排展开位置在Device侧的AI CPU计算单元。

-  AIV：代表通信算法的编排展开位置在Device侧的Vector Core计算单元。

-  HOST：代表通信算法的编排展开位置为Host侧CPU，Device侧根据硬件型号自动选择相应的调度器。

-  HOST_TS：代表通信算法的编排展开位置为Host侧CPU，Host向Device的Task Scheduler下发任务，Device的Task Scheduler负责任务的调度与执行。

下表所示为不同产品支持的配置以及相关场景说明，此表中未列出的产品不支持此环境变量设置，若设置了不支持的环境变量，会使用默认值。

表4-3 HCCL_OP_EXPANSION_MODE 环境变量支持范围表

| 产品型号 | 支持的配置 | 约束说明 | 默认值 |
| --- | --- | --- | --- |
| Atlas 300I Duo 推理卡 | AI_CPU | • 仅支持单机单通信域场景。; • 仅支持AllReduce算子，AllReduce算子支持的数据类型可参见《HCCL集合通信库用户指南》中的“接口参考”。; • 配置为“AI_CPU”后，通信算子不再支持profiling性能数据采集与分析功能。; • 对于静态shape图，不支持此配置项，即不支持指定通信算法编排展开位置为AI CPU。 | HOS T |
|  | HOST | 无 |  |

- **Atlas A2 训练系列产品中的以下产品型号： Atlas 800T A2 训练服务器 Atlas 900 A2 PoD 集群基础单元 Atlas 200T A2 Box16异构子框**
  - **支持的配置**: AIV HOST HOST_TS
  - **约束说明**: • 该配置项仅支持这些产品的推理特性。; • 该配置项不支持多通信域并行的场景（因为不支持多个通信域同时配置为“AIV” 模式），否则可能会导致不可预期行为。 您可以在初始化具有特定配置的通信域时，通过“HcclCommConfgi ”将某个通信域的算法编排展开位置设置为 “AIV”，关于HcclCommConfig的描述可参见《HCCL集合通信库用户指南》。; • 该配置项仅支持AllReduce、AlltoAll、 AlltoAllV、AlltoAllVC、AllGather、 ReduceScatter、AllGatherV、 ReduceScatterV算子。 – 针对AllReduce算子，数据类型支持 int8、int16、int32、float16、 float32、bfp16，reduce的操作类型仅支持sum、max、min。 – 针对AlltoAll、AlltoAllV、AlltoAllVC 算子，数据类型支持int8、uint8、 int16、uint16、int32、uint32、 float16、float32、bfp16。针对 AlltoAllV、AlltoAllVC算子，仅支持单机场景；针对AlltoAll算子的图模式运行方式，仅支持单机场景。 – 针对AllGather算子，数据类型支持 int8、uint8、int16、uint16、int32、 uint32、float16、float32、bfp16。 针对该算子的图模式运行方式，仅支持单机场景。 – 针对ReduceScatter算子，数据类型支持int8、int16、int32、float16、 float32、bfp16，reduce的操作类型仅支持sum、max、min。针对该算子的图模式运行方式，仅支持单机场景。 –
  针对AllGatherV算子，数据类型支持 int8、uint8、int16、uint16、int32、 uint32、int64、uint64、float16、 float32、float64、bfp16，仅支持单机场景的单算子模式，仅支持Atlas 800T A2 训练服务器与Atlas 900 A2 PoD 集群基础单元。 – 针对ReduceScatterV算子，数据类型支持int8、int16、int32、float16、 float32、bfp16，仅支持单机场景的单算子模式，仅支持Atlas 800T A2 训练 服务器与Atlas 900 A2 PoD 集群基础单元。 注意：; • 若HCCL_DETERMINISTIC环境变量配置为“true”时，仅在单机单算子场景下， 且数据量≤8MB时，支持AllReduce和 ReduceScatter算子同时开启确定性计算和AIV，其他场景和其他算子此配置项不再生效，以HCCL_DETERMINISTIC配置为准。; • 若HCCL_DETERMINISTIC配置为 “strict”，此配置项不再生效，以 HCCL_DETERMINISTIC配置为准。; • 对于Atlas 200T A2 Box16异构子框，不支持跨框通信场景。 无 无
  - **默认值**: HOS T
- **Atlas A3 训练系列产品/Atlas A3 推理系列产品**
  - **支持的配置**: AI_CPU
  - **约束说明**: 在超节点内与超节点间支持全量通信算子。 针对Reduce、ReduceScatter、AllReduce算子，数据类型仅支持int8、int16、int32、 float16、float32、bfp16，且reduce的操作类型仅支持sum、max、min。 其他通信算子支持的数据类型可参见《HCCL 集合通信库用户指南》中的“接口参考”。 注意： 采用AI CPU模式时，单卡上的并发通信域数量不能超过6个，否则可能会因AI CPU核被占满而导致通信阻塞。
  - **默认值**: AI_CPU

- **产品型号**
  - **支持的配置**: AIV
  - **约束说明**: • 该配置项仅支持Atlas A3 训练系列产品的推理特性。; • 该配置项不支持多通信域并行的场景（因为不支持多个通信域同时配置为“AIV” 模式），否则可能会导致不可预期行为。 您可以在初始化具有特定配置的通信域时，通过“HcclCommConfgi ”将某个通信域的算法编排展开位置设置为 “AIV”，关于HcclCommConfgi 的描述可参见《HCCL集合通信库用户指南》。; • 该配置项仅支持AllReduce、 ReduceScatter、AllGather、AlltoAll、 AlltoAllV、AlltoAllVC算子。 – 针对AllReduce算子，数据类型支持 int8、int16、int32、float16、 float32、bfp16，reduce的操作类型仅支持sum、max、min，仅支持单机场景。 – 针对ReduceScatter算子，数据类型支持int8、int16、int32、float16、 float32、bfp16，reduce的操作类型仅支持sum、max、min，仅支持超节点内的单机/多机通信，不支持跨超节点间通信。 – 针对AllGather、AlltoAll、AlltoAllV、 AlltoAllVC算子，数据类型支持int8、 uint8、int16、uint16、int32、 uint32、float16、float32、bfp16， 仅支持超节点内的单机/多机通信，不支持跨超节点间通信。 – 针对AllReduce、ReduceScatter、 AllGather、AlltoAll（单机通信场景） 算子，当数据量超过一定值时，为防止性能下降，系统会自动切换为
  AI_CPU模式（该阈值并非固定，会根据算子运行模式、是否启动确定性计算及网络规模等因素有所调整）；针对AlltoAllV、AlltoAllVC、AlltoAll （多机通信场景）算子，当配置为AIV 模式时，系统不会自动切换为AI_CPU 模式，为避免性能劣化，建议配置为 AIV模式时，任意两个rank之间的最大通信数据量不超过1MB，否则请采用 AI_CPU模式。 注意： 算法编排展开位置设置为“AIV”时，若同时设置了HCCL_DETERMINISTIC环境变量为 “true”或“strict”，以 HCCL_DETERMINISTIC配置为准。

配置示例

export HCCL_OP_EXPANSION_MODE="HOST"

使用约束

针对Atlas 800T A2 训练服务器/Atlas 900 A2 PoD 集群基础单元/Atlas 200T A2 Box16异构子框这些产品的推理特性：

```
●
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

-  配置为“AIV”的场景下，若网络的运行模式为图模式，图执行时不支持开启单流模式（默认为多流执行），即：

– PyTorch图模式执行场景下，不支持将“enable_single_stream”参数配置为 “TRUE”。

– Ascend Graph图执行场景下，不支持将“ENABLE_SINGLE_STREAM”参数配置为“true”。

– 通过ATC命令行工具解析模型的场景下，不支持将“--enable_single_stream”参数配置为“true”。

4.6.27 HCCL_OP_RETRY_ENABLE

功能描述

此环境变量用于配置是否开启HCCL算子的重执行特性。重执行是指当通信算子执行报 SDMA或者RDMA CQE类型的错误时，HCCL会尝试重新执行此通信算子。

在集群环境中，可能会存在硬件闪断的情况，此时通信算子会执行报错，通过此环境变量开启HCCL的重执行特性，可以更好地避免由于硬件闪断造成的通信中断，提升通信稳定性。

通过此环境变量，开发者可以在Server内、Server间、超节点间三个物理层级的通信域中配置是否开启重执行特性，每个层级支持配置两种状态：开启或关闭。

配置方法如下：

export HCCL_OP_RETRY_ENABLE="L0:0, L1:1, L2:0"

-  L0代表通信域的物理范围为Server内通信域，取值为0表示此通信域内的task不开启重执行，取值为1表示此通信域内的task开启重执行，默认值为0。

-  L1代表通信域的物理范围为Server间通信域，取值为0表示此通信域内的task不开启重执行，取值为1表示此通信域内的task开启重执行，默认值为0。

注意：task范围包括此通信域中的Server间通信以及Server内通信。

-  L2代表通信域的物理范围为超节点间通信域，取值为0表示此通信域内的task不开启重执行，取值为1表示此通信域内的task开启重执行，默认值为0。

注意：task的范围包括此通信域中的Server内通信、Server间通信以及超节点间通信。

L2配置为“1”时，超节点间通信支持某一Device网卡故障时使用备用Device网卡进行通信，备用网卡为属于同一NPU中的另一个Die网卡。

– 如果通信域的创建方式为“基于ranktable创建通信域”，需要开发者在 ranktable文件中通过“backup_device_ip”参数配置备用网卡。

– 如果通信域的创建方式为“基于root节点信息创建通信域”，会自动将同一 NPU下的两个Die互为备用网卡，无需开发者手工配置。

关于通信域创建方式的详细介绍可参见《HCCL集合通信库用户指南》中的“通信功能开发 > 通信域管理”章节。

须知

1. 为了确保借轨功能正常执行，需要满足如下条件：

-  备用网卡的通信链路正常。

-  互为主备的Device均需在业务可见范围内。

例如，NPU1中包含Device0与Device1两个Die，互为主备，假设通过环境变量ASCEND_RT_VISIBLE_DEVICES指定了业务可见Device为Device0， Device1不对业务可见，则借轨功能无法执行。

2. 如果通信过程中发生了借轨（假设某个NPU的Die0网卡故障，启用了备用的 Die1网卡），原Die0的网卡流量也会通过Die1网卡收发，导致Die1的流量增大，总体性能会由于物理带宽减半、端口冲突导致下降。

3. 开启借轨通信功能时，建议一个NPU的两个Die分配给同一个训练或推理任务。

如果同一个NPU的两个Die分给两个不同的训练或推理任务，一个任务发生故障，会借用另一个任务的网卡，两个任务均会发生一定程度的性能下降。

4. 同一NPU仅支持发生一次借轨，且不支持回切。

如图4-2所示，“图示一”中rank0 -> rank1间通信链路故障，启用了备用链路，发生借轨，通信正常进行；若再发生“图示二”所示故障，则不再支持借轨，会报错退出。

图4-2 借轨通信示例

另外开发者可以通过环境变量4.6.28 HCCL_OP_RETRY_PARAMS配置最大重执行的次数与重传间隔时间等信息。

配置建议：

-  开启重执行特性后会有一定的性能损失，针对Atlas A3 训练系列产品/Atlas A3 推理系列产品，Server内默认为电互联，稳定性较高，所以建议Server内不开启 HCCL重执行；Server间与超节点间，会经过光互联域，稳定性较低，建议开启 HCCL重执行。

-  此环境变量在各个超节点上的配置需要保持一致，否则超节点间建链会超时。

-  针对MC²通算融合算子（计算和通信融合的算子，例如AllGatherMatmul、 MatmulReduceScatter、AlltoAllAllGatherBatchMatMul等），会在Server间与 Server内分别创建通信域。因此，为了使MC²通算融合算子的重执行功能生效， L0与L1需要配置为“1”。

配置示例

export HCCL_OP_RETRY_ENABLE="L0:0, L1:1, L2:0"

使用约束

开启HCCL重执行特性时，需要满足以下约束条件，约束条件不满足时重执行会失败， 走常规无重执行的HCCL流程。

1. 通信算法的编排展开位置在Device的AI CPU计算单元，重执行特性仅在AI CPU调度模式下使能，需要通过环境变量HCCL_OP_EXPANSION_MODE设置。 export HCCL_OP_EXPANSION_MODE="AI_CPU" 2. 通信算子的输入内存在执行过程中不能存在被污染的风险。

一个集合通信算子是一系列任务的组合，HCCL重执行以通信算子为粒度，从算子的输入内存开始将一个通信算子的系列任务重新执行一遍。若通信算子的输入内存在执行过程中存在被污染的风险，则可能会造成重执行失败。

输入内存存在被污染风险的场景示例如下：

– 示例1：PyTorch的AllReduce算子，其入参tensor即作为算子的输入，又作为算子的输出。在算子的通信过程中，部分结果写入后，tensor内容就会发生变化，如果在污染的input上重新执行一遍，会得到错误的计算结果。

– 示例2：PyTorch的ReduceScatter/AllGather算子，输入与输出进行了内存复用（如使用了inplace操作），此种场景也不支持重执行。

3. HCCL重执行会自动进行一系列的条件判断，确认当前出错算子是否能够重执行， 所以重执行会有一定的概率失败。HCCL重执行时会进行如下几种条件判断：

– 判断故障发生时是否所有rank都停在同一个通信算子。若不同的rank停在不同的通信算子上，则不能重执行。如下图所示，故障点A不能重执行，故障点 B可以重执行。

– 判断Host侧socket网络通信是否正常。重执行时会使用Host侧socket通信进行通信域中各卡状态的协商，如果socket网络故障，则无法进行重执行。

– 确保故障的链路已恢复，例如路由收敛成功，光模块闪断恢复成功或者借用备用网卡通信成功等。如果故障的链路无法恢复，再次执行通信任务仍然会失败，当重执行次数超过设置的最大重传次数后（可参见环境变量 HCCL_OP_RETRY_PARAMS），重执行失败。

说明

-  若Host侧调试日志中出现关键字为“[OpRetry]...timeout”的ERROR错误信息，说明 HCCL重执行过程中Host侧socket通信异常，此时可以搜集通信域内所有节点的日志， 进一步定位故障发生位置。

-  若Host侧调试日志中出现关键字为“can not retry”的ERROR错误信息，说明当前场景不满足HCCL重执行条件。

Host侧应用程序产生的调试日志默认存储路径为：$HOME/ascend/log/debug/plog/。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

异常处理

若开启重执行特性后，出现"[OpRetryConnection][RecvAckTag] Recv unmatched ack"的错误，可能是由于HCCL通信时使用的默认端口被占用，导致HCCL连接了错误的Server，解决方法如下：

1. 使用“sysctl -w net.ipv4.ip_local_reserved_ports”命令预留HCCL使用的默认端口60000-60015，避免端口被操作系统随机分配。 sysctl -w net.ipv4.ip_local_reserved_ports=60000-60015

2. 如果前一种方法仍出现该错误，那么建议使用HCCL_IF_BASE_PORT环境变量修改HCCL使用的默认端口，同时使用“sysctl -w net.ipv4.ip_local_reserved_ports”命令预留指定的端口。
\# 例如指定HCCL使用以17777端口开始的连续16个端口 export HCCL_IF_BASE_PORT=17777
\# 预留以17777-17792共16个端口 sysctl -w net.ipv4.ip_local_reserved_ports=17777-17792

4.6.28 HCCL_OP_RETRY_PARAMS

功能描述

当开发者通过环境变量4.6.27 HCCL_OP_RETRY_ENABLE开启了HCCL的算子重执行特性时，可通过本环境变量配置第一次重执行的等待时间、最大重执行的次数以及两次重执行的间隔时间。

配置方法如下：

export HCCL_OP_RETRY_PARAMS="MaxCnt:3, HoldTime:5000, IntervalTime:1000"

-  MaxCnt：最大重传次数，uint32类型，取值范围为[1,10]，默认值为1，单位次。

-  HoldTime：从检测到通信算子执行失败到开始第一次重新执行的等待时间， uint32类型，取值范围[0,60000]，默认值为5000，单位ms。

-  IntervalTime：同一个通信算子两次重执行的间隔时间，uint32类型，取值范围 [0,60000]，默认值为1000，单位ms。

配置示例

export HCCL_OP_RETRY_PARAMS="MaxCnt:5, HoldTime:5000, IntervalTime:5000"

使用约束

仅通过环境变量4.6.27 HCCL_OP_RETRY_ENABLE开启了HCCL的重执行特性时（开启任一层级的重执行特性即可），此环境变量才生效。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.29 HCCL_DETERMINISTIC

功能描述

此环境变量用于配置是否开启归约类通信算子的确定性计算或保序功能，其中归约类通信算子包括AllReduce、ReduceScatter、Reduce，归约保序是指严格的确定性计算，在确定性的基础上保证归约顺序一致。

开启归约算子的确定性计算或保序功能后，算子在相同的硬件和输入下，多次执行将产生相同的输出。

HCCL_DETERMINISTIC支持的取值如下：

-  false：默认值，关闭确定性计算。

-  true：开启归约类通信算子的确定性计算。

– 针对Atlas A2 训练系列产品，支持通信算子AllReduce、ReduceScatter、 Reduce。

– 针对Atlas A3 训练系列产品/Atlas A3 推理系列产品，若算法的编排展开位置为AI CPU，所有归约类算子都为确定性计算，且不受此环境变量影响；若算法的编排展开位置为Vector Core，仅通信算子AllReduce和ReduceScatter涉及非确定性计算，配置为“true”后支持切换为确定性计算。

-  strict：开启归约类通信算子的严格确定性计算，即保序功能（在确定性的基础上保证所有bit位的归约顺序均一致），配置为该参数时需满足以下条件：

– 仅支持Atlas A2 训练系列产品，且仅支持单机和多机对称分布场景，不支持多机单卡和非对称分布的场景。

– 仅支持通信算子AllReduce和ReduceScatter。

– 开启保序时，不支持饱和模式，仅支持INF/NaN模式。

– 相较于确定性计算，开启保序功能后会产生一定的性能下降，建议在推理场景下使用该功能。

一般情况下无需开启归约算子的确定性计算或保序功能，当模型多次执行结果不同或者精度调优时，可通过此环境变量开启确定性计算或保序功能进行辅助调试调优，但开启后，算子执行时间会变慢，导致性能下降。

配置示例

export HCCL_DETERMINISTIC=true

使用约束

无

支持的型号

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.30 HCCL_LOGIC_SUPERPOD_ID

功能描述

针对Atlas A3 训练系列产品/Atlas A3 推理系列产品的超节点模式组网，若不使用 ranktable文件配置集群资源信息，可通过此环境变量指定当前节点运行进程所属的超节点ID，实现将一个物理超节点划分为多个逻辑超节点的功能。

该环境变量取值为string类型，长度需要小于128个字符，默认值为空字符串。

若不配置此环境变量，会获取环境中“Super Pod ID”的值作为超节点ID，“Super Pod ID”的取值可通过“npu-smi info -t spod-info -i id -c chip_id”命令查看。

配置示例

export HCCL_LOGIC_SUPERPOD_ID=super_pod_id_1

使用约束

-  此环境变量仅适用于超节点模式组网下未使用ranktable文件配置集群信息的场景，若使用了ranktable文件，则优先使用ranktable文件中的配置。

-  此环境变量的作用为将一个物理超节点划分为多个逻辑超节点，不支持将归属于不同物理超节点的rank配置到一个逻辑超节点内。

-  归属于同一超节点的rank id需要按照Device物理连接顺序连续排布，不支持交叉配置。

例如一个AI Server中有4个rank，按物理连接顺序分别为rank0、rank1、rank2、 rank3，假设将这四个rank划分为两个超节点，分别标识为“super_pod_0”与 “super_pod_1”：

– 正确配置示例：将rank0、rank1归属为“super_pod_0”，将rank2、rank3 归属为“super_pod_1”。

– 错误配置示例：将rank0、rank2归属为“super_pod_0”，将rank1、rank3 归属为“super_pod_1”。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.31 HCCL_DEBUG_CONFIG

功能描述

启用此环境变量后，运行日志（即“$HOME/ascend/log/run”目录下的日志）将包含 HCCL特定子模块的详细运行信息。目前支持ALG或alg（算法编排模块）、TASK或 task（任务编排模块）两个模块的配置。

该环境变量支持如下两种形式的配置：

```
●
正向配置：支持配置1个或多个模块，各模块间使用英文逗号分隔，其中TASK
（或task）、ALG（或alg）不区分大小写。
# 运行日志中记录task模块的运行信息。
export HCCL_DEBUG_CONFIG="TASK"
# 运行日志中记录alg与task模块运行信息。
export HCCL_DEBUG_CONFIG="alg,task"
●
反向配置：在第一个模块名前面加上“^”，表示除了配置的子模块外，运行日志
中会记录其他模块的详细运行信息。
# 运行日志中记录除了task模块之外的其他所有模块的运行信息（当前版本代表仅记录alg模块的运行信
息）。
export HCCL_DEBUG_CONFIG="^task"
# 运行日志中记录除了task与alg模块之外的其他所有模块的运行信息（由于当前版本仅支持task与alg两个
模块的配置，如下配置等同于不启用此环境变量）
export HCCL_DEBUG_CONFIG="^task,alg"
```

注意：环境变量配置时，不允许存在多余空格，否则配置无效，例如：export HCCL_DEBUG_CONFIG="alg, task "，task前后存在多余空格，此环境变量配置无效。

配置示例

export HCCL_DEBUG_CONFIG="ALG,TASK"

使用约束

无

支持的型号

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

4.6.32 HCCL_DFS_CONFIG

功能描述

HCCL提供了多种故障检测功能的开关设置，包括建链故障探测时间配置、集群心跳监测开关以及进程卡死检测开关。这些检测功能默认开启，能够在业务出现异常时快速定位并显示故障根节点信息，有助于问题及时排查处理。在某些特定场景下，用户也可以通过该环境变量选择性地关闭这些检测功能。

该环境变量有以下三个配置项：

-  connection_fault_detction_time：建链故障探测时间。

HCCL会在建链超时时启动建链失败根节点定位能力，并将失败根节点信息传播。 整个过程耗时为：“connection_fault_detction_time”参数取值 + 10s的根节点信息传播时间。

“connection_fault_detction_time”参数支持的取值：0，[20, 7200]。单位s， 默认为20。

该参数配置为“0”时，代表关闭建链故障探测功能，即建链失败时无额外等待时间，建链进程立即退出。

-  cluster_heartbeat：集群心跳监测开关，用于通信操作执行超时的情况下，扩散故障信息，并在运行日志中记录故障根节点信息。

该参数支持两种取值：on（开启心跳监测功能）、off（关闭心跳监测功能），默认值为on。

说明：关闭集群心跳监测开关后，通信操作执行超时的异常情况无法探测，集群故障扩散能力丢失，且根节点故障信息不会记录到运行日志中。

-  stuck_detection：进程卡死检测开关。

该参数支持两种取值：on（开启进程卡死检测能力）、off（关闭进程卡死检测能力），默认值为on。

针对对通信性能非常敏感的场景，可通过此参数关闭进程卡死检测能力，但需要注意，关闭进程卡死检测能力后，不会再主动探测上报业务异常卡死故障。

须知

本检测功能仅用于辅助定位集群故障点位置，在某些复杂场景下可能不是集群业务失败的根因位置。请基于探测事件的生成时间、被检测节点的具体报错进一步确认故障根节点位置。

配置示例

export HCCL_DFS_CONFIG="connection_fault_detction_time:30,cluster_heartbeat:on,stuck_detection:on"

使用约束

无

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品

---

## 5 辅助功能

5 辅助功能

AOE调优

AMCT模型压缩

性能数据采集

日志

故障信息收集

5.1 AOE 调优

5.1.1 场景说明

本节描述推理与训练场景下，使用AOE工具进行性能调优时，AOE调优工具提供的可用环境变量，当然，调优过程中，您也可以使用编译或执行相关的环境变量。

5.1.2 TUNE_BANK_PATH

功能描述

可通过此环境变量指定调优后自定义知识库的存储路径。

设置的存储路径必须为绝对路径或相对于执行AOE调优引擎所在路径的相对路径，配置的路径需要为已存在的目录，且执行用户具有读、写、可执行权限。若配置的 TUNE_BANK_PATH路径不存在或用户无权限，则调优进程会报错并退出。

-  子图自定义知识库

– 若不配置此环境变量，请使用env命令查询ASCEND_CACHE_PATH是否存在，若存在，自定义知识库存储在：${ASCEND_CACHE_PATH}/aoe_data； 若不存在，自定义知识库默认存储在：${HOME}/Ascend/latest/data/aoe/custom/graph/${soc_version}。

– 若配置了此环境变量，自定义知识库存储在该环境变量路径下。

-  算子自定义知识库

– 若不配置此环境变量，请使用env命令查询ASCEND_CACHE_PATH是否存在，若存在，自定义知识库存储在：${ASCEND_CACHE_PATH}/aoe_data/$

{soc_version}；若不存在，自定义知识库默认存储在：${HOME}/Ascend/latest/data/aoe/custom/op/${soc_version}。

– 若配置此环境变量，则调优后的最优策略存储在配置路径的${soc_version}。

说明

在多用户共享知识库场景下，共享知识库的用户需要设置TUNE_BANK_PATH为同一路径，并且对配置的路径具有读、写权限。

若调优时自定义了知识库路径，后续进行模型转换时，若想直接使用自定义知识库，也需要配置此环境变量。

配置示例

export TUNE_BANK_PATH=/home/HwHiAiUser/custom_tune_bank

调优前设置该环境变量，作用是指定自定义的知识库存储路径，设置后，会在 TUNE_BANK_PATH指定的目录下，生成如下结构的目录和文件。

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

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas 200I/500 A2 推理产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

5.1.3 REPEAT_TUNE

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

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas 200I/500 A2 推理产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

5.1.4 AOE_MODE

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件 （AOE_MODE取值仅支持2和4）

Atlas A3 训练系列产品/Atlas A3 推理系列产品（AOE_MODE取值仅支持2）

5.2 AMCT 模型压缩

5.2.1 场景说明

本节描述使用AMCT工具进行模型压缩时，AMCT工具提供的可用环境变量。

5.2.2 AMCT_LOG_FILE_LEVEL

功能描述

控制日志文件（PyTorch框架：amct_pytorch.log；Caffe框架：amct_caffe.log， ONNX：amct_onnx.log）的信息级别以及生成精度仿真模型时，对应量化层生成的日志文件信息级别。

取值为：

-  DEBUG：输出DEBUG/INFO/WARNING/ERROR级别的运行信息。包括详细的流程信息，包括量化层及对应的处理阶段（融合，参数量化或者数据量化等）。

-  INFO：（默认值）输出INFO/WARNING/ERROR级别的运行信息。概要的量化处理信息，包含量化的阶段等信息。

-  WARNING：输出WARNING/ERROR级别的运行信息。量化处理过程中的警告信息。

-  ERROR：输出ERROR级别的运行信息。量化处理过程中的错误信息。

配置示例

export AMCT_LOG_FILE_LEVEL=INFO

使用约束

无

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas 200I/500 A2 推理产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

5.2.3 AMCT_LOG_LEVEL

功能描述

控制屏幕输出的信息级别。该环境变量仅适用于PyTorch框架、Caffe框架、ONNX网络模型的量化。

取值为：

-  DEBUG：输出DEBUG/INFO/WARNING/ERROR级别的运行信息。包括详细的流程信息，包括量化层及对应的处理阶段（融合，参数量化或者数据量化等）。

-  INFO：（默认值）输出INFO/WARNING/ERROR级别的运行信息。概要的量化处理信息，包含量化的阶段等信息。

-  WARNING：输出WARNING/ERROR级别的运行信息。量化处理过程中的警告信息。

-  ERROR：输出ERROR级别的运行信息。量化处理过程中的错误信息。

配置示例

export AMCT_LOG_LEVEL=INFO

使用约束

无

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas 200I/500 A2 推理产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

5.2.4 DUMP_AMCT_RECORD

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

5.2.5 AMCT_LOG_DUMP

功能描述

控制训练后量化过程中日志落盘等信息的环境变量。该环境变量仅适用于调用 AscendCL接口（aclgrphCalibration）进行的量化。

取值为：

-  1：（默认值）日志落盘到当前路径的“amct_log_{timestamp}/amct_acl.log” 文件中，不保存量化因子record文件和graph文件。

-  2：日志落盘到当前路径的“amct_log_{timestamp}/amct_acl.log”文件中，同时在“amct_log_{timestamp}”目录下保存量化因子record文件。

-  3：日志落盘到当前路径的“amct_log_{timestamp}/amct_acl.log”文件中，同时在“amct_log_{timestamp}”目录下保存量化因子record文件和包含量化过程中各阶段图描述信息的graph文件。

配置示例

export AMCT_LOG_DUMP=1

使用约束

无

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas 200I/500 A2 推理产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

5.3 性能数据采集

5.3.1 场景说明

Profiling性能分析工具可在推理或训练任务执行过程中进行性能数据的采集，辅助定位系统的软、硬件性能瓶颈，提高性能分析的效率。

本节描述Profiling性能分析工具提供的相关环境变量。

5.3.2 PROFILING_MODE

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

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

5.3.3 PROFILING_OPTIONS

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

-  hccl：控制通信数据采集开关，可选on或off，默认为off。

说明

此开关后续版本会废弃，请使用task_trace、task_time开关控制相关数据采集。

-  aicpu：采集AICPU算子的详细信息，如：算子执行时间、数据拷贝时间等。取值 on/off，默认为off。

-  fp_point：指定训练网络迭代轨迹正向算子的开始位置，用于记录前向计算开始时间戳。配置值为指定的正向第一个算子名字。用户可以在训练脚本中，通过 tf.io.write_graph将graph保存成.pbtxt文件，并获取文件中的name名称填入；也可直接配置为空，由系统自动识别正向算子的开始位置，例如"fp_point":""。

-  bp_point：指定训练网络迭代轨迹反向算子的结束位置，记录后向计算结束时间戳，bp_point和fp_point可以计算出正反向时间。配置值为指定的反向最后一个算子名字。用户可以在训练脚本中，通过tf.io.write_graph将graph保存成.pbtxt文件，并获取文件中的name名称填入；也可直接配置为空，由系统自动识别反向算子的结束位置，例如"bp_point":""。

-  aic_metrics：AI Core和AI Vector Core的硬件信息，取值如下：

– ArithmeticUtilization：各种计算类指标占比统计。

– PipeUtilization：计算单元和搬运单元耗时占比，该项为默认值。

– Memory：外部内存读写类指令占比。

– MemoryL0：内部L0内存读写类指令占比。

– MemoryUB：内部UB内存读写类指令占比。

– ResourceConflictRatio：流水线队列类指令占比。

– L2Cache：读写L2 Cache命中次数和缺失后重新分配次数。

– MemoryAccess：算子在核上访存的带宽数据量。

Atlas 训练系列产品：支持AI Core采集，不支持AI Vector Core，不支持L2 Cache、MemoryAccess参数。

Atlas A2 训练系列产品：支持AI Core和AI Vector Core采集。

Atlas A3 训练系列产品/Atlas A3 推理系列产品：支持AI Core和AI Vector Core采集。

说明

支持自定义需要采集的寄存器，例如： "aic_metrics":"Custom:0x49,0x8,0x15,0x1b,0x64,0x10"。

-  Custom字段表示自定义类型，配置为具体的寄存器值，范围[0x1, 0x6E]。

-  配置的寄存器数最多不能超过8个，寄存器通过“,”区分开。

-  寄存器的值支持十六进制或十进制。

-  l2：控制L2 Cache采样数据的开关，可选on或off，默认为off。

-  msproftx：控制msproftx用户和上层框架程序输出性能数据的开关，可选on或 off，默认值为off。

-  runtime_api：控制runtime api性能数据采集开关，可选on或off，默认为off。可采集runtime-api性能数据，包括Host与Device之间、Device间的同步异步内存复制时延等。

-  sys_hardware_mem_freq：片上内存、QoS的带宽及内存信息采集频率、LLC的读写带宽数据采集频率、Acc PMU数据和SOC传输带宽信息采集频率、组件内存采集频率，范围[1,100]，单位Hz。

不同产品支持情况不同，请以实际实现为准。

说明

已知在安装有glibc<2.34的环境上采集memory数据，可能触发glibc的一个已知Bug 19329，通过升级环境的glibc版本可解决此问题。

-  llc_profiling：LLC Profiling采集事件，可以设置为：

– Atlas 训练系列产品，可选read（读事件，三级缓存读速率）或write（写事件，三级缓存写速率），默认为read。

– Atlas A2 训练系列产品，可选read（读事件，三级缓存读速率）或write（写事件，三级缓存写速率），默认为read。

– Atlas A3 训练系列产品/Atlas A3 推理系列产品，可选read（读事件，三级缓存读速率）或write（写事件，三级缓存写速率），默认为read。

-  sys_io_sampling_freq：NIC、ROCE采集频率。范围[1,100]，单位Hz。

– Atlas 训练系列产品：支持采集NIC和ROCE。

– Atlas A2 训练系列产品：支持采集NIC和ROCE。

– Atlas A3 训练系列产品/Atlas A3 推理系列产品：支持采集NIC和ROCE。

-  sys_interconnection_freq：集合通信带宽数据（HCCS）、PCIe数据采集频率以及片间传输带宽信息采集频率。范围[1,50]，单位Hz。

– Atlas 训练系列产品：支持采集HCCS、PCIe数据。

– Atlas A2 训练系列产品：支持采集HCCS、PCIe数据、片间传输带宽信息。

– Atlas A3 训练系列产品/Atlas A3 推理系列产品：支持采集HCCS、PCIe数据、片间传输带宽信息。

-  dvpp_freq：DVPP采集频率。范围[1,100]，单位Hz。

-  instr_profiling_freq：AI Core和AI Vector的带宽和延时采集频率。范围 [300,30000]，单位Hz。

– Atlas 训练系列产品：不支持。

– Atlas A2 训练系列产品：支持，但instr_profiling_freq与training_trace、 task_trace、hccl、aicpu、fp_point、bp_point、aic_metrics、l2、 task_time、runtime_api互斥，无法同时执行。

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

-  使用此环境变量前，请通过5.3.2 PROFILING_MODE开启Profiling采集功能。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

5.4 日志

5.4.1 场景说明

日志主要用于记录系统的运行过程及异常信息，帮助用户快速定位系统运行过程中出现的问题以及开发过程中的程序调试问题。开发者可通过本节描述的环境变量，控制日志的落盘路径以及日志级别等信息。

5.4.2 ASCEND_PROCESS_LOG_PATH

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

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

5.4.3 ASCEND_SLOG_PRINT_TO_STDOUT

功能描述

是否开启日志打屏。开启后，日志将不会保存在log文件中，而是将产生的日志直接打屏显示。

取值为：

-  0：关闭日志打屏，即日志采用默认输出方式，将日志保存在log文件中。

-  1：开启日志打屏。

-  其他值为非法值。

说明

-  通过执行echo $ASCEND_SLOG_PRINT_TO_STDOUT命令可以查看环境变量设置的值。

-  若环境变量未配置/配置为非法值/配置为空，表示采用日志默认输出方式。

配置示例

export ASCEND_SLOG_PRINT_TO_STDOUT=1

使用约束

无

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

5.4.4 ASCEND_GLOBAL_LOG_LEVEL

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

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

5.4.5 ASCEND_MODULE_LOG_LEVEL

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

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

5.4.6 ASCEND_GLOBAL_EVENT_ENABLE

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

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

5.4.7 ASCEND_LOG_DEVICE_FLUSH_TIMEOUT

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

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

5.4.8 ASCEND_HOST_LOG_FILE_NUM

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

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

5.4.9 ASCEND_COREDUMP_SIGNAL

功能描述

设置trace处理的core dump信号量。

取值如下：

-  none：关闭表5-1中的信号集。

-  非none的其他值：打开表5-1中的信号集。

trace默认开启堆栈功能，进程触发以下异常场景（信号）时，将栈信息记录在 stackcore_tracer_*.txt文件中。

表5-1 信号集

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

若业务部署时，使用到了与表5-1中的信号注册有冲突的功能（比如jvm信号捕获，如
图5-1所示）时，需要通过该环境变量关闭信号注册。

图5-1 jvm 与trace 信号捕获冲突时产生的core dump 堆栈

关闭信号注册后，如果业务发生core dump异常，trace不会生成栈信息文件，需要借助其他手段定位异常。

配置示例

export ASCEND_COREDUMP_SIGNAL=none

使用约束

无

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

5.4.10 ASCEND_LOG_SYNC_SAVE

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

Atlas 200/300/500 推理产品

Atlas 200I/500 A2 推理产品

Atlas 推理系列产品

Atlas 训练系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品

5.5 故障信息收集

5.5.1 NPU_COLLECT_PATH

功能描述

在复现问题场景下，使用该环境变量指定故障信息（包括dump图、AI Core算子异常数据、算子编译信息等）的保存路径，可配置为绝对路径或相对路径（此处是相对执行程序或命令的路径），执行用户需对该路径具有读、写、可执行权限，若路径不存在，系统会自动创建该路径中的目录。

注意，使用该环境变量需关注以下事项：

-  设置该环境变量，默认自动开启异常算子dump数据采集功能。

-  设置该环境变量之后转换模型，在编译om模型时会增加调试信息，导致om模型文件增大，若关注内存规划或内存资源有限时，则在调试完成后及时删除该环境变量。

-  设置该环境变量，仅收集L1 exception dump信息，不收集模型Dump信息、单算子Dump信息、溢出算子Dump信息、L0 exception dump信息。

L1 exception dump信息存放目录的优先级从高到低依次为： NPU_COLLECT_PATH -> ASCEND_WORK_PATH -> 默认路径（指执行程序的当前路径的extra-info目录）

L1 exception dump是普通exception dump，L0 exception dump是Lite exception dump（即轻量化的exception dump），两者都会导出算子输入&输出、workspace数据等信息，但相比L0 exception dump，L1 exception dump的信息更多，开启L1 exception dump时，会在Host应用类日志文件（即plog日志）中打印出来各tensor的dtype等信息，还会把算子相关的算子名、kernel都打印出来。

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

– 使用Ascend Graph方式构图时，将op_debug_config配置为oom或将 OP_DEBUG_CONFIG配置为oom，详细配置请参见《Ascend Graph开发指南》。

– 基于TensorFlow的Python API开发的训练脚本迁移到昇腾AI处理器上执行训练时，将op_debug_config参数配置为oom，详细配置请参见《TensorFlow 1.15模型迁移指南》、《TensorFlow 2.6.5模型迁移指南》。

支持的型号

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas 200I/500 A2 推理产品

Atlas 推理系列产品

Atlas 训练系列产品

Atlas 200/300/500 推理产品

---

## 6 后续版本废弃环境变量

6 后续版本废弃环境变量

GE_USE_STATIC_MEMORY

ENABLE_ACLNN

6.1 GE_USE_STATIC_MEMORY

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

-  配置为“3”和“4”的场景下，会有内存收益，但可能会造成一定的性能损失。

-  针对TensorFlow训练场景与在线推理场景，此环境变量与配置参数 “static_memory_policy”不可同时使用，否则网络运行会冲突。建议开发者优先使用配置参数“static_memory_policy”设置网络运行时的内存分配方式。

-  针对Ascend Graph构图场景，此环境变量与配置参数“ge.exec.staticMemoryPolicy”不可同时使用，否则网络运行会冲突。建议开发者优先使用配置参数 “ge.exec.staticMemoryPolicy”设置网络运行时的内存分配方式。

配置示例

export GE_USE_STATIC_MEMORY=2

使用约束

无

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

6.2 ENABLE_ACLNN

功能描述

该环境变量在后续版本会废弃。

图编译时，通过设置该环境变量，决定是否在图执行时调用算子注册的host执行函数实现host执行逻辑以及kernel下发。取值如下：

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品/A200I A2 Box 异构组件

Atlas A3 训练系列产品/Atlas A3 推理系列产品
