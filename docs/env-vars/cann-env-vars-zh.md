# CANN 8.0.0 Environment Variable Reference (ZH)

> Version: `CANN 8.0.0` | Sections: 6 | Source: CANN 8.0.0 Environment Variable Reference (ZH) (CANN 8.0.0, official PDF)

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

环境变量支持通过命令、接口、配置等方式实现，包括export命令、putenv/getenv/setenv/unsetenv/clearenv函数、os.environ、os.getenv等。建议用户在应用进程拉起前设置环境变量，否则可能引起环境变量访问冲突，导致程序异常。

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
| 3.3.4 IGNORE_INFER_ERROR | 算子入图时，跳过算子原型交付件校验的开关。交付件包括shape推导等算子入图适配函数的实现。 |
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
| NPU_ENABLE_PERF | TensorFlow 2.6.5训练与在线推理场景下 ，用于开启TF Adapter图耗时打印功能。 |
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
| Ascend Extension for PyTorch |  |
| INF_NAN_MODE_ENABLE | PyTorch训练与在线推理场景下，用于控制芯片对输入数据为Inf/NaN的处理能力，即控制芯片使用饱和模式还是INF_NAN模式。 |
| COMBINED_ENABLE | PyTorch训练与在线推理场景下，可通过此环境变量设置 combined标志。设置为0表示关闭此功能；设置为1表示开启，用于优化非连续两个算子组合类场景。 |
| ASCEND_LAUNCH_BLOCKING | PyTorch训练或在线推理场景，可通过此环境变量控制算子执行时是否启动同步模式。 |
| ACL_OP_COMPILER_CACHE_DIR | Pytorch训练或者在线推理场景，可以通过此环境变量配置算子编译磁盘缓存的目录。 |
| ACL_OP_COMPILER_CACHE_MODE | Pytorch训练或者在线推理场景，可以通过此环境变量配置算子编译磁盘缓存模式。 |
| PYTORCH_NPU_ALLOC_CONF | PyTorch训练或在线推理场景，可通过此环境变量控制缓存分配器行为。 |
| HCCL_ASYNC_ERROR_HANDLING | PyTorch训练或在线推理场景下，当使用HCCL作为通信后端时，可通过此环境变量控制是否开启异步错误处理。 |
| HCCL_DESYNC_DEBUG | PyTorch训练或在线推理场景下，当使用HCCL作为通信后端时，可通过此环境变量控制是否进行通信超时分析。 |
| HCCL_EVENT_TIMEOUT | PyTorch训练或在线推理场景下，当使用HCCL作为通信后端时，可通过此环境变量设置等待Event完成的超时时间。 |
| P2P_HCCL_BUFFSIZE | 此环境变量用于控制是否开启点对点通信 （torch.distributed.isend、torch.distributed.irecv和 torch.distributed.batch_isend_irecv）使用独立通信域功能。 |
| PYTORCH_NO_NPU_MEMORY_CACHING | 此环境变量用于控制是否关闭内存复用机制。 |
| OOM_SNAPSHOT_ENABLE | 此环境变量用于控制在网络发生“NPU out of memory. Tried to allocate...”的内存不足报错时，是否保存内存数据，以供分析内存不足原因。 |
| OOM_SNAPSHOT_PATH | 此环境变量用于配置在网络发生oom时内存数据保存路径。 |
| RANK_TABLE_FILE | 此环境变量用于控制是否通过ranktable flie进行集合通信域建链。 |
| TORCH_NPU_DISABLED_WARNING | 此环境变量用于控制Ascend Extension for PyTorch的告警信息是否打印。 |
| TASK_QUEUE_ENABLE | 此环境变量用于控制开启task_queue算子下发队列优化的等级。 |
| 集合通信 |  |
| HCCL_IF_IP | 配置HCCL的初始化root通信网卡IP。 |
| HCCL_IF_BASE_PORT | 单算子模式下，使用Host网卡进行HCCL初始化或集合通信计算时，可以通过该环境变量指定Host网卡起始端口号，配置后系统默认占用以该端口起始的16个端口进行集群信息收集。 |
| HCCL_SOCKET_IFNAME | 配置HCCL初始化Host侧root通信网卡名，HCCL可通过该网卡名获取Host IP，完成通信域创建。 |
| HCCL_SOCKET_FAMILY | 该环境变量指定通信网卡使用的IP协议。 |
| HCCL_CONNECT_TIMEOUT | 分布式训练或推理场景下，用于限制不同设备之间 socket建链过程的超时等待时间。 |
| HCCL_EXEC_TIMEOUT | 不同设备进程在分布式训练或推理过程中存在卡间执行任务不一致的场景（如仅特定进程会保存checkpoint数据），通过该环境变量可控制设备间执行时同步等待的时间，在该配置时间内各设备进程等待其他设备执行通信同步。 |
| HCCL_ALGO | 此环境变量用于配置集合通信Server间跨机通信算法， 支持全局配置算法类型与按算子配置算法类型两种配置方式。 |
| HCCL_BUFFSIZE | 此环境变量用于控制两个NPU之间共享数据的缓存区大小。单位为M，需要配置为整数，取值大于等于1，默认值为200，单位M。 |
| HCCL_INTRA_PCIE_ENABLE | 用于配置Server内是否使用PCIe环路进行多卡间的通信。 |
| HCCL_INTRA_ROCE_ENABLE | 用于配置Server内是否使用RoCE环路进行多卡间的通信。 |
| HCCL_WHITELIST_DISABLE | 配置在使用HCCL时是否开启通信白名单。 |
| HCCL_WHITELIST_FILE | 当通过HCCL_WHITELIST_DISABLE开启了通信白名单校验功能时，需要通过此环境变量配置指向HCCL通信白名单配置文件的路径，只有在通信白名单中的IP地址才允许进行集合通信。 |
| HCCL_DIAGNOSE_ENABLE | 此环境变量用于配置集合通信是否缓存部分任务的详细信息，以便任务执行失败时，打印详细日志，用于问题定位。 |
| HCCL_ENTRY_LOG_ENABLE | 此环境变量用于控制是否实时打印通信算子的调用行为日志。 |
| HCCL_RDMA_TC | 用于配置RDMA网卡的traffic class。 |
| HCCL_RDMA_SL | 用于配置RDMA网卡的service level，该值需要和网卡配置的PFC优先级保持一致，若配置不一致可能导致性能劣化。 |
| HCCL_RDMA_TIMEOUT | RDMA网卡重传超时时间最小值的计算公式为：4.096 μs * 2 ^ timeout，其中timeout为该环境变量配置值， 且实际重传超时时间与用户网络状况有关。 |
| HCCL_RDMA_RETRY_CNT | 用于配置RDMA网卡的重传次数，需要配置为整数，取值范围为[1,7]，默认值为7。 |
| HCCL_RDMA_PCIE_DIRECT_POST_NOSTRICT | 如下场景下，当通信算子下发性能Host Bound时，开发者可通过此环境变量设置通过PCIe Direct的方式提交 RDMA任务，提升通信算子下发性能：; • 多机通信场景。; • Host操作系统小页内存页表大小不是4KB。 |
| HCCL_RDMA_QPS_PER_CONNECTION | 两个rank之间RDMA通信时会默认创建1个QP（Queue Pair）进行数据传输，若开发者想让两个rank之间的 RDMA通信使用多个QP，可通过此环境变量实现。 |
| HCCL_RDMA_QP_PORT_CONFIG_PATH | 两个rank之间RDMA通信时会默认创建1个QP（Queue Pair）进行数据传输，若开发者想让两个rank之间的 RDMA通信使用多个QP，并指定多QP通信时使用的源端口号，可通过此环境变量实现。 |
| HCCL_MULTI_QP_THRESHOLD | rank间RDMA通信使用多QP通信的场景下，开发者可通过本环境变量设置每个QP分担数据量的最小阈值。 |
| HCCL_OP_EXPANSION_MODE | 此环境变量用于配置通信算法的编排展开位置。 |
| HCCL_DETERMINISTIC | 此环境变量用于配置是否开启归约类通信算子的确定性计算，其中归约类通信算子包括AllReduce、 ReduceScatter、Reduce。开启确定性计算后，算子在相同的硬件和输入下，多次执行将产生相同的输出。 |
| AOE调优 |  |
| TUNE_BANK_PATH | 可通过此环境变量指定调优后自定义知识库的存储路径。 |
| REPEAT_TUNE | 是否重新发起调优，此环境变量在开启子图调优或算子调优的场景下生效。 |
| AOE_MODE | 在线推理与训练场景下，可通过此环境变量指定AOE调优模式。 |
| AMCT模型压缩 |  |
| AMCT_LOG_FILE_LEVEL | 控制日志文件（Pytorch框架：amct_pytorch.log；Caffe 框架：amct_caffe.log，ONNX：amct_onnx.log）的信息级别以及生成精度仿真模型时，对应量化层生成的日志文件信息级别。 |
| AMCT_LOG_LEVEL | 控制屏幕输出的信息级别。该环境变量仅适用于Pytorch 框架、Caffe框架、ONNX网络模型的量化。 |
| DUMP_AMCT_RECORD | 控制是否生成权重和数据的量化因子。该环境变量仅适用于MindSpore框架的模型压缩。 |
| AMCT_LOG_DUMP | 控制训练后量化过程中日志落盘等信息的环境变量。该环境变量仅适用于调用AscendCL接口 （aclgrphCalibration）进行的量化。 |
| 性能数据采集 |  |
| PROFILING_MODE | 该环境变量用于控制是否开启Profiling功能。 |
| PROFILING_OPTIONS | 训练或在线推理场景下，开发者可通过 PROFILING_OPTIONS环境变量配置Profliing配置选项。 |
| PROF_CONFIG_PATH | PyTorch训练场景Ascend PyTorch Profiler接口的 dynamic_proflie采集功能profiler_confgi .json配置文件路径环境变量。 |
| 日志 |  |
| ASCEND_PROCESS_LOG_PATH | 设置日志落盘路径。 |
| ASCEND_SLOG_PRINT_TO_STDOUT | 是否开启日志打屏。开启后，日志将不会保存在log文件中，而是将产生的日志直接打屏显示。 |
| ASCEND_GLOBAL_LOG_LEVEL | 设置应用类日志的日志级别及各模块日志级别，仅支持调试日志。 |
| ASCEND_MODULE_LOG_LEVEL | 设置应用类日志的各模块日志级别，仅支持调试日志。 |
| ASCEND_GLOBAL_EVENT_ENABLE | 设置应用类日志是否开启Event日志。 |
| ASCEND_LOG_DEVICE_FLUSH_TIMEOUT | 业务进程退出前，系统有2000ms的默认延时将Device侧应用类日志回传到Host侧，超时后业务进程退出。未回传到Host侧的日志直接在Device侧落盘（路径为/var/log/npu/slog）。 Device侧应用类日志回传到Host侧的延时时间可以通过此环境变量进行设置。 |
| ASCEND_HOST_LOG_FILE_NUM | Ascend EP场景下，设置应用类日志目录（plog和 device-id）下存储每个进程日志文件的数量。 |
| ASCEND_COREDUMP_SIGNAL | 设置trace处理的coredump信号量。 |
| 5.4.10 ASCEND_LOG_SYNC_SAVE | 指定日志拥塞处理方式。 |
| 故障信息收集 |  |
| NPU_COLLECT_PATH | 在复现问题场景下，使用该环境变量指定故障信息（包括dump图、AI Core算子异常数据、算子编译信息等） 的保存路径，可配置为绝对路径或相对路径（此处是相对执行程序或命令的路径），执行用户需对该路径具有读、写、可执行权限，若路径不存在，系统会自动创建该路径中的目录。 |
| 后续版本废弃环境变量 |  |
| GE_USE_STATIC_MEMORY | 此环境变量用于配置网络运行时使用的内存分配方式。 |
| ENABLE_ACLNN | 图编译时，通过设置该环境变量，决定是否在图执行时调用算子注册的host执行函数实现host执行逻辑以及 kernel下发。 |

---

## 2 安装配置相关

2 安装配置相关

2.1 安装包相关

2.2 落盘文件配置

2.1 安装包相关

描述CANN软件安装完成后，系统通过“set_env.sh”脚本默认配置的程序编译、执行相关的基础环境变量，以及后续程序编译执行时，需要手工配置的跟安装包相关的环境变量。

安装后自动配置环境变量

CANN软件安装完成后，默认会自动配置程序编译、执行所依赖的基础环境变量，但用户进程结束后相关环境变量自动失效，您也可以通过如下环境变量脚本一键式配置。

\# root用户安装时环境变量配置示例：
\# 安装toolkit包时 source /usr/local/Ascend/ascend-toolkit/set_env.sh
\# 安装nnrt包时 source /usr/local/Ascend/nnrt/set_env.sh
\# 安装nnae包时 source /usr/local/Ascend/nnae/set_env.sh #安装tfplugin包时 source /usr/local/Ascend/tfplugin/set_env.sh
\# 非root用户安装时环境变量配置示例：
\# 安装toolkit时 source ${HOME}/Ascend/ascend-toolkit/set_env.sh
\# 安装nnrt包时 source ${HOME}/Ascend/nnrt/set_env.sh
\# 安装nnae包时 source ${HOME}/Ascend/nnae/set_env.sh
\# 安装tfplugin包时 source ${HOME}/Ascend/tfplugin/set_env.sh

用户也可以通过修改~/.bashrc文件方式设置永久环境变量，操作如下：

1. 以运行用户在任意目录下执行vi ~/.bashrc命令，打开.bashrc文件，在文件最后一行后面添加上述内容。

2. 执行:wq!命令保存文件并退出。

3. 执行source ~/.bashrc命令使其立即生效。

详细环境变量说明如下表所示。

表2-1 环境变量说明

