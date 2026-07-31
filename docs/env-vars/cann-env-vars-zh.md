# CANN 9.1.0 Environment Variable Reference (ZH)

> Version: `CANN 9.1.0` | Sections: 13 | Source: CANN 9.1.0 Environment Variable Reference (ZH) (CANN 9.1.0, official PDF)

## Table of Contents

1. 1 环境变量列表
2. 2 安装配置相关
3. 3 图编译
4. 4 算子编译
5. 5 资源配置
6. 6 算子执行
7. 7 图执行
8. 8 AOE调优
9. 9 AMCT模型压缩
10. 10 性能数据采集
11. 11 日志
12. 12 故障信息收集
13. 13 后续版本废弃环境变量

---

## 1 环境变量列表

1 环境变量列表

本手册描述开发者基于CANN构建AI应用和业务过程中可使用的环境变量。

注意

环境变量支持通过命令、接口、配置等方式实现，包括export命令、putenv/getenv/setenv/unsetenv/clearenv函数、os.environ、os.getenv等。建议用户在应用进程拉起前设置环境变量，否则可能引起环境变量访问冲突，导致程序异常。

集合通信相关环境变量请参见《HCCL集合通信库》的“相关参考 > 环境变量参考”。

PyPTO相关环境变量请参见《PyPTO算子开发》。

安装配置相关

| 环境变量 | 简介 |
| --- | --- |
| ASCEND_CACHE_PATH | 若开发者期望编译运行过程中产生的文件落盘到归一路径，可通过此环境变量设置共享文件的存储路径，各组件编译运行过程中产生的可共享文件会存储到此环境变量定义的路径中。 |
| ASCEND_WORK_PATH | 若开发者期望编译运行过程中产生的文件落盘到归一路径，可通过此环境变量设置单机独享文件的存储路径， 各组件编译运行过程中产生的单机独享文件会存储到此环境变量定义的路径中。 |
| ASCEND_CUSTOM_OPP_PATH | 用户自定义算子包安装路径。开发者编译生成的自定义算子包需要安装到指定路径下时，需要配置该路径。 |
| CANN_KNOWLEDGE_BANK_PROCESS_NUM | 用于设置知识库管理模块查询知识库的进程数。 |

图编译

| 环境变量 | 简介 |
| --- | --- |
| DUMP_GE_GRAPH | 把整个流程中各个阶段的图描述信息打印到文件中，此环境变量控制dump图的内容多少。 |
| DUMP_GRAPH_LEVEL | 把整个图编译流程中各个阶段的图描述信息打印到文件中。 |
| DUMP_GRAPH_FORMAT | 控制需要生成的dump文件类型。 |
| DUMP_GRAPH_PATH | 指定DUMP图文件的保存路径，可配置为绝对路径或脚本执行目录的相对路径。 |
| OP_NO_REUSE_MEM | 计算图在昇腾平台编译的过程中默认采用内存复用形式，在问题定位场景中，如果开发者怀疑是内存复用错误导致计算结果异常，可通过此环境变量指定为某算子单独分配内存。 |
| ASCEND_ENGINE_PATH | 单算子JSON文件转换成离线模型场景，如果希望模型转换时只使用TBE算子（不查找AI CPU算子，找不到TBE算子则报错），则需要使用该环境变量。 |
| MAX_COMPILE_CORE_NUMBER | 此环境变量用于指定图编译时可用的CPU核数。 |
| MULTI_THREAD_COMPILE | 此环境变量用于控制模型转换时是否使用单线程编译。 |
| ENABLE_NETWORK_ANALYSIS_DEBUG | TensorFlow训练场景下，计算图编译失败时默认会终止训练流程，不会继续向Device下发剩余的图。若开发者希望图编译失败时，不终止训练流程，允许TF Adapter 持续向Device下发计算图，可通过设置该环境变量实现。 |

算子编译

| 环境变量 | 简介 |
| --- | --- |
| TE_PARALLEL_COMPILER | 网络模型较大时，可通过配置此环境变量开启算子的并行编译功能。 |
| ASCEND_MAX_OP_CACHE_SIZE | 启用算子编译缓存功能时，可通过此环境变量限制某个 AI处理器下缓存文件夹的磁盘空间的大小。 |
| ASCEND_REMAIN_CACHE_SIZE_RATIO | 启用算子编译缓存功能时，当编译缓存空间大小达到 ASCEND_MAX_OP_CACHE_SIZE而需要删除旧的kernel 文件时，系统需要保留缓存的空间大小比例，默认为 50，单位为百分比。 |
| IGNORE_INFER_ERROR | 算子入图时，跳过算子原型交付件校验的开关。交付件包括shape推导等算子入图适配函数的实现。 |

资源配置

| 环境变量 | 简介 |
| --- | --- |
| ASCEND_DEVICE_ID | 指定当前进程所用的AI处理器的逻辑ID。 |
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
| ASCEND_SLOG_PRINT_TO_STDOUT | 是否开启Host侧应用类日志打印。开启后，日志将不会保存在log文件中，而是将产生的日志直接打印显示。 |
| ASCEND_GLOBAL_LOG_LEVEL | 设置应用类日志的日志级别及各模块日志级别，仅支持调试日志。 |
| ASCEND_MODULE_LOG_LEVEL | 设置应用类日志的各模块日志级别，仅支持调试日志。 |
| ASCEND_GLOBAL_EVENT_ENABLE | 设置应用类日志是否开启Event日志。 |
| ASCEND_LOG_DEVICE_FLUSH_TIMEOUT | 指定Device侧应用类日志回传到Host侧的延时时间。 |
| ASCEND_HOST_LOG_FILE_NUM | Ascend EP场景下，设置应用类日志目录（plog和 device-id）下存储每个进程日志文件的数量。 |
| ASCEND_COREDUMP_SIGNAL | 设置trace处理的core dump信号量。 |
| ASCEND_LOG_SYNC_SAVE | 指定日志拥塞处理方式。 |
| ASCEND_TRACE_RECORD_NUM | 设置trace日志文件的老化规格，取值范围[10, 1000]。 |

故障信息收集

| 环境变量 | 简介 |
| --- | --- |
| NPU_COLLECT_PATH | 在复现问题场景下，使用该环境变量指定故障信息（包括dump图、AI Core算子异常数据、算子编译信息等） 的保存路径，可配置为绝对路径或相对路径（此处是相对执行程序或命令的路径），执行用户需对该路径具有读、写、可执行权限，若路径不存在，系统会自动创建该路径中的目录。 |
| ASCEND_DUMP_SCENE | 在复现问题场景时，使用该环境变量开启异常算子 Dump，导出异常算子的输入输出数据、workspace信息和Tiling信息。 |
| ASCEND_DUMP_PATH | 指定异常算子Dump信息的存储路径，可配置为绝对路径或执行程序的相对路径。指定的路径支持大小写字母 （a-z，A-Z）、数字（0-9）、下划线（_）、中划线 （-）、句点（.）、中文字符，执行用户需具有读、 写、执行权限，若路径不存在，系统会自动创建该路径中的目录。不指定路径时，异常算子Dump信息默认存放在应用程序的当前执行目录。 |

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

CANN_KNOWLEDGE_BANK_PROCESS_NUM

2.1 安装后自动配置环境变量

描述CANN软件安装完成后，系统通过“set_env.sh”脚本默认配置的程序编译、执行相关的基础环境变量，以及后续程序编译执行时，需要手工配置的与安装包相关的环境变量。

CANN软件安装完成后，默认会自动配置程序编译、执行所依赖的基础环境变量，但用户进程结束后相关环境变量自动失效，您也可以通过如下环境变量脚本一键式配置。

\# root用户安装时环境变量配置示例：
\# 安装Toolkit包时 source /usr/local/Ascend/cann/set_env.sh
\# 安装NNAL包的ATB加速库时 source /usr/local/Ascend/nnal/atb/set_env.sh
\# 安装NNAL包的SiP加速库时 source /usr/local/Ascend/nnal/asdsip/set_env.sh
\# 非root用户安装时环境变量配置示例：
\# 安装Toolkit包时 source ${HOME}/Ascend/cann/set_env.sh
\# 安装NNAL包的ATB加速库时 source ${HOME}/Ascend/nnal/atb/set_env.sh
\# 安装NNAL包的SiP加速库时 source ${HOME}/Ascend/nnal/asdsip/set_env.sh

用户也可以通过修改~/.bashrc文件方式设置永久环境变量，操作如下：

1. 以运行用户在任意目录下执行vi ~/.bashrc命令，打开.bashrc文件，在文件最后一行后面添加上述内容。

2. 执行:wq!命令保存文件并退出。

3. 执行source ~/.bashrc命令使其立即生效。

详细环境变量说明如下表所示。

表2-1 环境变量说明

- **开发套件包 （Toolkit）**
  - **环境变量名称**: PATH
  - **环境变量说明**: 可执行文件查找路径。
- **软件包**
  - **环境变量名称**: LD_LIBRARY_PATH
  - **环境变量说明**: 动态库的查找路径。
- **软件包**
  - **环境变量名称**: PYTHONPATH
  - **环境变量说明**: Python搜索路径。
- **软件包**
  - **环境变量名称**: ASCEND_OPP_PATH
  - **环境变量说明**: 算子库根目录。
- **软件包**
  - **环境变量名称**: ASCEND_AICPU_PATH
  - **环境变量说明**: AI CPU组件的安装路径。
- **软件包**
  - **环境变量名称**: TOOLCHAIN_HOME
  - **环境变量说明**: 工具链安装路径。
- **软件包**
  - **环境变量名称**: ASCEND_HOME_PATH
  - **环境变量说明**: 同ASCEND_TOOLKIT_HOME，代表Toolkit软件安装后文件存储路径。
- **软件包**
  - **环境变量名称**: ASCEND_TOOLKIT_HOME
  - **环境变量说明**: Toolkit软件包安装后文件存储路径。
- **软件包**
  - **环境变量名称**: CMAKE_PREFIX_PATH
  - **环境变量说明**: CMAKE的内置环境变量，用于指定CMake库配置文件路径，供 'fni d_package()'等命令检索。
- **神经网络加速库（NNAL） 中ATB加速库**
  - **环境变量名称**: ATB_HOME_PATH
  - **环境变量说明**: ATB软件包安装后文件存储路径。
- **软件包**
  - **环境变量名称**: LD_LIBRARY_PATH
  - **环境变量说明**: Linux系统中加载动态库时的搜寻路径列表。
- **软件包**
  - **环境变量名称**: PATH
  - **环境变量说明**: 将ATB软件包bin目录的路径添加到系统PATH环境变量中，推荐使用默认路径。
- **软件包**
  - **环境变量名称**: ATB_STREAM_SYNC_EVERY_KERNEL_ENABLE
  - **环境变量说明**: 用于问题定位，确定报错所在的 kernel。当变量配置为1时，每个 Kernel的Execute结束时就做流同步。