- **开发套件包 （too lkit）**
  - **环境变量名称**: LD_LIBRARY_PATH
  - **环境变量说明**: 动态库的查找路径。
  - **配置示例**: export LD_LIBRARY_PATH=/usr/local/Ascend/driver/lib64:/usr/local/Ascend/driver/lib64/common:/usr/local/Ascend/driver/lib64/driver:$LD_LIBRARY_PATH export ASCEND_TOOLKIT_HOME=/home/HwHiAiUser/Ascend/ascend-toolkit/latest export LD_LIBRARY_PATH=${ASCEND_TOOLKIT_HOME}/lib64:${ASCEND_TOOLKIT_HOME}/lib64/plugin/opskernel:${ASCEND_TOOLKIT_HOME}/lib64/plugin/nnengine:$LD_LIBRARY_PATH export PYTHONPATH=${ASCEND_TOOLKIT_HOME}/python/site-packages:${ASCEND_TOOLKIT_HOME}/opp/built-in/op_impl/ai_core/tbe:$PYTHONPATH export PATH=${ASCEND_TOOLKIT_HOME}/bin:${ASCEND_TOOLKIT_HOME}/compiler/ccec_compiler/bin:$PATH export ASCEND_AICPU_PATH=${ASCEND_TOOLKIT_HOME} export ASCEND_OPP_PATH=${ASCEND_TOOLKIT_HOME}/opp export TOOLCHAIN_HOME=${ASCEND_TOOLKIT_HOME}/toolkit export
  ASCEND_HOME_PATH=${ASCEND_TOOLKIT_HOME}
- **软件包**
  - **环境变量名称**: ASCEND_TOOLKIT_HOME
  - **环境变量说明**: CANN-toolkit软件包安装后文件存储路径。
- **软件包**
  - **环境变量名称**: PYTHONPAT H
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
  - **环境变量说明**: 同 ASCEND_TOOL KIT_HOME，代表CANN-toolkit 软件安装后文件存储路径。
- **离线推理引擎包 （nnr t）**
  - **环境变量名称**: ASCEND_NNRT_HOME
  - **环境变量说明**: nnrt软件包安装后文件存储路径。
  - **配置示例**: export LD_LIBRARY_PATH=/usr/local/Ascend/driver/lib64:/usr/local/Ascend/driver/lib64/common:/usr/local/Ascend/driver/lib64/driver:$LD_LIBRARY_PATH export ASCEND_NNRT_HOME=/home/HwHiAiUser/Ascend/nnrt/latest export LD_LIBRARY_PATH=${ASCEND_NNRT_HOME}/lib64:$LD_LIBRARY_PATH export PYTHONPATH=${ASCEND_NNRT_HOME}/python/site-packages:$PYTHONPATH export ASCEND_AICPU_PATH=${ASCEND_NNRT_HOME} export ASCEND_OPP_PATH=${ASCEND_NNRT_HOME}/opp
- **软件包**
  - **环境变量名称**: LD_LIBRARY_PATH
  - **环境变量说明**: 动态库的查找路径。
- **软件包**
  - **环境变量名称**: PYTHONPAT H
  - **环境变量说明**: Python搜索路径。
- **软件包**
  - **环境变量名称**: ASCEND_AICPU_PATH
  - **环境变量说明**: AI CPU组件的安装路径。
- **软件包**
  - **环境变量名称**: ASCEND_OPP_PATH
  - **环境变量说明**: 算子库根目录。

| 软件包 | 环境变量名称 | 环境变量说明 | 配置示例 |
| --- | --- | --- | --- |
| 深度学习引擎包 （nn ae） | ASCEND_NNAE_HOME | nnae软件包安装后文件存储路径。 | export LD_LIBRARY_PATH=/usr/local/Ascend/driver/lib64:/usr/local/Ascend/driver/lib64/common:/usr/local/Ascend/driver/lib64/driver:$LD_LIBRARY_PATH export ASCEND_NNAE_HOME=/home/HwHiAiUser/Ascend/nnae/latest export LD_LIBRARY_PATH=${ASCEND_NNAE_HOME}/lib64:${ASCEND_NNAE_HOME}/lib64/plugin/opskernel:${ASCEND_NNAE_HOME}/lib64/plugin/nnengine:$LD_LIBRARY_PATH export PYTHONPATH=${ASCEND_NNAE_HOME}/python/site-packages:${ASCEND_NNAE_HOME}/opp/built-in/op_impl/ai_core/tbe:$PYTHONPATH export PATH=${ASCEND_NNAE_HOME}/bin:${ASCEND_NNAE_HOME}/compiler/ccec_compiler/bin:$PATH export ASCEND_AICPU_PATH=${ASCEND_NNAE_HOME} export ASCEND_OPP_PATH=${ASCEND_NNAE_HOME}/opp export ASCEND_HOME_PATH=${ASCEND_NNAE_HOME} |
|  | LD_LIBRARY_PATH | 动态库的查找路径。 |  |
|  | PYTHONPAT H | Python搜索路径。 |  |
|  | PATH | 可执行文件查找路径。 |  |
|  | ASCEND_AICPU_PATH | AI CPU组件的安装路径。 |  |
|  | ASCEND_OPP_PATH | 算子库根目录。 |  |
|  | ASCEND_HOME_PATH | 同 ASCEND_NNAE_HOME，代表 nnae软件安装后文件存储路径。 |  |
| Tens orFlo w框架插件包 （tfp lugin ） | ASCEND_PLUGIN_HOME | 框架包安装后文件存储路径。 | export ASCEND_PLUGIN_HOME=/usr/local/Ascend/tfplugin/latest export PYTHONPATH=${ASCEND_PLUGIN_HOME}/python/site-packages:$PYTHONPATH |
|  | PYTHONPAT H | Python搜索路径。 |  |

手工配置环境变量

程序编译执行过程中，可能会需要配置跟软件包安装相关的环境变量。下面描述CANN 提供的不同场景下需要手工配置的环境变量。

表2-2 手工配置环境变量列表

| 软件包 | 环境变量名称 | 环境变量说明 | 配置示例 |
| --- | --- | --- | --- |
| 自定义算子安装包 | ASCEND_CUSTOM_OPP_PATH | 用户自定义算子包安装路径。 支持配置多个路径，以英文冒号分隔，排在最前面的优先级最高。 | export ASCEND_CUSTOM_OPP_PATH =/home/HwHiAiUser/Ascend/ascend-toolkit/latest/opp/vendor_name2:/home/HwHiAiUser/Ascend/ascend-toolkit/latest/opp/vendor_name1 |

2.2 落盘文件配置

2.2.1 场景说明

若开发者期望程序编译运行过程中产生的文件落盘到归一目录，可使用本章提供的
2.2.2 ASCEND_CACHE_PATH与2.2.3 ASCEND_WORK_PATH环境变量，分别设置共享文件的存储路径与进程独享文件的存储路径。

一般有以下使用场景：

-  多服务器或单服务器场景，可通过本章的两个环境变量实现落盘文件的路径归一。

-  多服务器共享同一网络磁盘的场景，可通过共享知识库，加速网络编译。

-  单机多卡场景，可多卡共享算子编译缓存文件，加速网络编译。

2.2.2 ASCEND_CACHE_PATH

功能描述

若开发者期望编译运行过程中产生的文件落盘到归一路径，可通过此环境变量设置共享文件的存储路径，各组件编译运行过程中产生的可共享文件会存储到此环境变量定义的路径中。

-  此环境变量指定的路径支持大小写字母（a-z，A-Z）、数字（0-9）、下划线 （_）、中划线（-）、句点（.）、中文字符。

-  请确保指定的路径存在且路径有效，执行用户需要具有读、写、可执行权限。

各组件落盘到${ASCEND_CACHE_PATH}路径下的文件如下表所示。

表2-3 各组件共享文件落盘路径汇总

| 组件 | 共享文件落盘路径 | 文件内容 | 优先级说明 |
| --- | --- | --- | --- |
| AOE | ${ASCEND_CACHE_PA TH}/aoe_data | 知识库文件。 支持多机共享。 | TUNE_BANK_PATH> ASCEND_CACHE_PATH> 默认知识库路径关于默认知识库路径的说明，请参见 TUNE_BANK_PATH中说明。 |
| ATC | ${ASCEND_CACHE_PA TH}/kernel_cache | 算子编译缓存文件。 支持单机多卡共享。 | 参数“--op_compiler_cache_dir” > ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data） |
| PyTorchAdapter | ${ASCEND_CACHE_PA TH}/kernel_cache | 算子编译缓存文件。 支持单机多卡共享。 | ACL_OP_COMPILER_CACHE_DIR > ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data）。 |
| TF Adapte r | ${ASCEND_CACHE_PA TH}/kernel_cache | 算子编译缓存文件。 支持单机多卡共享。 | TF Adapter配置参数 “op_compiler_cache_dir”> ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data）。 TF Adapter配置参数 “op_compiler_cache_dir”的详细说明可参见：; • 《TF Adapter API（1.x）》中的 “session配置 > session配置参数说明”。; • 《TF Adapter API（2.x）》中的 “npu.global_options > 配置参数说明。 |
| Ascend CL | ${ASCEND_CACHE_PA TH}/kernel_cache | 算子编译缓存文件。 支持单机多卡共享。 | • 构图接口“aclgrphBuildInitialize” 中参数 “OP_COMPILER_CACHE_DIR”> ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data）; • 构图接口“aclgrphBuildModel”中参数 “OP_COMPILER_CACHE_DIR”> ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data）; • 应用编译接口“aclCompileOpt”中编译选项 “ACL_OP_COMPILER_CACHE_DIR ” > ASCEND_CACHE_PATH > 默认路径（$HOME/atc_data） |

配置示例

export ASCEND_CACHE_PATH=/repo/task001/cache

使用约束

-  共享存储需要支持Linux文件锁（如NFSV4、OceanStor Pacific 9950和9550 ）， 对于不支持Linux文件锁的存储（如NFSV3），建议优先存储到本地目录。

-  多服务器场景下，各机器上的AI处理器型号以及固件驱动与CANN软件版本需要保持一致。

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

2.2.3 ASCEND_WORK_PATH

功能描述

若开发者期望编译运行过程中产生的文件落盘到归一路径，可通过此环境变量设置单机独享文件的存储路径，各组件编译运行过程中产生的单机独享文件会存储到此环境变量定义的路径中。

-  此环境变量指定的路径支持大小写字母（a-z，A-Z）、数字（0-9）、下划线 （_）、中划线（-）、句点（.）、中文字符。

-  请确保指定的路径存在且路径有效，执行用户需要具有读、写、可执行权限。

各组件落盘到${ASCEND_WORK_PATH}路径下的文件如下表所示。

表2-4 各组件进程独享文件落盘路径汇总

- **AOE**
  - **共享文件落盘路径**: ${ASCEND_WO RK_PATH}/aoe_data
  - **文件内容**: 记录AOE调优过程中的相关信息，包括调优任务名称、 调优耗时、调优前后的模型执行时间/算子执行时间、知识库命中信息等。
  - **优先级说明**: ASCEND_WORK_PATH > AOE默认调优工作目录 AOE默认调优工作目录为： ${install_path}/latest/tools/aoe/conf/aoe.ini中“WORK_PATH” 参数的取值。
- **LOG**
  - **共享文件落盘路径**: ${ASCEND_WO RK_PATH}/log
  - **文件内容**: 日志文件。
  - **优先级说明**: ASCEND_PROCESS_LOG_PATH > ASCEND_WORK_PATH > 日志默认存储路径（$HOME/ascend/log）
- **TRACE**
  - **共享文件落盘路径**: ${ASCEND_WO RK_PATH}/atrace
  - **文件内容**: trace日志文件。
  - **优先级说明**: ASCEND_WORK_PATH > trace日志默认存储路径（$HOME/ascend/atrace）
- **ATC**
  - **共享文件落盘路径**: ${ASCEND_WO RK_PATH}/kernel_meta
  - **文件内容**: 算子编译生成的调试相关的过程文件，包括但不限于算子.o（算子二进制文件）、.json（算子描述文件）、.cce 等文件。
  - **优先级说明**: 参数“debug_dir” > ASCEND_WORK_PATH > 默认路径（./当前执行路径）
- **组件**
  - **共享文件落盘路径**: ${ASCEND_WO RK_PATH}/
  - **文件内容**: 预检结果文件 check_result.json。
  - **优先级说明**: 参数“check_report” > ASCEND_WORK_PATH > 默认路径（./当前执行路径）
- **组件**
  - **共享文件落盘路径**: $ASCEND_WO RK_PATH/FE/${进程号}/fusion_result.js on
  - **文件内容**: 除去 fusion_switch.cfg文件中关闭的融合规则外，仍旧使用的融合规则。
  - **优先级说明**: ASCEND_WORK_PATH > 默认路径（./当前执行路径）
- **组件**
  - **共享文件落盘路径**: ${ASCEND_WO RK_PATH}/
  - **文件内容**: 开启DUMP图描述信息打印的场景下 （即配置环境变量 DUMP_GE_GRAPH 的场景），会落盘相应的DUMP图文件。
  - **优先级说明**: 环境变量 “DUMP_GRAPH_PATH” > ASCEND_WORK_PATH > 默认路径（./当前执行路径）
- **TF Adapt er**
  - **共享文件落盘路径**: ${ASCEND_WO RK_PATH}/kernel_meta ${ASCEND_WO RK_PATH}_<pi d>_<sessionid> ${ASCEND_WO RK_PATH}/ ${ASCEND_WO RK_PATH}/extra-info/data-dump/<device_id> $ASCEND_WO RK_PATH/FE/${进程号}/fusion_result.js on
  - **文件内容**: 算子编译生成的调试相关的过程文件，包括但不限于算子.o（算子二进制文件）、.json（算子描述文件）、.cce 等文件。 开发者通过配置参数 “external_weight ”开启权重外置的场景下，此目录下存储Const/Constant节点的权重文件。 开启DUMP图描述信息打印的场景下 （即配置环境变量 DUMP_GE_GRAPH 的场景），会落盘相应的DUMP图文件。 配置参数 “enable_exception_dump”取值为 “2”且未配置环境变量 “NPU_COLLECT_P ATH”的场景下， 落盘异常算子的输入数据。 除去 fusion_switch.cfg文件中关闭的融合规则外，仍旧使用的融合规则。
  - **优先级说明**: TF Adapter配置参数 “debug_dir” > ASCEND_WORK_PATH > 默认路径（./当前执行路径）。 TF Adapter配置参数 “debug_dir”的详细说明可参见：; • 《TF Adapter API（1.x）》 中的“session配置 > session 配置参数说明”。; • 《TF Adapter API（2.x）》 中的“npu.global_options > 配置参数说明。 ASCEND_WORK_PATH > 默认路径（./当前执行路径） 环境变量 “DUMP_GRAPH_PATH” > ASCEND_WORK_PATH > 默认路径（./当前执行路径） ASCEND_WORK_PATH > 默认存储路径（当前执行路径）。 ASCEND_WORK_PATH > 默认路径（./当前执行路径）
- **Ascen dCL**
  - **共享文件落盘路径**: ${ASCEND_WO RK_PATH}/kernel_meta ${ASCEND_WO RK_PATH}_<pi d>_<sessionid>
  - **文件内容**: 算子编译生成的调试相关的过程文件，包括但不限于算子.o（算子二进制文件）、.json（算子描述文件）、.cce 等文件。 开发者通过配置参数 “external_weight ”开启权重外置的场景下，此目录下存储Const/Constant节点的权重文件。
  - **优先级说明**: • 构图接口 "aclgrphBuildInitialize"中参数 “DEBUG_DIR” > ASCEND_WORK_PATH > 默认路径（./当前执行路径）; • 构图接口 "aclgrphBuildModel"中参数 “DEBUG_DIR” > ASCEND_WORK_PATH > 默认路径（./当前执行路径）; • 应用编译接口 “aclCompileOpt”中参数 ACL_DEBUG_DIR > ASCEND_WORK_PATH > 默认路径（./当前执行路径） ASCEND_WORK_PATH > 默认路径（./当前执行路径）

| 组件 | 共享文件落盘路径 | 文件内容 | 优先级说明 |
| --- | --- | --- | --- |
| Profili ng | ${ASCEND_WO RK_PATH}/profiling_data | Profliing工具收集到的性能数据的存放路径。 | 离线推理场景：; • 若通过msprof命令采集性能数据，优先级如下： --output参数 > ASCEND_WORK_PATH > 默认路径（推理执行的模型文件存储路径）; • 若通过“acl.json”配置文件方式采集性能数据，优先级如下： 配置参数“output” > ASCEND_WORK_PATH > 默认路径（应用工程可执行文件所在目录） TensorFlow训练/在线推理场景： PROFILING_OPTIONS环境变量中的“output”参数、训练脚本 “profiling_options”配置中的 “output”参数、训练脚本调用 Proflier类配置的 “output_path”参数，优先级大于ASCEND_WORK_PATH。 需要注意：训练/在线推理场景下，output/output_path参数与环境变量ASCEND_WORK_PATH 二者需要配置一个，否则 profiling性能数据采集功能报错。 PyTorch训练/在线推理场景： on_trace_ready=tensorboard_tra ce_handler函数指定的性能数据路径 > ASCEND_WORK_PATH > 默认路径若配置 tensorboard_trace_handler函数后未指定具体路径，可以通过环境变量ASCEND_WORK_PATH设置，此时落盘的性能数据会自动解析；若代码中未使用 on_trace_ready=torch_npu.profil er.tensorboard_trace_handler函数，那么通过环境变量 ASCEND_WORK_PATH设置并落盘的性能数据为原始数据。 |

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

---

## 3 编译相关

3 编译相关

3.1 场景说明

3.2 图编译

3.3 算子编译

3.1 场景说明

本章节描述图编译与算子编译过程中可用的环境变量。

涉及图编译与算子编译的场景如下：

-  使用ATC工具将原始AI框架模型转换为适配昇腾AI处理器的离线模型，ATC工具的使用可参见《ATC工具使用指南》。

-  将TensorFlow/PyTorch等框架网络脚本迁移到昇腾平台执行训练。

-  将TensorFlow/PyTorch等框架网络脚本迁移到昇腾平台进行在线推理。

-  通过CANN提供的构图接口进行Ascend Graph开发，编译Graph为离线模型或者直接在线编译Graph的过程。

-  使用AOE工具进行网络调优的过程，AOE工具的使用可参见《AOE工具使用指南》。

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

-  ge_proto*.txt：protobuf格式存储的文本文件，该文件可以转成json格式文件方便用户定位问题。该文件与ge_onnx*.pbtxt成对出现，但是ge_proto*.txt比 ge_onnx*.pbtxt文件会多string类型的属性信息，因此ge_proto*.txt显示的更完整， 用户选择其中一种文件打开即可。

由于ge_proto*.txt文件结构相比ge_onnx*.pbtxt已经做了文件大小的优化，因此 DUMP_GE_GRAPH环境变量设置为2或3，对ge_proto*.txt文件效果相同，都显示为不含有权重等数据的基本版dump。

配置示例

export DUMP_GE_GRAPH=1

使用约束

无

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

3.2.2 DUMP_GRAPH_LEVEL

功能描述

把整个图编译流程中各个阶段的图描述信息打印到文件中。

此环境变量支持如下两种配置方式，两种方式均是控制图落盘的个数，用户可以按需使用，注意两种配置方式不支持混合使用：

-  配置数值，取值如下：

– 1：dump所有图。

– 2：dump除子图外的所有图。

– 3：dump最后的生成图，即经过GE优化、编译后的图。

– 4：dump最早的生成图，即经过GE解析映射算子后，最早下沉到Device上的整图，此时图结构尚未经过GE的编译优化。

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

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

此环境变量需要配合DUMP_GE_GRAPH使用，即开启DUMP_GE_GRAPH的场景下， 可通过DUMP_GRAPH_PATH指定dump图文件的存储路径。

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

3.2.7 MULTI_THREAD_COMPILE

功能描述

此环境变量用于控制模型转换时是否使用单线程编译。

-  0：开启单线程编译

-  1：开启多线程编译

默认值为“1”。

配置示例

export MULTI_THREAD_COMPILE=0

使用约束

-  该环境变量仅适用于使用ATC工具进行模型转换，生成离线om文件的场景。

-  如果此环境变量设置了其他非法值，可能会导致未定义的行为发生。

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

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

3.3 算子编译

3.3.1 TE_PARALLEL_COMPILER

功能描述

算子最大并行编译进程数，当大于1时开启并行编译。

网络模型较大时，可通过配置此环境变量开启算子的并行编译功能。最大不超过cpu核数*80%/昇腾AI处理器个数，取值范围1~32，默认值是8。

配置示例

export TE_PARALLEL_COMPILER=8

使用约束

无

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

3.3.2 ASCEND_MAX_OP_CACHE_SIZE

功能描述

启用算子编译缓存功能时，可通过此环境变量限制某个昇腾AI处理器下缓存文件夹的磁盘空间的大小。默认为500，单位为MB。

-  当编译缓存文件的大小超过此环境变量的设置值，且超过半小时缓存文件未被访问时，缓存文件就会老化。

-  若需要关闭编译缓存老化功能，可将环境变量 “ASCEND_MAX_OP_CACHE_SIZE”设置为“-1”，此时访问算子缓存时不会更新访问时间，算子编译缓存不会老化，磁盘空间使用默认大小500M。

说明

算子编译时，不会因为编译缓存文件大小超过设置值而中断，所以当此环境变量的值设置过小时，会出现实际编译缓存文件大小超过此设置值的情况。

配置示例

export ASCEND_MAX_OP_CACHE_SIZE=500

使用约束

系统读取缓存磁盘空间大小配置的优先级如下：

算子编译磁盘缓存的目录下的“op_cache.ini”配置文件 > ASCEND_MAX_OP_CACHE_SIZE环境变量 > 默认值。

即若开发者同时配置了op_cache.ini文件和环境变量，则优先读取op_cache.ini文件中的配置项，若op_cache.ini文件和环境变量都未设置，则读取系统默认值：默认磁盘空间大小为500M。

关于“op_cache.ini”配置文件的详细说明可参见op_cache.ini文件说明。

op_cache.ini 文件说明

业务开启算子编译缓存功能后，会在指定的算子编译磁盘缓存的目录下自动生成 op_cache.ini文件，开发者可通过该配置文件进行缓存磁盘空间大小的配置。若 op_cache.ini文件不存在，可在该路径下手动创建。

不同场景下指定算子编译磁盘缓存目录的方法不同，例如：

-  基于AscendCL接口开发AI应用场景下，可在“aclCompileOpt”接口中通过编译选项ACL_OP_COMPILER_CACHE_DIR设置。

-  Ascend Graph构图场景下，可通过配置参数“ge.op_compiler_cache_dir”设置。

-  ATC模型转换场景下，可通过参数“--op_compiler_cache_dir”设置。

-  PyTorch框架场景下，可通过环境变量ACL_OP_COMPILER_CACHE_DIR设置。

-  TensorFlow框架场景下，可通过配置参数“op_compiler_cache_dir”设置。

TF Adapter配置参数“op_compiler_cache_dir”的详细说明可参见：

– 《TF Adapter API（1.x）》中的“session配置 > session配置参数说明”。

– 《TF Adapter API（2.x）》中的“npu.global_options > 配置参数说明。

说明

以上列举场景仅为示例，若无法覆盖您所使用的场景，请查看对应场景的用户手册。

在“op_cache.ini”文件中，增加如下信息：

```
#配置文件格式，必须包含，自动生成的文件中默认包括如下信息，手动创建时，需要输入
[op_compiler_cache]
#限制某个昇腾AI处理器下缓存文件的磁盘空间的大小，整数，单位为MB
max_op_cache_size=500
#当磁盘空间不足时，设置需要保留的缓存空间比例，取值范围：[1,100]，单位为百分比；例如80表示磁盘空间
不足时，会保留80%的缓存文件，其余删除
remain_cache_size_ratio=80
```

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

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

-  PyTorch框架场景下，可通过环境变量ACL_OP_COMPILER_CACHE_DIR设置。

-  TensorFlow框架场景下，可通过配置参数“op_compiler_cache_dir”设置。

TF Adapter配置参数“op_compiler_cache_dir”的详细说明可参见：

– 《TF Adapter API（1.x）》中的“session配置 > session配置参数说明”。

– 《TF Adapter API（2.x）》中的“npu.global_options > 配置参数说明。

说明

以上列举场景仅为示例，若无法覆盖您所使用的场景，请查看对应场景的用户手册。

在“op_cache.ini”文件中，增加如下信息：

```
#配置文件格式，必须包含，自动生成的文件中默认包括如下信息，手动创建时，需要输入
[op_compiler_cache]
#限制某个昇腾AI处理器下缓存文件的磁盘空间的大小，整数，单位为MB
max_op_cache_size=500
#当磁盘空间不足时，设置需要保留的缓存空间比例，取值范围：[1,100]，单位为百分比；例如80表示磁盘空间
不足时，会保留80%的缓存文件，其余删除
remain_cache_size_ratio=80
```

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

3.3.4 IGNORE_INFER_ERROR

功能描述

该环境变量为试验特性，后续版本可能会存在变更。

算子入图时，跳过算子原型交付件校验的开关。交付件包括shape推导等算子入图适配函数的实现。

-  非空：算子入图交付件缺失场景下，算子编译时跳过校验报错，快速恢复用例。

-  不配置：算子入图交付件缺失时，算子编译报错。

配置示例

如下示例中的取值“1”仅为参考样例，可以设置为其他非空字符串。

export IGNORE_INFER_ERROR=1

使用约束

该环境变量不推荐使用，仅用于用户自定义算子入图交付件缺失且编译报错时，希望快速恢复用例的场景。

如果自定义算子入图交付件缺失（比如缺少InferDataType实现），有可能导致编译失败或者精度问题，建议参考算子入图（GE图）开发进行补齐。

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

---

## 4 执行相关

4 执行相关

4.1 场景说明

4.2 资源配置

4.3 算子执行

4.4 图执行

4.5 TF Adapter

4.6 Ascend Extension for PyTorch

4.7 集合通信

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

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

4.2.2 ASCEND_RT_VISIBLE_DEVICES

功能描述

指定哪些Device对当前进程可见，支持一次指定一个或多个Device ID。通过该环境变量，可实现不修改应用程序即可调整所用Device的功能。

其中Device ID为昇腾AI处理器的逻辑ID，例如可用Device数量为8，Device ID分别为：0、1、2、3、4、5、6、7，使用场景说明如下：

-  设置“export ASCEND_RT_VISIBLE_DEVICES=1”，则表示当前进程仅可使用 device ID为1的device，获取到的device数量为1，此时device的索引值为0，后续在指定device计算设备时，需使用该索引值。

-  设置“export ASCEND_RT_VISIBLE_DEVICES=1,2,3”，则表示当前进程仅可使用 device ID为1、2、3的三个device，获取到的device数量为3，此时各device的索引值分别为0、1、2，后续在指定device计算设备时，需使用该索引值。

多个Device ID之间以英文逗号分隔，不能包含其它字符，若包含其它字符，则只读取其它字符之前的Device ID。例如，若设置“export ASCEND_RT_VISIBLE_DEVICES=1, 2,3”环境变量设置命令中，2前面有一个空格，则这时只读取空格之前的Device ID，也就是1。

须知

- 该环境变量为试用环境变量，后续版本可能存在变更，不支持应用于商用产品中。

- 当前版本仅支持指定的Device ID按照升序配置。

- 不支持使用DCMI接口时使用该环境变量。DCMI接口说明请参见《DCMI API参考》。

- 不支持使用HCCN Tool接口时使用该环境变量。HCCN Tool接口说明请参见 《HCCN Tool 接口参考》。

该环境变量使用场景：

离线推理程序执行场景。