- **软件包**
  - **环境变量名称**: ATB_STREAM_SYNC_EVERY_RUNNER_ENABLE
  - **环境变量说明**: 用于问题定位，确定报错所在的 runner。当变量配置为1时，每个 Runner的Execute时就做流同步。
- **软件包**
  - **环境变量名称**: ATB_STREAM_SYNC_EVERY_OPERATION_ENABLE
  - **环境变量说明**: 用于问题定位，确定报错所在的 Operation。当变量配置为1时，每个Operation的Execute时就做同步。
- **软件包**
  - **环境变量名称**: ATB_OPSRUNNER_KERNEL_CACHE_LOCAL_COUNT ATB_OPSRUNNER_KERNEL_CACHE_GLOBAL_COUNT ATB_WORKSPACE_MEM_ALLOC_ALG_TYPE ATB_COMPARE_TILING_EVERY_KERNEL ATB_SHARE_MEMORY_NAME_SUFFIX ATB_MATMUL_SHUFFLE_K_ENABLE LCCL_DETERMINISTIC LCCL_PARALLEL
  - **环境变量说明**: 本地kernelCache的槽位数。; • 槽位数增加时：增加cache命中率，但降低检索效率。; • 槽位数减少时：提高检索效率，但降低cache命中率。 全局kernelCache的槽位数。; • 槽位数增加：增加cache命中率，但降低检索效率。; • 槽位数减少：提高检索效率， 但降低cache命中率。 workspace内存分配算法选择。根据环境变量配置不同，ATB会选择不同的算法去计算workspace大小与workspace分配，用户可通过选择不同算法自行测试workspace分配情况。 每个Kernel运行后，比较运行前和后的NPU上tiling内容是否变化， 一般用于检查是否发生tiling内存踩踏。 共享内存命名后缀，多用户同时使用通信算子时，需通过设置该值进行共享内存的区分。 Shuffle-K使能，矩阵乘的结果矩阵不同位置计算时的累加序一致/不一致。会影响matmul算子内部累加序。 LCCL确定性AllReduce（保序加） 是否开启。需注意，开启功能在 rankSize<=8时生效。 开启后会有如下影响：; • 影响部分通信算子性能。; • 影响lccl通信算子的累加序。 该功能和确定性计算无法同时开启，"LCCL_DETERMINISTIC"需要为0或者false。 多通信域并行功能使用结束后， LCCL_PARALLEL需要设置回 false，否则会导致基础场景性能下降。不支持在运行过程中修改。 该环境变量只支持allReduce多线程并发场景使用，仅支持Atlas A2 训练系列产品/Atlas A2 推理系列产品8卡且数据量小于100MB。
- **神经网络加速库（NNAL） 中SiP加速库**
  - **环境变量名称**: ASDSIP_HOME_PATH LD_LIBRARY_PATH
  - **环境变量说明**: SiP软件包安装后文件存储路径。 Linux系统中加载动态库时的搜索路径列表。

2.2 ASCEND_CACHE_PATH

功能描述

若开发者期望编译运行过程中产生的文件落盘到统一路径，可通过此环境变量设置共享文件的存储路径，各组件编译运行过程中产生的可共享文件会存储到此环境变量定义的路径中。

-  路径支持大小写字母（a-z，A-Z）、数字（0-9）、下划线（_）、中划线（-）、 句点（.）、中文字符。

-  需要确保指定的路径存在且有效，执行用户具有读、写、执行权限。

${ASCEND_CACHE_PATH}路径下的文件如下表所示。

表2-2 共享文件落盘路径汇总

| 落盘文件 | 文件内容 | 优先级说明 |
| --- | --- | --- |
| ${ASCEND_CACHE_P ATH}/aoe_data | AOE调优知识库文件。 支持多机共享。 | TUNE_BANK_PATH> ASCEND_CACHE_PATH> 默认知识库路径关于默认知识库路径的说明，请参见 TUNE_BANK_PATH中说明。 |

- **${ASCEND_CACHE_P ATH}/kernel_cache**
  - **文件内容**: 算子编译缓存文件。 支持单机多卡共享。
  - **优先级说明**: 以下场景提供了设置算子编译缓存文件存储路径的参数或接口，其优先级高于 ASCEND_CACHE_PATH环境变量，详细描述如下：; • 使用ATC工具进行离线模型编译的场景参数“--op_compiler_cache_dir” > ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data）; • 使用AscendCL接口构建或编译模型的场景 – 构图接口“aclgrphBuildInitialize”中参数“OP_COMPILER_CACHE_DIR”> ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data） – 构图接口“aclgrphBuildModel”中参数 “OP_COMPILER_CACHE_DIR”> ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data） – 应用编译接口“aclCompileOpt”中编译选项 “ACL_OP_COMPILER_CACHE_DIR” > ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data）; • TensorFlow网络训练或在线推理场景 TF Adapter配置参数 “op_compiler_cache_dir”> ASCEND_CACHE_PATH > 默认路径 （$HOME/atc_data）。 TF Adapter配置参数 “op_compiler_cache_dir”的详细说明可参见： – 《TensorFlow 1.15模型迁移》中的TF Adapter 1.x接口参考 > session配置 > session配置参数说明。 – 《TensorFlow 2.6.5模型迁移》中的TF Adapter 2.x接口参考 > npu.global_options > 配置参数说明。

配置示例

export ASCEND_CACHE_PATH=/repo/task001/cache

使用约束

-  共享存储需要支持Linux文件锁（如NFSv4、OceanStor Pacific 9950和OceanStor Pacific 9550 ），对于不支持Linux文件锁的存储（如NFSv3），建议存储到本地目录。

-  多服务器场景下，各机器上的AI处理器型号以及固件驱动与CANN软件版本需要保持一致。

支持的型号

Ascend 950PR/Ascend 950DT

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 训练系列产品

Atlas 推理系列产品

Atlas 200I/500 A2 推理产品

2.3 ASCEND_WORK_PATH

功能描述

若开发者期望编译运行过程中产生的文件落盘到归一路径，可通过此环境变量设置单机独享文件的存储路径，各组件编译运行过程中产生的单机独享文件会存储到此环境变量定义的路径中。

-  路径支持大小写字母（a-z，A-Z）、数字（0-9）、下划线（_）、中划线（-）、 句点（.）、中文字符。

-  若指定的路径存在且有效，请确保执行用户具有读、写、执行权限；若指定的路径不存在，软件会自动创建。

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
| ${ASCEND_WORK_PATH}/kernel_meta/ | 算子编译生成的调试相关的过程文件，包括但不限于算子.o（算子二进制文件）、.json（算子描述文件）、.cce等文件。 | 以下场景提供了设置算子编译生成的调试过程文件存储路径的参数或接口，其优先级高于ASCEND_WORK_PATH环境变量， 详细描述如下：; • 使用ATC工具进行离线模型编译的场景参数“--debug_dir” > ASCEND_WORK_PATH > 默认路径（./当前执行路径）; • 使用AscendCL接口构建或编译模型的场景 – 构图接口"aclgrphBuildInitialize"中参数“DEBUG_DIR” > ASCEND_WORK_PATH > 默认路径 （./当前执行路径） – 构图接口"aclgrphBuildModel"中参数“DEBUG_DIR” > ASCEND_WORK_PATH > 默认路径 （./当前执行路径） – 应用编译接口“aclCompileOpt”中参数ACL_DEBUG_DIR > ASCEND_WORK_PATH > 默认路径 （./当前执行路径）; • TensorFlow网络训练或在线推理场景 TF Adapter配置参数“debug_dir” > ASCEND_WORK_PATH > 默认路径（./当前执行路径）。 TF Adapter配置参数“debug_dir”的详细说明可参见： – 《TensorFlow 1.15模型迁移》中的 TF Adapter 1.x接口参考 > session 配置 > session配置参数说明。 – 《TensorFlow 2.6.5模型迁移》中的TF Adapter 2.x接口参考 > npu.global_options > 配置参数说明。 |
| ${ASCEND_WORK_PATH}/${pid}_${device_id}/ | 开启DUMP图描述信息打印的场景下（即配置环境变量 DUMP_GE_GRA PH的场景），会落盘相应的 DUMP图文件。 | 环境变量“DUMP_GRAPH_PATH” > ASCEND_WORK_PATH > 默认路径（./当前执行路径） |
| ${ASCEND_WORK_PATH}/extra-info/data-dump/ | exception dump 文件、异常算子编译信息。 | 环境变量“NPU_COLLECT_PATH” > ASCEND_WORK_PATH > 默认存储路径 （当前执行路径）。 |
| ${ASCEND_WORK_PATH}/tmp_weight_${pid}_${session_id} | 开启权重外置的场景下，此目录下存储Const、 Constant节点的权重文件。 不同场景下开启权重外置的方法不同，具体可参考对应场景的用户指南或开发指南。 | ASCEND_WORK_PATH > 默认路径（./当前执行路径） |
| ${ASCEND_WORK_PATH}/FE/${pid}/fusion_result.json | 除去 “fusion_switch.c fg”文件中已关闭的融合规则后，仍然在使用的融合规则。 | ASCEND_WORK_PATH > 默认路径（./当前执行路径） |
| ${ASCEND_WORK_PATH}/check_result.json | 模型预检结果文件。 使用ATC工具进行离线模型编译时，当atc命令中的--mode=0且模型解析失败时， 或者--mode=3仅做模型预检时， 通过该环境变量可指定预检结果文件的保存路径。 | 参数“--check_report”> ASCEND_WORK_PATH > 默认路径（./当前执行路径） |
| ${ASCEND_WORK_PATH}/printf/ | 算子Kernel数据 Dump的数据文件。 | ASCEND_DUMP_PATH > ASCEND_WORK_PATH > 默认路径（当前执行路径）。 |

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

Ascend 950PR/Ascend 950DT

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

Ascend 950PR/Ascend 950DT

Atlas 200I/500 A2 推理产品

2.5 CANN_KNOWLEDGE_BANK_PROCESS_NUM

功能描述

CANN_KNOWLEDGE_BANK_PROCESS_NUM用于设置知识库管理模块查询知识库的进程数。

取值范围[0, 8]。默认值8（即在算子编译阶段，默认会启动8个进程查询知识库）。

启动的进程数越多，消耗的host内存越多，编译越快。

启动的进程数越少，消耗的host内存越少，编译越慢。

当CANN_KNOWLEDGE_BANK_PROCESS_NUM=0时，表示不启动知识库管理模块， 不查询知识库。

配置示例

export CANN_KNOWLEDGE_BANK_PROCESS_NUM=5

使用约束

无

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Ascend 950PR/Ascend 950DT

Atlas 200I/500 A2 推理产品

---

## 3 图编译

3 图编译

ASCEND_ENGINE_PATH

ASCEND_GE_PY_PASS_PATH

DUMP_GE_GRAPH

DUMP_GRAPH_LEVEL

DUMP_GRAPH_FORMAT

DUMP_GRAPH_PATH

ENABLE_NETWORK_ANALYSIS_DEBUG