TensorFlow/PyTorch等框架网络在昇腾平台执行训练或在线推理的场景。

配置示例

-  指定一个Device ID： export ASCEND_RT_VISIBLE_DEVICES=1

-  指定多个Device ID： export ASCEND_RT_VISIBLE_DEVICES=1,2,3

使用约束

针对TensorFlow框架网络在昇腾平台执行训练或在线推理的场景， ASCEND_RT_VISIBLE_DEVICES环境变量的优先级高于ASCEND_DEVICE_ID。若同时使用两个环境变量，则ASCEND_DEVICE_ID环境变量处只能设置 ASCEND_RT_VISIBLE_DEVICES环境变量中的device索引值，否则会导致训练或推理应用程序运行异常。

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

4.3 算子执行

4.3.1 ACLNN_CACHE_LIMIT

功能描述

此环境变量用于配置单算子执行API在Host侧缓存的算子信息条目个数。缓存的算子信息包含workspace大小、算子计算的执行器、tiling信息等。

单位：个，取值范围：[1,10000000]，默认值为10000。

一般场景下不建议设置ACLNN_CACHE_LIMIT环境变量，保持默认值即可。针对动态 shape场景下，若算子shape范围较大，开发者可结合业务场景适当增加此环境变量取值增加算子缓存条目，从而提升调度性能。但需要注意，增加算子信息缓存条目会增加Host内存开销，详细可参见使用约束。

配置示例

export ACLNN_CACHE_LIMIT=10000

使用约束

1. 单算子的缓存按线程管理，线程之间使用不同的缓存，互不影响。 ACLNN_CACHE_LIMIT配置的是每个线程的算子缓存条目个数。因此线程越多， 算子缓存条目越多。

每个算子缓存条目大约占2KB左右的Host内存，单算子cache的总内存占用大小为：ACLNN_CACHE_LIMIT * 线程数 * 2KB。

以10个线程，ACLNN_CACHE_LIMIT=100000为例，这种情况下单算子cache的总内存占用为：10*100000*2KB=2GB。

2. 融合算子（大kernel算子）的缓存在进程级单独的内存池管理，单条cache占约 20KB左右的Host内存，融合算子cache的总内存占用是：ACLNN_CACHE_LIMIT * 20KB。

3. 使用者应结合Host的内存总大小、线程数以及每一个算子缓存条目的大小合理地设置ACLNN_CACHE_LIMIT，设置过大可能导致Host内存占用过多，造成调度性能下降。

支持的型号

Atlas 推理系列产品

Atlas 训练系列产品

Atlas A2 训练系列产品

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

PyTorch图模式场景下，图编译config中single stream的配置优先级高于 ENABLE_DYNAMIC_SHAPE_MULTI_STREAM环境变量。

换言之，若PyTorch图模式的config开启了单流执行，同时使能了多流执行的环境变量，以前者为准，PyTorch图模式配置示例如下：

config.ge_config.enable_single_stream = True

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

4.4.2 MAX_RUNTIME_CORE_NUMBER

功能描述

训练与在线推理场景下，针对动态shape图模式执行的网络，可通过设置此环境变量开启图执行器（Host侧）的多线程任务调度。

该环境变量需要配置为整数，当取值大于等于2时，表示Host侧图执行调度任务开启多线程，多线程数量与此环境变量取值相同。

建议此环境变量取值不超过当前环境的CPU核数，否则会造成性能劣化。

配置示例

export MAX_RUNTIME_CORE_NUMBER=5

使用约束

1. 当前版本此环境变量仅用于图模式场景。

2. 配置此环境变量时，Host侧可用于执行的CPU核数需要大于等于2。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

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

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品

4.5.2 ENABLE_FORCE_V2_CONTROL

功能描述

TensorFlow 1.15训练场景下，如果输入是动态shape，由于tf.case/tf.cond/tf.while_loop这些API对应TensorFlow V1版本的控制流算子（例如Switch、Merge、 Enter、LoopCond、NextIteration、Exit、ControlTrigger等）不支持动态shape，仅 TensorFlow V2版本的控制流算子（例如If、Case、While、For、PartitionedCall等） 支持动态shape，因此，如果用户的训练脚本中使用了这些API，需要将V1版本的控制

流算子转换为V2版本，用于支持动态shape功能。另外，如果网络中的分支结构较多，采用V1版本的控制流算子可能导致流数超限，此时也需要将V1版本的控制流算子转换成V2版本算子解决。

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

Atlas 训练系列产品

Atlas A2 训练系列产品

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

op_precison_mode(ByNodeName，按节点名称设置精度模式) > ENABLE_HF32_EXECUTION > op_precison_mode(ByOpType，按算子类型设置精度模式)

-  启用FP32数据类型自动转换为HF32数据类型的功能时，需要确保算子输入或者输出类型为float32。在线推理场景下，由于TF Adapter精度模式配置参数 “precision_mode”与“precision_mode_v2”的默认值分别为“force_fp16”与 “fp16”，即网络模型中的算子如果既支持float16又支持float32数据类型，会强制使用float16，这种场景下环境变量“ENABLE_HF32_EXECUTION”无法生效， 所以建议修改精度配置参数“precision_mode”与“precision_mode_v2”的值分别为“must_keep_origin_dtype”与“origin”。

支持的型号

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

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品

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

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品

4.5.6 NPU_ENABLE_PERF

功能描述

TensorFlow 2.6.5训练与在线推理场景下 ，用于开启TF Adapter图耗时打印功能。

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

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品

4.5.7 NPU_LOOP_SIZE

功能描述

TensorFlow 2.6.5训练与在线推理场景下，用于设置NPU上循环下沉的次数。

配置示例

export NPU_LOOP_SIZE=32

使用约束

-  该变量需要在import npu_device前设置。

-  该环境变量仅适用于TensorFlow 2.6.5网络在昇腾平台执行训练或在线推理的场景。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品

4.5.8 STEP_NOW

功能描述

TensorFlow 1.15训练场景下，若通过“experimental_accelerate_train_mode”参数或者“accelerate_train_mode”参数触发了训练加速功能，可通过此环境变量设置 NPU上当前的执行步数。

-  若训练脚本中使用session配置，关于该环境变量使用场景的详细介绍可参见《TF Adapter API（1.x）》中“session配置 > session配置参数说明 > 试验参数”中的“experimental_accelerate_train_mode”参数的介绍。

-  若训练脚本中使用NPURunConfig配置，关于该环境变量使用场景的详细介绍可参见《TF Adapter API（1.x）》中“npu_bridge.estimator.npu.npu_config > ExperimentalConfig构造函数 ”中的“accelerate_train_mode”参数的介绍。

该环境变量取值为int类型，无默认值。

配置示例

export STEP_NOW=100

使用约束

该环境变量仅适用于TensorFlow 1.15网络在昇腾平台执行训练的场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.5.9 TOTAL_STEP

功能描述

TensorFlow 1.15训练场景下，若通过“experimental_accelerate_train_mode”参数或者“accelerate_train_mode”参数触发了训练加速功能，可通过此环境变量设置 NPU上总的训练步数。

-  若训练脚本中使用session配置，关于该环境变量使用场景的详细介绍可参见《TF Adapter API（1.x）》中“session配置 > session配置参数说明 > 试验参数”中的“experimental_accelerate_train_mode”参数的介绍。

-  若训练脚本中使用NPURunConfig配置，关于该环境变量使用场景的详细介绍可参见《TF Adapter API（1.x）》中“npu_bridge.estimator.npu.npu_config > ExperimentalConfig构造函数 ”中的“accelerate_train_mode”参数的介绍。

该环境变量取值为int类型，无默认值。

配置示例

export TOTAL_STEP=10000

使用约束

该环境变量仅适用于TensorFlow 1.15网络在昇腾平台执行训练的场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.5.10 LOSS_NOW

功能描述

TensorFlow 1.15训练场景下，若通过“experimental_accelerate_train_mode”参数或者“accelerate_train_mode”参数触发了训练加速功能，可通过此环境变量设置 NPU上当前迭代的loss值。

-  若训练脚本中使用session配置，关于该环境变量使用场景的详细介绍可参见《TF Adapter API（1.x）》中“session配置 > session配置参数说明 > 试验参数”中的“experimental_accelerate_train_mode”参数的介绍。

-  若训练脚本中使用NPURunConfig配置，关于该环境变量使用场景的详细介绍可参见《TF Adapter API（1.x）》中“npu_bridge.estimator.npu.npu_config > ExperimentalConfig构造函数 ”中的“accelerate_train_mode”参数的介绍。

该环境变量取值为浮点类型，无默认值。

配置示例

export LOSS_NOW=7.0

使用约束

该环境变量仅适用于TensorFlow 1.15网络在昇腾平台执行训练的场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.5.11 TARGET_LOSS

功能描述

TensorFlow 1.15训练场景下，若通过“experimental_accelerate_train_mode”参数或者“accelerate_train_mode”参数触发了训练加速功能，可通过此环境变量设置 NPU上的目标训练loss值。

-  若训练脚本中使用session配置，关于该环境变量使用场景的详细介绍可参见《TF Adapter API（1.x）》中“session配置 > session配置参数说明 > 试验参数”中的“experimental_accelerate_train_mode”参数的介绍。

-  若训练脚本中使用NPURunConfig配置，关于该环境变量使用场景的详细介绍可参见《TF Adapter API（1.x）》中“npu_bridge.estimator.npu.npu_config > ExperimentalConfig构造函数 ”中的“accelerate_train_mode”参数的介绍。

该环境变量取值为浮点类型，无默认值。

配置示例

export TARGET_LOSS=3.0

使用约束

该环境变量仅适用于TensorFlow 1.15网络在昇腾平台执行训练的场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.5.12 RANK_TABLE_FILE

功能描述

TensorFlow分布式训练或推理场景下，通过此环境变量指定参与集合通信的昇腾AI处理器的ranktable资源配置文件，包含ranktable文件路径和文件名。

关于ranktable配置文件的说明可参见ranktable文件配置资源信息。

配置示例

export RANK_TABLE_FILE=/home/test/ranktable.json

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

4.5.13 RANK_ID

功能描述

TensorFlow分布式训练或推理场景下，通过此环境变量指定当前进程在集合通信进程组中对应的rank标识。

配置示例

export RANK_ID=0

使用约束

该环境变量的取值需要与ranktable文件中的rank_id字段保持一致，关于ranktable配置文件的说明可参见ranktable文件配置资源信息。

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

4.5.14 RANK_SIZE

功能描述

TensorFlow分布式训练或推理场景下，通过此环境变量指定当前训练进程对应的 Device在本集群大小，即集群Device的数量。

配置示例

export RANK_SIZE=2

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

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

该环境变量需要配置为整数，取值范围“0~65520”。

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

该环境变量需要配置为整数，取值范围：[0，AI Server内的最大Device数量-1]。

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

本环境变量“CM_WORKER_SIZE”用于配置本次业务通信域Device的数量。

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

4.6 Ascend Extension for PyTorch

4.6.1 INF_NAN_MODE_ENABLE

功能描述

PyTorch训练与在线推理场景下，用于控制芯片对输入数据为Inf/NaN的处理能力，即控制芯片使用饱和模式还是INF_NAN模式。默认值为“1”。

-  0：饱和模式，计算出现溢出时，计算结果会饱和为浮点数极值（+-MAX）。

-  1：INf_NAN模式，根据定义输出Inf/NaN的计算结果。

针对Atlas 训练系列产品，仅支持饱和模式，该环境变量不生效。

针对Atlas A2 训练系列产品，默认值为“1”INF_NAN模式，支持配置为“0”饱和模式。

须知

Atlas A2 训练系列产品，该环境变量默认为“1”INF_NAN模式。如模型中使用了Inf/NaN，配置为“0”饱和模式时，会有不可预期的精度问题。因此，请勿在模型中使用了Inf/NaN的情况下进行配置更改。

饱和模式：Inf置为max，NaN置为0。

```
torch.exp(torch.tensor([12], dtype=torch.float16).npu())
# tensor([65504.], device='npu:0', dtype=torch.float16)
```

INF_NAN模式：IEEE 754标准模式，与GPU行为一致。

```
torch.exp(torch.tensor([12], dtype=torch.float16).npu())
# tensor([inf], device='npu:0', dtype=torch.float16)
```

配置示例

export INF_NAN_MODE_ENABLE=1

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.6.2 COMBINED_ENABLE

功能描述

PyTorch训练与在线推理场景下，可通过此环境变量设置combined标志。设置为0表示关闭此功能；设置为1表示开启，用于优化非连续两个算子组合类场景。

默认配置为0。

配置示例

export COMBINED_ENABLE=1

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.6.3 ASCEND_LAUNCH_BLOCKING

功能描述

PyTorch训练或在线推理场景，可通过此环境变量控制算子执行时是否启动同步模式。

由于NPU模型训练时默认算子异步执行，导致算子执行过程中出现报错时，打印的报错堆栈信息并不是实际的调用栈信息。当设置为“1”时，强制算子采用同步模式运行，这样能够打印正确的调用栈信息，从而更容易地调试和定位代码中的问题。设置为“0”时则会采用异步方式执行。

默认配置为0。

注意

ASCEND_LAUNCH_BLOCKING设置为“1”时，强制算子采用同步模式运行会导致性能下降。

ASCEND_LAUNCH_BLOCKING设置为“1”时，task_queue算子队列关闭， TASK_QUEUE_ENABLE设置不生效。

配置示例

export ASCEND_LAUNCH_BLOCKING=1

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.6.4 ACL_OP_COMPILER_CACHE_DIR

功能描述

Pytorch训练或者在线推理场景，可以通过此环境变量配置算子编译磁盘缓存的目录。

优先级：ACL_OP_COMPILER_CACHE_DIR > ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data）

如果设置了该环境变量，则按照该环境变量指定路径落盘算子编译缓存；未设置则使用ASCEND_CACHE_PATH指定路径；若未设置该环境变量且未使用 ASCEND_CACHE_PATH指定路径，则使用默认路径（$HOME/atc_data）。

配置示例

export ACL_OP_COMPILER_CACHE_DIR=/home/cache

使用约束

-  该环境变量仅在单算子模式下可以使用，图模式不支持该环境变量。

-  该环境变量需要与ACL_OP_COMPILER_CACHE_MODE配合使用。

-  如果同时设置了环境变量和torch_npu_option，则以代码中的torch_npu_option 方式为优先。

-  如果设置了ACL_OP_DEBUG_LEVEL编译选项，则只有编译选项值为0或3才会启用编译缓存功能，其它取值禁用编译缓存功能。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

Atlas 800I A2 推理产品

4.6.5 ACL_OP_COMPILER_CACHE_MODE

功能描述

Pytorch训练或者在线推理场景，可以通过此环境变量配置算子编译磁盘缓存模式。

-  配置为enable：启用算子编译缓存。启用后可以避免针对相同编译参数及算子参数的算子重复编译，从而提升编译速度。

-  配置为disable：禁用算子编译缓存。

-  配置为force：强制刷新缓存。当用户的Python或者依赖库等发生变化时，需要指定为force用于清理已有的缓存。

默认配置为enable。

配置示例

export ACL_OP_COMPILER_CACHE_MODE=enable

使用约束

-  该环境变量仅在单算子模式下可以使用，图模式不支持该环境变量。

-  开启算子编译缓存的场景下，可以通过ACL_OP_COMPILER_CACHE_DIR配置算子编译缓存文件存储路径。

-  如果同时通过环境变量和通过torch_npu_option方式指定了，以代码中的 torch_npu_option方式为优先。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

Atlas 800I A2 推理产品

4.6.6 PYTORCH_NPU_ALLOC_CONF

功能描述

PyTorch训练或在线推理场景，可通过此环境变量控制缓存分配器行为。

可选参数：

-  max_split_size_mb:<value>，内存块允许切分上限。

大于设定值的内存块在使用过程中不会进行切分，这有助于减少内存碎片。此选项主要应用于当模型由于oom(内存不足)而中断并显示存在大量非活动的拆分内存块场景的优化。<value>默认值为无限大，单位MB，即所有大小的内存块都可以拆分，最小设置值大于20MB。

-  garbage_collection_threshold:<value>，垃圾回收阈值。

主动回收未使用的NPU内存块，不会触发同步机制。在设置value阈值（例如 0.8）后，如果NPU内存容量使用超过阈值（即分配给NPU应用程序的总内存的 80%），缓存分配器将开始回收NPU内存块，优先释放最先申请和长时间未复用的内存块，避免释放积极复用的内存块。其中<value>取值范围为(0.0,1.0)，默认值为0.0。

-  expandable_segments：使能内存池扩展段功能，即虚拟内存特性。

默认为False。如果设置为True，此设置将指示缓存分配器创建特定的内存块分配，这些内存块后续可以扩展，以便能更好地处理内存使用中频繁变更使用内存大小的情况。如果设置为False，关闭内存池扩展段功能，使用原有的内存申请方式。

-  base_addr_aligned_kb：取值范围为0~16，设置值需为整数，单位KB，默认值为 16。仅在expandable_segments设置为true的时候生效。若此参数配置为16，在申请大块内存（大于等于2M）的时候，会尽量保持申请内存的基地址16KB对齐；若配置为0时，申请内存的基地址512B对齐。此外配置此参数会对内存占用量、性能造成波动。

参数配置格式 PYTORCH_NPU_ALLOC_CONF=<option1>:<value1>,<option2>:<value2>。

说明

max_split_size_mb和garbage_collection_threshold中任意一个为非默认值时， expandable_segments必须设置为False。

用户使用Ascend Extension for PyTorch 6.0.rc3版本配套的驱动（Ascend HDK 24.1.RC3），开启虚拟内存特性时，可以使用单进程多卡特性；用户使用Ascend Extension for PyTorch 6.0.rc3 之前版本配套的驱动（Ascend HDK 24.1.RC3之前版本），开启虚拟内存特性时，不能使用单进程多卡特性。

配置示例

示例一：

export PYTORCH_NPU_ALLOC_CONF=max_split_size_mb:32,garbage_collection_threshold:0.6

示例二：

export PYTORCH_NPU_ALLOC_CONF=expandable_segments:True,base_addr_aligned_kb:16

使用约束

expandable_segments特性需在Ascend HDK 23.0.0及以上版本上使用。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.6.7 HCCL_ASYNC_ERROR_HANDLING

功能描述

PyTorch训练或在线推理场景下，当使用HCCL作为通信后端时，可通过此环境变量控制是否开启异步错误处理。

-  0：不开启异步错误处理。

-  1：开启异步错误处理。

当PyTorch版本为1.11.0时，默认值为0；当PyTorch版本大于等于2.1.0时，默认值为 1。

说明

-  当前版本，开启异步处理时，若出现ERROR CQE错误，进程会终止；其他错误信息，仅打屏提示，不会终止进程。

-  当前版本该环境变量为试用环境变量，后续版本可能会存在变更。

配置示例

export HCCL_ASYNC_ERROR_HANDLING=1

使用约束

-  此环境变量仅适用于PyTorch网络，且使用HCCL作为通信后端的场景。

-  通过此环境变量开启异步错误处理时，为了更好地明确HCCL超时原因，建议 init_process_group传参的timeout时间大于HCCL_CONNECT_TIMEOUT和 HCCL_EXEC_TIMEOUT环境变量配置的时间。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.6.8 HCCL_DESYNC_DEBUG

功能描述

PyTorch训练或在线推理场景下，当使用HCCL作为通信后端时，可通过此环境变量控制是否进行通信超时分析。

-  0：不开启通信超时分析。

-  1：开启通信超时分析。

默认值：0。

说明

-  当前版本，仅打印超时分析结果，不会终止进程。

-  当前版本该环境变量为试用环境变量，后续版本可能会存在变更。当集群组网规模较大时， 若启用此环境变量，可能会出现训练进程异常卡死的情况。

配置示例

export HCCL_DESYNC_DEBUG=1

使用约束

-  PyTorch版本为1.11.0时，此环境变量需要与HCCL_ASYNC_ERROR_HANDLING 同时使用，即若HCCL_DESYNC_DEBUG配置为1， HCCL_ASYNC_ERROR_HANDLING需要同步配置为1。

-  此环境变量仅适用于PyTorch网络，且使用HCCL作为通信后端的场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.6.9 HCCL_EVENT_TIMEOUT

功能描述

PyTorch训练或在线推理场景下，当使用HCCL作为通信后端时，可通过此环境变量设置等待Event完成的超时时间。

一个进程内，调用acl.init接口初始化pyACL后，调用acl.rt.set_op_wait_timeout接口设置超时时间，本进程内后续调用acl.rt.stream_wait_event接口下发的任务支持在所设置的超时时间内等待，若等待的时间超过所设置的超时时间，则pyACL会返回报错。

单位为s， 取值范围为[0, 2147483647]，默认值为0。

说明

-  acl.init接口详情具体请参见“应用开发接口 > AcendCL API（Python）> 系统配置 > 函数： init”。

-  acl.rt.set_op_wait_timeout接口详情具体请参见“应用开发接口 > AcendCL API（Python） > Runtime（rt）> Event管理 > 函数：set_op_wait_timeout”。

-  acl.rt.stream_wait_event接口详情具体请参见“应用开发接口 > AcendCL API（Python）> Runtime（rt）> Event管理 > 函数：stream_wait_event”。

配置示例

export HCCL_EVENT_TIMEOUT=1800

使用约束

此环境变量仅适用于PyTorch网络，且使用HCCL作为通信后端的场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.6.10 P2P_HCCL_BUFFSIZE

功能描述

此环境变量用于控制是否开启点对点通信（torch.distributed.isend、 torch.distributed.irecv和torch.distributed.batch_isend_irecv）使用独立通信域功能。

-  配置为0或未配置时：关闭点对点通信使用独立通信域功能。

-  配置大于等于1时：开启点对点通信使用独立通信域功能，并且缓存区大小为配置值。

当开启点对点通信使用独立通信域功能时，每一个通信域都会额外占用 P2P_HCCL_BUFFSIZE大小的缓存区。若集群网络中存在较多的通信域，此缓存区占用量就会增多，可能存在影响模型数据正常存放的风险，此种场景下，可通过此环境变量减少点对点通信域占用的缓存区大小；若业务的模型数据量较小，但点对点通信数据量较大，则可通过此环境变量增大点对点通信域占用的缓存区大小，提升点对点通信效率。单位为M，建议配置值为20。

注意

- 该环境变量申请的内存为HCCL独占，不可与其他业务内存复用。

- 每个通信域额外占用“2*P2P_HCCL_BUFFSIZE”大小的内存，分别用于收发内存。

- 该资源按通信域粒度管理，每个通信域独占一组“2*P2P_HCCL_BUFFSIZE”大小的内存。

配置示例

export P2P_HCCL_BUFFSIZE=20

使用约束

此环境变量仅适用于PyTorch网络，且使用HCCL作为通信后端的场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.6.11 PYTORCH_NO_NPU_MEMORY_CACHING

功能描述

此环境变量用于控制是否关闭内存复用机制。

-  未配置时，开启内存复用机制。

-  配置为“1”时，关闭内存复用机制。

此环境变量默认为未配置。

关闭内存复用机制后，每次申请内存通过aclrtmalloc接口，生命周期结束后，立即通过aclrtfree接口释放回驱动。

注意

- 关闭内存复用机制，默认使用aclrtmalloc和aclrtfree接口，虚拟内存默认关闭。

- 关闭内存复用机制，作为一种debug手段，配置后模型性能可能会下降，在内存申请、释放频繁的模型场景可能出现严重下降。

- 若需使用torch_npu.npu.check_uce_in_memory，此环境变量必须为未配置状态， 即开启内存复用机制。

配置示例

关闭内存复用机制示例：

export PYTORCH_NO_NPU_MEMORY_CACHING=1

重新启用内存复用机制示例：

unset PYTORCH_NO_NPU_MEMORY_CACHING

使用约束

此环境变量仅适用于PyTorch网络，且使用pytorch内存机制管理内存的场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.6.12 OOM_SNAPSHOT_ENABLE

功能描述

此环境变量用于控制在网络发生“NPU out of memory. Tried to allocate...”的内存不足报错时，是否保存内存数据，以供分析内存不足原因。

-  配置为1时，在网络内存不足时，开启此功能，保存内存数据。

-  配置为0时，关闭此功能，不保存内存数据。

此环境变量默认为0。

注意

仅在网络出现“NPU out of memory. Tried to allocate...”的内存不足报错时，开启此功能，才能保存内存数据。其余内存不足报错，配置此环境变量不生效。

配置示例

export OOM_SNAPSHOT_ENABLE=1

使用约束

此环境变量仅适用于PyTorch网络，且使用PyTorch内存机制管理内存的场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

Atlas 800I A2 推理产品

4.6.13 OOM_SNAPSHOT_PATH

功能描述

此环境变量用于配置在网络发生oom时内存数据保存路径。

-  未配置时，内存数据默认保存至当前路径。

-  配置时，内存数据保存至指定路径。

此环境变量默认为未配置。

注意

必须与4.6.12 OOM_SNAPSHOT_ENABLE配套使用。

配置示例

export OOM_SNAPSHOT_PATH="/home/usr/"

使用约束

此环境变量仅适用于PyTorch网络，且使用PyTorch内存机制管理内存的场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

Atlas 800I A2 推理产品

4.6.14 RANK_TABLE_FILE

功能描述

此环境变量用于控制是否通过ranktable file进行集合通信域建链。

-  未配置时，通过默认的协商流程进行集合通信域建链。

-  配置且文件全路径有效时，通过ranktable file进行集合通信域建链。

此环境变量默认未配置。

说明

配置RANK_TABLE_FILE场景下，执行模型分布式训练时如果出现“RuntimeError: The Inner Error ...”的报错，建议将HCCL_CONNECT_TIMEOUT的超时时间适当增大，避免ranktable场景下无协商导致的建链超时问题，具体请参考《Ascend Extension for PyTorch 常见问题》的 “在进行模型分布式训练时遇到报错“RuntimeError: The Inner Error ...””章节。

配置示例

启用ranktable file方式建链示例：

注意

- 配置的文件路径不存在时，会通过默认的协商流程进行集合通信域建链。

- 配置的文件路径存在，但配置信息有误时，不会通过默认的协商流程进行集合通信域建链，而是在实际通信时会进行相应的报错。

- 配置的文件路径不能为软链接，且存在读取权限。

- 配置的文件需要为json格式，具体可参考《集合通信用户指南》的“通信功能开发 > 集群信息配置 > ranktable文件配置资源信息”章节。

export RANK_TABLE_FILE=/home/ranktable.json

关闭ranktable file方式建链示例：

unset RANK_TABLE_FILE

使用约束

此环境变量仅适用于PyTorch网络，且使用分布式集合通信的场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.6.15 TORCH_NPU_DISABLED_WARNING

功能描述

此环境变量用于控制Ascend Extension for PyTorch的告警信息是否打印。

-  未配置或配置值不为1时，开启告警信息打印，告警信息会正常打印在首节点的屏幕上。

-  配置值为1时，关闭告警信息打印，告警信息不会打印在屏幕上。

此环境变量默认未配置。

注意

- 关闭告警信息打印，仅针对Ascend Extension for PyTorch的告警信息，不会影响原生Torch、第三方库或用户脚本中的告警。

- 该环境变量仅在PyTorch2.1及以上版本生效。

配置示例

关闭告警信息打印：

export TORCH_NPU_DISABLED_WARNING=1

重新开启告警信息打印：

unset TORCH_NPU_DISABLED_WARNING

使用约束

环境变量仅适用于PyTorch网络，且不需要打印告警信息的场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

Atlas 800I A2 推理产品