MAX_COMPILE_CORE_NUMBER

MULTI_THREAD_COMPILE

OP_NO_REUSE_MEM

3.1 ASCEND_ENGINE_PATH

功能描述

单算子JSON文件转换成离线模型场景，如果希望模型转换时只使用TBE算子（不查找 AI CPU算子，找不到TBE算子则报错），则需要使用该环境变量。

设置该环境变量后，如果用户想要执行其他操作，需要删除上述环境变量：执行unset ASCEND_ENGINE_PATH命令，使其失效。

配置示例

```
export ASCEND_ENGINE_PATH=${INSTALL_DIR}/lib64/plugin/opskernel/libfe.so:${INSTALL_DIR}/lib64/
plugin/opskernel/libge_local_engine.so:${INSTALL_DIR}/lib64/plugin/opskernel/librts_engine.so
```

其中${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。以root用户安装为例，安装后文件默认存储路径为：/usr/local/Ascend/cann。

使用约束

该环境变量仅适用于将算子json文件转换为离线om模型的场景。

支持的型号

全量芯片支持

3.2 ASCEND_GE_PY_PASS_PATH

功能描述

ASCEND_GE_PY_PASS_PATH是GE（Graph Engine）Python Pass系统的路径发现环境变量，用于告诉GE引擎去哪些路径加载用户编写的Python融合Pass插件。

该环境变量控制的是一个完整的“发现-注册-执行”链路：

1. GE编译阶段启动Pass加载流程时，C++侧检查ASCEND_GE_PY_PASS_PATH是否已设置且非空。

2. 若已设置，GE通过C++/Python bridge将该环境变量同步到Python侧。

3. Python侧按路径扫描并加载用户编写的Pass模块。

4. 模块加载过程中，用户通过@register_fusion_pass或@register_decompose_pass 等装饰器将Pass注册到Python注册表。

5. 注册信息回传到C++侧的PassRegistry，在后续编译阶段由GE Pass调度框架统一执行。

当前阶段，ASCEND_GE_PY_PASS_PATH是Python Pass发现的主路径（而非兜底机制），后续版本将补充entry_points(group="ge.passes.plugins")自动发现机制。

配置取值：

ASCEND_GE_PY_PASS_PATH=<path1>[:<path2>[:...]]

路径要求：多个路径之间以冒号（:）分隔；每个路径可以是.py文件或目录；路径建议使用绝对路径。

路径类型说明：

| 路径类型 | 扫描行为 |
| --- | --- |
| 单个.py 文件 | 直接作为Python模块加载 |
| 目录 | 遍历其中不以 _ 开头的.py文件作为模块加载；包含__init__.py的子目录作为Python包导入 |

配置示例

-  指向单个Python文件 export ASCEND_GE_PY_PASS_PATH=/path/to/my_pass.py

-  指向目录（目录下所有 .py文件和Python包都会被扫描） export ASCEND_GE_PY_PASS_PATH=/path/to/pass_dir/

-  支持多个路径，以冒号分隔 export ASCEND_GE_PY_PASS_PATH=/path/to/pass1.py:/path/to/pass_dir2/

扫描规则

-  目录扫描规则

当路径指向目录时，bootstrap模块按以下规则扫描：

a. 目录下以_开头的文件和子目录将被跳过，不参与扫描。

b. 非下划线开头的.py文件作为独立模块直接加载。

c. 包含__init__.py的子目录作为Python包通过importlib.import_module()导入。

d. 目录下的子目录按名称排序后依次扫描。

-  模块命名

每个通过文件路径加载的模块均分配唯一内部名称，格式为_ge_py_pass_{stem}_{hash}，避免与用户自定义模块名冲突。同一个文件路径不会被重复加载。

使用约束

-  必须在GE初始化之前设置该环境变量。GE在编译阶段首次加载Pass时读取该变量，运行过程中动态修改环境变量不会生效。

-  路径指向的.py 文件必须包含合法的Python代码，且应使用 @register_fusion_pass或@register_decompose_pass装饰器注册至少一个Pass。 未注册任何Pass的模块会被加载但不会产生效果。

-  路径指向的目录必须存在，否则会在Pass加载阶段抛出FileNotFoundError。

-  文件路径必须以.py为后缀，否则会抛出ValueError。

-  环境变量值为空或不设置时，GE将跳过Python Pass加载流程，不影响C++自定义 Pass的正常加载。

-  同一个文件路径只会被加载一次，重复出现在多个路径段中不会导致重复注册。

支持的型号

全量芯片支持

3.3 DUMP_GE_GRAPH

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

全量芯片支持

3.4 DUMP_GRAPH_LEVEL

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

-  如果开启了采集算子dump数据功能，可以参考《图开发》>“接口参考 > C++语言接口 > 图基础数据结构和接口 > options参数说明 > ge.exec.enableDump”参数，即使不配置DUMP_GRAPH_LEVEL环境变量，或者配置export DUMP_GRAPH_LEVEL="PreRunBegin|AfterInfershape"但不包括“Build”字符串，最终都会dump子图ge_proto_xxxx_Build.txt。

-  此环境变量需要配合DUMP_GE_GRAPH使用，即开启DUMP_GE_GRAPH的场景下，可通过DUMP_GRAPH_LEVEL控制生成的dump图信息。全量dump图信息请参见表3-1。

表3-1 dump 图详细信息说明

| 序号 | 子图名称 | 涉及组件 | 所处阶段描述 | 是否白名单 |
| --- | --- | --- | --- | --- |
| 1 | ge_proto_xxxx_GraphPre RunBegin.txt | G E | Graph编译前的图 | - |
| 2 | ge_proto_xxxx_AfterFlow GraphPartition.txt | G E | Flow切分后的图（flow切分是应用于DataFlow中的切分方式） | - |
| 3 | ge_proto_xxxx_AfterParal lelPartitioner.txt | G E | pipeline并行切分后的图（这里的 pipeline指后端推理场景的PP） | - |
| 4 | ge_proto_xxxx_PreRunBe gin.txt | G E | 原始图结构 | 白名单 |
| 5 | ge_proto_xxxx_RunCusto mPassBeforeInfershape.t xt | G E | 在InferShape之前用户自定义Pass 的出口图 | 白名单 |
| 6 | ge_proto_xxxx_PreRunAft erInitPreparation.txt | FE | 经历了图准备阶段所有初始化处理之后的图结构 | - |
| 7 | ge_proto_xxxx_PreRunAft erHandleSummaryOp.txt | G E | 对Summary节点做处理之后的图结构 | - |
| 8 | ge_proto_xxxx_PrepareAfterCheckAndUpdateInput .txt | G E | 校验并更新图输入数据处理之后的图结构 | - |
| 9 | ge_proto_xxxx_PrepareAfterGraphEquivalentTrans formation.txt | G E | 将For循环图结构同等替换成 While循环图结构处理之后的图结构 | - |
| 10 | ge_proto_xxxx_PrepareAf terProcessOutput.txt | G E | 对图数据进行相关处理之后的图结构 | - |
| 11 | ge_proto_xxxx_PrepareAfterOptimizeAfterGraphN ormalization.txt | G E | 图标准化后图优化操作出口图 | - |
| 12 | ge_proto_xxxx_PrepareAf terInsertAipp.txt | G E | 在配置了AIPP参数下，对图进行 AIPP相关处理之后的图结构 | - |
| 13 | ge_proto_xxxx_PrepareAfterProcessAippNodesDat aFormat.txt | G E | AIPP节点格式刷新出口图 | - |
| 14 | ge_proto_xxxx_PreRunAft erNormalizeGraph.txt | G E | 图标准化出口图 | 白名单 |
| 15 | ge_proto_xxxx_PreRunAft erOptimizeGraphInit.txt | G E | 图优化初始化出口图 | - |
| 16 | ge_proto_xxxx_OptimizeGraph_TagNoConstFoldin gAfter.txt | FE | 量化场景使用，FE会给算子打上不做常量折叠标签，GE在执行常量折叠时会判断此标签，如果存在，则不执行常量折叠 | - |
| 17 | ge_proto_xxxx_HcclAfter OptimizeGraphPrepare.tx t | H C CL | HCCL图准备阶段优化后的图 | - |
| 18 | ge_proto_xxxx_PreRunAfterOptimizeGraphPrepare.txt | G E | 经过各算子信息库原图准备处理 （OptimizeGraphPrepare接口调用）之后的图结构 | - |
| 19 | ge_proto_xxxx_PrepareAfterProcessBeforeInfersha pe.txt | G E | 对条件算子进行死边消除处理之后的图结构 | - |
| 20 | ge_proto_xxxx_AfterFirstI nferformat.txt | G E | 经过全图inferformat处理之后的图结构 | - |
| 21 | ge_proto_xxxx_AfterInfer shape.txt | G E | 经过全图infershape处理之后的图结构，会伴随常量折叠 | 白名单 |
| 22 | ge_proto_xxxx_PrepareAfterInferFormatAndShape.txt | G E | 经历完所有InferFormat与 InferShape处理之后的图结构，与上图间经历了第二次全图 InferFormat | - |
| 23 | ge_proto_xxxx_RunCusto mPass_AfterInferShape.t xt | G E | 在InferShape之后用户自定义Pass 的出口图 | 白名单 |
| 24 | ge_proto_xxxx_AfterSeco ndInferformat.txt | G E | 第二次格式推导之后的图 | - |
| 25 | ge_proto_xxxx_PrepareAf terCtrlFlowPreProcess.txt | G E | 对条件算子做预处理之后的图结构 | - |
| 26 | ge_proto_xxxx_PrepareAfterGetDynamicOutputSh ape.txt | G E | 动态档位下，对图输出做处理之后的图结构 | - |
| 27 | ge_proto_xxxx_PrepareAf terProcessAippStage2.txt | G E | 在AIPP模式下，对图输入节点做相关处理之后的图结构 | - |
| 28 | ge_proto_xxxx_PrepareAf terPrepareOptimize.txt | G E | 在图准备阶段，做相关优化处理之后的图结构 | - |
| 29 | ge_proto_xxxx_PreRunAft erPrepare.txt | G E | 目前和上张图相同，经历过所有图准备处理之后的图结构 | 白名单 |
| 30 | ge_proto_xxxx_OptimizeQuantGraph_FeGraphFus ionAfter.txt | FE | 图优化阶段的量化流程结束后的图结构 | - |
| 31 | ge_proto_xxxx_OptimizeOriginalGraph_FeGraphF usionAfter.txt | FE | 图融合流程结束后的图结构 | - |
| 32 | ge_proto_xxxx_OptimizeOriginalGraph_FeTopoSo rtingAfter.txt | FE | 图融合后进行拓扑排序，排查融合后是否成环的图结构 | - |
| 33 | ge_proto_xxxx_OptimizeOriginalGraph_DSAFeOp JudgeAfter.txt | FE | 经过动态shape分析后的格式 DataType和Format选择的图 | - |
| 34 | ge_proto_xxxx_HcclBeforeOptimizeOriginalGraph.txt | H C CL | HCCL原图优化之前的图 | - |
| 35 | ge_proto_xxxx_HcclAfter OptimizeOriginalGraph.t xt | H C CL | HCCL原图优化之后的图 | - |
| 36 | ge_proto_xxxx_RunCustomPassAfterBuiltinFusion Pass.txt | G E | 内部Pass之后用户自定义Pass的出口图 | 白名单 |
| 37 | ge_proto_xxxx_PreRunAfterOptimizeOriginalGraph .txt | G E | 经过各算子信息库原图优化处理 （OptimizeOriginalGraph接口调用）之后的图结构 | 白名单 |
| 38 | ge_proto_xxxx_PrepareAfterUpdateInputOutputBy UserOptions.txt | G E | 根据用户参数，对图输入输出做相关处理之后的图结构 | - |
| 39 | ge_proto_xxxx_PrepareAfterUpdateVariableForma ts.txt | G E | 对变量的Format进行相关处理之后的图结构 | - |
| 40 | ge_proto_xxxx_PreRunAfterPrepareRunningFormat Refiner.txt | G E | 与上图相同 | - |
| 41 | ge_proto_xxxx_BeforeOptimizeOriginalGraphJudge Insert.txt | FE | op_judge流程的入口图 | - |
| 42 | ge_proto_xxxx_OptimizeOriginalGraph_FeOpDtyp eJudgeAfter.txt | FE | 精度模式选择后的图 | - |
| 43 | ge_proto_xxxx_PreRunAfterRefineRunningPrecisio n.txt | G E | 精度选择之后的图 | - |
| 44 | ge_proto_xxxx_AfterPreci sionRefine.txt | G E | 精度选择之后经过转换算子融合生成的图 | - |
| 45 | ge_proto_xxxx_PreRunAfterAfterPrecisionRefni e.txt | G E | 精度选择之后经过转换算子融合，再经过自动融合生成的图如果未开启自动融合功能，该子图的内容会和 ge_proto_xxxx_AfterPrecisionRefi ne.txt子图内容一致 | - |
| 46 | ge_proto_xxxx_OptimizeOriginalGraph_FeOpFor matJudgeAfter.txt | FE | 格式选择后完整op_judge的图 | - |
| 47 | ge_proto_xxxx_OptimizeOriginalGraph_FeDistHe avyFormatAfter.txt | FE | 重型算子扩散后的图结构 | - |
| 48 | ge_proto_xxxx_OptimizeOriginalGraph_FeInsertTr ansNodeAfter.txt | FE | 插入转换算子后的图结构 | - |
| 49 | ge_proto_xxxx_PreRunAft erRefineRunningFormat.t xt | G E | 经过各算子信息库优化处理 （OptimizeOriginalGraphJudgeI nsert接口调用）之后的图结构 | - |
| 50 | ge_proto_xxxx_PreRunAfterSubexpressionMigratio n.txt | G E | 动态分档场景下公共子表达式提取之后的图结构 | - |
| 51 | ge_proto_xxxx_before_SameTransdataBreadthFusi onPass.txt | G E | SameTransdataBreadthFusionPa ss入口图 | - |
| 52 | ge_proto_xxxx_after_SameTransdataBreadthFusion Pass.txt | G E | SameTransdataBreadthFusionPa ss出口图 | - |
| 53 | ge_proto_xxxx_Optimize Stage1_1.txt | G E | 图优化1_1阶段处理之后的图结构 | - |
| 54 | ge_proto_xxxx_Optimize Stage1_2.txt | G E | 图优化1_2阶段处理之后的图结构 | - |
| 55 | ge_proto_xxxx_PreRunAft erOptimize1.txt | G E | 所有图优化1阶段处理之后的图结构 | - |
| 56 | ge_proto_xxxx_PreRunAft erOptimizeAfterStage1.tx t | G E | 经过各算子信息库优化处理 （OptimizeAfterStage1接口调用）之后的图结构 | 白名单 |
| 57 | ge_proto_xxxx_RunCustomPassAfterOriginGraphO ptimize.txt | G E | 在原图优化阶段后执行自定义 pass | 白名单 |
| 58 | ge_proto_xxxx_PreRunAft erInferShape2.txt | G E | 第二次InferShape处理之后的图结构 | - |
| 59 | ge_proto_xxxx_BeforeSta gePartition.txt | G E | Stage切分前的图 | - |
| 60 | ge_proto_xxxx_AfterStag ePartition.txt | G E | Stage切分后的图 | - |
| 61 | ge_proto_xxxx_AfterEngi nePlacer.txt | G E | 引擎选择完成后的图 | - |
| 62 | ge_proto_xxxx_Before_DS P.txt | G E | 动静模型拆分前的图 | - |
| 63 | ge_proto_xxxx_After_DSP.txt | G E | 动静模型拆分后的图 | - |
| 64 | ge_proto_xxxx_AfterDyna micShapePartition.txt | G E | 动态shape图拆分之后的图结构 | - |
| 65 | ge_proto_xxxx_MergedComputeGraphAfterComp ositeEnginePartition.txt | G E | 经历对立子图拆分与子图优化处理之后的合并图结构 | - |
| 66 | ge_proto_xxxx_partition0_rank0_inputNodeGraph_AtomicEnginePartitionin g.txt | G E | 原子引擎规则图拆分后，输入节点子图的图结构 | - |
| 67 | ge_proto_xxxx_partition0_rank1_new_sub_graph1_AtomicEnginePartitionin g.txt | G E | 原子引擎规则图拆分后，子图1的图结构 | - |
| 68 | ge_proto_xxxx_partition0_rank2_new_sub_graph110_AtomicEnginePartitio ning.txt | G E | 原子引擎规则图拆分后，子图110 的图结构 | - |
| 69 | ge_proto_xxxx_Optimize SubgraphPreProc.txt | G E | 子图优化预处理出口图 | - |
| 70 | ge_proto_xxxx_DNN_VM_RTS_OptimizeSubGraph Before.txt | R TS | - | - |
| 71 | ge_proto_xxxx_DNN_VM_RTS_OptimizeSubGraph After.txt | R TS | - | - |
| 72 | ge_proto_xxxx_AIcoreEngine_OptimizeSubGraphB efore.txt | FE | AI Core子图优化入口图 | - |
| 73 | ge_proto_xxxx_Optimize SubGraphBefore.txt | G E | 子图优化操作前的子图结构，每张子图都有一份，同名不同序号，总个数根据子图个数确定 | - |
| 74 | ge_proto_xxxx_Optimize SubGraphAfter.txt | G E | 子图优化操作后的子图结构，每张子图都有一份，同名不同序号，总个数根据子图个数确定 | - |
| 75 | ge_proto_xxxx_partition0_rank1_new_sub_graph1_lxfusion_input.txt | A O E(lxf us io n) | ATC场景和AOE baseline场景的 sgat输入图 | - |
| 76 | ge_proto_xxxx_partition0_rank1_new_sub_graph1_after_rebuild.txt | A O E(lxf us io n) | AOE sgat内部流程UB融合图 | - |
| 77 | ge_proto_xxxx_AIcoreEngine_OptimizeSubGraphAf ter.txt | FE | AI Core子图优化出口图 | - |
| 78 | ge_proto_xxxx_Optimize SubgraphPostProc.txt | G E | 子图优化后处理出口图 | - |
| 79 | ge_proto_xxxx_mergedCo mputeGraph.txt | G E | 图合并之后的图结构，与上图相同 | - |
| 80 | ge_proto_xxxx_MergedComputeGraphAfterAtomi cEnginePartition.txt | G E | 经历对立原子引擎拆分与子图优化处理之后的合并图结构 | - |
| 81 | ge_proto_xxxx_PreRunAft erOptimizeSubgraph.txt | G E | 子图优化处理之后的图结构 | 白名单 |
| 82 | ge_proto_xxxx_OptimizeWholeGraphaicpu_tf_opt imizer.txt | G E | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| 83 | ge_proto_xxxx_OptimizeWholeGraphaicpu_ascen d_optimizer.txt | G E | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| 84 | ge_proto_xxxx_OptimizeWholeGraphdvpp_graph_optimizer.txt | G E | 整图优化DVPP优化后出口图 | - |
| 85 | ge_proto_xxxx_OptimizeWholeGraphhccl_alltoall vc_fusion_optimizer.txt | H C CL | HCCL原图优化阶段融合优化后的图 | - |
| 86 | ge_proto_xxxx_OptimizeWholeGraphAIcoreEngin e.txt | G E | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| 87 | ge_proto_xxxx_Optimize WholeGraphDSAEngine.t xt | FE | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| 88 | ge_proto_xxxx_OptimizeWholeGraphhccl_graph_optimizer.txt | H C CL | HCCL原图优化阶段优化的图 | - |
| 89 | ge_proto_xxxx_OptimizeWholeGraphDNN_VM_RTS_GRAPH_OPTIMIZER_S TORE.txt | G E | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| 90 | ge_proto_xxxx_OptimizeWholeGraphDNN_VM_RTS_FFTS_PLUS_GRAPH_O PTIMIZER_STORE.txt | R TS | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| 91 | ge_proto_xxxx_OptimizeWholeGraphDNN_VM_H OST_CPU_OPTIMIZER.txt | G E | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| 92 | ge_proto_xxxx_OptimizeWholeGraphge_local_gra ph_optimizer.txt | G E | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| 93 | ge_proto_xxxx_Optimize WholeGraphffts_plus.txt | FE | 调用各引擎的原图优化接口后的图信息，OptimizeWholeGraph后为引擎名称 | - |
| 94 | ge_proto_xxxx_PreRunAft erOptimizeWholeGraph.t xt | G E | 经过各算子信息库优化处理 （OptimizeWholeGraph接口调用）之后的图结构 | - |
| 95 | ge_proto_xxxx_PreRunAft erOptimize2.txt | G E | 所有图优化2阶段处理之后的图结构 | - |
| 96 | ge_proto_xxxx_PreRunAfterOptimizeGraphBeforeB uild.txt | G E | 模型编译入口图 | 白名单 |
| 97 | ge_proto_xxxx_PreRunAft erOptimizeTensorMove.t xt | G E | 优化冗余TensorMove节点之后的图 | - |
| 98 | ge_proto_xxxx_BeforeHa ndleMemConflict.txt | G E | 处理内存冲突之前的图 | - |
| 99 | ge_proto_xxxx_AfterHan dleMemConflict.txt | G E | 处理内存冲突之后的图 | - |
| 10 0 | ge_proto_xxxx_BeforeHandleMemoryLayoutConfli ct.txt | G E | 解决内存排布冲突入口图 | - |
| 10 1 | ge_proto_xxxx_PreRunAft erMemConfilctProc.txt | G E | 解决内存读写冲突出口图 | - |
| 10 2 | ge_proto_xxxx_partition0_rank0_inputNodeGraph_SecondPartitioning.txt | G E | 二拆操作后，输入节点子图的图结构 | - |
| 10 3 | ge_proto_xxxx_partition0_rank1_new_sub_graph1_SecondPartitioning.txt | G E | 二拆操作后，子图1的图结构 | - |
| 10 4 | ge_proto_xxxx_partition0_rank2_new_sub_graph1 10_SecondPartitioning.tx t | G E | 二拆操作后，子图110的图结构 | - |
| 10 5 | ge_proto_xxxx_BeforeUnf oldSubgraphs.txt | G E | 动态shape图展开之前的图 | - |
| 10 6 | ge_proto_xxxx_AfterUnfo ldSubgraphs.txt | G E | 动态shape图展开之后的图 | - |
| 10 7 | ge_proto_xxxx_RunCustomPass_BeforeAssignLogi cStream{pass_name}.txt | G E | 用户自定义流分配Pass处理之前的图 | 白名单 |
| 10 8 | ge_proto_xxxx_RunCustomPass_AfterAssignLogicS tream{pass_name}.txt | G E | 用户自定义流分配Pass处理之后的图 | 白名单 |
| 10 9 | ge_proto_xxxx_AfterAssig nResource.txt | G E | 流分配、内存分配、GenTask之后的图 | - |
| 11 0 | ge_proto_xxxx_Build.txt | G E | 模型编译出口图 | 白名单 |
| 11 1 | ge_proto_xxxx_PreRunAft erBuild.txt | G E | 与上图相同 | - |
| 11 2 | ge_proto_xxxx_BeforeAtt rsCompress.txt | G E | 离线模型压缩前的图 | - |
| 11 3 | ge_proto_xxxx_AfterAttrs Compress.txt | G E | 离线模型压缩后的图 | - |
| 11 4 | ge_proto_xxxx_BeforeAtt rsDecompress.txt | G E | 离线模型解压前的图 | - |
| 11 5 | ge_proto_xxxx_AfterAttrs Decompress.txt | G E | 离线模型解压后的图 | - |
| 11 6 | ge_proto_xxxx_Compute GraphBeforeLowering.txt | G E | lowering前的计算图 | 白名单 |
| 11 7 | ge_proto_xxxx_Before_MultiStream_LoweringFirst LastEventSync.txt | G E | 多流插入Event之前的执行图 | - |
| 11 8 | ge_proto_xxxx_ExeGraph BeforeOptimize.txt | G E | 执行图优化前的执行图 | 白名单 |
| 11 9 | ge_proto_xxxx_AfterZero Copy.txt | G E | 零拷贝优化之后的执行图 | - |
| 12 0 | ge_proto_xxxx_AfterCEM.txt | G E | CEM优化之后的执行图 | - |
| 12 1 | ge_proto_xxxx_AfterCopy FlowLaunch.txt | G E | 随路拷贝优化后的执行图 | - |
| 12 2 | ge_proto_xxxx_TrustOutT ensorAfter.txt | G E | TrustOutTensor优化之后的执行图 | - |
| 12 3 | ge_proto_xxxx_AfterAicp uFuseHostInputs.txt | G E | AicpuFuseHostInputs优化之后的图 | - |
| 12 4 | ge_proto_xxxx_ExecuteGr aphAfterSplit.txt | G E | 动态shape最终的执行图 | 白名单 |

支持的型号

全量芯片支持

3.5 DUMP_GRAPH_FORMAT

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

-  如果开启了采集算子dump数据功能，可以参考《图开发》>“接口参考 > C++语言接口 > 图基础数据结构和接口 > options参数说明 > ge.exec.enableDump”参数，

即使DUMP_GRAPH_FORMAT环境变量取值不包括“ge_proto”，最终都会 dump子图ge_proto_xxxx_Build.txt。

readable 文件解析

```
●
如下为一个完整的ge_readable*.txt文件：
graph("MakeTransformerSubGraph"):
  %input_0 : [#users=1] = Node[type=Data] (attrs = {index: 0})
  %input_1 : [#users=1] = Node[type=Data] (attrs = {index: 1})
  %input_2 : [#users=1] = Node[type=Data] (attrs = {index: 2})
  %Const_0 : [#users=1] = Node[type=Const] (attrs = {value: [-1 7168]})
  %Reshape_1 : [#users=1] = Node[type=Reshape] (inputs = (x=%input_0, shape=%Const_0), attrs =
{axis: 0, num_axes: -1})
  %Cast_2 : [#users=1] = Node[type=Cast] (inputs = (x=%Reshape_1), attrs = {dst_type: 0})
  %Cast_3 : [#users=1] = Node[type=Cast] (inputs = (x=%input_1), attrs = {dst_type: 0})
  %Const_4 : [#users=1] = Node[type=Const] (attrs = {value: [1 0]})
  %Transpose_5 : [#users=1] = Node[type=Transpose] (inputs = (x=%Cast_3, perm=%Const_4))
  %MatMul_6 : [#users=1] = Node[type=MatMul] (inputs = (x1=%Cast_2, x2=%Transpose_5), attrs =
{transpose_x1: false, transpose_x2: false})
  %Sigmoid_7 : [#users=1] = Node[type=Sigmoid] (inputs = (x=%MatMul_6))
  %Const_8 : [#users=1] = Node[type=Const] (attrs = {value: [-1 256]})
  %Reshape_9 : [#users=1] = Node[type=Reshape] (inputs = (x=%Sigmoid_7, shape=%Const_8), attrs
= {axis: 0, num_axes: -1})
%Unsqueeze_10 : [#users=1] = Node[type=Unsqueeze] (inputs = (x=%input_2), attrs = {axes: {0}})
  %Cast_11 : [#users=1] = Node[type=Cast] (inputs = (x=%Unsqueeze_10), attrs = {dst_type: 0})
  %Add_12 : [#users=1] = Node[type=Add] (inputs = (x1=%Reshape_9, x2=%Cast_11))
  %Const_13 : [#users=1] = Node[type=Const] (attrs = {value: [2]})
  %TopKV2_14 : [#users=2] = Node[type=TopKV2] (inputs = (x=%Add_12, k=%Const_13), attrs =
{sorted: true, dim: -1, largest: true, indices_dtype: 3})
  %ret : [users=1] = get_element[node=%TopKV2_14](0)
  %ret_1 : [users=0] = get_element[node=%TopKV2_14](1)
  %Const_15 : [#users=1] = Node[type=Const] (attrs = {value: [-1]})
  %ReduceSum_16 : [#users=1] = Node[type=ReduceSum] (inputs = (x=%ret, axes=%Const_15), attrs
= {keep_dims: false, noop_with_empty_axes: true})
  %Const_17 : [#users=1] = Node[type=Const] (attrs = {value: [4]})
  %TopKV2_18 : [#users=2] = Node[type=TopKV2] (inputs = (x=%ReduceSum_16, k=%Const_17), attrs
= {sorted: false, dim: -1, largest: true, indices_dtype: 3})
  %ret_2 : [users=0] = get_element[node=%TopKV2_18](0)
  %ret_3 : [users=1] = get_element[node=%TopKV2_18](1)
  %Cast_19 : [#users=1] = Node[type=Cast] (inputs = (x=%ret_3), attrs = {dst_type: 9})
  %ZerosLike_20 : [#users=1] = Node[type=ZerosLike] (inputs = (x=%ReduceSum_16))
  %Shape_21 : [#users=1] = Node[type=Shape] (inputs = (x=%Cast_19), attrs = {dtype: 3})
  %Const_22 : [#users=1] = Node[type=Const] (attrs = {value: [1.000000]})
  %Cast_23 : [#users=1] = Node[type=Cast] (inputs = (x=%Const_22), attrs = {dst_type: 0})
  %Fill_24 : [#users=1] = Node[type=Fill] (inputs = (dims=%Shape_21, value=%Cast_23))
  %ScatterElements_25 : [#users=1] = Node[type=ScatterElements] (inputs = (data=%ZerosLike_20,
indices=%Cast_19, updates=%Fill_24), attrs = {axis: 0, reduction: "none"})
  %Unsqueeze_26 : [#users=1] = Node[type=Unsqueeze] (inputs = (x=%ScatterElements_25), attrs =
{axes: {-1}})
  %Const_27 : [#users=1] = Node[type=Const] (attrs = {value: [256 256]})
  %BroadcastTo_28 : [#users=1] = Node[type=BroadcastTo] (inputs = (x=%Unsqueeze_26, shape=
%Const_27))
  %Identity_29 : [#users=1] = Node[type=Identity] (inputs = (x=%BroadcastTo_28))
  %Const_30 : [#users=1] = Node[type=Const] (attrs = {value: [256 256]})
  %Reshape_31 : [#users=1] = Node[type=Reshape] (inputs = (x=%Identity_29, shape=%Const_30),
attrs = {axis: 0, num_axes: -1})
  %Cast_32 : [#users=1] = Node[type=Cast] (inputs = (x=%Reshape_31), attrs = {dst_type: 12})
  %LogicalNot_33 : [#users=1] = Node[type=LogicalNot] (inputs = (x=%Cast_32))
  %Const_34 : [#users=1] = Node[type=Const] (attrs = {value: [0.000000]})
  %MaskedFill_35 : [#users=1] = Node[type=MaskedFill] (inputs = (x=%Add_12, mask=
%LogicalNot_33, value=%Const_34))
  %Const_36 : [#users=1] = Node[type=Const] (attrs = {value: [4]})
  %TopKV2_37 : [#users=2] = Node[type=TopKV2] (inputs = (x=%MaskedFill_35, k=%Const_36), attrs
= {sorted: false, dim: -1, largest: true, indices_dtype: 3})
  %ret_4 : [users=0] = get_element[node=%TopKV2_37](0)
  %ret_5 : [users=1] = get_element[node=%TopKV2_37](1)
  %Cast_38 : [#users=1] = Node[type=Cast] (inputs = (x=%ret_5), attrs = {dst_type: 9})
  %GatherElements_39 : [#users=1] = Node[type=GatherElements] (inputs = (x=%Sigmoid_7, index=
%Cast_38), attrs = {dim: 1})
  %Const_40 : [#users=1] = Node[type=Const] (attrs = {value: [0.000001]})
  %RealDiv_41 : [#users=1] = Node[type=RealDiv] (inputs = (x1=%GatherElements_39, x2=
%Const_40))
  %Const_42 : [#users=1] = Node[type=Const] (attrs = {value: [2.500000]})
  %Mul_43 : [#users=1] = Node[type=Mul] (inputs = (x1=%RealDiv_41, x2=%Const_42))
  %Cast_44 : [#users=1] = Node[type=Cast] (inputs = (x=%Mul_43), attrs = {dst_type: 0})
return (output_0=%Cast_38, output_1=%Cast_44)
●
如下为一个包含子图的文件：
graph("TransformerBlockSubgraph"):
  %input_0 : [#users=1] = Node[type=Data] (attrs = {index: 0})
  %pred_1 : [#users=1] = Node[type=Data] (attrs = {index: 1})
  %If_0 : [#users=1] = Node[type=If] (inputs = (cond=%pred_1, input_0=%input_0), attrs =
{then_branch: %If_then, else_branch: %If_else})
  %Const_1 : [#users=1] = Node[type=Const] (attrs = {value: [0]})
  %Const_2 : [#users=1] = Node[type=Const] (attrs = {value: [4]})
  %Const_3 : [#users=1] = Node[type=Const] (attrs = {value: [1]})
  %For_6 : [#users=2] = Node[type=For] (inputs = (start=%Const_1, limit=%Const_2, delta=%Const_3,
input_1=%If_0), attrs = {body: %For_body})
  %ret : [users=1] = get_element[node=%For_6](0)
  %ret_1 : [users=1] = get_element[node=%For_6](1)
return (output_0=%ret, output_1=%ret_1)
graph("If_then"):
  %input_0 : [#users=1] = Node[type=Data] (attrs = {index: 0})
  %Const_0 : [#users=1] = Node[type=Const] (attrs = {value: [0.900000]})
  %Mul_1 : [#users=1] = Node[type=Mul] (inputs = (x1=%input_0, x2=%Const_0))
  return (%Mul_1)
graph("If_else"):
  %input_0 : [#users=1] = Node[type=Data] (attrs = {index: 0})
  %Identity_0 : [#users=1] = Node[type=Identity] (inputs = (x=%input_0))
  return (%Identity_0)
graph("For_body"):
  %iter : [#users=1] = Node[type=Data] (attrs = {index: 0})
  %hidden : [#users=1] = Node[type=Data] (attrs = {index: 1})
  %Const_0 : [#users=1] = Node[type=Const] (attrs = {value: [1]})
  %Add_0 : [#users=1] = Node[type=Add] (inputs = (x1=%iter, x2=%Const_0))
  %Const_1 : [#users=1] = Node[type=Const] (attrs = {value: [0.500000]})
  %Mul_1 : [#users=1] = Node[type=Mul] (inputs = (x1=%hidden, x2=%Const_1))
  %Add_2 : [#users=1] = Node[type=Add] (inputs = (x1=%hidden, x2=%Mul_1))
return (output_0=%Add_0, output_1=%Add_2)
```

字段解释如下：

-  图名称：graph("<图名称>")。

-  节点实例：%<节点实例名称> : [#users=<出度>] = Node[type=<节点类型>] (inputs = (<输入名称1>=%<输入实例1>, ...), attrs = {<属性名称1>: <属性值 1>, ...})。

– <节点实例名称>：节点实例名称。

– #users=<出度> ：节点输出个数。

– Node[type=<节点类型>]：节点对应的算子类型，例如MatMul节点显示为 Node[type=MatMul]。

– inputs = (<输入名称1>=%<输入实例1>, ...)：节点输入以“参数名=实例名” 形式展示；参数名解析异常时，回退为_input_N序列。当节点无输入时该字段缺省。

动态输入：对动态输入参数使用输入名称_#cnt形式编号（输入名称_0, 输入名称_1, ...）。

– attrs = {<属性名称1>: <属性值1>, ...}：节点属性集合，包含子图属性项与普通属性项，当属性为空时该字段缺省。

-  多输出节点的输出引用：%ret/ret_#cnt : [#users=<消费者个数>] = get_element[node=%<节点实例名称>](<输出index>)。

– %ret/ret_#cnt：多输出节点的每一路输出统一使用ret命名ret, ret_1, ret_2, ...。

– [#users=<消费者个数>]：该输出的消费者数量。

– get_element[node=%<节点实例名称>](<输出index>)：以get_element表示 “从多输出节点提取第 <输出index> 路输出”。

-  图输出：return (<输出列表>)

-  表示图的输出，对应NetOutput节点的输入。

– 单输出：return (%<输出实例>)。

– 多输出：return (output_0=%<输出实例0>, output_1=%<输出实例1>, ...)。 输出使用output_#cnt形式编号（output_0, output_1, ...）。

-  子图表示：包含子图的节点按以下规则表示：

– 子图声明：在父节点的attrs中声明：attrs = {<子图属性名称>: %<子图实例名>, ... }；子图属性名称解析异常时，回退为_graph_N序列。

– 输入对应关系：父节点的输入input_#cnt（或args_#cnt）对应子图中index 属性值为cnt的Data节点。例如：父节点的input_0 →子图的Data(attrs = {index: 0})。

– 输出对应关系：
-  单输出：子图返回值直接作为父节点输出。
-  多输出：子图的输出output_#cnt对应父节点的第cnt路输出，父节点通过get_element[node=%<父节点>](cnt)提取对应输出。

– 子图展示位置：子图内容在父图主体输出结束后单独展示；每个子图以 graph("<子图实例名>"):开始。

支持的型号

全量芯片支持

3.6 DUMP_GRAPH_PATH

功能描述

指定DUMP图文件的保存路径，可配置为绝对路径或脚本执行目录的相对路径。

指定的路径支持大小写字母（a-z，A-Z）、数字（0-9）、下划线（_）、中划线 （-）、句点（.）、中文字符，执行用户需具有读、写、执行权限。

-  如果指定的路径不存在，则会自动创建相应目录。

-  如果指定的路径执行用户权限不足，则会在当前执行目录下生成DUMP图文件。

说明

1. 设置“DUMP_GRAPH_PATH”环境变量的场景下，程序会在指定路径下创建“pid_${pid}_deviceid_${deviceid}”子文件夹，存储DUMP图文件。其中${pid}为进程ID，${deviceid}为设备ID。

2. 若不设置“DUMP_GRAPH_PATH”环境变量，DUMP图文件直接存储在当前脚本执行路径，不会创建“pid_${pid}_deviceid_${deviceid}”子文件夹。

DUMP图文件存储路径优先级为：

环境变量“12.3 ASCEND_DUMP_PATH” > 环境变量“DUMP_GRAPH_PATH” > 环境变量“ASCEND_WORK_PATH” > 默认存储路径（当前脚本执行路径）。

配置示例

export DUMP_GRAPH_PATH=/home/dumpgraph

则DUMP图文件存储在/home/dumpgraph/pid_${pid}_deviceid_${deviceid}路径下， 例如/home/dumpgraph/pid_53343_deviceid_0。

使用约束

此环境变量需要配合DUMP_GE_GRAPH使用，即开启DUMP_GE_GRAPH的场景下， 可通过DUMP_GRAPH_PATH指定DUMP图文件的存储路径。

支持的型号

全量芯片支持

3.7 ENABLE_NETWORK_ANALYSIS_DEBUG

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

Ascend 950PR/Ascend 950DT

3.8 MAX_COMPILE_CORE_NUMBER

功能描述

此环境变量用于指定图编译时可用的CPU核数。

该环境变量需要配置为整数，表示图编译时开启多线程，多线程数量与配置的CPU核数相同。

取值范围：1~CPU核数，默认为1，不开启多线程；取值小于等于0时，按照默认值1处理。

建议此环境变量取值不超过当前环境的CPU核数，否则会造成性能劣化。

配置示例

export MAX_COMPILE_CORE_NUMBER=5

支持的型号

全量芯片支持

3.9 MULTI_THREAD_COMPILE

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

全量芯片支持

3.10 OP_NO_REUSE_MEM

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

全量芯片支持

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

最大不超过CPU核数*80%/AI处理器个数，取值范围1~32，默认值是8。

支持的型号

全量芯片支持

4.2 ASCEND_MAX_OP_CACHE_SIZE

功能描述

启用算子编译缓存功能时，可通过此环境变量限制某个AI处理器下缓存文件夹的磁盘空间的大小。默认为500，单位为MB。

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

-  PyTorch框架场景下，可通过环境变量“ACL_OP_COMPILER_CACHE_DIR”设置，关于“ACL_OP_COMPILER_CACHE_DIR”的介绍可参见《TorchNPU环境变量》。

-  TensorFlow框架场景下，可通过配置参数“op_compiler_cache_dir”设置。

TF Adapter配置参数“op_compiler_cache_dir”的详细说明可参见：

– 《TensorFlow 1.15模型迁移》中的TF Adapter 1.x接口参考 > session配置 > session配置参数说明。

– 《TensorFlow 2.6.5模型迁移》中的TF Adapter 2.x接口参考 > npu.global_options > 配置参数说明。

说明

以上列举场景仅为示例，若无法覆盖您所使用的场景，请查看对应场景的用户手册。

在“op_cache.ini”文件中，添加如下信息：

```
#配置文件格式，必须包含，自动生成的文件中默认包括如下信息，手动创建时，需要填写
[op_compiler_cache]
#限制某个AI处理器下缓存文件的磁盘空间的大小，整数，单位为MB
max_op_cache_size=500
#当磁盘空间不足时，设置需要保留的缓存文件比例，取值范围：[1,100]，单位为百分比；例如80表示磁盘空间
不足时，会保留80%的缓存空间中的文件，其余删除
remain_cache_size_ratio=80
```

支持的型号

全量芯片支持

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

-  PyTorch框架场景下，可通过环境变量“ACL_OP_COMPILER_CACHE_DIR”设置，关于“ACL_OP_COMPILER_CACHE_DIR”的介绍可参见《TorchNPU环境变量》。

-  TensorFlow框架场景下，可通过配置参数“op_compiler_cache_dir”设置。

TF Adapter配置参数“op_compiler_cache_dir”的详细说明可参见：

– 《TensorFlow 1.15模型迁移》中的TF Adapter 1.x接口参考 > session配置 > session配置参数说明。

– 《TensorFlow 2.6.5模型迁移》中的TF Adapter 2.x接口参考 > npu.global_options > 配置参数说明。

说明

以上列举场景仅为示例，若无法覆盖您所使用的场景，请查看对应场景的用户手册。

在“op_cache.ini”文件中，添加如下信息：

```
#配置文件格式，必须包含，自动生成的文件中默认包括如下信息，手动创建时，需要填写
[op_compiler_cache]
#限制某个AI处理器下缓存文件的磁盘空间的大小，整数，单位为MB
max_op_cache_size=500
#当磁盘空间不足时，设置需要保留的缓存文件比例，取值范围：[1,100]，单位为百分比；例如80表示磁盘空间
不足时，会保留80%的缓存空间中的文件，其余删除
remain_cache_size_ratio=80
```

支持的型号

全量芯片支持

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

如果自定义算子入图交付件缺失（比如缺少InferDataType实现），有可能导致编译失败或者精度问题，建议参考《Ascend C算子开发》手册的“编程指南 > 附录 > 算子入图（GE图）开发”章节进行补齐。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Ascend 950PR/Ascend 950DT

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

指定当前进程所用的AI处理器的逻辑ID。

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

Ascend 950PR/Ascend 950DT

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 200I/500 A2 推理产品

Atlas 推理系列产品

Atlas 训练系列产品

5.2 ASCEND_RT_VISIBLE_DEVICES

功能描述

指定哪些Device对当前进程可见，支持一次指定一个或多个Device ID。通过该环境变量，可实现不修改应用程序即可调整所用Device的功能。

其中Device ID为AI处理器的逻辑ID，例如可用Device数量为8，Device ID分别为：0、 1、2、3、4、5、6、7，使用场景说明如下：

-  设置“export ASCEND_RT_VISIBLE_DEVICES=1”，则表示当前进程仅可使用 Device ID为1的Device，获取到的Device数量为1，此时Device的索引值为0，后续在指定Device计算设备时，需使用该索引值。

-  设置“export ASCEND_RT_VISIBLE_DEVICES=1,2,3”，则表示当前进程仅可使用 Device ID为1、2、3的三个Device，获取到的Device数量为3，此时各Device的索引值分别为0、1、2，后续在指定Device计算设备时，需使用该索引值。

多个Device ID之间以英文逗号分隔，不能包含其它字符或无效的Device ID，若包含其它字符或无效的Device ID，则只读取其它字符或无效Device ID之前的Device ID。例如，若设置“export ASCEND_RT_VISIBLE_DEVICES=1, 2,3”环境变量设置命令中，2前面有一个空格，则这时只读取空格之前的Device ID，也就是1；若设置“export ASCEND_RT_VISIBLE_DEVICES=1,3,8”环境变量设置命令中，8是无效的Device ID，则这时只读取8之前的Device ID，也就是1和3。

须知

- 该环境变量为试用环境变量，后续版本可能存在变更，不支持应用于生产环境。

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

Ascend 950PR/Ascend 950DT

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

-  1：是，表示允许算子搬移数据可以不经过L2 Cache，具体是否经过L2 Cache， 由算子Kernel代码中的逻辑决定。默认值为1。

配置为1后，部分算子性能可得到提升，但可能存在AI Core Error风险。

须知

本环境变量为试验特性，后续版本可能会存在变更，不支持应用于生产环境。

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

异构资源描述信息文件是JSON文件，包含单节点以及集群的描述信息，配置示例以及字段含义可参见《DataFlow开发》手册中的“附录 > numa_config.json配置”章节。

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

单位：个，取值范围：[0,10000000]，默认值为10000。当取值为0时，表示不开启算子信息缓存功能。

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

Ascend 950PR/Ascend 950DT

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

换言之，若PyTorch图模式（TorchAir）的config开启了单流执行，同时开启了多流执行的环境变量，以前者为准，图模式配置示例如下：

config.ge_config.enable_single_stream = True

支持的型号

全量芯片支持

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
import os
import psutil
import torch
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

Ascend 950PR/Ascend 950DT

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 推理系列产品

Atlas 训练系列产品

---

## 8 AOE调优

8 AOE 调优

场景说明

TUNE_BANK_PATH

REPEAT_TUNE

AOE_MODE

8.1 场景说明

本节描述推理与训练场景下，使用AOE工具进行性能调优时，AOE调优工具提供的可用环境变量。另外，调优过程中，您也可以使用编译或执行相关的环境变量。

8.2 TUNE_BANK_PATH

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

8.3 REPEAT_TUNE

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

8.4 AOE_MODE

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

## 9 AMCT模型压缩

9 AMCT 模型压缩

场景说明

AMCT_LOG_FILE_LEVEL

AMCT_LOG_LEVEL

AMCT_LOG_DUMP

9.1 场景说明

本节描述使用AMCT工具进行模型压缩时，AMCT工具提供的可用环境变量。

9.2 AMCT_LOG_FILE_LEVEL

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

全量芯片支持

9.3 AMCT_LOG_LEVEL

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

全量芯片支持

9.4 AMCT_LOG_DUMP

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

Ascend 950PR/Ascend 950DT

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas 200I/500 A2 推理产品

Atlas 训练系列产品

Atlas 推理系列产品

---

## 10 性能数据采集

10 性能数据采集

场景说明

PROFILING_MODE

PROFILING_OPTIONS

10.1 场景说明

Profiling性能分析工具可在推理或训练任务执行过程中进行性能数据的采集，辅助定位系统的软、硬件性能瓶颈，提高性能分析的效率。

本节描述Profiling性能分析工具提供的相关环境变量。

10.2 PROFILING_MODE

功能描述

是否开启Profiling采集功能。

-  true：开启Profiling功能，从PROFILING_OPTIONS读取Profiling的采集选项。

-  false或者不配置：关闭Profiling功能。

-  dynamic：动态采集性能数据时（attach方式），需在训练任务执行前配置该参数。

配置示例

export PROFILING_MODE=true

使用约束

-  此环境变量仅适用于TensorFlow训练和在线推理场景。

-  通过AscendCL接口或者TF Adapter接口参数“profiling_mode”开启Profiling功能的优先级高于该环境变量优先级（PROFILING_MODE=dynamic时除外）。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Ascend 950PR/Ascend 950DT

10.3 PROFILING_OPTIONS

功能描述

训练或在线推理场景下，开发者可通过PROFILING_OPTIONS环境变量配置Profiling配置选项。

-  output：Profiling采集结果文件保存路径。支持配置绝对路径或相对路径（相对执行命令行时的当前路径）。路径中不能包含特殊字符："\n"、"\f"、"\r"、 "\b"、"\t"、"\v"、"\u007F"。

– 绝对路径配置以“/”开头，例如：/home/output。

– 相对路径配置直接以目录名开始，例如：output。

– 该参数优先级高于ASCEND_WORK_PATH。

– 该路径无需用户提前创建，采集过程中会自动创建。

-  storage_limit：指定落盘目录允许存放的最大文件容量。当Profiling数据文件在磁盘中即将占满本参数设置的最大存储空间或剩余磁盘总空间即将被占满时（总空间剩余<=20MB），则将磁盘内最早的文件进行老化删除处理。

范围[200, 4294967295]，单位为MB，设置该参数时必须带单位，例如200MB。

未配置本参数时，采集前，如果磁盘可用空间小于20MB时，则不落盘数据。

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

Ascend 950PR/Ascend 950DT：不支持该参数。

说明

支持自定义需要采集的寄存器，例如： "aic_metrics":"Custom:0x49,0x8,0x15,0x1b,0x64,0x10"。

-  Custom字段表示自定义类型，配置为具体的寄存器值，范围[0x1, 0x6E]。

-  配置的寄存器数最多不能超过8个，寄存器通过“,”区分开。

-  寄存器的值支持十六进制或十进制。

-  l2：控制L2 Cache和TLB页表缓存命中率的开关，可选on或off，默认为off。

若在aclgraph场景执行模型阶段开启profiling，则该采集项无法生效。

– Atlas 推理系列产品：支持采集L2 Cache的命中率

– Atlas 训练系列产品：支持采集L2 Cache的命中率

– Atlas A2 训练系列产品/Atlas A2 推理系列产品：支持采集L2 Cache和TLB页表缓存的命中率；分析AI Core命中L2次数推荐使用aic-metrics=L2Cache。

– Atlas A3 训练系列产品/Atlas A3 推理系列产品：支持采集L2 Cache和TLB页表缓存的命中率；分析AI Core命中L2次数推荐使用aic-metrics=L2Cache。

– Ascend 950PR/Ascend 950DT：支持采集L2 Cache和TLB页表缓存的命中率；分析AI Core命中L2次数推荐使用aic-metrics=L2Cache。

-  msproftx：控制msproftx用户和上层框架程序输出性能数据的开关，可选on或 off，默认值为off。

需要先在应用程序脚本中添加如下mstx API或msproftx API，推荐使用mstx API。

-  runtime_api：控制runtime API性能数据采集开关，可选on或off，默认为off。可采集runtime API性能数据，包括Host与Device之间、Device间的同步异步内存复制时延等。

-  sys_hardware_mem_freq：片上内存、QoS传输带宽、LLC三级缓存带宽、加速器带宽、SoC传输带宽、组件内存占用等的采集开关。不同产品的采集内容略有差异，请以实际结果为准。范围[1,100]，单位Hz。

Ascend 950PR/Ascend 950DT，Qos和SoC支持的采集频率最大支持配置10000， 其他采集项支持的最大采集频率仍为100，若配置超出范围，其他采集项则按照最大采集频率100进行采集。

已知在安装有glibc<2.34的环境上采集memory数据，可能触发glibc的一个已知 Bug 19329，通过升级环境的glibc版本可解决此问题。

对于以下型号，采集任务结束后，不建议用户增大采集频率，否则可能导致SoC传输带宽数据丢失。

Atlas 200I/500 A2 推理产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

-  llc_profiling：LLC Profiling采集事件，可以设置为：

– read：读事件，三级缓存读速率，默认为read。

– write：写事件，三级缓存写速率。

-  sys_io_sampling_freq：NIC、ROCE、UB带宽数据采集频率。范围[1,100]，单位 Hz。

Atlas 推理系列产品：不支持该参数。

Atlas A2 训练系列产品/Atlas A2 推理系列产品：支持采集NIC、ROCE

Atlas A3 训练系列产品/Atlas A3 推理系列产品：支持采集NIC、ROCE

Ascend 950PR/Ascend 950DT：支持采集UB带宽数据

-  sys_interconnection_freq：集合通信带宽数据（HCCS）、集合通信硬件加速单元 （CCU）带宽数据、SIO数据、PCIe数据、UB带宽数据采集频率以及片间传输带宽信息采集频率。范围[1,50]，单位Hz。

– Atlas 训练系列产品：支持采集HCCS、PCIe数据。

– Atlas A2 训练系列产品/Atlas A2 推理系列产品：支持采集HCCS、PCIe数据、片间传输带宽信息。

– Atlas A3 训练系列产品/Atlas A3 推理系列产品：支持采集HCCS、PCIe数据、片间传输带宽信息、SIO数据。

– Ascend 950PR/Ascend 950DT：支持采集PCIe数据、片间传输带宽信息、 CCU带宽数据、SIO数据、UB带宽数据。

-  dvpp_freq：DVPP采集频率。范围[1,100]，单位Hz。

-  instr_profiling：AI Core和AI Vector的带宽和延时采集开关。取值on/off，默认为 off。

– Atlas 训练系列产品：不支持该功能。

– Atlas A2 训练系列产品/Atlas A2 推理系列产品：不支持该开关，通过 instr_profiling_freq控制该功能。

– Atlas A3 训练系列产品/Atlas A3 推理系列产品：不支持该开关，通过 instr_profiling_freq控制该功能。

– Ascend 950PR/Ascend 950DT：支持，但可能会因最后一段指令的统计时间超长导致统计不准确，建议使用msprof op方式采集。

-  instr_profiling_freq：AI Core和AI Vector的带宽和延时采集开关，配置了采集频率即开启相关采集能力。范围[300,30000]，单位Hz。

– Atlas 训练系列产品：不支持该功能。

– Atlas A2 训练系列产品/Atlas A2 推理系列产品：支持，但 instr_profiling_freq与training_trace、task_trace、hccl、aicpu、fp_point、 bp_point、aic_metrics、l2、task_time、runtime_api互斥，无法同时执行。

– Atlas A3 训练系列产品/Atlas A3 推理系列产品：支持，但 instr_profiling_freq与training_trace、task_trace、hccl、aicpu、fp_point、 bp_point、aic_metrics、l2、task_time、runtime_api互斥，无法同时执行。

– Ascend 950PR/Ascend 950DT：不支持该开关，通过instr_profiling控制该功能。

-  host_sys：Host侧性能数据采集开关。取值如下，可选其中的一项或多项，选多项时用英文逗号隔开，例如"host_sys": "cpu,mem"。

– cpu：进程级别的CPU利用率。

– mem：进程级别的内存利用率。

– disk：进程级别的磁盘I/O利用率。采集Host侧disk性能数据需要安装第三方开源工具iotop，采集osrt性能数据需要安装第三方开源工具perf和ltrace。

– network：系统级别的网络I/O利用率。

– osrt：进程级别的syscall和pthreadcall。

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

-  使用此环境变量前，请通过10.2 PROFILING_MODE开启Profiling采集功能。

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Ascend 950PR/Ascend 950DT

---

## 11 日志

11 日志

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

ASCEND_TRACE_RECORD_NUM

11.1 场景说明

日志主要用于记录系统的运行过程及异常信息，帮助用户快速定位系统运行过程中出现的问题以及开发过程中的程序调试问题。开发者可通过本节描述的环境变量，控制日志的落盘路径以及日志级别等信息。

11.2 ASCEND_PROCESS_LOG_PATH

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

Ascend 950PR/Ascend 950DT

Atlas 200I/500 A2 推理产品

11.3 ASCEND_SLOG_PRINT_TO_STDOUT

功能描述

是否开启Host侧应用类日志打印。开启后，日志将不会保存在log文件中，而是将产生的日志直接打印显示。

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

Ascend 950PR/Ascend 950DT

11.4 ASCEND_GLOBAL_LOG_LEVEL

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

Ascend 950PR/Ascend 950DT

Atlas 200I/500 A2 推理产品

11.5 ASCEND_MODULE_LOG_LEVEL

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

Ascend 950PR/Ascend 950DT

Atlas 200I/500 A2 推理产品

11.6 ASCEND_GLOBAL_EVENT_ENABLE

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

Ascend 950PR/Ascend 950DT

Atlas 200I/500 A2 推理产品

11.7 ASCEND_LOG_DEVICE_FLUSH_TIMEOUT

功能描述

指定Device侧应用类日志回传到Host侧的延时时间。

业务进程退出前，系统有2000ms的默认延时将Device侧应用类日志回传到Host侧，超时后业务进程退出。未回传到Host侧的日志直接在Device侧落盘（路径为/var/log/npu/slog）。通过该环境变量可以修改该延时时间，取值范围为[0, 180000]，单位为ms，默认值为2000。

说明

-  通过执行echo $ASCEND_LOG_DEVICE_FLUSH_TIMEOUT命令可以查看环境变量设置的值。

-  若环境变量未配置/配置为非法值/配置为空，表示采用日志默认值。

-  如果业务进程不需要等待所有Device侧应用类日志回传到Host侧，可将环境变量设置为0。

-  针对业务进程退出后仍然有Device侧应用类日志未回传到Host侧的情况，建议设置更大的延时时间，具体调节的大小可以根据device-app-pid的日志内容进行判断。

配置示例

export ASCEND_LOG_DEVICE_FLUSH_TIMEOUT=5000

使用约束

仅适用于Ascend EP标准形态

支持的型号

Atlas 训练系列产品

Atlas 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Ascend 950PR/Ascend 950DT

Atlas 200I/500 A2 推理产品

11.8 ASCEND_HOST_LOG_FILE_NUM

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

Ascend 950PR/Ascend 950DT

Atlas 200I/500 A2 推理产品

11.9 ASCEND_COREDUMP_SIGNAL

功能描述

设置trace处理的core dump信号量。

取值如下：

-  none：关闭表11-1中的信号集。

-  非none的其他值：打开表11-1中的信号集。

trace默认开启堆栈功能，进程触发以下异常场景（信号）时，将栈信息记录在 stackcore_tracer_*.txt文件中。

表11-1 信号集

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

若业务部署时，使用到了与表11-1中的信号注册有冲突的功能（比如JVM信号捕获， 如图11-1所示）时，需要通过该环境变量关闭信号注册。

图11-1 jvm 与trace 信号捕获冲突时产生的core dump 堆栈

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

Ascend 950PR/Ascend 950DT

Atlas 200I/500 A2 推理产品

11.10 ASCEND_LOG_SYNC_SAVE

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

Ascend 950PR/Ascend 950DT

11.11 ASCEND_TRACE_RECORD_NUM

功能描述

设置trace日志文件的老化规格，取值范围[10, 1000]。

具体指$HOME/ascend/atrace/trace_{进程组pid}_{首次加载trace动态库的进程 pid}_{首次加载trace动态库的时间戳}/目录下“schedule_event_{当前进程pid}_{目录生成时的时间戳}”子目录的老化规格。Host侧的trace日志文件和Device侧的trace日志文件分开计数，配置后将分别控制Host和Device的目录数量。

配置示例

export ASCEND_TRACE_RECORD_NUM=15

表示$HOME/ascend/atrace/trace_{进程组pid}_{首次加载trace动态库的进程pid}_{首次加载trace动态库的时间戳}/下最多生成15个名称为“schedule_event_{当前进程 pid}_{目录生成时的时间戳}”的目录。超过该目录数量后，会自动删除时间戳较老的目录。

使用约束

无。

支持的型号

Atlas 200I/500 A2 推理产品

Atlas 推理系列产品

Atlas 训练系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Ascend 950PR/Ascend 950DT

---

## 12 故障信息收集

12 故障信息收集

NPU_COLLECT_PATH

ASCEND_DUMP_SCENE

ASCEND_DUMP_PATH

12.1 NPU_COLLECT_PATH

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

– 使用ATC模型转换工具时，在--op_debug_config参数指定的配置文件中配置 oom，详细配置请参见《ATC离线模型编译工具》。

– 使用op_compiler算子编译工具时，在--op_debug_config参数指定的配置文件中配置oom，详细配置请参见《算子编译工具》。

– 使用Ascend Graph方式构图时，在op_debug_config或OP_DEBUG_CONFIG 参数指定的配置文件中配置oom，详细配置请参见《图开发》。

– 基于TensorFlow的Python API开发的训练脚本迁移到AI处理器上执行训练时，将op_debug_config参数指定的配置文件中配置oom，详细配置请参见 《TensorFlow 1.15模型迁移》、《TensorFlow 2.6.5模型迁移》。

支持的型号

Ascend 950PR/Ascend 950DT

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 200I/500 A2 推理产品

Atlas 推理系列产品

Atlas 训练系列产品

12.2 ASCEND_DUMP_SCENE

功能描述

在复现问题场景时，使用该环境变量开启异常算子Dump，导出异常算子的输入输出数据、workspace信息和Tiling信息。

支持如下取值：

-  aic_err_brief_dump：表示轻量化exception dump，用于导出AI Core错误算子的输入&输出、workspace数据。

-  aic_err_norm_dump：表示普通exception dump，在轻量化exception dump基础上，还会导出Shape、Data Type、Format以及属性信息。

-  aic_err_detail_dump：在轻量化exception dump基础上，还会导出AI Core的内部存储、寄存器以及调用栈信息。

配置该选项时，有以下注意事项：

– 该选项仅支持以下型号：

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas A3 训练系列产品/Atlas A3 推理系列产品

– 导出dump文件过程中，会暂停问题算子所在的AI Core，因此可能会影响 Device上其他业务进程的正常执行，导出dump文件后，会自行恢复AI Core。

– 导出dump文件后，会强制退出Host侧用户业务进程，强制退出过程中的报错可不作为AI Core问题分析的输入。

– 配置aic_err_detail_dump选项后，如果生成了dump文件，但不是*.core文件，则表示aic_err_detail_dump对应的功能没有启动成功，系统自动切换为按aic_err_brief_dump选项进行dump。

配置示例

export ASCEND_DUMP_SCENE=aic_err_brief_dump

使用约束

-  开启异常算子Dump功能有多种方式，优先级从高到低依次为： ASCEND_DUMP_SCENE环境变量 > NPU_COLLECT_PATH环境变量 > 配置文件 （aclInit接口、aclmdlSetDump接口）。

-  通过此环境变量导出的dump信息存储路径，优先级从高到低依次为： ASCEND_DUMP_PATH环境变量 > ASCEND_WORK_PATH环境变量 > 默认路径 （应用程序的当前执行目录）。

支持的型号

Ascend 950PR/Ascend 950DT

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 200I/500 A2 推理产品

Atlas 推理系列产品

Atlas 训练系列产品

MC62CM12A AI处理器

12.3 ASCEND_DUMP_PATH

功能描述

指定异常算子Dump信息的存储路径，可配置为绝对路径或执行程序的相对路径。指定的路径支持大小写字母（a-z，A-Z）、数字（0-9）、下划线（_）、中划线（-）、句点（.）、中文字符，执行用户需具有读、写、执行权限，若路径不存在，系统会自动创建该路径中的目录。不指定路径时，异常算子Dump信息默认存放在应用程序的当前执行目录。

使用该环境变量需关注以下事项：

-  通过ASCEND_DUMP_SCENE环境变量开启异常算子Dump时，优先级从高到低依次为：ASCEND_DUMP_PATH环境变量 > ASCEND_WORK_PATH环境变量 > 默认路径（应用程序的当前执行目录）。

-  通过配置文件（aclInit接口、aclmdlSetDump接口）开启异常算子Dump时，优先级从高到低依次为：ASCEND_DUMP_PATH环境变量 > ASCEND_WORK_PATH 环境变量 > 配置文件路径（dump_path字段） > 默认路径（应用程序的当前执行目录）。

-  设置该环境变量，默认自动开启算子Kernel数据Dump功能。Dump信息存储路径优先级从高到低依次为：ASCEND_DUMP_PATH环境变量 > ASCEND_WORK_PATH环境变量 > 配置文件路径（dump_path字段）。

配置示例

export ASCEND_DUMP_PATH=/repo/task001

使用约束

-  开启异常算子Dump时，该环境变量需要和ASCEND_DUMP_SCENE配合使用。

-  开启算子Kernel数据Dump时，只需要配置该环境变量。

支持的型号

Ascend 950PR/Ascend 950DT

Atlas A3 训练系列产品/Atlas A3 推理系列产品

Atlas A2 训练系列产品/Atlas A2 推理系列产品

Atlas 200I/500 A2 推理产品

Atlas 推理系列产品

Atlas 训练系列产品

MC62CM12A AI处理器

---

## 13 后续版本废弃环境变量

13 后续版本废弃环境变量

GE_USE_STATIC_MEMORY

ENABLE_ACLNN

13.1 GE_USE_STATIC_MEMORY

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

13.2 ENABLE_ACLNN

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