4.6.16 TASK_QUEUE_ENABLE

功能描述

此环境变量用于控制开启task_queue算子下发队列优化的等级。

-  配置为“0”时：关闭task_queue算子下发队列优化，算子下发任务如图4-2所示。

图4-2 关闭task_queue

-  配置为“1”或未配置时：开启task_queue算子下发队列Level 1优化，算子下发任务如图4-3所示。

Level 1优化：使能task_queue算子下发队列优化，将算子下发任务分为两段，一部分任务（主要是aclnn算子的调用）放在新增的二级流水上，一、二级流水通过算子队列传递任务，相互并行，通过部分掩盖减少整体的下发耗时，提升端到端性能。

图4-3 Level 1 优化

-  配置为“2”时：开启task_queue算子下发队列Level 2优化，算子下发任务如图 4-4所示。

Level 2优化：包含Level 1的优化并进一步平衡了一、二级流水的任务负载，主要是将workspace相关任务迁移至二级流水，掩盖效果更好，性能收益更大。该配置仅在二进制场景生效，建议配置值为Level 2优化。

图4-4 Level 2 优化

此环境变量默认配置为1。

注意

ASCEND_LAUNCH_BLOCKING设置为“1”时，task_queue算子队列关闭， TASK_QUEUE_ENABLE设置不生效。

TASK_QUEUE_ENABLE配置为“2”时，由于内存并发，可能导致运行中NPU内存峰值上升，但不会使原本可运行的场景出现内存不足的情况。

配置示例

export TASK_QUEUE_ENABLE=2

使用约束

环境变量仅适用于PyTorch网络的场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

Atlas 800I A2 推理产品

4.7 集合通信

4.7.1 HCCL_IF_IP

功能描述

配置HCCL的初始化root通信网卡IP。

格式为字符串，要求为常规IPv4或IPv6格式，暂只支持Host网卡，且只能配置一个ip地址。

HCCL按照如下优先级顺序选择Host通信网卡：

环境变量HCCL_IF_IP > 环境变量HCCL_SOCKET_IFNAME > docker/lo以外网卡(网卡名字典序升序) > docker网卡 > lo网卡。

配置示例

export HCCL_IF_IP=10.10.10.1

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

4.7.2 HCCL_IF_BASE_PORT

功能描述

单算子模式下，使用Host网卡进行HCCL初始化或集合通信计算时，可以通过该环境变量指定Host网卡起始端口号，配置后系统默认占用以该端口起始的16个端口进行集群信息收集。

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

4.7.3 HCCL_SOCKET_IFNAME

功能描述

配置HCCL初始化Host侧root通信网卡名，HCCL可通过该网卡名获取Host IP，完成通信域创建。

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

例如：export HCCL_SOCKET_IFNAME=^=eth0,enp0，表示不使用eht0与enp0网卡。

说明

-  HCCL_SOCKET_IFNAME中可配置多个网卡，取最先匹配到的网卡作为root网卡。

-  环境变量HCCL_IF_IP的优先级高于HCCL_SOCKET_IFNAME。

-  如果用户未指定HCCL_IF_IP和HCCL_SOCKET_IFNAME，按照如下优先级选择：

-  docker/lo以外网卡(网卡名字典序升序) > docker 网卡 > lo网卡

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

4.7.4 HCCL_SOCKET_FAMILY

功能描述

该环境变量指定通信网卡使用的IP协议，支持如下两种配置：

-  AF_INET：代表使用IPv4协议。

-  AF_INET6：代表使用IPv6协议

缺省使用IPv4协议。

该环境变量有以下两种使用场景：

-  配置HCCL初始化时，Host侧root通信网卡使用的IP协议版本。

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

4.7.5 HCCL_CONNECT_TIMEOUT

功能描述

分布式训练或推理场景下，用于限制不同设备之间socket建链过程的超时等待时间。

该环境变量需要配置为整数，取值范围[120,7200]，默认值为120，单位s。

不同设备进程在集合通信初始化之前由于其他因素会导致执行不同步。该环境变量控制设备间的建链超时等待时间，在该配置时间内各设备进程等待其他设备建链同步。

配置示例

export HCCL_CONNECT_TIMEOUT=200

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

4.7.6 HCCL_EXEC_TIMEOUT

功能描述

不同设备进程在分布式训练或推理过程中存在卡间执行任务不一致的场景（如仅特定进程会保存checkpoint数据），通过该环境变量可控制设备间执行时同步等待的时间，在该配置时间内各设备进程等待其他设备执行通信同步。

-  针对Atlas 训练系列产品，单位为s，取值范围为：(0, 17340]，默认值为1836。

需要注意：针对Atlas 训练系列产品，系统实际设置的超时时间 = 环境变量的取值先整除“68”，然后再乘以“68”，单位s。如果环境变量的取值小于68，则默认按照68s进行处理。

例如，假设HCCL_EXEC_TIMEOUT=600，则系统实际设置的超时时间为：600整除68乘以68 = 8*68 = 544s。

-  针对Atlas 300I Duo 推理卡，单位为s，取值范围为：(0, 17340]，默认值为 1836。

需要注意：针对Atlas 300I Duo 推理卡，系统实际设置的超时时间 = 环境变量的取值先整除“68”，然后再乘以“68”，单位s。如果环境变量的取值小于68， 则默认按照68s进行处理。

例如，假设HCCL_EXEC_TIMEOUT=600，则系统实际设置的超时时间为：600整除68乘以68 = 8*68 = 544s。

-  针对Atlas A2 训练系列产品，单位为s，取值范围为：[0, 2147483647]，默认值为1836，当配置为0时代表永不超时。

说明

一般情况下，用户保持默认值即可。当默认值无法满足设备间执行通信同步的需求时，可通过此环境变量适当增大设备间的同步等待时间。

配置示例

export HCCL_EXEC_TIMEOUT=1800

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

4.7.7 HCCL_ALGO

功能描述

此环境变量用于配置集合通信Server间跨机通信算法，支持全局配置算法类型与按算子配置算法类型两种配置方式。

须知

HCCL提供自适应算法选择功能，默认会根据产品形态、数据量和Server个数选择合适的算法，一般情况下用户无需手工指定。若通过此环境变量指定了Server间通信算法，则自适应算法选择功能不再生效。

-  全局配置算法类型，配置方式如下：

export HCCL_ALGO="level0:NA;level1:<algo>"

其中level0代表Server内通信算法，当前仅支持配置为NA；level1代表Server间通信算法，支持如下几种取值：

– ring：基于环结构的通信算法，通信步数多（线性复杂度），时延相对较高，但通信关系简单，受网络拥塞影响较小。适合通信域内Server个数较少、通信数据量较小、网络存在明显拥塞、且pipeline算法不适用的场景。

– H-D_R：递归二分和倍增算法（Recursive Halving-Doubling：RHD），通信步数少（对数复杂度），时延相对较低，但在非2次幂节点规模下会引入额外的通信量。适合通信域内Server个数是2的整数次幂且pipeline算法不适用， 或Server个数不是2的整数次幂但通信数据量较小的场景。

– NHR：非均衡的层次环算法（Nonuniform Hierarchical Ring），通信步数少 （对数复杂度），时延相对较低。适合通信域内Server个数较多且pipeline算法不适用的场景。

– NHR_V1：对应历史版本的NHR算法，通信步数少（根复杂度），时延相对较低，适合通信域内Server数为非2的整数次幂且pipeline算法不适用的场景。NHR_V1算法理论性能低于新版NHR算法，该配置项未来会逐步下线， 建议开发者使用NHR算法。

– NB：非均匀的数据块通信算法（Nonuniform Bruck），通信步数少（对数复杂度），时延相对较低。适合通信域内Server个数较多且pipeline算法不适用的场景。

– pipeline：流水线并行算法，可并发使用Server内与Server间的链路，适合通信数据量较大且通信域内每机包含多卡的场景。

– pairwise：逐对通信算法，仅用于AlltoAll、AlltoAllV与AlltoAllVC算子，通信步数较多（线性复杂度），时延相对较高，但可以避免网络中出现一打多现象，适合通信数据量较大、需要规避网络一打多的场景。

说明

每种通信算法支持的通信算子、数据类型、归约类型、网络运行模式、产品型号等说明可参见Server间通信算法支持度。

-  按算子类型配置通信算法，配置方式如下：

export HCCL_ALGO="<op0>=level0:NA;level1:<algo0>/<op1>=level0:NA;level1:<algo1>"

其中：

– <op>为通信算子的类型，支持配置为：allgather、reducescatter、 allreduce、broadcast、reduce、scatter、alltoall。

– <algo>为指定的通信算子采用的server间通信算法，支持的配置同全局配置方法中的level1取值，请确保指定的通信算法为通信算子支持的算法类型，每种算法支持的通信算子可参见表4-1，未指定通信算法的通信算子会根据产品形态、节点数以及数据量自动选择通信算法。

– 多个算子之间的配置使用“/”分隔。

当不设置此环境变量时：

-  针对Atlas 训练系列产品，当通信域内Server的个数为非2的整数次幂时，默认使用ring算法；其他场景默认使用H-D_R算法。

-  针对Atlas A2 训练系列产品，内部会根据产品形态、节点数以及数据量自动选择算法。

配置示例

-  全局配置算法类型 export HCCL_ALGO="level0:NA;level1:H-D_R"

-  按算子配置算法类型
\# AllReduce算子使用ring算法，其他算子根据产品形态、节点数以及数据量自动选择通信算法。 export HCCL_ALGO="allreduce=level0:NA;level1:ring"

Server 间通信算法支持度

表4-1 Server 间通信算法支持度列表

| 算法类型 | 集合通信算子 | 数据类型 | 归约类型 | 网络运行模式 | 是否支持确定性计算 | 支持的产品型号 | 不支持算子处理方法 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ring | ReduceScatt er、 AllGather、 AllReduce、 Reduce、 Scatter | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | sum、 prod、 max、 min | 单算子/图模式 | 是 | Atlas 训练系列产品 Atlas A2 训练系列产品 | 自动选择为H-D_R |
| H-D_R | ReduceScatt er、 AllGather、 AllReduce、 Broadcast、 Reduce | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | sum、 prod、 max、 min | 单算子/图模式 | 是 | Atlas 训练系列产品 Atlas A2 训练系列产品 | 自动选择为ring 算法 |
| NH R | ReduceScatt er、 AllGather、 AllReduce、 Broadcast、 Scatter | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | sum、 prod、 max、 min | 单算子/图模式 | 是 | Atlas 训练系列产品 Atlas A2 训练系列产品 | 自动选择为H-D_R或者 ring算法 |
| NH R_V1 | ReduceScatt er、 AllGather、 AllReduce、 Broadcast | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | sum、 prod、 max、 min | 单算子/图模式 | 是 | Atlas 训练系列产品 Atlas A2 训练系列产品 | 自动选择为H-D_R或者 ring算法 |
| NB | ReduceScatt er、 AllGather、 AllReduce、 Broadcast、 Scatter | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | sum、 prod、 max、 min | 单算子/图模式 | 是 | Atlas 训练系列产品 Atlas A2 训练系列产品 | 自动选择为H-D_R或者 ring算法 |
| pipe line | AllReduce AllGather ReduceScatter AlltoAll AlltoAllV | int8、 int16、 int32、 float16、 float32、 bfp16 int8、 int16、 int32、 int64、 float16、 float32、 bfp16 int8、 int16、 int32、 float16、 float32、 bfp16 int8、 int16、 int32、 int64、 float16、 float32、 bfp16 int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | sum、 max、 min - sum、 max、 min - - | 单算子模式/图模式的动态 shap e场景 单算子模式/图模式的动态 shap e场景 单算子模式/图模式的动态 shap e场景 单算子模式/图模式的动态 shap e场景 单算子模式/图模式的动态 shap e场景 | 否 - 否 - - | Atlas A2 训练系列产品 Atlas A2 训练系列产品 Atlas A2 训练系列产品 Atlas A2 训练系列产品 Atlas A2 训练系列产品 | 自动选择为H-D_R或者 ring算法 自动选择为H-D_R或者 ring算法 自动选择为H-D_R或者 ring算法 自动选择为 pairwise 算法 自动选择为 pairwise 算法 |
| pair wise | AlltoAll、 AlltoAllV、 AlltoAllVC | int8、 int16、 int32、 int64、 float16、 float32、 bfp16 | - | 单算子模式/图模式 | - | Atlas A2 训练系列产品 | 自动选择为H-D_R或者 ring算法 |

使用约束

当前版本Server内通信算法仅支持配置为“NA”。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

4.7.8 HCCL_BUFFSIZE

功能描述

此环境变量用于控制两个NPU之间共享数据的缓存区大小。单位为M，需要配置为整数，取值大于等于1，默认值为200，单位M。

集合通信网络中，每一个HCCL通信域都会占用HCCL_BUFFSIZE大小的缓存区。若集群网络中存在较多的HCCL通信域，此缓存区占用量就会增多，可能存在影响模型数据正常存放的风险，此种场景下，可通过此环境变量减少通信域占用的缓存区大小；若业务的模型数据量较小，但通信数据量较大，则可通过此环境变量增大HCCL通信域占用的缓存区大小，提升数据通信效率。

大语言模型中的建议配置值如下：

(MircobatchSize * SequenceLength * hiddenSize * sizeOf (DataType) )/(1024*1024)，向上取整。

此环境变量一般用于以下场景：

-  动态shape网络场景。

-  开发人员调用集合通信库HCCL的C语言接口进行框架对接的场景，HCCL库的C语言接口可参见《集合通信用户指南》。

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

4.7.9 HCCL_INTRA_PCIE_ENABLE

功能描述

用于配置Server内是否使用PCIe环路进行多卡间的通信。

该环境变量可以单独配置，也可以与环境变量HCCL_INTRA_ROCE_ENABLE同时使用，配置说明如下：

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

4.7.10 HCCL_INTRA_ROCE_ENABLE

功能描述

用于配置Server内是否使用RoCE环路进行多卡间的通信。

该环境变量可以单独配置，也可以与环境变量HCCL_INTRA_PCIE_ENABLE同时使用， 配置说明如下：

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

4.7.11 HCCL_WHITELIST_DISABLE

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

4.7.12 HCCL_WHITELIST_FILE

功能描述

当通过HCCL_WHITELIST_DISABLE开启了通信白名单校验功能时，需要通过此环境变量配置指向HCCL通信白名单配置文件的路径，只有在通信白名单中的IP地址才允许进行集合通信。

HCCL通信白名单配置文件格式为：

{ "host_ip": ["ip1", "ip2"], "device_ip": ["ip1", "ip2"] }

其中：

-  device_ip为预留字段，当前版本暂不支持。

-  ip格式为点分十进制。

注意

白名单ip需要指定为集群通信使用的有效ip。

配置示例

export HCCL_WHITELIST_FILE=/home/test/whitelist

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

4.7.13 HCCL_DIAGNOSE_ENABLE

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

4.7.14 HCCL_ENTRY_LOG_ENABLE

功能描述

此环境变量用于控制是否实时打印通信算子的调用行为日志。

-  1：代表实时打印通信算子的调用行为日志，即调用一次通信算子，打印一条运行日志。

-  0：代表不打印通信算子的调用行为运行日志。当程序运行出错或进程结束时，可在trace日志查看通信算子的详细调用信息。

默认值为“0”。

HCCL的默认运行日志存储路径为：$HOME/ascend/log/run/plog/plog-pid_*.log；默认trace日志存储路径为：$HOME/ascend/atrace。关于日志的详细说明可参见《日志参考》。

配置示例

export HCCL_ENTRY_LOG_ENABLE=1

使用约束

仅用于集合通信算子的单算子调用场景。

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

4.7.15 HCCL_RDMA_TC

功能描述

用于配置RDMA网卡的traffic class。

该环境变量的值对应RoCE报文的DSCP。由于IP报文头中DSCP在DS域的高6bit中 “bit0~1”固定为零，因此，该值应配置为DSCP值乘以4。

默认值为132，对应DSCP为33（132=33*4）。

配置示例

```
# DSCP为25，则该环境变量配置为25*4 = 100
export HCCL_RDMA_TC=100
```

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

4.7.16 HCCL_RDMA_SL

功能描述

用于配置RDMA网卡的service level，该值需要和网卡配置的PFC优先级保持一致，若配置不一致可能导致性能劣化。

该环境变量需要配置为整数，取值范围[0,7]，默认值4。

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

4.7.17 HCCL_RDMA_TIMEOUT

功能描述

用于配置RDMA网卡重传超时时间的系数timeout。

RDMA网卡重传超时时间最小值的计算公式为：4.096 μs * 2 ^ timeout，其中timeout 为该环境变量配置值，且实际重传超时时间与用户网络状况有关。

-  针对Atlas 训练系列产品，该环境变量配置为整数，取值范围为[5,24]，默认值为 20。

-  针对Atlas 300I Duo 推理卡，该环境变量配置为整数，取值范围是[5,24]，默认值为20。

-  针对Atlas A2 训练系列产品，该环境变量配置为整数，取值范围为[5,20]，默认值为20。

配置示例

```
#超时时间配置为6
export HCCL_RDMA_TIMEOUT=6
```

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 300I Duo 推理卡

Atlas A2 训练系列产品

4.7.18 HCCL_RDMA_RETRY_CNT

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

4.7.19 HCCL_RDMA_PCIE_DIRECT_POST_NOSTRICT

功能描述

如下场景下，当通信算子下发性能Host Bound时，开发者可通过此环境变量设置通过 PCIe Direct的方式提交RDMA任务，提升通信算子下发性能：

-  多机通信场景。

-  Host操作系统小页内存页表大小不是4KB。

此环境变量支持如下取值：

-  TRUE：代表通过PCIe Direct的方式提交RDMA任务 。

-  FALSE：代表通过HDC（Host Device Communication，主机设备通信）方式提交 RDMA任务。

若不配置此环境变量，如果Host侧小页内存页表大小是4KB，采用RDMA Direct方式提交RDMA任务；如果Host侧小页内存页表大小不是4KB，采用HDC方式提交RDMA 任务。

说明

-  此环境变量设置为TRUE时，会额外消耗Device侧的大页内存（每个通信链路会额外多占用 1MB的大页内存）。

-  如果开发者既想通过此环境变量提升通信算子下发性能，又想节省Device侧大页内存占用， 可通过HCCL_ALGO环境变量将server间通信算法设置为ring，以控制通信链接数量。 export HCCL_ALGO="level0:NA;level1:ring"

配置示例

export HCCL_RDMA_PCIE_DIRECT_POST_NOSTRICT=TRUE

使用约束

使用此环境变量时，需要满足功能描述中所述场景，即：

-  多机通信场景。

-  Host操作系统小页内存页表大小不是4KB。

支持的型号

Atlas A2 训练系列产品

4.7.20 HCCL_RDMA_QPS_PER_CONNECTION

功能描述

两个rank之间RDMA通信时会默认创建1个QP（Queue Pair）进行数据传输，若开发者想让两个rank之间的RDMA通信使用多个QP，可通过此环境变量实现。

此环境变量代表两个rank间需要使用的QP个数，需要配置为整数，取值范围： [1,32]，建议配置范围：[1,8]，QP个数超过8时无法确保性能收益，还可能会造成由于内存占用过多导致业务运行失败的情况。默认值：1。

假设HCCL_RDMA_QPS_PER_CONNECTION环境变量配置为N1，则会在每两个rank之间创建N1个QP，两个rank之间通过RDMA传递的业务数据会平均分配到N1个QP上并行收发。

开启多QP传输的功能后，开发者可通过环境变量4.7.22 HCCL_MULTI_QP_THRESHOLD设置每个QP分担数据量的最小阈值；若开发者想指定每个QP使用的源端口号，可通过环境变量4.7.21 HCCL_RDMA_QP_PORT_CONFIG_PATH实现。

配置示例

export HCCL_RDMA_QPS_PER_CONNECTION=4

使用约束

该环境变量仅支持Atlas A2 训练系列产品的单算子调用方式，不支持静态图模式。

支持的型号

Atlas A2 训练系列产品

4.7.21 HCCL_RDMA_QP_PORT_CONFIG_PATH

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

-  该环境变量仅支持Atlas A2 训练系列产品的单算子调用方式，不支持静态图模式。

-  该环境变量的优先级高于环境变量4.7.20 HCCL_RDMA_QPS_PER_CONNECTION，此环境变量配置后，两个rank间通信时使用的QP个数以“MultiQpSrcPort.cfg”文件中配置的源端口号个数为准。

支持的型号

Atlas A2 训练系列产品

4.7.22 HCCL_MULTI_QP_THRESHOLD

功能描述

rank间RDMA通信使用多QP通信的场景下，开发者可通过本环境变量设置每个QP分担数据量的最小阈值。

该环境变量需要配置为整数，取值范围：[1,8192]，默认值：512， 单位：KB。

-  如果“(rank间单次通信数据量 / HCCL_RDMA_QPS_PER_CONNECTION取值) < HCCL_MULTI_QP_THRESHOLD取值”，则HCCL执行时会自动减少QP个数，使得每个QP上分担的数据量大于等于HCCL_MULTI_QP_THRESHOLD的取值，例如：

rank间单次通信数据量为1MB，HCCL_RDMA_QPS_PER_CONNECTION配置为 4，HCCL_MULTI_QP_THRESHOLD配置为512，此时每个QP最少要求分担512KB 的数据量，则HCCL执行时，会减少QP个数为2，仅使用2个QP进行rank间的数据传输。

-  当rank间数据量小于HCCL_MULTI_QP_THRESHOLD时使用单QP传输。

-  当每个QP分担的数据量大于512KB时，使用HCCL Test工具进行RDMA流量测试时 （仅测试跨机流量，不使用HCCS链路），多QP场景的下发调度开销相对于单QP 场景性能劣化小于3%。

说明

可通过环境变量4.7.20 HCCL_RDMA_QPS_PER_CONNECTION或4.7.21 HCCL_RDMA_QP_PORT_CONFIG_PATH开启多QP通信。

配置示例

export HCCL_MULTI_QP_THRESHOLD=512

使用约束

该环境变量仅支持Atlas A2 训练系列产品的单算子调用方式，不支持静态图模式。

支持的型号

Atlas A2 训练系列产品

4.7.23 HCCL_OP_EXPANSION_MODE

功能描述

该环境变量用于配置通信算法的编排展开位置，支持如下取值：

-  AI_CPU：代表通信算法的编排展开位置在Device侧的AI CPU计算单元。

-  AIV： 代表通信算法的编排展开位置在Device侧的AI Vector Core计算单元。

-  HOST：代表通信算法的编排展开位置为Host侧CPU。

下表所示为不同产品支持的配置以及相关场景说明。此表中未列出的产品不支持此环境变量设置。

表4-2 HCCL_OP_EXPANSION_MODE 环境变量支持范围表

| 产品型号 | 支持的配置 | 约束说明 | 默认值 |
| --- | --- | --- | --- |
| Atlas 300I Duo 推理卡 | AI_CPU | • 仅支持单机单通信域场景。; • 仅支持AllReduce算子，AllReduce算子支持的数据类型可参见集合通信接口参考。; • 配置为“AI_CPU”后，通信算子不再支持profiling性能数据采集与分析功能。; • 对于静态shape图，不支持此配置项，即不支持指定通信算法编排展开位置为AI CPU。 | HOS T |
|  | HOST | 无 |  |
| Atlas A2 训练系列产品中的以下产品型号： Atlas 800T A2 训练服务器 Atlas 900 A2 PoD 集群基础单元 Atlas 200T A2 Box16异构子框 | AIV | 该配置项仅支持这些产品的推理特性。 该配置项当前仅支持AllReduce、AlltoAll、 AlltoAllV算子。; • 针对AllReduce算子，数据类型支持int8、 int16、int32、float16、float32、 bfp16，且reduce的操作类型仅支持 sum、max、min。; • 针对AlltoAll、AlltoAllV算子，数据类型支持int8、uint8、int16、uint16、 int32、uint32、float16、float32、 bfp16，当前版本仅支持单机场景。 注意：; • 若HCCL_DETERMINISTIC环境变量配置为“true”，则此配置项不再生效，以确定性计算为准。; • 对于Atlas 200T A2 Box16异构子框，不支持跨框通信场景。 | HOS T |
|  | HOST | 无 |  |

配置示例

export HCCL_OP_EXPANSION_MODE="HOST"

使用约束

针对Atlas 800T A2 训练服务器/Atlas 900 A2 PoD 集群基础单元/Atlas 200T A2 Box16异构子框这些产品的推理特性：

-  配置为“AIV”的场景下，若通过“CTRL+C”方式强制结束进程，在 msnpureport工具导出的Device侧日志文件中可能会出现Device访问非法地址的错误，日志关键词为“devmm_page_fault_d2h_query_flag”、 “devmm_svm_device_fault”或“ipc_fault_msg_para_check”，如下所示，此种场景不会影响Device上卡的状态，不会影响后续新起任务的执行。

```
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

4.7.24 HCCL_DETERMINISTIC

功能描述

此环境变量用于配置是否开启归约类通信算子的确定性计算，其中归约类通信算子包括AllReduce、ReduceScatter、Reduce。开启确定性计算后，算子在相同的硬件和输入下，多次执行将产生相同的输出。

HCCL_DETERMINISTIC支持的取值如下：

-  true：开启归约类通信算子的确定性计算。

-  false：不开启确定性计算。

默认值为“false”。

一般情况下无需开启确定性计算，当模型多次执行结果不同或者精度调优时，可通过此环境变量开启确定性计算进行辅助调试调优，但开启确定性计算后，算子执行时间会变慢，导致性能下降。

配置示例

export HCCL_DETERMINISTIC=true

使用约束

无

支持的型号

Atlas A2 训练系列产品

---

## 5 辅助功能

5 辅助功能

5.1 AOE调优

5.2 AMCT模型压缩

5.3 性能数据采集

5.4 日志

5.5 故障信息收集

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

使用约束

无

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品（AOE_MODE取值仅支持2和4）

5.2 AMCT 模型压缩

5.2.1 场景说明

本节描述使用AMCT工具进行模型压缩时，AMCT工具提供的可用环境变量。

5.2.2 AMCT_LOG_FILE_LEVEL

功能描述

控制日志文件（Pytorch框架：amct_pytorch.log；Caffe框架：amct_caffe.log， ONNX：amct_onnx.log）的信息级别以及生成精度仿真模型时，对应量化层生成的日志文件信息级别。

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

5.2.3 AMCT_LOG_LEVEL

功能描述

控制屏幕输出的信息级别。该环境变量仅适用于Pytorch框架、Caffe框架、ONNX网络模型的量化。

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

5.3 性能数据采集

5.3.1 场景说明

Profiling性能分析工具可在推理或训练任务执行过程中进行性能数据的采集，辅助定位系统的软、硬件性能瓶颈，提高性能分析的效率。

本节描述Profling性能分析工具提供的相关环境变量。

5.3.2 PROFILING_MODE

功能描述

是否开启Profiling功能。

-  true：开启Profiling功能，从PROFILING_OPTIONS读取Profiling的采集选项。

-  false或者不配置：关闭Profiling功能。

-  dynamic：动态采集性能数据时（attach方式），需在训练任务执行前配置该参数。

配置示例

export PROFILING_MODE=true

使用约束

-  此环境变量仅适用于TensorFlow训练和在线推理场景。

-  通过AscendCL接口或者TF Adapter接口参数“profiling_mode”使能profiling的优先级高于该环境变量优先级。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品

5.3.3 PROFILING_OPTIONS

功能描述

训练或在线推理场景下，开发者可通过PROFILING_OPTIONS环境变量配置Profiling配置选项。

-  output：Profiling采集结果文件保存路径。支持配置绝对路径或相对路径（相对执行命令行时的当前路径）。路径中不能包含特殊字符："\n"、"\f"、"\r"、 "\b"、"\t"、"\v"、"\u007F"。

– 绝对路径配置以“/”开头，例如：/home/HwHiAiUser/output。

– 相对路径配置直接以目录名开始，例如：output。

– 该参数优先级高于ASCEND_WORK_PATH。

– 该路径无需用户提前创建，采集过程中会自动创建。

-  storage_limit：指定落盘目录允许存放的最大文件容量。当Profiling数据文件在磁盘中即将占满本参数设置的最大存储空间或剩余磁盘总空间即将被占满时（总空间剩余<=20MB），则将磁盘内最早的文件进行老化删除处理。

取值范围为[200, 4294967295]，单位为MB，设置该参数时必须带单位，例如 200MB。

未配置本参数时，默认取值为Profiling数据文件存放目录所在磁盘可用空间的 90%。

-  training_trace：采集迭代轨迹数据开关，即训练任务及AI软件栈的软件信息，实现对训练任务的性能分析，重点关注前后向计算和梯度聚合更新等相关数据。当采集正向和反向算子数据时该参数必须配置为on。

-  task_trace、task_time：控制采集算子下发耗时和算子执行耗时的开关。涉及在 task_time、op_summary、op_statistic等文件中输出相关耗时数据。配置值：

– on：开启，默认值，和配置为l1的效果一样。

– off：关闭。

– l0：采集算子下发耗时、算子执行耗时数据。与l1相比，由于不采集算子基本信息数据，采集时性能开销较小，可更精准统计相关耗时数据。

– l1：采集算子下发耗时、算子执行耗时数据以及算子基本信息数据，提供更全面的性能分析数据。

当训练profiling mode开启即采集训练Profiling数据时，配置task_trace为on的同时training_trace也必须配置为on。

-  hccl：控制hccl数据采集开关，可选on或off，默认为off。

说明

此开关后续版本会废弃，请使用task_trace、task_time开关控制相关数据采集。

-  aicpu：采集AICPU算子的详细信息，如：算子执行时间、数据拷贝时间等。取值 on/off，默认为off。如果将该参数配置为“on”和“off”之外的任意值，则按配置为“off”处理。

-  fp_point：指定训练网络迭代轨迹正向算子的开始位置，用于记录前向计算开始时间戳。配置值为指定的正向第一个算子名字。用户可以在训练脚本中，通过

tf.io.write_graph将graph保存成.pbtxt文件，并获取文件中的name名称填入；也可直接配置为空，由系统自动识别正向算子的开始位置，例如"fp_point":""。

-  bp_point：指定训练网络迭代轨迹反向算子的结束位置，记录后向计算结束时间戳，BP_POINT和FP_POINT可以计算出正反向时间。配置值为指定的反向最后一个算子名字。用户可以在训练脚本中，通过tf.io.write_graph将graph保存成.pbtxt 文件，并获取文件中的name名称填入；也可直接配置为空，由系统自动识别反向算子的结束位置，例如"bp_point":""。

-  aic_metrics：AI Core和AI Vector Core的硬件信息，取值如下：

– ArithmeticUtilization：各种计算类指标占比统计。

– PipeUtilization： 计算单元和搬运单元耗时占比，该项为默认值。

– Memory：外部内存读写类指令占比。

– MemoryL0：内部L0内存读写类指令占比。

– MemoryUB：内部UB内存读写类指令占比。

– ResourceConflictRatio：流水线队列类指令占比。

– L2Cache：读写L2 Cache命中次数和缺失后重新分配次数。

Atlas 训练系列产品：支持AI Core采集，不支持AI Vector Core，不支持L2 Cache 参数。

Atlas A2 训练系列产品：支持AI Core和AI Vector Core采集。

说明

支持自定义需要采集的寄存器，例如： "aic_metrics":"Custom:0x49,0x8,0x15,0x1b,0x64,0x10"。

-  Custom字段表示自定义类型，配置为具体的寄存器值，取值范围为[0x1, 0x6E]。

-  配置的寄存器数最多不能超过8个，寄存器通过“,”区分开。

-  寄存器的值支持十六进制或十进制。

-  l2：控制L2 Cache采样数据的开关，可选on或off，默认为off。

-  msproftx：控制msproftx用户和上层框架程序输出性能数据的开关，可选on或 off，默认值为off。

-  runtime_api：控制runtime api性能数据采集开关，可选on或off，默认为off。可采集runtime-api性能数据，包括Host与Device之间、Device间的同步异步内存复制时延等。

-  sys_hardware_mem_freq：片上内存、QoS的带宽及内存信息采集频率、LLC的读写带宽数据采集频率、Acc PMU数据和SOC传输带宽信息采集频率、组件内存采集频率，取值范围为[1,100]，单位hz。

不同产品支持情况不同，请以实际实现为准。

说明

已知在安装有glibc<2.34的环境上采集memory数据，可能触发glibc的一个已知Bug 19329，通过升级环境的glibc版本可解决此问题。

-  llc_profiling：LLC Profiling采集事件，可以设置为：

– Atlas 训练系列产品，可选read（读事件，三级缓存读速率）或write（写事件，三级缓存写速率），默认为read。

– Atlas A2 训练系列产品，可选read（读事件，三级缓存读速率）或write（写事件，三级缓存写速率），默认为read。

-  sys_io_sampling_freq：NIC、ROCE采集频率。取值范围为[1,100]，单位hz。

– Atlas 训练系列产品：支持采集NIC和ROCE。

– Atlas A2 训练系列产品：支持采集NIC和ROCE。

-  sys_interconnection_freq：集合通信带宽数据（HCCS）、PCIe数据采集频率以及片间传输带宽信息采集频率。取值范围为[1,50]，单位hz。

– Atlas 训练系列产品：支持采集HCCS、PCIe数据。

– Atlas A2 训练系列产品：支持采集HCCS、PCIe数据、片间传输带宽信息。

-  dvpp_freq：DVPP采集频率。取值范围为[1,100]，单位hz。

-  instr_profiling_freq：AI Core和AI Vector的带宽和延时采集频率。取值范围 [300,30000]，单位cycle。（Atlas A2 训练系列产品）

说明

instr_profiling_freq与training_trace、task_trace、hccl、aicpu、fp_point、bp_point、 aic_metrics、l2、task_time、runtime_api互斥，无法同时执行。

-  host_sys：Host侧性能数据采集开关。取值如下，可选其中的一项或多项，选多项时用英文逗号隔开，例如"host_sys": "cpu,mem"。

– cpu：进程级别的CPU利用率。

– mem：进程级别的内存利用率。

-  host_sys_usage：采集Host侧系统及所有进程的CPU和内存数据。取值包括cpu和 mem，可选其中的一项或多项，选多项时用英文逗号隔开。

-  host_sys_usage_freq：配置Host侧系统和所有进程CPU、内存数据的采集频率。 取值范围为[1,50]，默认值50，单位hz。

说明

-  除动态shape场景外的其他场景，fp_point、bp_point为自动配置项，无需用户手动配置。动态shape场景不支持自动配置fp/bp，需要用户手动设置。

-  在线推理支持task_trace和aicpu，不支持training_trace。

配置示例

```
export PROFILING_OPTIONS='{"output":"/tmp/
profiling","training_trace":"on","task_trace":"on","fp_point":"","bp_point":"","aic_metrics":"PipeUtilization"}'
```

使用约束

此环境变量仅适用于TensorFlow训练或在线推理场景。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品

5.3.4 PROF_CONFIG_PATH

功能描述

PyTorch训练场景Ascend PyTorch Profiler接口的dynamic_profile采集功能 profiler_config.json配置文件路径环境变量。

配置示例

export PROF_CONFIG_PATH="profiler_config_path"

配置该环境变量后启动训练，dynamic_profile会在profiler_config_path下自动创建模板文件profiler_config.json，用户可基于模板文件自定义修改配置项。

dynamic_profile采集功能及profiler_config.json文件的详细介绍请参见《性能调优工具指南》中的“其他采集方式介绍 > 使用PyTorch框架接口采集 > Ascend PyTorch Profiler接口采集 > dynamic_profile动态采集”。

使用约束

此环境变量仅适用于PyTorch训练场景。

支持的型号

Atlas 训练系列产品

Atlas A2 训练系列产品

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

仅适用于Ascend EP形态

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

5.4.5 ASCEND_MODULE_LOG_LEVEL

功能描述

设置应用类日志的各模块日志级别，仅支持调试日志。配置示例：

export ASCEND_MODULE_LOG_LEVEL=TBE=0:RUNTIME=0

-  日志级别取值：

– 0：对应DEBUG级别。

– 1：对应INFO级别。

– 2：对应WARNING级别。

– 3：对应ERROR级别。

– 4：对应NULL级别，不输出日志。

– 其他值为非法值。

-  模块名取值：GE、ASCENDCL、DRV、RUNTIME等，详细请参见CANN软件安装目录/include/experiment/slog/toolchain/slog.h。

说明

-  等号前后无空格，冒号为英文格式且前后无空格；如果同时设置多个模块日志级别，模块间使用冒号间隔。如果命令行格式错误（如存在除等号和冒号以外其他符号）、包括了不支持的模块名称，则命令行整体不生效。

-  通过执行echo $ASCEND_MODULE_LOG_LEVEL命令可以查看环境变量设置的日志级别。

-  若环境变量未配置/配置为非法值/配置为空，表示采用全局日志级别。 ASCEND_MODULE_LOG_LEVEL环境变量优先级高于ASCEND_GLOBAL_LOG_LEVEL，即如果同时设置，则以ASCEND_MODULE_LOG_LEVEL为准。

-  设置为DEBUG级别后，可能会因为日志流量过大影响业务性能。

-  该环境变量只针对调试日志生效，对运行日志、安全日志不生效。

使用约束

无

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

5.4.7 ASCEND_LOG_DEVICE_FLUSH_TIMEOUT

功能描述

业务进程退出前，系统有2000ms的默认延时将Device侧应用类日志回传到Host侧，超时后业务进程退出。未回传到Host侧的日志直接在Device侧落盘（路径为/var/log/npu/slog）。

Device侧应用类日志回传到Host侧的延时时间可以通过环境变量 ASCEND_LOG_DEVICE_FLUSH_TIMEOUT进行设置。

环境变量取值范围为[0, 180000]，单位为ms，默认值为2000。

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

5.4.9 ASCEND_COREDUMP_SIGNAL

功能描述

设置trace处理的信号集。取值如下：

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

图5-1 jvm 与trace 信号捕获冲突时产生的coredump 堆栈

关闭信号注册后，如果业务发生coredump异常，trace不会生成栈信息文件，需要借助其他手段定位异常。

配置示例

export ASCEND_COREDUMP_SIGNAL=none

使用约束

无

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

5.5 故障信息收集

5.5.1 NPU_COLLECT_PATH

功能描述

在复现问题场景下，使用该环境变量指定故障信息（包括dump图、AI Core算子异常数据、算子编译信息等）的保存路径，可配置为绝对路径或相对路径（此处是相对执

行程序或命令的路径），执行用户需对该路径具有读、写、可执行权限，若路径不存在，系统会自动创建该路径中的目录。

注意，使用该环境变量需关注以下事项：

-  设置该环境变量，默认自动开启异常算子dump数据采集功能。

-  设置该环境变量之后转换模型，在编译om模型时会增加调试信息，导致om模型文件增大，若关注内存规划或内存资源有限时，则在调试完成后及时删除该环境变量。

-  设置该环境变量，仅收集L1 exception dump信息，不收集模型Dump信息、单算子Dump信息、溢出算子Dump信息、L0 exception dump信息。

L1 exception dump信息存放目录的优先级从高到低依次为： NPU_COLLECT_PATH -> ASCEND_WORK_PATH -> 默认路径（指执行程序的当前路径的extra-info目录）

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

– 使用ATC模型转换工具时，在--op_debug_config参数指定的配置文件中配置 oom，详细配置请参见《ATC工具使用指南》。

– 使用op_compiler算子编译工具时，在--op_debug_config参数指定的配置文件中配置oom，详细配置请参见《算子编译工具使用指南》。

– 使用Ascend Graph方式构图时，将op_debug_config配置为oom或将 OP_DEBUG_CONFIG配置为oom，详细配置请参见《Ascend Graph开发指南》。

– 基于TensorFlow的Python API开发的训练脚本迁移到昇腾AI处理器上执行训练时，将op_debug_config参数配置为oom，详细配置请参见《TensorFlow 1.15模型迁移指南》、《TensorFlow 2.6.5模型迁移指南》。

支持的型号

Atlas 200/300/500 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas 800I A2 推理产品

Atlas 200I/500 A2 推理产品

---

## 6 后续版本废弃环境变量

6 后续版本废弃环境变量

6.1 GE_USE_STATIC_MEMORY

6.2 ENABLE_ACLNN

6.1 GE_USE_STATIC_MEMORY

功能描述

网络运行时使用的内存分配方式，支持以下取值：

-  0：动态分配内存，即按照实际大小动态分配。

-  2：静态shape支持内存动态扩展。网络运行时，可以通过此取值实现同一session 中多张图之间的内存复用，即以最大图所需内存进行分配。例如，假设当前执行图所需内存超过前一张图的内存时，直接释放前一张图的内存，按照当前图所需内存重新分配。

-  3：动态shape支持内存动态扩展，解决内存动态分配时的碎片问题，降低动态 shape网络内存占用。

-  4：静态shape和动态shape同时支持内存动态扩展。

默认值是0。为兼容历史版本配置，配置为“1”的场景下，系统会按照“2”动态扩展内存的方式进行处理。

说明

-  该环境变量在后续版本会废弃。

-  针对训练与在线推理场景，多张图并发执行时，不支持配置为“2”和“4”。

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

Atlas A2 训练系列产品/Atlas 800I A2 推理产品
