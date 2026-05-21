# CANN 9.0.0 Troubleshooting & Error Codes (ZH)

> Version: `CANN 9.0.0` | Sections: 44 | Source: CANN 9.0.0 Troubleshooting & Error Codes (ZH) (CANN 9.0.0, official PDF)

## Table of Contents

1. 1 故障处理简介
2. 2.1 AI Core Error问题定位专题
3. 2.2 内存OOM问题定位专题
4. 2.3 进程中断问题定位专题
5. 2.4 进程卡住问题定位专题
6. 3.1 asys工具使用指导
7. 3.2 msaicerr工具使用指导
8. 4.1 通过Device日志获取故障ID并排查RAS硬件故障
9. 4.2 通过Device日志查看资源占用过高的信息
10. 4.3 通过Device日志确认Host进程的拉起与结束时间
11. 4.4 如何查看Python、C&C++应用程序的堆栈
12. 5.1 案例集说明
13. 5.2 运行时资源异常问题
14. 5.3 模型推理问题
15. 5.4 算子执行问题
16. 5.5 DVPP处理图片/视频问题
17. 5.6 Camera处理图片问题
18. 5.7 Audio处理声音问题
19. 5.8 HDMI显示数据问题
20. 5.9 编译/执行AI应用问题
21. 6.1 使用说明
22. 6.2 GE Errors
23. 6.3 FE Errors
24. 6.4 AI CPU Errors
25. 6.5 TEFusion Errors
26. 6.6 Vector Operator Plugin Errors
27. 6.7 Vector Operator Errors
28. 6.8 TBE Pass Compiler Errors
29. 6.9 Auto Tune Errors
30. 6.10 RLTune Errors
31. 6.11 RTS Errors
32. 6.12 LxFusion Errors
33. 6.13 AOE Errors
34. 6.14 ACL Errors
35. 6.15 HCCL Errors
36. 6.16 Profiling Errors
37. 6.17 Driver Errors
38. 6.18 Queue Schedule Errors
39. 6.19 DVPP Errors
40. 6.20 AMCT Errors
41. 6.21 DUMP Errors
42. 6.22 Public Operator Errors
43. 6.23 AclNN Errors
44. 6.24 E*9*** Inner Error

---

## 1 故障处理简介

1 故障处理简介

本文主要以开发者在执行推理、训练过程中可能遇到的各类异常故障现象为入口，提供自助式问题定位、问题处理方法，方便开发者快速定位并解决故障，内容包括：屏幕打印的错误码信息及处理方法、一键式日志收集以及各类问题定位工具使用。

故障处理总体流程主要包括以下过程：收集故障信息、分析故障原因、故障排除。具体实施过程如图1-1所示。

图1-1 故障处理流程

-  收集故障信息

故障信息是故障处理的重要依据，故障处理人员应尽可能多的收集故障信息，包括但不限于日志、环境信息等。

故障信息包括应用类日志、Device侧系统类日志和其他维测信息。

– 应用类日志：用于记录在Host和Device上运行应用程序产生的用户态日志， 其中常用的日志为plog-pid_*.log，通常称为plog日志。

关于日志级别、日志路径以及日志文件的详细介绍请参见《日志参考》。

– Device侧系统类日志和其他维测信息：用于记录系统运行信息，包括内核态日志、系统进程运行产生的用户态日志等。

Device侧系统类日志和其他维测信息需要使用msnpureport工具导出到Host 侧，详细使用方法及约束请参见《msnpureport 工具》。

-  分析故障原因

分析故障原因是指从众多可能原因中找出故障原因的过程。通过一定的方法或手段分析、比较各种可能的故障成因，不断排除可能因素，最终确定故障发生的具体原因。

其中，日志信息，一般采用自上而下的日志分析方法，根据业务流程逐步缩小到底层故障现象。

-  故障排除

故障排除是指根据不同的故障原因清除故障的过程。

故障排除后应记录故障处理要点，给出针对此类故障的防范和改进措施，避免同类故障再次发生。

说明

您也可以将故障处理案例分享到开发者社区论坛，分享您的经验、提供给其他开发者参考，形成良性循环，丰富社区内容，大家共同受益。

本文提供的故障处理步骤中涉及的第三方工具（如eseye u、Netron），均为举例，非必须工具，请根据您自己实际情况参考使用或替换成其他类似工具。

---

## 2.1 AI Core Error问题定位专题

2.1 AI Core Error 问题定位专题

2.1.1 AI Core Error 问题现象描述

用户应用程序报错退出，终端屏幕日志错误码为EZ9999，且日志中包含“there is an aivec error exception”或“there is an aicore error exception”；或者plog日志中存在报错日志“Aicore kernel execute failed”。

报错示例如下所示：

```
-----------------------------------------
   Ascend Error Message:
-----------------------------------------
EZ9999: Inner Error!
EZ9999: The error from device(chipId:4, dieId:0), serial number is 2, there is an aivec error exception, core
id is 11, error code = 0x10, dump info: pc start: 0x1240c46650b8, vec error info: 0xd019ddc1a, mte error
info: 0x2ffeba07af, ifu error info: 0x4e5c097530000, ccu error info: 0x30c255954a000023, cude error info:
0,0, aic error mask: 0x65000020bd000288, para base: 0x1240c51b1dd0.[FUNC:ProcessStarsCoreErrorInfo]
[FILE:device_error_proc.cc][LINE:1100]
        TraceBack (most recent call last):
        The extend info: errcode:(0x10, 0, 0) errorStr: Illegal instruction, which is usually caused by unaligned
UUB addresses, fixp_error0 info: 0xeba07af, fixp_error, mId:0, tslot:0, threadId:0, ctxid:0, blk:0, sublk:0,
subErrType:4.[FUNC:ProcessStarsCoreErrorInfo][FILE:device_error_proc.cc][LINE:1112]
        Aicore kernel execute failed, device_id=4, stream_id=450, report_stream_id=2, task_id=442,
flip_num=0, fault kernel_name=00_131_Gradients/Default/AddN.op56419/program id=2089,
hash=16296079633597215637.[FUNC:GetError][FILE:stream.cc][LINE:1467]
        [AIC_INFO] after execute:args print end[FUNC:GetError][FILE:stream.cc][LINE:1467]
        rtStreamSynchronize execute failed, reason=[The model stream execute failed]
[FUNC:FuncErrorReason][FILE:error_message_manage.cc][LINE:50]
(Please search "Ascend Error Message" at https://www.mindspore.cn for error code description)
-----------------------------------------
   C++ Call Stack: (For framework developers)
-----------------------------------------
```

报错日志解读：

-  chipId、dieId：分别表示报错芯片chipId及dieId，可用于判定是否固定chipId报错；

-  core id：表示报错芯片核id，可用于判定是否在同一个core上执行报错；

-  errcode、errorStr：分别表示AI Core Error的报错错误码、错误描述；

-  fault kernel_name/fault kernel info ext：表示报错kernel名字，可用于查看报错算子。

异步任务执行场景下，例如连续下发多个算子执行任务，可能会有多个算子报错，错误信息中可能包含多个算子错误，用户需从首报错算子开始排查问题。

2.1.2 AI Core Error 问题定位思路

您可以按如下步骤定位问题，若无法解决问题，再联系技术支持。您可以获取日志后单击Link联系技术支持。

图2-1 定位流程

准备阶段，需收集故障信息，包括：CANN日志文件、exception dump文件、算子编译信息（*.o和*.json）。如何收集故障信息，请参见2.1.3 收集AI Core Error问题信息。

定位阶段如下：

步骤1 排查RAS硬件故障。

RAS硬件故障是指与硬件的可靠性（Reliability）、可用性（Availability）和可服务性 （Serviceability）有关的故障。

从收集的日志中，在slog/dev-os-id/run/event/event_*.log中找到发生AI Core Error问题附近时间、对应Device的系统日志，检查日志中是否存在“event_id”关键字，若不存在，则跳转到步骤2继续排查；若存在，则获取“event_id”的值（即RAS硬件故障码），单击《健康管理故障定义》获取对应版本的手册并查阅其中的解决方法，典型问题案例请参见2.1.5.1 HBM比特ECC故障、2.1.5.2 icache数据校验故障、2.1.5.3 AI Core超时故障。

步骤2 排查NPU硬件故障。

从收集的应用类日志中，找到发生AI Core Error问题附近时间的日志log/[run|debug]/plog/plog-pid_*.log，检查日志中的报错信息是否存在ECC相关报错（报错中有 “ECC”或“ECC error”关键字）或者存在多次报错在同一个chipId上：

-  若不存在，则跳转到步骤3继续排查；

若存在，则继续使用ascend-dmi工具压测AI Core，若压测异常，则表示已知硬件故障，需联系技术支持更换硬件（典型问题案例请参见2.1.5.4 AI Core硬件故障）；若压测正常，则需要在程序中指定其它Device，再执行程序看问题是否可以复现，如果复现则跳转步骤3继续排查，如果不复现则表示可能为硬件故障，需联系技术支持更换硬件。您可以获取日志后单击Link联系技术支持。

ascend-dmi工具需要单独安装，压测AI Core的命令示例如下，若报错 GENERAL_WARN或EMERGENCY_WARN表示可能存在AI Core问题：

ascend-dmi --dg -i aicore -s

ascend-dmi工具在MindCluster ToolBox软件包中，该软件与CANN的配套关系请单击Link查询，ascend-dmi工具的安装及详细使用指导请参见Link。

步骤3 排查软件故障。

1. 从收集的应用类日志中，找到发生AI Core Error问题附近时间的日志log/[run| debug]/plog/plog-pid_*.log，检查日志中是否存在索引类算子0x800000的报错， 若不存在，则跳转到步骤3.2继续排查；若存在，则参考2.1.5.5 索引类算子索引越界排查算子输入数据问题。

典型索引类算子包括GatherV2、Scatter、GatherElements等。

2. 借助msaicerr工具分析准备阶段收集的信息，msaicerr工具输出分析报告 （info.txt文件），将执行msaicerr工具的结果数据（包括分析AI Core Error问题的最小集信息、分析报告等）提供给技术支持，待进一步分析定位。您可以获取日志后单击Link联系技术支持。

msaicerr工具的详细操作请参见2.1.4 使用msaicerr工具分析AI Core Error问题。

----结束

2.1.3 收集AI Core Error 问题信息

收集信息类别介绍

注意：在收集日志时，需收集本次AI Core Error问题附近时间的日志，旧日志中的不相关信息或其它报错信息可能导致后续msaicerr工具分析AI Core Error问题时报错。

| 信息类别 | 用途说明 |
| --- | --- |
| 应用类日志 | 在Host或Device上运行应用程序产生的调试或运行日志，用于查看用户态日志。 |
| trace日志 | 查看软件栈的维测信息。 |
| 算子exception dump文件 | dump出来的数据包括算子输入、算子数据、workspace 数据等，用于后续由msaicerr工具分析问题时构造单算子用例。 |
| 异常算子编译信息 | 算子.o和.json文件，用于后续由msaicerr工具分析问题时构造单算子用例。 |
| Device侧系统类日志和其他维测信息 | 包括slog日志、syslog日志、黑匣子等，用于查看Device 系统运行信息、驱动内核态信息等。 |

本节在收集AI Core Error信息时，涉及各类日志的获取、环境变量的设置，日志获取路径以默认路径来说明、环境变量设置方法以示例来说明：

-  关于日志级别、日志路径以及日志文件的详细介绍请参见《日志参考》。

-  关于环境变量的详细说明及约束，请参见《环境变量参考》。

收集信息前先判断是否需要复跑业务

注意：如果日志中的时间与发生AI Core Error问题的时间相距较远，则旧日志可能已经被覆盖或清理，这种场景需复跑业务后，再收集故障信息。

| 场景 | 是否复跑 |
| --- | --- |
| 依赖PyTorch/MindSpore/TensorFlow 框架的业务，例如训练、 在线推理等 | 无需复跑业务系统默认记录定位AI Core Error问题的信息。 |
| 不依赖或不使用PyTorch/MindSpore/TensorFlow 框架的业务，例如离线推理、单算子调用、构图等。 | 需复跑业务用户手动收集部分信息时，需要先设置环境变量、再跑业务，才能收集。例如收集算子exception dump文件时，需要先设置NPU_COLLECT_PATH环境变量。关于 NPU_COLLECT_PATH的详细描述请参见《环境变量参考》中的“故障信息收集 > NPU_COLLECT_PATH”。 关于手动收集信息的详细描述请参见用户手动收集步骤。 若设置了环境变量NPU_COLLECT_PATH，会导致业务变慢，影响性能，不建议长期开启，定位问题之后建议及时关闭。 |

说明：性能敏感、但磁盘资源充足的情况下，后续希望在不复跑业务的情况下自动生成exception dump文件分析AI Core Error问题，可调用aclInit接口开启异常算子Dump 配置（即在json文件中配置dump_scene参数）。该方式下，大部分网络，性能影响在 1%以下，但开启后，多次AI Core Error问题生成的dump文件会消耗磁盘空间，用户需自行清理历史dump数据。详细接口说明请参见《应用开发 (C&C++)》中的 “Runtime运行时 API > 初始化和去初始化 > aclInit”章节。

收集信息方式介绍

定位AI Core Error问题时，需提前收集故障信息，支持以下两种方式：

| 收集方式 | 使用说明 |
| --- | --- |
| 用户手动收集 | 仅收集与AI Core Error问题有关的信息，包括exception dump文件、算子编译信息、Host应用类日志文件。具体收集方法请参见用户手动收集步骤。 |
| 工具自动收集 | 使用asys工具，收集所有故障相关信息（比手动收集的信息要多），包括安装版本信息、Device健康状态信息、exception dump文件、算子编译信息、全量日志文件等。具体收集方法请参见工具自动收集步骤。 注意：asys工具使用场景有限，集群、容器、虚拟机、 云场景不支持asys工具一键式收集故障信息。 |

用户手动收集步骤

-  无需复跑业务场景

a. 创建一个空目录（此处以aic_err_info为例），用于统一存放收集到的AI Core Error问题信息。 mkdir ${HOME}/aic_err_info

b. 收集应用类日志、trace日志、exception dump文件、异常算子编译信息，移至${HOME}/aic_err_info目录下统一管理。

先从以下环境变量指定的目录下获取这部分信息：
-  环境变量ASCEND_PROCESS_LOG_PATH指定的路径中存放应用类日志。关于ASCEND_PROCESS_LOG_PATH的详细描述请参见“日志 > ASCEND_PROCESS_LOG_PATH”。
-  环境变量ASCEND_WORK_PATH指定的路径中存放应用类日志、trace日志、exception dump文件。关于ASCEND_WORK_PATH的详细描述请参见“安装配置相关 > ASCEND_WORK_PATH”。
-  若两个环境变量同时存在，则从ASCEND_PROCESS_LOG_PATH环境变量指定的路径中获取应用类日志，从ASCEND_WORK_PATH环境变量指定的路径下获取trace日志、exception dump文件、异常算子编译信息。

若当前环境中未配置对应的环境变量，可从各类信息的默认目录下获取：
-  应用类日志：默认存放在Host服务器的${HOME}/ascend/log目录。
-  trace日志：默认存放在Host服务器的$HOME/ascend/atrace/目录。
-  exception dump文件、异常算子编译信息：默认存放在执行推理应用或训练脚本的当前路径的extra-info/data-dump/{device_id}目录下，该目录下包含AI Core Error相关的输入、输出数据文件exception_info. {stream_id}.{task_id}.{时间戳}，还包括异常算子编译信息，即算子.o 和.json文件。

说明

-  如果根据以上环境变量或默认目录，没有获取到异常算子编译信息，请参见
2.1.6.2 手动收集算子编译信息（算子.o和.json文件）中的指导获取这部分信息。

-  由于Host服务器中trace日志不会自动清理，占用磁盘空间可能比较大，如果内存空间有限，用户也可以按需拷贝$HOME/ascend/atrace/目录下的指定进程的 trace日志，拷贝命令示例：cp -rf $HOME/ascend/atrace/trace_{进程组pid}* aic_err_info/

-  此处收集的dump文件无法通过文本工具直接查看其内容，若需查看dump文件内容，先将dump文件转换为numpy格式文件后，再通过Python查看numpy格式文件，详细转换步骤请参见《精度调试工具》中的“扩展功能 > 查看dump数据文件”章节，转换后的结果示例如下：
\# 转换前的dump文件示例 aclnnMatmul_4886226_L0.MatMulCommon.3975510.1717053072064889
\# 转换后的npy文件示例 aclnnMatmul_4886226_L0.MatMulCommon.3975510.1717053072064889.input.0.npy aclnnMatmul_4886226_L0.MatMulCommon.3975510.1717053072064889.input.1.npy aclnnMatmul_4886226_L0.MatMulCommon.3975510.1717053072064889.output.0.npy

c. 收集Device侧系统类日志和其他维测信息，包括slog日志、syslog日志、黑匣子等。

在Host侧以root用户运行msnpureport工具，将这部分日志导出到Host侧， 然后再移动至aic_err_info目录下：
\# 在Host上有读写权限的目录下（例如${HOME}/ascend/report）执行msnpureport命令 msnpureport -f

```
# 移动日志文件到aic_err_info目录
mv ${HOME}/ascend/report aic_err_info/
```

d. 将${HOME}/aic_err_info目录下的信息移动到另一个目录下，目录名上可带上时间戳，便于按时间管理每一次收集的故障信息。 mv ${HOME}/aic_err_info  ${HOME}/aic_err_info_timestamp

-  需复跑业务场景

a. 创建一个空目录（此处以aic_err_info为例），用于统一存放收集到的AI Core Error问题信息。 mkdir ${HOME}/aic_err_info

b. 设置环境变量。

```
各环境变量的设置示例如下：
# 在ASCEND_WORK_PATH指定的目录下默认生成plog、atrace目录，分别存放应用类日志、trace日
志
export ASCEND_WORK_PATH=${HOME}/aic_err_info
# 指定存放应用类日志的目录，ASCEND_PROCESS_LOG_PATH环境变量存放应用类日志的优先级更
高
export ASCEND_PROCESS_LOG_PATH=${HOME}/aic_err_info/plog
# 在NPU_COLLECT_PATH指定的目录下默认生成extra-info目录，其子目录data-dump中存放
exception dump文件、异常算子编译信息
export NPU_COLLECT_PATH=${HOME}/aic_err_info/
```

关于环境变量的详细说明及约束，请参见《环境变量参考》中的以下章节：
-  “安装配置相关 > ASCEND_WORK_PATH”
-  “日志 > ASCEND_PROCESS_LOG_PATH”
-  “故障信息收集 > NPU_COLLECT_PATH”

c. 复跑业务，即再次运行用户的业务程序，可从环境变量指定的路径下获取应用类日志、trace日志、exception dump文件、异常算子编译信息。

此处要先检查下环境变量NPU_COLLECT_PATH指定的路径下是否有算子编译信息（*.o和*.json文件），如果没有，则可先从CANN软件默认安装路径为/usr/local/Ascend/cann下查找，再从默认目录${HOME}/atc_data下查找。具体查找方法请参见2.1.6.2 手动收集算子编译信息（算子.o和.json文件）。

d. 收集Device侧系统类日志和其他维测信息的方法与不复跑业务场景下的收集方法相同，请参见c。

e. 将${HOME}/aic_err_info目录下的信息移动到另一个目录下，目录名上可带上时间戳，便于按时间管理。

mv ${HOME}/aic_err_info  ${HOME}/aic_err_info_timestamp

工具自动收集步骤

asys工具的使用约束请参见3.1.1 asys工具功能及约束，在使用asys工具前需先安装、 配置asys工具，请先参见3.1.2 asys工具环境准备处的前提条件说明。

-  无需复跑业务场景，执行asys collect命令，直接收集故障信息： asys collect --output=path

output表示收集信息所存放的目录，详细参数说明及约束请参见3.1.3 故障信息收集。

-  需复跑业务场景，执行asys launch命令，同时执行业务复跑和收集故障信息： asys launch --task="sh ../app_run.sh" --output=path

task表示要复跑的任务，output表示收集信息所存放的目录，详细参数说明及约束请参见3.1.4 业务复跑+故障信息收集。

注意：离线推理场景下，若需要重新构建模型（例如通过ATC工具转换模型）， 需先使用asys launch命令复跑构建模型的任务，再使用重新编译的模型、使用 asys launch命令复跑推理业务。另外，还需将构建模型时收集的维测信息与推理时收集的维测信息放到一个目录下，例如：$HOME/asys_output。

说明

使用工具收集信息后，需检查dfx/data-dump目录下是否存在dump文件、异常算子编译信息 （算子编译*.o和*.json文件）、检查dfx/log/host/cann目录下是否存在日志文件，若不存在，则无法使用msaicerr工具提取AI Core Error信息。

2.1.4 使用msaicerr 工具分析AI Core Error 问题

msaicerr工具的功能及约束请参见3.2.1 msaicerr工具功能及约束，环境准备请参见
3.2.2 msaicerr工具环境准备。

操作步骤

步骤1 以运行用户登录Host服务器。

步骤2 使用msaicerr工具快速定位AI Core Error问题的关键原因。

进入“${Toolkit包安装路径}/tools/msaicerr”目录，根据2.1.3 收集AI Core Error问题信息中收集的信息，执行以下命令提取AI Core Error问题相关的关键信息。以下命令中aic_err_info_timestamp为存放AI Core Error问题信息的目录，请根据实际情况替换。

python3 msaicerr.py -p ${HOME}/aic_err_info_timestamp -out $HOME/result

以上命令示例中，通过-p参数指定存放故障信息的目录，例如此处为${HOME}/aic_err_info_timestamp；通过-out参数指定解析结果文件的存放路径，例如此处为 $HOME/result，如果不指定，则解析结果默认存放在执行命令的当前路径下。

注意：不能进入-p参数指定的目录或子目录下执行msaicerr工具，例如此处不能进入到aic_err_info_timestamp目录或其子目录中执行msaicerr工具；-out参数指定的目录也不能为-p参数指定的目录或子目录。否则，会出现工具解析卡住或失败的情况。

执行命令后，用户根据终端界面提示的info.txt文件所在的路径，通过info.txt文件中的提示信息进行问题分析和定位，重点关注下表所示的关键信息。若2.1.3 收集AI Core Error问题信息中收集的信息中存在多个AI Core Error问题，则msaicerr工具按日志时间解析第一次出现的AI Core Error问题。

表2-1 关键信息

| 关键信息 | 问题原因 | 典型案例及处理方法 |
| --- | --- | --- |
| Failed to execute the built-in sample operator. Check the environment. | 环境异常。 | 2.1.5.6 系统环境/硬件问题 |
| Failed to execute the single-operator test case. The operator logic may be incorrect. | 单算子实现异常或编译过程异常。 根据提示信息分析是用户自定义算子，还是 cann内置算子。 查看debug_info.txt文件中的如下提示，表示工具自动生成了单算子用例脚本，您可以执行该脚本复现单算子问题， 根据提示排查问题，如果复现不了问题或者排查不出问题，请联系技术支持。您可以获取日志后单击Link联系技术支持。 Run 'export PYTHONPATH=/usr/local/Ascend/CANN-7.3/tools/msaicerr/:$PYTHONPATH;cd /usr/local/Ascend/CANN-7.3/tools/msaicerr;python3 /home/xxxxxxx/xxx/info_xxxx/aicerror_xxxx/test_single_op.py' can test op! | 2.1.5.7 单算子运行报错 |
| Atomic add has a precision overflow. Check the operator precision. Note that if tasks are concurrently executed on the NPU, a false warning may be reported. | 由于精度问题导致溢出。 | 2.1.5.8 atomic add精度溢出 |
| The input/output memory address of the operator is abnormal (or the original dumped data fails). Check the framework or application. | 算子输入输出数据地址异常。 或者框架分配内存问题，此时需要区分是GE 或其它框架，联系技术支持。您可以获取日志后单击Link联系技术支持。 | 2.1.5.9 算子输入输出数据地址异常; 2.1.5.11 Dump数据失败 |
| If the arguments are inconsistent before and after operator execution, memory access may be out of bounds. You are advised to use the memory error detection model to locate the fault. | 算子输入输出参数异常。 | 2.1.5.10 算子输入args下发前后不一致 |
| The number of AI Cores in the environment is less than that required by the operator. | 环境中的AI Core数量比算子所需的AI Core数量少。 | 请检查使用msaicerr工具的环境与真实出错环境的AI Core数量是否一致，若一致，再联系技术支持处理。您可以获取日志后单击Link联系技术支持。 |
| The memset or atomic_clean operatoris not inserted before this operator in the graph, while memory cleanup is required before operator execution. | 构图异常。 | 联系技术支持处理。您可以获取日志后单击Link联系技术支持。 |
| The set_flag and wait_flag instructionsare not used togetherin the operator code. | set_falg和wait_flag指令不匹配。 | CANN内置算子联系技术支持处理。您可以获取日志后单击 Link联系技术支持。 自定义算子用户需自行排查算子代码。 |
| The single-operator test case is successfully executed. In case of an unknown error mode, you are advised to: (1) check the operator again by using the msSanitizer tool. (2) If out-of-bounds memory access occurson other operators, you are advised to enable memory error detection with op_debug_config=oom and then check the operators. For details: https://www.hiascend.com/zh /document. (3) For details aboutthe framework, contact technical support. | 单算子复现执行成功。 | 联系技术支持处理。您可以获取日志后单击Link联系技术支持。 |
| Internal error. Contact technical support. | 内部错误。 | 联系技术支持处理。您可以获取日志后单击Link联系技术支持。 |
| The maintenance and test information is insufficient or the format is incorrect, contact technical support. | 维测信息不足或格式错误。根据具体报错信息修改维测数据或格式。 | 联系技术支持处理。您可以获取日志后单击Link联系技术支持。 |

若执行msaicerr工具失败：

1. 检查使用工具的前提条件是否满足、2.1.3 收集AI Core Error问题信息中收集的信息是否完整；

2. 再参见2.1.5.12 算子输入args错误排查算子参数问题；

3. 如果无法定位问题，您可以获取日志后单击Link联系技术支持。

----结束

2.1.5 典型问题案例

2.1.5.1 HBM 比特ECC 故障

问题现象

Device的event日志（slog/dev-os-id/run/event/event_*.log）中存在 “event_id=0x80E01809”或“event_id=0x80E01801”关键字。

Device黑匣子日志（在hisi_logs/device-id/*/bbox目录中）中存在“Hardware Error” 报错关键字：

```
/hisi_logs/device-2/20240420162417-271713000/bbox/kbox.txt:2014[2454.830692] {6}[Hardware Error]
Hardware error from APEI Generic Hardware Error Source: 0
/hisi_logs/device-2/20240420162417-271713000/bbox/kbox.txt:2015[2454.830693] {6}[Hardware
Error]event severity: recoverable
/hisi_logs/device-2/20240420162417-271713000/bbox/kbox.txt:2016[2454.830694] {6}[Hardware Error]
Error 0, type: recoverable
/hisi_logs/device-2/20240420162417-271713000/bbox/kbox.txt:2017[2454.830696] {6}[Hardware Error]
section_type: memory error
/hisi_logs/device-2/20240420162417-271713000/bbox/kbox.txt:2018[2454.830697] {6}[Hardware Error]
physical_address: 0x0000101efe36d3c0
/hisi_logs/device-2/20240420162417-271713000/bbox/kbox.txt:2019[2454.830699] {6}[Hardware Error]
node: 2 card: 259 module: 51 rank: 1 bank: 10 row: 30691  column: 56
/hisi_logs/device-2/20240420162417-271713000/bbox/kbox.txt:2020[2454.830701] {6}[Hardware Error]
error_type: 3, multi-bit ECC
/hisi_logs/device-2/20240420162417-271713000/bbox/kbox.txt:2024[2454.830702] {6}[Hardware Error]
DIMM location: not present. DMI handle: 0x0000
```

故障根因

通过上述日志中的报错判断是HBM比特ECC故障导致AI Core Error。

处理方法

单击《健康管理故障定义》获取对应版本的手册，HBM比特ECC故障有如下说明（列举部分关键字段）：

| Event ID | 0x80E01809 |
| --- | --- |
| 故障事件名称 | HBM内存颗粒巡检多bit ECC错误。 |
| 故障解释/可能原因 | HBMC（HBM Control）巡检（Patrol Scrubbing和Demand Scrubbing）触发的多bit ECC错误，可能原因为HBM颗粒部分失效、 HBM无法正常保持数据等，通常是硬件问题。 |
| 故障影响 | 1. 启动过程中访问到错误地址，可能会启动失败。; 2. 业务访问到错误地址会返回错误数据，可能导致业务失败。; 3. 业务未访问到错误地址，不会影响当前业务。 |
| 故障自处理模式 | 1.上报通知事件到设备管理，记录错误地址，尝试在线隔离，重启后进行离线隔离。; 2.记录错误日志。 |
| 系统处理建议 | 无需操作。 |
| Event ID | 0x80E01801 |
| 故障事件名称 | HBM用户内存空间内存颗粒访问多bit ECC错误。 |
| 故障解释/可能原因 | HBM内存空间被访问，触发多bit ECC错误且地址热隔离失败，可能原因为HBM颗粒部分失效且失效地址仍被占用，通常是硬件问题。 |
| 故障影响 | 访问HBM返回错误数据，可能导致NPU启动失败或者业务失败。 |
| 故障自处理模式 | 1.上报故障事件到设备管理。; 2.记录错误日志。 |
| 系统处理建议 | 如上报Host PID为零，建议复位SOC；如上报Host PID非零，kill进程，等待一个恢复时长后，如故障仍不恢复，建议复位SOC。 |

2.1.5.2 icache 数据校验故障

问题现象

Device的event日志（slog/dev-os-id/run/event/event_*.log）中存在 “event_id=0x80C98000”关键字。

Atlas A2 训练系列产品/Atlas A2 推理系列产品上，trace日志（默认在$HOME/ascend/atrace/路径下）中存在“stars_print_error_pc_icache_and_hbm_info”报错关键字。

```
2024-04-22-09-06-17/hisi_logs/device-2/20240422090623-533810000/log/ts.log:5177:[ERROR]
TSCH(-1,null):2024-04-20-17:02:52.772.875 35906 (dieid:0,cpuid:0) aicore.c:767
stars_print_error_pc_icache_and_hbm_info: stat for dump pc start, aiv_id=47, icache_miss_num=8161,
hbm_miss_num=0, compare_num=32, compare_fail_num=0
```

Atlas 推理系列产品上，trace日志（默认在$HOME/ascend/atrace/路径下）中存在 “check_error_pc_icache_and_hbm_info”报错关键字。

```
[ERROR] TSCH(-1,null):2024-09-04-00:12:52.986.322 438 (dieid:0,cpuid:0) aicore_icache_plat.c:848
check_error_pc_icache_and_hbm_info: stat for dump pc start, aic_id=1, icache_miss_num=8176,
hbm_miss_num=0, compare_num=17, compare_fail_num=0
```

故障根因

在报错关键字处，查看compare_fail_num打印信息，若compare_fail_num值不等于 0，则说明存在icache内存跳变硬件故障。

处理方法

单击《健康管理故障定义》获取对应版本的手册，icache内存跳变故障有如下说明 （列举部分关键字段）：

| Event ID | 0x80C98000 |
| --- | --- |
| 故障事件名称 | AICORE指令数据校验失败。 |
| 故障解释/可能原因 | icache数据与GM校验不一致。可能原因包括：; 1. icache数据跳变。; 2. GM数据被改写。 |
| 故障影响 | 当前AI任务失败，如果该AI Core没有恢复正常，则后续AI任务也失败。 |
| 故障自处理模式 | 1. TSFW通过TSDrv上报故障至故障管理。; 2. TSFW记录错误日志。; 3. TSFW通过业务面返回任务失败。; 4. TSFW复位AIC，若复位成功则通过TSDrv上报恢复；若复位失败则进行拔核处理（隔离核后，业务调度不再使用该核）并记录错误日志。 |
| 系统处理建议 | 1. 建议AI训练任务退出重新执行或重新发起推理请求。; 2. 若AI任务重新执行异常则建议复位SOC，如果故障持续建议返厂送修。 |

2.1.5.3 AI Core 超时故障

问题现象

Host应用类日志（log/[run|debug]/plog/plog-pid_*.log）中存在如下报错：

```
[ERROR] RUNTIME(3813,python3):2025-01-10-17:53:52.846.403 [device_error_proc.cc:1409] 3813
ProcessStarsCoreErrorInfo:[INIT][DEFAULT]report error module_type=5, module_name=EZ9999
[ERROR] RUNTIME(3813,python3):2025-01-10-17:53:52.846.427 [device_error_proc.cc:1409] 3813
ProcessStarsCoreErrorInfo:[INIT][DEFAULT]The error from device(chipId:4, dield:0), serial number is 67,
there is an aivector error exception, core id is 18, error code = 0, dump info: pc start: 0x124800000000,
current: 0x12480000008c, vec error info: 0x5a1e95250c, mte error info: 0xf3ff16bb18, ifu error info:
0xcd34130e0080, ccu error info : 0x8405bf692593f308, cube error info: 0, biu error info: 0, aic error mask:
0x6500020bd00028c, para base: 0x12c1c001c00．
[ERROR] RUNTIME(3813,python3):2025-01-10-17:53:52.846.526 [device_error_proc.cc:1421] 3813
ProcessStarsCoreErrorInfo: report error module_type=5, module_name=EZ9999
[ERROR] RUNTIME(3813,python3):2025-01-10-17:53:52.846.528 [device_error_proc.cc:1421] 3813
ProcessStarsCoreErrorInfo: The extend info: errcode:(0, 0, 0) errorStr: timeout or trap error. fixp_error0
info: 0xf16bb18, fixp_error1 info: 0xf3 fsmId:0, tslot:5, thread:0, ctxid:0, blk:11, subblk:0, subErrType:4.
```

Device的event日志（slog/dev-os-id/run/event/event_*.log）中存在 “event_id=0x80C98001”或“event_id=0x80CB8001”关键字。

故障根因

使用ascend-dmi工具压测AI Core，压测异常，提示a timeout error occurred，表示 AI Core超时。报错示例如下所示：

```
Hardware:
    aicore:
        FAIL
        *** Some processes are seizing the NPU. Test results may be affected.
        *** Device 4: a timeout error occurred.
```

ascend-dmi工具需要单独安装，压测AI Core的命令示例如下：

ascend-dmi --dg -i aicore -s -q

ascend-dmi工具在MindCluster ToolBox软件包中，该软件与CANN的配套关系请单击 Link查询，ascend-dmi工具的安装及详细使用指导请参见Link。

处理方法

建议下电重启后再使用ascend-dmi工具压测，如果对应设备依旧出现timeout报错， 则判断为硬件故障，需联系技术支持更换硬件。

您可以获取日志后单击Link联系技术支持。

2.1.5.4 AI Core 硬件故障

问题现象

Host应用类日志（log/[run|debug]/plog/plog-pid_*.log）中存在如下报错：

```
plog/plog-377228_20240402154414713.log:70:[ERROR] RUNTIME(377228,ascend-
dmi):2024-04-02-15:49:01.883.834 [device_error_proc.cc:1164] 377265 ProcessStarsCoreErrorInfo:The error
from device(chipId:2, dield:0), serial number is 4, there is an fftsplus aivector error exception, core id is 34,
error code = 0, dump info: pc start: 0x12406ce78f54, current: 0x12406ce7C430, vec error info:
0xef1d17c368, mte error info: 0xf3dff1cf9b, ifu error info: 0x63f70dc00e200, ccu error info :
0x6f6d518f0004d700, cube error info: 0, biu error info: 0, aic error mask: 0x6500020bd000288, para base:
0x1240403e5000．
plog/plog-377228_20240402154414713.log:71:[ERROR] RUNTIME(377228,ascend-
dmi):2024-04-02-15:49:01.883.875 [device_error_proc.cc:1176] 377265 ProcessStarsCoreErrorInfo: report
error module_type=5, module_name=EZ9999
plog/plog-377228_20240402154414713.log:72:[ERROR] RUNTIME(377228,ascend-
dmi):2024-04-02-15:49:01.883.876 [device_error_proc.cc:1176] 377265 ProcessStarsCoreErrorInfo: The
extend info: errcode:(0, 0x80000000, 0) errorStr: A 2-bit ECC error occurs in the data-cache data-ram.
fixp_error0 info: 0xff1cf9b, fixp_error1 info: 0xf3 fsmId:0, tslot:0, ctxid:0, blk:16, subblk:0, subErrType:4.
```

故障根因

使用ascend-dmi工具压测AI Core，压测异常，提示EMERGENCY_WARN，表示AI Core故障。

ascend-dmi工具需要单独安装，压测AI Core的命令示例如下：

ascend-dmi --dg -i aicore

ascend-dmi工具在MindCluster ToolBox软件包中，该软件与CANN的配套关系请单击 Link查询，ascend-dmi工具的安装及详细使用指导请参见Link。

处理方法

AI Core故障，需联系技术支持更换硬件。您可以获取日志后单击Link联系技术支持。

2.1.5.5 索引类算子索引越界

问题现象

Host应用类日志（log/[run|debug]/plog/plog-pid_*.log）中存在索引类算子0x800000 的报错。

当前常见的索引类算子包括GatherV2（对应PyTorch的API为index_select）、Scatter （对应PyTorch的API为scatter_update）、GatherElements（对应PyTorch的API为 gather）等，该类算子的特征为，一般有个输入名称是index、indices。

故障根因

该类算子由于性能原因，算子自身无法做索引越界检查。因此无法正确报错，当索引越界时，可能会出现0x800000的AI Core ERROR。

处理方法

以GatherV2算子为例，该算子对应PyTorch的API为index_select：

torch.index_select(input, dim, index, *, out=None)

该算子涉及input、dim、index等参数，若该算子出现0x800000，开发者可使用 python打印功能，将input的shape、dim的值，以及index的值打印出来。进而进一步确定是索引越界。并通过查阅代码方式，查找index的来源，规则如下：

0 <= index[i] < input.shape[dim]

2.1.5.6 系统环境/硬件问题

分析结果

如果在info.txt中给出如下分析结论，则一般为系统环境/硬件问题：

```
"**********************Root cause conclusion******************"
Failed to execute the built-in sample operator. Check the environment.
```

故障根因

在执行msaicerr工具分析时，会运行一个标杆算子，该标杆算子不进行复杂的运算， 仅调用了从gm（Global Memory）搬运到ub（Unified Buffer）、从ub搬运到gm、从 ub搬运到ub、vector指令、cube指令（这些指令是一个算子的最小流程所必需的指令）。正常情况该算子能够正常运行，如果出现分析结果中的情况，说明标杆算子运行失败，系统环境/硬件功能异常。

说明

该类问题一般为网络中第一个算子报AI Core error。

处理方法

出现该问题，可以尝试使用MindCluster ToolBox检查系统环境/硬件是否正常；如果无法排除故障，将asys收集的故障信息和msaicerr工具分析结果文件通过https://gitee.com/ascend网站提交issue获取帮助。

2.1.5.7 单算子运行报错

分析结果

如果info.txt中给出如下结论，说明是单算子运行报错或pass异常。

```
**********************Root cause conclusion******************
Failed to execute the single-operator test case. The operator logic may be incorrect.
```

此时可以结合info.txt文件中的以下信息，通过单算子复现的方法进行问题处理。还可以执行python3 test_single_op.py进一步查看异常算子执行过程中的报错信息，便于分析异常算子的报错原因。

```
1.
Basic information中给出的算子信息，示例如下：
***********************1. Basic information********************
error time   : 2023-06-09-06:55:34.798.772
device id    : 0
core id      : 0
task id      : 6
stream id    : 7
node name    : GatherV2
kernel name  :
te_gatherv2_657cb48fa1743a43209d7bc779fe8c294760a5b09b3079a3323fdf18376fc408_1
flip num     :
kernel file  :
te_gatherv2_657cb48fa1743a43209d7bc779fe8c294760a5b09b3079a3323fdf18376fc408_1.o
json file  :
te_gatherv2_657cb48fa1743a43209d7bc779fe8c294760a5b09b3079a3323fdf18376fc408_1.json
cce file          :
rts_block_dim     : 8
driver_aicore_num : 24
2.
AICERROR code中给出的详细报错信息，示例如下：
***********************2. Ai Core DFX Register***********************
error code  : 0x10
CCU_ERR_INFO: 0x2c6290000324442
ccu_err_addr bit[22:8]=011001001000100  meaning:CCU Error Address [17:3]  approximate:0x19220
ccu_illegal_instr，非法执行：1.指令的binary错误  2.指令地址非对齐
3.
Instructions中给出的大概报错的cce行号，示例如下：
***********************3. Operator Error Line Number************************
start   pc   : 0x1000124080064000
current pc   : 0x124080067d2c
Error occurred most likely at line: 3d08
/home/HwHiAiUser/tf/info_20230609065654/aicerror_0_20230609065534/
te_gatherv2_657cb48fa1743a43209d7bc779fe8c294760a5b09b3079a3323fdf18376fc408_1.o.txt:3d08
te_gatherv2_657cb48fa1743a43209d7bc779fe8c294760a5b09b3079a3323fdf18376fc408_1.cce:1364
....../opp/built-in/op_impl/ai_core/tbe/impl/dynamic/gather_v2.py:1214
....../opp/built-in/op_impl/ai_core/tbe/impl/dynamic/gather_v2.py:1214
related instructions (error occurred before the mark *):
3d08: <not available>
3d0c: <not available>
3d10: <not available>
3d14: <not available>
3d18: <not available>
3d1c: <not available>
3d20: <not available>
3d24: <not available>
3d28: <not available>
*   3d2c: <not available>
For complete instructions, please view /home/tf/info_20230609065654/aicerror_0_20230609065534/
te_gatherv2_657cb48fa1743a43209d7bc779fe8c294760a5b09b3079a3323fdf18376fc408_1.o.txt
```

故障根因

出现该问题，可能由以下原因：

-  算子自身逻辑错误，比如读写一些未分配的地址。

-  编译器错误，算子的逻辑正确，但编译器将其编译成了错误的底层汇编指令，导致芯片报AI Core error。

-  输入数据错误。通常输入数据是作为索引输入，错误的索引导致算子的非法访问。

-  tilingdata数据计算或选择问题。

处理方法

此类问题可以通过单算子复现的方法定位处理：

在执行msaicerr.py工具分析结束后，在执行msaicerr.py工具的同级目录下，会生成 “info_{时间戳}/debug_info.txt”文件、异常算子测试脚本“info_{时间戳}/aicerror_{number}_{时间戳}/test_single_op.py”。

在debug_info.txt文件中异常算子测试脚本的执行命令（命令示例如下），再执行脚本，复现AI Core error问题。

```
Run 'export PYTHONPATH=/usr/local/Ascend/CANN-7.3/tools/msaicerr/:$PYTHONPATH;cd /usr/local/
Ascend/CANN-7.3/tools/msaicerr;python3 /home/xxxxxxx/xxx/info_xxxx/aicerror_xxxx/test_single_op.py' can
test op!
```

说明

该问题需要您收集msaicerr.py工具分析结果信息（info_时间戳目录下所有文件），根据这些文件如果无法定位或解决问题，再通过https://gitee.com/ascend网站提交issue获取帮助。

2.1.5.8 atomic add 精度溢出

分析结果

如果info.txt中给出如下结论，说明是精度溢出导致的AI Core error。

```
Analysis result: success.
"**********************Root cause conclusion******************"
Atomic add has a precision overflow. Check the operator precision.Note that if tasks are concurrently
executed on the NPU, a false warning may be reported.
```

在Device的slog日志（report/*/slog/dev-os-id/[run|debug]/device-os/device-os_*.log）中，检查是否出现"Vm fault failed"关键字，如果没有出现，则确定是 atomic精度溢出问题导致的AI Core Error问题；如果出现，则说明是内存越界问题， 不是atomic精度溢出。slog日志示例如下：

```
2024-02-20-17-07-25/slog/dev-os-0/debug/device-os/device-os_20240122045443091.log:461:[EVENT]
KERNEL(4128,sklogd):2024-01-22-05:03:02.259.649 [klogd.c:253][2572550.901383] [ascend] [ERROR]
[devmm] [devmm_svm_device_fault 438] <kworker/u16:186:9871,9871> Vm fault failed. (hostpid=1885445;
devid=0; vfid=0; ret=64; fault_addr=0x1240f1fa0000; start=0x1240f1fa0000)
```

Atlas A2 训练系列产品/Atlas A2 推理系列产品上，由于硬件优化，不会出现atomic add精度溢出问题。

故障根因

出现该问题，是由于在算子运算过程中，有极端的数据遇到了atomic累加指令， atomic累加时如果出现溢出，则会报0x800000错误。

处理方法

此类问题一般为输入数据错误导致，应通过精度调优手段进行下一步定位。

推理场景下，请参考《应用开发 (C&C++)》中的“精度/性能优化”章节调优精度。

训练场景下，对于TensorFlow框架，请参考《TensorFlow 2.6.5模型迁移》的“精度调优”章节调优精度。

训练场景下，对于PyTorch框架，请参考《PyTorch 训练模型迁移调优指南》调优精度。

2.1.5.9 算子输入输出数据地址异常

分析结果

如果info.txt中给出如下分析结论，一般为地址非法错误：

```
"**********************Root cause conclusion******************"
The input/output memory address of the operator is abnormal (or the original dumped data fails). Check
the framework or application.
```

同时在info.txt文件中“4. Operator Input/Output Memory”处会有如下信息：

```
****************4. Operator Input/Output Memory*******************
*[ERROR]input[1] is out of range
*[ERROR]input[2] is out of range
input[0] addr: 0x124080042000 end_addr:0x124080042100 size: 0x100
input[1] addr: 0xaaaaaaaa end_addr:0xaaaaaab2 size: 0x8
input[2] addr: 0x0 end_addr:0x4 size: 0x4
output[0] addr: 0x124080052000 end_addr:0x124080052008 size: 0x8
arg[4][0x1240003E5070] cannot find alloc log, if it is not tiling_gm, please check
arg[2][0x0] cannot find alloc log, if it is not tiling_gm, please check
workspace_bytes:0
```

故障根因

msaicerr工具检查Device上内存申请成功的地址、Device上内存释放的地址相关的日志，通过计算这两个值的差集确定可用的内存地址范围，如果input、output地址不在这个范围内，则会报错。

处理方法

针对地址非法错误，一般需要确认算子地址是否合法。有以下情况：

1. 如果是离线推理图的输入输出或单算子调用，一般为用户应用程序中申请的地址空间错误，请检查应用源码。

2. 其他情况一般为框架申请的地址空间异常，您需准备好asys工具收集的故障信息和msaicerr工具分析结果文件，再联系技术支持检查定位。您可以获取日志后单击Link联系技术支持。

2.1.5.10 算子输入args 下发前后不一致

分析结果

如果在info.txt中给出如下分析结论，则一般为args错误：

```
"**********************Root cause conclusion******************"
If the arguments are inconsistent before and after operator execution, memory access may be out of
bounds. You are advised to use the memory error detection model to locate the fault.
```

同时在info.txt文件中“4. Operator Input/Output Memory”处会有如下信息：

```
****************4. Operator Input/Output Memory*******************
input[0] addr: 0x124080042000 end_addr:0x124080042100 size: 0x100
input[1] addr: 0x124080022000 end_addr:0x124080022008 size: 0x8
input[2] addr: 0x0 end_addr:0x4 size: 0x4
output[0] addr: 0x0 end_addr:0x8 size: 0x8
workspace_bytes:0
args before execute: [[0x124080042000, 0x124080022000, 0x124080032000, 0x124080052000,
0x1240003e5070, 0x124080010000, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x124080010000, 0x100000001,
0x100000040, 0x100000002]]
args after  execute: [[0x124080042000, 0x124080022000, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0,
0x0, 0x124080010000, 0x100000001, 0x100000040, 0x100000002]]
```

故障根因

观察上面打印的args before execute与args after execute内容，可以发现args在下发前后不一致。args为算子kernel的入参，前几位是输入、输出、workspace、tiling_gm （表示存放tiling数据的内存）的地址，如果args错误，则有可能导致AI Core error。

处理方法

出现上面情况，参考以下方法处理：

打开算子踩内存检测开关（参考下文描述），再通过asys复跑业务收集故障信息，通过https://gitee.com/ascend网站提交issue获取帮助。

推理场景：执行ATC模型转换，通过--op_debug_config调测选项使能内存检测功能。

假设使能Global Memory内存检测功能的配置文件名称为gm_debug.cfg，文件内容配置示例如下：

op_debug_config=ccec_O0,ccec_g,oom

将该文件上传到ATC工具所在服务器，例如上传到$HOME/module，使用示例如下：

--op_debug_config=$HOME/module/gm_debug.cfg

训练场景：通过修改NPU默认配置项npu.global_options().op_debug_config使能内存检测功能。

需要修改默认配置项，在初始化NPU设备前设置全局配置项，调用示例如下：

```
import npu_device as npu
npu.global_options().op_debug_config="/root/gm_debug.cfg"
npu.open().as_default()
```

其中，gm_debug.cfg文件信息为：

op_debug_config = ccec_O0,ccec_g,oom

说明

-  --op_debug_config调测选项的详细介绍请参考《ATC离线模型编译工具》。

-  npu.global_options().op_debug_config配置项的详细介绍请参考《TensorFlow 2.6.5模型迁移》。

2.1.5.11 Dump 数据失败

分析结果

如果在info.txt中给出如下分析结论，则推断为dump数据失败：

```
"**********************Root cause conclusion******************"
The input/output memory address of the operator is abnormal (or the original dumped data fails). Check
the framework or application.
```

同时在info.txt文件中“Dump info”处会有如下信息：

```
***********************5. Operator Dump File Parsing*************************
tiling data in int32: [1, 1, 64, 1, 2, 1, 1]
tiling data in int64: Cannot decode in this dtype
tiling data in float16: [5.960464477539063e-08, 0.0, 5.960464477539063e-08, 0.0, 3.814697265625e-06,
0.0, 5.960464477539063e-08, 0.0, 1.1920928955078125e-07, 0.0, 5.960464477539063e-08, 0.0,
5.960464477539063e-08, 0.0]
Failed to get dump data of error op!
```

故障根因

AI Core Error发生后，框架会在错误的回调里尝试通过输入/输出的地址和大小去 dump一份数据供开发者定位。如果dump失败，则可以推断算子的输入/输出地址有错误：AI Core无法读取这段地址导致了AI Core Error，同时，错误回调中dump功能也无法读取这段地址导致了dump数据失败。

处理方法

出现上面情况，参考以下方法处理：

查看info.txt文件中“4. Operator Input/Output Memory”处的输入/输出地址，同时判断该算子是否为推理中的首算子。

如果为推理首算子，则需要查看用户推理脚本，确认是否为网络分配了足够的地址空间；如果不是首算子，则需要联系技术支持分析错误地址的来源。您可以获取日志后单击Link联系技术支持。

```
****************4. Operator Input/Output Memory*******************
input[0] addr: 0x1240c0047000 end_addr:0x1240c0047100 size: 0x100
input[1] addr: 0x1240c0027000 end_addr:0x1240c0027008 size: 0x8
input[2] addr: 0x1240c0037000 end_addr:0x1240c0037004 size: 0x4
output[0] addr: 0x1240c0057000 end_addr:0x1240c0057008 size: 0x8
```

2.1.5.12 算子输入args 错误

问题现象

Host应用类日志（log/[run|debug]/plog/plog-pid_*.log）中存在如下报错：

```
[ERROR] RUNTIME(85483,python):2024-04-19-18:13:17.186.318 [task_info.cc:1678]85658
PrintErrorInfoForDavinciTask:Aicore kernel execute failed, device_id=0, stream_id=2, report_stream_id=2,
task_id=57783, flip_num=3, fault
kernel_name=RealDiv_ee98c6628030785f610b924ab1557b31_high_precision_210000000, fault kernel info
ext=none, program id=9, hash=10612039229658031084.
[ERROR] RUNTIME(85483,python):2024-04-19-18:13:17.186.336 [task_info.cc:1617]85658 GetArgsInfo:
[AIC_INFO] args(0 to 9) after execute:0x4f453840, 0x124201ea7400, 0x12420240cc00, 0x1241c006dc28,
0x124100011000, 0x1, 0x1, 0x1, 0,
```

故障根因

在plog日志的报错信息中，args(xxxx) after execute部分的日志很关键，需检查args after execute处的参数地址是否合理，如果出现0，可以认定是地址分配错误导致。

在Atlas 训练系列产品上，地址是0x1240开头，如果出现不是0x1240开头的地址则可能异常，需排查。以上报错日志中，在Atlas 训练系列产品上，args after execute处 0x4f453840、0x124201ea7400、0x12420240cc00、0x1241c006dc28等信息，其中第一个参数0x4f453840，非0x1240开头，怀疑该参数地址是Host内存地址而不是 Device内存地址，导致AI Core读取错误。

在Atlas A2 训练系列产品/Atlas A2 推理系列产品上，地址不是0x1240开头，如果出现0x1240开头的地址则可能异常，需排查。

处理方法

需排查训练脚本，对于使用除法的地方，例如使用了cpu_tensor/npu_tensor，由于 cpu_tensor是Host内存地址，而npu_tensor又是Device内存地址，这会导致AI Core读取错误，应将两张都修改为Device内存地址。

2.1.6 参考信息

2.1.6.1 使用msnpureport 工具收集更多AI Core Error 信息

联系技术支持定位一些疑难AI Core Error问题时，除了2.1.3 收集AI Core Error问题信息中收集的信息外，还需借助msnpureport工具获取Device配置信息、设置 TaskSchedule是否自动复位加速器、导出寄存器信息、设置AI Core上任务串联或并行执行、屏蔽指定AI Core或Vector Core上的任务执行等，以便更进一步排查算子问题、 硬件问题。定位问题后，建议恢复配置，以免影响业务性能。

关于msnpureport工具的详细使用方法及约束请参见《msnpureport 工具》中的“查询和设置Device维测配置信息”。应用进程运行过程中不支持使用“查询和设置 Device维测配置信息”中的命令，可能会导致应用进程运行异常或本步骤中的命令执行异常，需应用进程退出后才能使用。

2.1.6.2 手动收集算子编译信息（算子.o 和.json 文件）

先从CANN软件安装路径下查找算子.json和.o文件，CANN软件默认安装路径为/usr/local/Ascend/cann，如果找不到，再从缓存目录下查找，默认为${HOME}/atc_data 目录，如果配置了ASCEND_CACHE_PATH环境变量，则从该环境变量配置的路径下查找。关于环境变量的详细说明及约束，请参见《环境变量参考》。

查找算子.json文件时，以日志中的kernel_name为关键字，但如果kernel_name中包含_mix_aic或_mix_aiv，在搜索时需剔除_mix_aic或_mix_aiv，例如kernel_name为 xxx_mix_aic_kernel0，在搜索时需使用xxx_kernel0关键字来搜索；再例如 kernel_name为xxx_tilingkey_mix_aic，在搜索时需以关键字xxx_tilingkey来搜索。查找命令示例如下，在/usr/local/Ascend/cann目录下查找：

```
# 剔除_mix_aic或_mix_aiv，其中xxxxxx需替换为实际的kernel_name
kernel_name=xxxxxx
kernel_name=$(echo $kernel_name | sed 's/_mix_aic//g' | sed 's/_mix_aiv//g' )
# 找到对应的json文件
find /usr/local/Ascend/cann -name "*.json"|xargs grep -rn $kernel_name
# 将对应的.json文件拷贝到aic_err_info目录中
cp  xxxxxx.json aic_err_info/
```

查找算子.o文件时，以算子.json文件中的binFileName字段值（该值为.o文件名）为关键字搜索。查找命令示例如下，在/usr/local/Ascend/cann目录下查找：

```
# 在json文件中查看"binFileName":xxxxxx获取到.o文件名
find /usr/local/Ascend/cann -name xxxxxx.o
# 将对应的.o文件拷贝到aic_err_info目录中
cp  xxxxxx.o aic_err_info/
```

---

## 2.2 内存OOM问题定位专题

2.2 内存OOM 问题定位专题

2.2.1 内存OOM 问题现象描述

业务使用内存过多引起内存申请失败。

plog日志中的报错示例如下，该示例中，aclrtMallocPhysical用于申请Device上的物理内存，申请内存失败：

```
[ERROR] DRV(4176881,python3.7):2024-06-29-16:19:28.520.037 [ascend][curpid: 4176881, 4176881][drv]
[devmm][share_log_read_in_single_module 634]Msg send failed. (ret=-12; devid=0; vfid=0;
host_pid=4176881)
[ERROR] DRV(4176881,python3.7):2024-06-29-16:19:28.520.085 [ascend][curpid: 4176881, 4176881][drv]
[devmm][halMemCreate 3073]<errno:12, 6> Mem create failed. (ret=6; size=20971520; side=1; devid=0)
[ERROR] RUNTIME(4176881,python3.7):2024-06-29-16:19:28.521.874 [npu_driver.cc:5757]4176881
MallocPhysical:[INIT][DEFAULT][drv api]halMemCreate failed. drvRetCode=6.
[ERROR] RUNTIME(4176881,python3.7):2024-06-29-16:19:28.521.933 [api_c.cc:4738]4176881
rtMallocPhysical:[INIT][DEFAULT]ErrCode=207001, desc=[driver error:out of memory],
InnerCode=0x7020016
[ERROR] RUNTIME(4176881,python3.7):2024-06-29-16:19:28.521.939
[error_message_manage.cc:53]4176881 FuncErrorReason:[INIT][DEFAULT]report error module_type=3,
module_name=EE8888
[ERROR] RUNTIME(4176881,python3.7):2024-06-29-16:19:28.521.947
[error_message_manage.cc:53]4176881 FuncErrorReason:[INIT][DEFAULT]rtMallocPhysical execute failed,
reason=[driver error:out of memory]
[ERROR] ASCENDCL(4176881,python3.7):2024-06-29-16:19:28.521.991 [memory.cpp:634]4176881
aclrtMallocPhysical: [INIT][DEFAULT]malloc physical memory failed, runtime result = 207001
```

若Device侧系统内存不足，从Device导出的syslog日志（{日志导出目录}/{时间戳目录}/message/dev-os-{id}/messages.*）中存在oom关键字，示例如下：

```
(none) kern.info kernel: [144171.324674][T28699] [kbox] catch oom event on cpu 0.
(none) kern.info kernel: [144171.324682][T28699] [kbox] catch oom event, start logging, idx: 2120, time:
2024-06-29 16:19:28.253015
```

2.2.2 内存OOM 问题定位思路

您可以按如下步骤定位问题，若无法解决问题，再联系技术支持。您可以获取日志后单击Link联系技术支持。

准备阶段，需收集CANN日志文件。如何收集CANN日志文件（包括应用类日志、 Device侧系统类日志），请参见2.2.3 收集内存OOM问题信息。收集的日志所存放的目录，下文以${HOME}/err_log_info/为例。

定位阶段如下：

步骤1 排查C语言原生接口问题。

用户检查应用程序中是否使用C标准接口malloc/memset等申请Host内存，若使用C标准接口申请Host内存，可使用第三方asan工具检测内存问题并优化代码逻辑。

步骤2 排查CANN内存申请问题。

在Host应用类日志中${HOME}/err_log_info/log/[run|debug]/plog/plog-pid_*.log 中，找到发生OOM问题附近时间的日志，根据报错接口判断问题类别。

-  如果报错处的提示信息使用CANN提供的aclrtMallocHost接口申请Host内存，则是因为Host内存问题导致OOM。

针对该场景的问题，则可在日志中搜索“mem_stats”关键字，查看各组件申请内存的统计信息，日志分析方法请参见2.2.4.2 查看CANN各组件内存统计信息， 若各组件占用的内存不符合预期，需联系技术支持进一步定位问题。

-  如果报错处的提示信息是使用CANN提供的aclrtMalloc、aclrtMallocPhysical、 hi_mpi_dvpp_malloc等接口申请Device内存，则是因为Device内存问题导致 OOM。

针对该场景的问题，可在日志中搜索“mem_stats”关键字，查看各组件或框架申请内存的统计信息，日志分析方法请参见2.2.4.2 查看CANN各组件内存统计信息，若各组件占用的内存不符合预期，需联系技术支持进一步定位问题。

-  其它报错提示信息，一般是因为Device业务进程异常导致OOM，可在日志中搜索 “DEV_PROC_MEM”关键字，查看各业务进程的内存统计信息，日志分析方法请参见2.2.4.3 查看Device业务进程内存统计信息，若业务进程占用的内存不符合预期，需联系技术支持进一步定位问题。

----结束

2.2.3 收集内存OOM 问题信息

支持用户手动收集、工具自动收集两种方式。

-  用户手动收集：收集Host、Device日志和文件，仅收集最小集信息。

-  工具自动收集：在Host服务上，使用asys工具收集所有故障相关信息，包括安装版本信息、Device健康状态信息、dump文件、算子编译信息、全量日志文件等。

注意：asys工具使用场景有限，集群、容器、虚拟机、云场景不支持asys工具一键式收集故障信息。

用户手动收集方法

收集应用类日志、Device侧系统类日志和其他维测信息，详细步骤如下：

1. 在Host服务器规划一个存放日志的目录，例如${HOME}/err_log_info/。

2. 应用类日志的默认路径为Host服务器的${HOME}/ascend/log目录。将日志文件移动至err_log_info目录下: mv ${HOME}/ascend/log ${HOME}/err_log_info/

3. 使用msnpureport工具将Device侧系统类日志和其他维测信息导出到Host侧，包括slog日志、syslog日志、黑匣子等。
\# 在${HOME}/err_log_info目录下创建一个存放日志和文件的目录 cd ${HOME}/err_log_info mkdir report

```
# 在report目录下执行msnpureport命令
cd report
msnpureport -f
```

关于日志级别、日志路径以及日志文件的详细介绍请参见《日志参考》。

工具自动收集方法

asys工具的使用约束请参见3.1.1 asys工具功能及约束，在使用asys工具前需先安装、 配置asys工具，请先参见3.1.2 asys工具环境准备处的前提条件说明。

asys工具命令示例如下，执行asys collect命令，收集故障信息：

asys collect --output="path"

output表示收集信息所存放的目录，详细参数说明及约束请参见3.1.3 故障信息收集。

2.2.4 日志分析手段&典型案例

2.2.4.1 使用第三方asan 工具检测内存错误问题

asan是一款面向C/C++语言的第三方内存错误问题检查工具，可以检测使用已释放内存、内存越界、内存泄漏等问题，gcc4.8以上版本中已包含asan工具，无需单独安装。

步骤1 查找到asan库的路径。

可参考以下示例命令查找： find 待查找目录 -name "libasan*"

本节以asan库在/usr/lib64/libasan.so.6.0.0路径下为例。

步骤2 执行应用程序时带上asan库的路径。

可参考以下示例命令（main表示应用程序的可执行文件，需根据实际情况修改）：

LD_PRELOAD=/usr/lib64/libasan.so.6.0.0 ./main

步骤3 应用程序执行时，若asan检查出了内存问题，用户可参考asan打印日志分析代码问

题。

asan检测出内存泄漏的报错日志示例如下，表示使用malloc接口申请10M内存，但没有使用free接口释放：

```
ERROR: LeakSanitizer: detected memory leaks
Direct leak of 10485760 byte(s) in 1 object(s) allocated from:
    #0 0xffff98d55034 in malloc (/usr/lib64/libasan.so.6.0.0+0xa5034)
    #1 0xffff93de3500 in SvmInit (/usr/local/Ascend/driver/lib64/driver/libascend_hal.so+0xf3500)
    #2 0xffff9975da48  (/lib/ld-linux-aarch64.so.1+0x3a48)
    #3 0xffff9975db30  (/lib/ld-linux-aarch64.so.1+0x3b30)
    #4 0xffff98c2d190 in _dl_catch_exception (/usr/lib64/libc.so.6+0x12c190)
    #5 0xffff99765f58  (/lib/ld-linux-aarch64.so.1+0xbf58)
    #6 0xffff98c2d130 in _dl_catch_exception (/usr/lib64/libc.so.6+0x12c130)
    #7 0xffff997662c4  (/lib/ld-linux-aarch64.so.1+0xc2c4)
    #8 0xffff98b7c180  (/usr/lib64/libc.so.6+0x7b180)
    #9 0xffff98c2d130 in _dl_catch_exception (/usr/lib64/libc.so.6+0x12c130)
    #10 0xffff98c2d1fc in _dl_catch_error (/usr/lib64/libc.so.6+0x12c1fc)
    #11 0xffff98b7bc5c  (/usr/lib64/libc.so.6+0x7ac5c)
    #12 0xffff98b7c254 in dlopen (/usr/lib64/libc.so.6+0x7b254)
    #13 0xffff98cfb5d0  (/usr/lib64/libasan.so.6.0.0+0x4b5d0)
```

----结束

2.2.4.2 查看CANN 各组件内存统计信息

1. 查看并解读日志

```
关键字：host侧用户态plog日志中搜索“mem_stats”，搜索结果示例如下所
示：
[INFO] DRV(4176893,python3.7):2024-06-29-16:19:28.436.386 [ascend][curpid: 4176893, 4185695]
[drv][devmm][_svm_mem_stats_show 148]SVM_MEM Mem stats (Bytes).
(module_name=RUNTIME; module_id=7; current_alloced_size=19927040;
alloced_peak_size=19927040; alloc_cnt=37; free_cnt=0)
[INFO] DRV(4176893,python3.7):2024-06-29-16:19:28.436.393 [ascend][curpid: 4176893, 4185695]
[drv][devmm][_svm_mem_stats_show 148]DEV_MEM dev6 Mem stats (Bytes).
(module_name=HCCL; module_id=3; current_alloced_size=419467264; alloced_peak_size=419500032;
alloc_cnt=6; free_cnt=2)
[INFO] DRV(4176893,python3.7):2024-06-29-16:19:28.436.401 [ascend][curpid: 4176893, 4185695]
[drv][devmm][_svm_mem_stats_show 148]DEV_MEM dev6 Mem stats (Bytes). (module_name=APP;
module_id=33; current_alloced_size=64680361984; alloced_peak_size=64680361984; alloc_cnt=3113;
free_cnt=0)
```

日志级别：ERROR级别（申请内存失败时）、进程退出时也会打印内存统计信息

打印格式：[内存属性] Mem stats (Bytes). (module_name=[模块名]; module_id=[id]; current_alloced_size=[size]; alloced_peak_size=[size]; alloc_cnt=[size]; free_cnt=[size])

– 内存属性：SVM_MEM（支持缺页的地址，CANN内部使用）、DEV_MEM （dev内存）、HOST_MEM（host内存）、DVPP_MEM（dvpp内存）；

– module_name：例如GE、RUNTIME、DVPP等；

– current_alloced_size：该模块当前已占用的内存大小(Bytes)；

– alloced_peak_size：该模块已占用的内存峰值大小(Bytes)；

– alloc_cnt：申请内存的次数；

– free_cnt：释放内存的次数。如果释放次数与申请次数不匹配，则需排查内存使用是否合理，例如上层业务框架通过内存池方式管理内存、内存泄漏。

2. 查找哪个组件申请内存增加导致的oom

– 如果用户是第一次运行应用，则通过日志中的内存统计信息分析各组件占用的内存是否符合预期或超出硬件物理内存，若不符合预期或超出硬件物理内存，则需要调整代码逻辑或重新规划内存使用。

例如，以参数量13B大模型为例，其中，B是Billion，代表十亿参数，13B就是130亿参数，每个参数全精度是float32，占用32位bit，也就是4Byte字节，1GB=10243Byte，那么13B模型占用13 * 109 * 4Byte ÷ 10243 ≈ 48.4GB，如果说当前硬件内存只有50G左右，那运行模型时大概率会超出硬件物理内存，而导致OOM。

– 如果非首次运行应用，则可将历史成功的版本与当前失败的版本对比，查看对应内存属性（大多数问题都是申请dev内存不足，查看DEV_MEM属性的打印），各模块的alloced_peak_size峰值内存，找到峰值增加的组件，哪个组件申请的内存与历史成功版本差距大，可重点分析。

历史成功版本的内存统计信息示例（APP申请约2G内存）：

```
[INFO] DRV(4052516,main_aarch64):2024-07-08-22:27:45.354.856 [ascend][curpid: 4052516,
4052516][drv][devmm][_svm_mem_stats_show 148]DEV_MEM dev0 Mem stats (Bytes).
(module_name=RUNTIME; module_id=7; current_alloced_size=44138496;
alloced_peak_size=44138496; alloc_cnt=18; free_cnt=0)
[INFO] DRV(4052516,main_aarch64):2024-07-08-22:27:45.354.866 [ascend][curpid: 4052516,
4052516][drv][devmm][_svm_mem_stats_show 148]DEV_MEM dev0 Mem stats (Bytes).
(module_name=APP; module_id=33; current_alloced_size=2078195712;
alloced_peak_size=2078195712; alloc_cnt=996; free_cnt=0)
```

当前问题版本的内存统计信息示例（APP申请约20G内存）：

```
[INFO] DRV(4052522,main_aarch64):2024-07-09-22:47:56.352.884 [ascend][curpid: 4052522,
4052522][drv][devmm][_svm_mem_stats_show 148]DEV_MEM dev0 Mem stats (Bytes).
(module_name=RUNTIME; module_id=7; current_alloced_size=44138496;
alloced_peak_size=44138496; alloc_cnt=18; free_cnt=0)
[INFO] DRV(4052522,main_aarch64):2024-07-09-22:47:56.352.894 [ascend][curpid: 4052522,
4052522][drv][devmm][_svm_mem_stats_show 148]DEV_MEM dev0 Mem stats (Bytes).
(module_name=APP; module_id=33; current_alloced_size=20781957120;
alloced_peak_size=20781957120; alloc_cnt=996; free_cnt=0)
```

注意事项：

– 若统计信息处module_name为APP的组件占用内存多，表示用户的应用进程占用内存多，用户需分析已申请内存和预估值的差距，若差距较大，用户需分析原因、排查并优化应用代码中内存申请的逻辑。

– 若module_name为GE、RUNTIME、HCCL等组件，表示CANN组件占用的内存，在分析CANN各组件内存是否占用过多时，可参考如下内存占用值：
-  训练场景下，针对不同框架CANN各组件占用的内存不同，以Pytorch框架场景为例，关键组件占用的内存参考值如下，供分析问题时参考，若 CANN组件占用内存较大，则需联系技术支持分析：

○ GE：约3M

○ RUNTIME：约26M

○ HCCL：HCCL占用内存 = 通信链路占用内存 + 缓冲区内存，通信链路占用的内存与集群规模、通信链路有关，缓冲区占用的内存与通信域个数、单个通信域占用的缓冲区大小有关。

例如，集群中有1024个server，需建立10个通信链路，3个通信域， 每个通信域占用“2 * HCCL_BUFFSIZE”大小的收发内存 （HCCL_BUFFSIZE是环境变量，由用户配置，默认值200M）， 则：单算子模式下通信链路占用的内存 = 通信链路个数 * 4M =10 * 4M = 40M，图模式下通信链路占用的内存 = 通信链路个数 * 图里的算子个数 * 0.3M = 10 * 图里的算子个数 * 0.3M = 图里的算子个数 * 3M，缓冲区内存 = 通信域个数 * 每个通信域占用的收发内存 =3 * 2 * 200M
-  推理场景下，以Pytorch模型为例，转换为适配AI处理器的离线模型进行推理时，关键组件占用的内存参考值如下，供分析问题时参考，若 CANN组件占用内存较大，则需联系技术支持分析：

○ GE：约86M

○ RUNTIME：约18M

– 可使用《算子开发工具》中的msSanitizer内存检测工具排查用户应用的内存问题，不过该工具当前仅支持Atlas A2训练系列产品/Atlas 800I A2推理产品、Atlas 推理系列产品。

2.2.4.3 查看Device 业务进程内存统计信息

1. 查看并解读日志

```
关键字：host侧用户态plog日志中搜索“DEV_PROC_MEM”，搜索结果示例如下
所示：
run/plog/plog-4176893_20240629161823165.log:474:[INFO]
DRV(4176893,python3.7):2024-06-29-16:19:29.085.761 [ascend][curpid: 4176893, 4185695][drv]
[devmm][svm_mem_stats_show_device_proc_mem 358]DEV_PROC_MEM dev6 Mem stats (Bytes).
(module_name=AICPU; module_id=36; total_size=75464704)
run/plog/plog-4176893_20240629161823165.log:475:[INFO]
DRV(4176893,python3.7):2024-06-29-16:19:29.085.765 [ascend][curpid: 4176893, 4185695][drv]
[devmm][svm_mem_stats_show_device_proc_mem 358]DEV_PROC_MEM dev6 Mem stats (Bytes).
(module_name=CUSTOM; module_id=76; total_size=75464704)
```

DEV_PROC_MEM表示Device侧进程，module_name用于区分Device侧的不同进程（例如AI CPU进程、自定义算子CUSTOM进程、HCCP进程等），total_size 表示不同进程占用物理内存的情况，包括这些进程本身malloc占用的常驻物理内存，还包括这些进程调buff申请接口申请的sharepool类型内存。

2. 查找哪个Device业务进程申请内存增加导致的oom

– 如果用户是第一次运行应用，则通过日志中的内存统计信息分析各进程占用的内存是否符合预期或超出硬件物理内存，若不符合预期或超出硬件物理内存，则需联系技术支持进一步定位。

– 如果非首次运行应用，则可将历史成功的版本与当前失败的版本对比，查看哪个业务进程申请的内存与历史成功版本差距大，可重点分析。

历史成功版本的内存统计信息示例（AI CPU进程申请约72M内存）：

```
[INFO] DRV(4052516,main_aarch64):2024-07-08-22:27:45.334.457 [ascend][curpid: 4052516,
4052516][drv][devmm][svm_mem_stats_show_device_proc_mem 358]DEV_PROC_MEM dev0
Mem stats (Bytes). (module_name=AICPU; module_id=36; total_size=75505664)
[INFO] DRV(4052516,main_aarch64):2024-07-08-22:27:45.334.461 [ascend][curpid: 4052516,
4052516][drv][devmm][svm_mem_stats_show_device_proc_mem 358]DEV_PROC_MEM dev0
Mem stats (Bytes). (module_name=CUSTOM; module_id=76; total_size=75505664)
```

当前问题版本的内存统计信息示例（AI CPU进程申请约150M内存）：

```
[INFO] DRV(4052533,main_aarch64):2024-07-08-22:47:49.335.448 [ascend][curpid: 4052533,
4052533][drv][devmm][svm_mem_stats_show_device_proc_mem 358]DEV_PROC_MEM dev0
Mem stats (Bytes). (module_name=AICPU; module_id=36; total_size=157286400)
[INFO] DRV(4052533,main_aarch64):2024-07-08-22:47:49.335.458 [ascend][curpid: 4052533,
4052533][drv][devmm][svm_mem_stats_show_device_proc_mem 358]DEV_PROC_MEM dev0
Mem stats (Bytes). (module_name=CUSTOM; module_id=76; total_size=75505664)
```

---

## 2.3 进程中断问题定位专题

2.3 进程中断问题定位专题

2.3.1 进程中断问题现象描述

应用进程异常退出，一般主要由于以下原因导致：

-  接口报错：plog日志中是否存在"acl***" 、“[drv api]”、“rt***”等接口报错；

-  任务执行出错：plog日志中存在“fault kernel_name”、“Task run failed”等报错；

-  TaskScheduler CPU心跳丢失：plog日志中存在“Device lost heartbeat”报错， 且黑匣子日志存在“HEARTBEAT EXCEPTION”关键报错；

-  Control CPU心跳丢失：syslog日志中存在“fatal panic”关键报错；

-  内存资源未及时释放：plog日志中存在“RESOURCE_ALLOC_FAIL”报错。

2.3.2 进程中断问题定位思路

您可以按如下步骤定位问题，若无法解决问题，再联系技术支持。您可以获取日志后单击Link联系技术支持。

准备阶段，需收集CANN日志文件。如何收集CANN日志文件（包括应用类日志、 Device侧系统类日志），请参见2.3.3 收集进程中断问题信息。收集的日志所存放的目录，下文以${HOME}/err_log_info/为例。

定位阶段如下：

在Host应用类日志中${HOME}/err_log_info/log/[run|debug]/plog/plog-pid_*.log 中，执行grep -rn "ERROR"命令，若首报错存在错误码（但E*9***类的错误除外，这部分错误码表示系统内部错误码），可以参见错误码参考中解决方法尝试解决，若无法解决再联系技术支持；若首报错不存在错误码，则继续下面的步骤排查问题。

步骤1 排查接口使用类错误。

从收集的Host应用类日志中，找到发生进程中断问题附近时间的日志${HOME}/err_log_info/log/[run|debug]/plog/plog-pid_*.log，检查日志中是否存在"acl***" 、 “[drv api]”、“rt***”等接口报错，若不存在，则跳转到步骤2继续排查；若存在对外发布接口的报错（一般acl开头的接口是对外接口），则需根据对应的API参考检查接口使用说明、参数说明，其它内部接口报错需联系技术支持进一步定位，典型问题案例请参见2.3.4.1 调用SetDevice接口错误导致无可用Context、2.3.4.2 rtMemcpyAsync异步参数校验报错。

步骤2 排查任务执行错误。

按本步骤中的内容先排查算子执行类的任务报错，再排查其它任务执行报错，若存在任务执行报错，则需提供对应报错信息，联系技术支持进一步定位问题；若不存在， 则跳转到步骤3继续排查。

1. 在Host应用类日志中${HOME}/err_log_info/log/[run|debug]/plog/plog-pid_*.log中，执行grep -rn "fault kernel_name"命令或执行grep -rn "kernelName"命令搜索关键字，若存在“fault kernel_name”关键字且其为首报错或者在“kernelName”关键字处存在报错，那么表示算子执行报错，这时需获取报错处的kernel名称，联系技术支持进一步定位问题；

```
–
存在“fault kernel_name”首报错的日志示例：
[ERROR] RUNTIME(539029,python3):2024-03-25-11:22:02.462.276 [stream.cc:1509]539029
GetError:[INIT][DEFAULT]Stream Synchronize failed, stream_id=2, retCode=0x31, [vector core
exception].
[ERROR] RUNTIME(539029,python3):2024-03-25-11:22:02.462.315 [stream.cc:1512]539029
GetError:[INIT][DEFAULT]report error module_type=5, module_name=EZ9999
[ERROR] RUNTIME(539029,python3):2024-03-25-11:22:02.462.346 [stream.cc:1512]539029
GetError:[INIT][DEFAULT]Aicore kernel execute failed, device_id=0, stream_id=2,
report_stream_id=2, task_id=1, flip_num=0, fault
```

kernel_name=Add_ee98c6628030785f610b924ab1557b31_high_performance_210000000, fault kernel info ext=none, program id=0, hash=11042444066001143980. [INFO] GE(539029,python3):2024-03-25-11:22:02.462.391 [error_manager.cc:306]539029 ReportInterErrMessage:report error_message, error_code:EZ9999, work_stream_id:53903439029, error_mode:0 [ERROR]
RUNTIME(539029,python3):2024-03-25-11:22:02.462.626 [stream.cc:1512]539029 GetError:[INIT][DEFAULT]report error module_type=5, module_name=EZ9999 [ERROR] RUNTIME(539029,python3):2024-03-25-11:22:02.462.650 [stream.cc:1512]539029 GetError:[INIT][DEFAULT][AIC_INFO] after execute:args print end [INFO] GE(539029,python3):2024-03-25-11:22:02.462.677 [error_manager.cc:306]539029
ReportInterErrMessage:report error_message, error_code:EZ9999, work_stream_id:53903439029, error_mode:0 [ERROR] RUNTIME(539029,python3):2024-03-25-11:22:02.462.840 [logger.cc:488]539029 StreamSynchronize:[INIT][DEFAULT]Stream synchronize failed, stream_id=2 [ERROR] RUNTIME(539029,python3):2024-03-25-11:22:02.462.883 [api_c.cc:782]539029
rtStreamSynchronize:[INIT][DEFAULT]ErrCode=507035, desc=[vector core exception], InnerCode=0x715005e [ERROR] RUNTIME(539029,python3):2024-03-25-11:22:02.462.913 [error_message_manage.cc:53]539029 FuncErrorReason:[INIT][DEFAULT]report error module_type=3, module_name=EE8888 – 在“kernelName”关键字处存在报错的日志示例： [ERROR] RUNTIME(3280125,python3):2023-12-11-11:42:58.805.278
[task_info.cc:8323]3280125 DoCompIeteSuccForFftspIusTask:[LOAD][LOAD]fftsplus report error, retcode=0x10f,  [fftsplus task exception]. [ERROR] RUNTIME(3280125,python3):2023-12-11-11:42:58.805.293 [stream.cc:1463]3280125 GetError:[LOAD][LOAD]Stream Synchronize failed,  stream_id = 2,  retcode=0x10f,  [fftsplus task exception]. [ERROR]
RUNTIME(3280125,python3):2023-12-11-11:42:58.805.409 [task_info.cc:8196]3280125 PrintAicAivErrorInfoForFftsPlusTask:[LOAD][LOAD]fftsplus task execute failed,  dev_id=0, stream_id=2, task_id=1948, context_id=0, thread_id=0,  err_type=11[fftsplus aicore error], pcStart=0x124dbce99914, kernelName:IncreFlashAttetion_b79da629624fb10fa525b749f186c95f_high_performance_18_mix_aic
[ERROR] RUNTIME(3280125,python3):2023-12-11-11:42:58.805.476 [task_info.cc:8196]3280125 TaskFailCallBackForFftsPlusTask:[LOAD][LOAD]fftsplus streamId=2, taskId=1948, context_id=0, expandtype=1, rtCode=0x715006c,[fftsplus task exception] [ERROR] RUNTIME(3280125,python3):2023-12-11-11:42:58.805.551 [engine.cc:3890]3280125 StarsResumeRtsq:[LOAD][LOAD]stop scheduling in abort
failure mode: stream_id=2, sq_id=2, sq_head=1948, task_id=1948, taskType=52. [TRACE] GE(3280125,python3):2023-12-11-11:42:58.833.094 [status:STOP] [ge_api.cc:851]3280125 RunGraphWithStreamAsync:Session run graph with stream async finished. [ERROR] RUNTIME(3280125,python3):2023-12-11-11:42:58.841.081 [stream.cc:1463]3280125 GetError:[LOAD][LOAD]Stream Synchronize failed,
stream_id=2, retCode=0x10f, [fftsplus task exception]. [ERROR] RUNTIME(3280125,python3):2023-12-11-11:42:58.841.113 [stream.cc:1466]3280125 GetError:[LOAD][LOAD]report error module_type=7, module_name=EE9999 [ERROR] RUNTIME(3280125,python3):2023-12-11-11:42:58.841.126 [stream.cc:1466]3280125 GetError:[LOAD][LOAD]fftsplus task execute failed, dev_id=0, stream_id=2,
task_id=1948, context_id=0, thread_id=0. 2. 在Host应用类日志中${HOME}/err_log_info/log/[run|debug]/plog/plog-pid_*.log中，若存在“Task run failed”关键字，且其为首报错，那么表示CANN 内部组件执行任务报错。 此时可以先使用ascend-dmi工具的故障诊断功能压测，提供压测报告以及报错日志，联系技术支持进一步定位问题。若暂时不具备压测环境，也可以在联系技术支持时提供报错日志，由技术支持进一步定位后，再决定是否进行压测。ascend-dmi工具在MindCluster ToolBox软件包中，该软件与CANN的配套关系请单击 Link查询，ascend-dmi工具的安装及详细使用指导请参见Link。
日志报错处的sqe_type表示报错组件或模块，当首错的sqe_type是notify wait 时，注意区分是否为模型里的算子报错，在下面plog中查看Error报错，然后再继续搜索“fault kernel_name”找到具体报错的算子。 报错日志示例如下：

```
[ERROR]  RUNTIME(2237671,python3) :2024-01-02-11:47:51.222.069 [ engine.CC:4057 ]2479231
ProcLogicCqReport:[EXEC][EXEC]Task run failed, device_id=5,  stream_id=6,  task_id=73,
sqe_type=0(ffts), errType=0x1(task exception), sqSwStatus=0
[ERROR]  RUNTIME(2237671,python3) :2024-01-02-11:47:52.260.748
[device_error_proc.cc:1166]2479231 ProcessStarsCoreErrorInfo:[EXEC][EXEC]report error
module_type=5, module_name=EZ9999
[ERROR]  RUNTIME(2237671,python3) :2024-01-02-11:47:52.260.832
[device_error_proc.cc:1166]2479231 ProcessStarsCoreErrorInfo:[EXEC][EXEC]The error from
device(chipId:5, dieId:0), serial number is 4, there is an aivec error exception, core id is 4, error code =
0x800000, dump info: pc start: 0x1240c144412c, current: 0x1240c1444210, vec error infor
0x5104540702, mte error info: 0x1003000072, ifu error info: 0x4289505b1ac00, ccu error info:
0x172d1b826001020, cube error info: 0, biu error info:0, aic error mask: 0x6500020bd000288, para
base: 0x124100043000.
[ERROR]  RUNTIME(2237671,python3) :2024-01-02-11:47:52.260.911
[device_error_proc.cc:1178]2479231 ProcessStarsCoreErrorInfo:[EXEC][EXEC]report error
module_type=5, module_name=EZ9999
[ERROR]  RUNTIME(2237671,python3) :2024-01-02-11:47:52.260.922
[device_error_proc.cc:1178]2479231 ProcessStarsCoreErrorInfo:[EXEC][EXEC]The extend info: errorcode:
(0x800000, 0, 0) errorStr: The DDR address of the MTE instruction is out of range. fixp_error0 info:
0x3000072, fixp_error1: 0x10 fsmId:0, tslot:0, thread:0, ctxid:0, blk:0, sublk:0, subErrType:4
```

步骤3 排查心跳丢失问题。

-  Host应用类日志${HOME}/err_log_info/log/[run|debug]/plog/plog-pid_*.log中存在“Device lost heartbeat”关键字，且Device侧黑匣子日志history.log（在${HOME}/err_log_info/report/*/hisi_logs目录下）中存在“HEARTBEAT EXCEPTION”关键字，则表示TaskScheduler CPU心跳丢失，需联系技术支持进一步定位问题。

-  Device侧syslog日志（${HOME}/err_log_info/report/*/message目录下）中存在 “fatal panic”关键字，则表示Control CPU心跳丢失，需要联系技术支持进一步定位问题。

-  Host应用类日志${HOME}/err_log_info/log/[run|debug]/plog/plog-pid_*.log日志中存在“RESOURCE_ALLOC_FAIL”关键字，表示存在资源未释放的情况，需检查应用程序的代码逻辑，在内存等资源使用完成后，需及时释放。

----结束

2.3.3 收集进程中断问题信息

支持用户手动收集、工具自动收集两种方式。

-  用户手动收集：收集Host、Device日志和文件，仅收集最小集信息。

-  工具自动收集：在Host服务上，使用asys工具收集所有故障相关信息，包括安装版本信息、Device健康状态信息、dump文件、算子编译信息、全量日志文件等。

注意：asys工具使用场景有限，集群、容器、虚拟机、云场景不支持asys工具一键式收集故障信息。

用户手动收集方法

收集应用类日志、Device侧系统类日志和其他维测信息，详细步骤如下：

1. 在Host服务器规划一个存放日志的目录，例如${HOME}/err_log_info/。

2. 应用类日志的默认路径为Host服务器的${HOME}/ascend/log目录。将日志文件移动至err_log_info目录下： mv ${HOME}/ascend/log ${HOME}/err_log_info/

3. 使用msnpureport工具将Device侧系统类日志和其他维测信息导出到Host侧，包括slog日志、syslog日志、黑匣子等。
\# 在${HOME}/err_log_info目录下创建一个存放日志和文件的目录 cd ${HOME}/err_log_info mkdir report

```
# 在report目录下执行msnpureport命令
cd report
msnpureport -f
```

关于日志级别、日志路径以及日志文件的详细介绍请参见《日志参考》。

此外，技术支持在定位问题时，可能还需要现场业务信息以及用户操作日志，现场业务信息是指现场跑的业务是单算子、模型推理还是模型训练，如果是训练，训练的集群规模是多大等，用户操作日志是指用户在Host服务器上操作记录。技术支持会根据这部分内容了解现场基本信息、是否存在用户手动中断进程的操作等。

工具自动收集方法

asys工具的使用约束请参见3.1.1 asys工具功能及约束，在使用asys工具前需先安装、 配置asys工具，请先参见3.1.2 asys工具环境准备处的前提条件说明。

asys工具命令示例如下，执行asys collect命令，收集故障信息：

asys collect --output="path"

output表示收集信息所存放的目录，详细参数说明及约束请参见3.1.3 故障信息收集。

2.3.4 典型案例

2.3.4.1 调用SetDevice 接口错误导致无可用Context

问题现象

参见2.3.3 收集进程中断问题信息收集日志文件，收集的日志所存放的目录，下文以${HOME}/err_log_info/为例。

Host应用类日志（${HOME}/err_log_info/log/[run|debug]/plog/plog-pid_*.log）日志中存在“ctx is NULL” 、“context pointer null”关键词，日志示例如下：

```
104069:[ERROR]RUNTIME(2977549,test_incre):2024-02-21-10:24:27.965.879[api_impl.cc:5544]2978321
CtxGetSysParamOpt:report error module_type=3,
module_name=EE8888
104070:[ERROR]RUNTIME(2977549,test_incre):2024-02-21-10:24:27.965.886[api_impl.cc:5544]2978321
CtxGetSysParamOpt:ctx is null!
104072:[ERROR]RUNTIME(2977549,test_incre):2024-02-21-10:24:27.966.091[api_c.cc:5200]2978321
rtCtxGetSysParamOpt:ErrCode=107002, desc=[context pointer null],InnerCode=0x7070001
104074:
[ERROR]RUNTIME(2977549,test_incre):2024-02-21-10:24:27.966.116[error_message_manage.cc:48]2978321
FuncErrorReason:rtCtxGetSysParamOpt execute
failed, reason=[context pointer null]
104080:[ERROR]RUNTIME(2977549,test_incre):2024-02-21-10:24:27.966.770[api_impl.cc:5553]2978321
CtxGetOverflowAddr:report error module_type=3,
module_name=EE8888
```

故障根因

SetDevice操作相关的接口调用异常，导致无可用Context。

acl对应接口：aclrtSetDevice

runtime对应接口为：rtSetDevice/rtSetDeviceEx

解决方法

执行export ASCEND_GLOBAL_LOG_LEVEL=1命令将日志级别设置为info后，重新执行业务、收集日志后，在plog日志中搜索关键字“SetDevice”，排查是否存在如下错误的SetDevice调用方式，并根据排查场景优化代码逻辑。

-  如果能搜索到“SetDevice”，需排查以下代码逻辑：

– 是否运行环境上Device异常，导致无法创建Context；

错误场景举例：做了SetDevice，但是运行环境上没有Device设备。

```
[root@localhost plog]# grep -rn "SetDevice"
plog-27441_20240221060831113.log:2210:[INFO]
ASCENDCL(28980,python3):2024-02-21-06:08:31.254.432 [device.cpp:148]28980 aclrtSetDevice:
start to execute aclrtSetDevice, deviceId = 0
plog-27441_20240221060831113.log:2231:[INFO]
RUNTIME(28980,python3):2024-02-21-06:08:31.254.750 [api_c.cc:1798] 28980 rtSetDevice:
There is no devId, do nothing.
plog-27441_20240221060831113.log:2235:[WARNING]
ASCENDCL(28980,python3):2024-02-21-06:08:31.254.818 [device.cpp:157]28980 aclrtSetDevice:
update platform info with device failed, deviceId = 0
plog-27441_20240221060831113.log:2236:[INFO]
ASCENDCL(28980,python3):2024-02-21-06:08:31.254.828 [device.cpp:160]28980 aclrtSetDevice:
successfully execute aclrtSetDevice, deviceId = 0
plog-27441_20240221060831113.log:6861:[INFO]
RUNTIME(28980,python3):2024-02-21-06:08:31.529.819 [api_c.cc:1798] 29157 rtSetDevice:
There is no devId, do nothing.
plog-27441_20240221060831113.log:11191:[INFO]
RUNTIME(28980,python3):2024-02-21-06:08:40.390.084 [api_c.cc:1798] 29157 rtSetDevice:
There is no devId, do nothing.
plog-27441_20240221060831113.log:36695:[INFO]
RUNTIME(28980,python3):2024-02-21-06:08:58.721.291 [api_c.cc:1798] 28980 rtSetDevice:
There is no devId, do nothing.
plog-27441_20240221060831113.log:36738:[INFO]
RUNTIME(28980,python3):2024-02-21-06:08:58.729.533 [api_c.cc:1798] 28980 rtSetDevice:
There is no devId, do nothing.
plog-27441_20240221060831113.log:36781:[INFO]
RUNTIME(28980,python3):2024-02-21-06:08:58.736.987 [api_c.cc:1798] 28980 rtSetDevice:
There is no devId, do nothing.
plog-27441_20240221060831113.log:36796:[INFO]
RUNTIME(28980,python3):2024-02-21-06:08:58.754.905 [api_c.cc:1798] 28980 rtSetDevice:
There is no devId, do nothing.
plog-27441_20240221060831113.log:561:[INFO]
RUNTIME(30104,host_cpu_executor):2024-02-21-06:08:41.913.634 [api_c.cc:1798] 30104
rtSetDevice: There is no devId, do nothing.
plog-27441_20240221060831113.log:9522:[INFO]
HCCL(30104,host_cpu_executor):2024-02-21-06:08:55.769.345 [hccl_impl_base.cc:2644] [30104]
[SetDevice] entry
plog-27441_20240221060831113.log:9526:[INFO]
HCCL(30104,host_cpu_executor):2024-02-21-06:08:55.769.494 [hccl_impl_base.cc:2622] [31143]
[SetDeviceThread]ctx[(nil)]
plog-27441_20240221060831113.log:9527:[INFO]
HCCL(30104,host_cpu_executor):2024-02-21-06:08:55.769.497 [hccl_impl_base.cc:2637] [31143]
[SetDeviceThread]exit
plog-27441_20240221060831113.log:9528:[INFO]
HCCL(30104,host_cpu_executor):2024-02-21-06:08:55.769.527 [hccl_impl_base.cc:2657] [30104]
[SetDevice]exit
[root@localhost plog]# grep -rn "ERROR"
plog-27441_20240221060831113.log:36899:[ERROR]
RUNTIME(28980,python3:2024-02-21-06:08:59.095.527) [api_impl.cc:1038]28980
GetMaxStreamAndTask:[FINAL][FINAL]report error module_type=3, module_name=EE8888
plog-27441_20240221060831113.log:36900:[ERROR]
RUNTIME(28980,python3:2024-02-21-06:08:59.095.531) [api_impl.cc:1038]28980
GetMaxStreamAndTask:[FINAL][FINAL]ctx is NULL!
plog-27441_20240221060831113.log:36902:[ERROR]
RUNTIME(28980,python3:2024-02-21-06:08:59.095.625) [logger.cc:417]28980
GetMaxStreamAndTask:[FINAL][FINAL]GetMax stream and task failed, streamType=0.
plog-27441_20240221060831113.log:36903:[ERROR]
RUNTIME(28980,python3:2024-02-21-06:08:59.095.668) [api_c.cc:850]28980
rtGetMaxStreamAndTask:[FINAL][FINAL]ErrCode=107002, desc[contextpointer null],
InnerCode=0x7070001
plog-27441_20240221060831113.log:36904:[ERROR]
RUNTIME(28980,python3:2024-02-21-06:08:59.095.675) [error_message_manage.cc:48]28980
FuncErrorReason:[FINAL][FINAL]report error module_name=EE1001
plog-27441_20240221060831113.log:36905:[ERROR]
RUNTIME(28980,python3:2024-02-21-06:08:59.095.683) [error_message_manage.cc:48]28980
FuncErrorReason:[FINAL][FINAL]rtGetMaxStreamAndTask execute failed, reason=[context
pointer null]
```

– 多线程场景下，排查一下SetDevice操作的线程和报错的线程是否一致，是否只对主线程（线程ID：2977549）做了SetDevice、子线程（线程ID： 2978321）没有做SetDevice，导致子线程中无可用Context；

错误场景举例：只对主线程做了SetDevice，其它线程没有做SetDevice，导致报错。

```
[root@localhost plog]# grep -rn "ERROR"
104069:[ERROR] RUNTIME(2977549, test_incre):2024-03-21-10:24:27.965.879
[api_impl.cc:5544]2978321
CtxGetSysParamOpt:report error module_type=3, module_name=EE8888
104070:[ERROR] RUNTIME(2977549, test_incre):2024-03-21-10:24:27.965.886
[api_impl.cc:5544]2978321 CtxGetSysParamOpt:ctx is NULL!
104072:[ERROR] RUNTIME(2977549, test_incre):2024-03-21-10:24:27.966.091
[api_c.cc:5200]2978321 rtCtxGetSysParamOpt:ErrCode=107002, desc[context pointer null],
InnerCode=0x7070001
104073:[ERROR] RUNTIME(2977549, test_incre):2024-03-21-10:24:27.966.104
[error_message_manage.cc:48]2978321 FuncErrorReason:report error module_name=EE1001
104074:[ERROR] RUNTIME(2977549, test_incre):2024-03-21-10:24:27.966.116
[error_message_manage.cc:48]2978321 FuncErrorReason:rtCtxGetSysParamOpt execute failed,
reason=[context pointer null]
104080:[ERROR] RUNTIME(2977549, test_incre):2024-03-21-10:24:27.966.770
[api_impl.cc:5553]2978321
CtxGetOverflowAddr:report error module_type=3, module_name=EE8888
104081:[ERROR] RUNTIME(2977549, test_incre):2024-03-21-10:24:27.966.776
[api_impl.cc:5553]2978321 CtxGetOverflowAddr:ctx is NULL!
104083:[ERROR] RUNTIME(2977549, test_incre):2024-03-21-10:24:27.966.832
[api_c.cc:5210]2978321 rtCtxGetOverflowAddr:ErrCode=107002, desc[context pointer null],
InnerCode=0x7070001
104084:[ERROR] RUNTIME(2977549, test_incre):2024-03-21-10:24:27.966.840
[error_message_manage.cc:48]2978321 FuncErrorReason:report error module_name=EE1001
104085:[ERROR] RUNTIME(2977549, test_incre):2024-03-21-10:24:27.966.847
[error_message_manage.cc:48]2978321 FuncErrorReason:rtCtxGetOverflowAddr execute failed,
reason=[context pointer null]
104087:[ERROR] OP(2977549, test_incre):2024-03-21-10:24:27.966.882
[nnopbase_executor.cpp:73][NNOP][NnopbaseSetOverFlowAddr][2978321] errno[361001]
Assert ((rtCtxGetOverflowAddr(&addr)) == 0) failed
104089:[ERROR] OP(2977549, test_incre):2024-03-21-10:24:27.968.636
[nnopbase_executor.cpp:216][NNOP][NnopbaseSetExecutorSetGlobalConfig][2978321]
errno[361001] Check NnopbaseSetOverFlowAddr(g_nnopbaseSysCfgParams.overflowAddr) failed
104091:[ERROR] OP(2977549, test_incre):2024-03-21-10:24:27.968.800 [nnopbase_api.cpp:44]
[NNOP][NnopbaseInit][2978321] errno[361001] Check
NnopbaseExecutorSetGlobalConfig() failed
104093:[ERROR] OP(2977549, test_incre):2024-03-21-10:24:27.968.822 [nnopbase_api.cpp:53]
[NNOP][NnopbaseCreateExecutorSpace][2978321]  errno[361001] Assert ((NnopbaseInit()) ==
0) failed
104095:[ERROR] OP(2977549, test_incre):2024-03-21-10:24:27.968.841 [nnopbase_api.cpp:19]
[NNOP][NnopbaseOpLogE][2978321] errno[361001] Check
NnopbaseCreateExecutorSpace(&executorSpace) failed
```

– 是否在报错后才调用SetDevice，导致无可用Context；

错误场景举例：申请内存前，没有调用SetDevice相关接口，导致报错。

```
[ERROR] RUNTIME(44525,python) :2024-01-22-04:26:23.625.738 [api_impl.cc:1401]45179
DevMalloc: [DUMP] [DEFAULT] report error module_type=3, module_name=EE8888
[ERROR] RUNTIME(44525,python) :2024-01-22-04:26:23.625.743 [api_impl.cc:1401]45179
DevMalloc: [DUMP] [DEFAULT] ctx is NULL!
[INFO] GE(44525,python) :2024-01-22-04:26:23.625.761 [error_manager.cc:296]45179
ReportInterErrMessage:report error message, error_code:EE8888, work_stream_id:4452545179
[ERROR] RUNTIME(44525,python) :2024-01-22-04:26:23.625.784 [logger.cc:581]45179
DevMalloc:[DUMP][DEFAULT]Device malloc failed, size=9(Byte), type=2.
[ERROR] RUNTIME(44525,python) :2024-01-22-04:26:23.625.805 [api_c.cc:1173]45179 rtMalloc:
[DUMP][DEFAULT]ErrCode=107002, desc=[context pointer null], InnerCode=0x7070001
[ERROR] RUNTIME(44525,python) :2024-01-22-04:26:23.625.811
[error_message_manage.cc:48]45179 FuncErrorReason:[DUMP][DEFAULT] report error
module_name=EE1001
[ERROR]RUNTIME(44525,python) :2024-01-22-04:26:23.625.816
[error_message_manage.cc:48]45179 FuncErrorReason:[DUMP][DEFAULT] rtMallocexecute
failed, reason=[context pointer null]
```

-  如果搜索不到“SetDevice”，说明没有做SetDevice操作，导致无可用Context。

2.3.4.2 rtMemcpyAsync 异步参数校验报错

问题现象

参见2.3.3 收集进程中断问题信息收集日志文件，收集的日志所存放的目录，下文以${HOME}/err_log_info/为例。

Host应用类日志（${HOME}/err_log_info/log/[run|debug]/plog/plog-pid_*.log）日志中存在“Memory async failed” 、“kind=x is invalid”关键词，日志示例如下：

```
[ERROR] RUNTIME(291088,python3):2024-01-29-19:2856.519.792 [api_error.cc:963]291577
MemcpyAsyncCheckKindAndLocation:[EXEC][EXEC]report error module_name=EE1001
[ERROR] RUNTIME(291088,python3):2024-01-29-19:2856.519.799 [api_error.cc:963]291577
MemcpyAsyncCheckKindAndLocation:[EXEC][EXEC]Memory async failed, src loc type=2, dst loc type=2,
kind=1 is invalid!
[INFO] GE(291088,python3):2024-01-29-19:2856.519.818 [error_manager.cc:301]291577
ReportErrMessage:report error_message, error_code:EE1001, work_stream_id:11.
[ERROR] RUNTIME(291088,python3):2024-01-29-19:2856.519.868 [api_error.cc:881]291577 MemcpyAsync:
[EXEC][EXEC]report error module_type=3, module_name=EE8888
[ERROR] RUNTIME(291088,python3):2024-01-29-19:2856.519.877 [api_error.cc:881]291577 MemcpyAsync:
[EXEC][EXEC]Memory async failed, check kind and loc,retCode=0x7110001
[INFO] GE(291088,python3):2024-01-29-19:2856.519.887 [error_manager.cc:2551]291577
ReportInterErrMessage:report error_message, error_code:EE8888, work_stream_id:11
[ERROR] RUNTIME(291088,python3):2024-01-29-19:2856.519.911 [api_c.cc:1428]291577 rtMemcpyAsync:
[EXEC][EXEC]ErrCode=107000, desc=[invalid value], InnertCode=0x7110001
[ERROR] RUNTIME(291088,python3):2024-01-29-19:2856.519.920 [error_message_manage.cc:48]291577
FuncErrorReason:[EXEC][EXEC]report error module_name=EE1001
[ERROR] RUNTIME(291088,python3):2024-01-29-19:2856.519.929 [error_message_manage.cc:48]291577
FuncErrorReason:[EXEC][EXEC]rtMemcpyAsync execute failed, reason=[invalid value]
[INFO] GE(291088,python3):2024-01-29-19:2856.519.938 [error_manager.cc:301]291577
ReportErrMessage:report error_message, error_code:EE1001, work_stream_id:11
[ERROR] ASCENDCL(291088,python3):2024-01-29-19:2856.519.952 [memory.cc:336]291577
aclrtMemcpyAsync:[EXEC][EXEC]asynchronized memcpy failed, kind = 1, runtime result = 107000
```

日志中关键字段解释如下：

-  loc type（地址类型）参数值解释如下：

– 1：Host内存地址

– 2：Device内存地址

– 3：SVM内存地址

– 4：DVPP内存地址

-  kind（拷贝类型）参数值解释如下：

– 0：Host内的数据拷贝

– 1：Host->Device的数据拷贝

– 2：Device->Host的数据拷贝

– 3：Device内的数据拷贝或两个Device之间的数据拷贝

– 4：管理内存，内部组件使用

– 5：Device内的数据拷贝或两个Device之间的数据拷贝，二级指针拷贝，内部组件使用

故障根因

进行异步拷贝时，用户需指定src和dst地址、以及拷贝类型kind(比如H2D/D2H等)， 然后runtime会根据用户的kind校验src和dst地址的有效性，比如H2D，这种情况下src 地址应该是Host内存地址，dst地址应该是Device内存地址，若src和dst的地址类型和 kind不匹配，则会引起报错。

解决方法

排查异步拷贝的代码逻辑，指定正确的src和dst地址、以及拷贝类型kind。

2.3.4.3 算子执行过程中D2D 拷贝出错

问题现象

参见2.3.3 收集进程中断问题信息收集日志文件，收集的日志所存放的目录，下文以${HOME}/err_log_info/为例。

Host应用类日志（${HOME}/err_log_info/log/[run|debug]/plog/plog-pid_*.log）日志中存在SDMA任务（即D2D拷贝任务）执行报错的信息，日志示例如下：

```
[ERROR] RUNTIME(33549,python3):2024-01-16-06:49:00.516.893 [device_error_proc.cc:1226]122568
ProcessStarsSdmaErrorInfo:[FINAL][FINAL]The error from device(chipId:7, dieId:0), serial number is 1. there
is a fftsplus sdma error, sdma channel is 6, sdmaState=0x6, sdmaTslotid=0x5, sdmaCxtid=0x1,
sdmaThreadid=0x0, irqStatus=0x420000, cqeStatus=0x150000.
```

故障根因

根据日志信息，获取cqeStatus=0x150000，将该参数值向右移1位cqeStatus>>1，可计算出真正的错误码code=000Ah，该错误码的含义如下：

| 错误码 | 描述 | 可能原因 |
| --- | --- | --- |
| 000Ah | SDMAA上报的错误，表示 SDMAA搬运过程中出现 COMPDATAERR。 | 数据异常，访问HBM返回 error。 一般出现该报错大概率是 HBM比特ECC故障了。 |

解决方法

在Device的slog日志（slog/dev-os-id/run/event/event_*.log）中搜索“event_id”关键字，并获取其参数值（该参数值就是故障码），然后再单击《健康管理故障定义》 获取对应版本的手册，并查找该故障的解决方法。

2.3.4.4 环境变量访问冲突，导致应用程序异常终止

问题现象

多卡训练场景，出现多次core dump，应用程序异常终止。

原因分析

1. 生成coredump文件。

– 物理机场景，执行ulimit -c unlimited命令，表示在程序崩溃时生成 coredump文件：

完成问题定位后，如果不需要生成coredump文件，可执行ulimit -c 0命令。

– Docker场景，在Docker启动命令中增加--ulimit core=-1设置。

2. 运行训练脚本，若进程崩溃，即可在当前目录下生成coredump文件。

3. 使用gdb工具调试core文件、打印堆栈信息。

进入gdb模式，调试coredump文件，命令示例如下。其中，python3表示产生 coredump文件的可执行程序名称，可根据实际情况修改；coredump文件名需根据实际文件名称修改。

gdb python3 core*.*

执行命令后，gdb工具会将发生异常的代码、其所在的函数、文件名和所在文件的行数打印到屏幕，堆栈信息的最上面是最底层的调用栈信息，方便定位问题。堆栈信息举例如下：

注意，调试coredump文件、打印堆栈信息要在出现问题的运行环境中，如果换一套环境，可能导致调试的堆栈信息不准确。

若环境中未安装gdb，则需要安装gdb，可通过包管理（如apt-get install gdb、 yum install gdb）进行安装，详细安装步骤及使用方法请参见GDB官方文档。

4. 分析堆栈信息。

生成coredump文件、检查打印的堆栈信息后，发现应用程序集中在getenv()函数时异常退出，因此初步判断可能是getenv()函数使用问题，该函数用于读取环境变量。

在程序中，对于环境变量的操作，如果同时存在读、写操作，例如getenv、 putenv，则可能导致环境变量访问冲突，进而导致程序异常。

5. 排查训练脚本中是否存在写环境变量的操作，导致与读环境变量的操作getenv冲突。

环境变量支持通过命令、接口、配置等方式实现，包括export命令、putenv/getenv/setenv/unsetenv/clearenv函数、os.environ、os.getenv等。您可以在训练脚本中排查这些方式，若存在，则可能引起环境变量访问冲突，导致程序异常。

本例中，训练脚本存在如下设置环境变量的代码，该方式实际调用的是C语言的 putenv函数，putenv函数与算子编译时的getenv函数存在环境变量访问冲突。

os.environ["xxxxxxxxx"] = "xxxxxxxxx"

解决方法

修改用户程序代码逻辑，删除代码中动态设置环境变量的逻辑，可在执行程序前设置环境变量。

---

## 2.4 进程卡住问题定位专题

2.4 进程卡住问题定位专题

2.4.1 进程卡住问题现象描述

用户在执行任务过程中出现卡住，此类问题一般会伴随超时报错，如果配置了永不超时，则会一直卡住。

2.4.2 进程卡住问题定位思路

您可以按如下步骤定位问题，若无法解决问题，再联系技术支持。您可以获取日志后单击Link联系技术支持。

准备阶段，需收集CANN日志文件。如何收集CANN日志文件，请参见2.4.3 收集进程卡住问题信息。收集的日志所存放的目录，下文以${HOME}/err_log_info/为例。

定位阶段如下：

步骤1 使用asys工具获取卡住进程的调用栈信息，同时结合plog运行日志排查框架在线编译

算子时间长的问题。

```
asys工具命令示例如下，其安装及详细参数说明请参见3.1.2 asys工具环境准备。
# pid表示卡住的用户进程ID，请根据实际情况替换
asys collect -r=stacktrace --remote=pid --all --quiet
```

asys命令执行成功后，可根据终端窗口中的stackcore file path提示获取堆栈结果文件。若使用gdb工具，也可参见查看C/C++应用程序的堆栈中的内容获取堆栈信息。

根据堆栈信息及日志，定位过程如下：

-  如果栈信息中没有任何CANN内部关键函数，说明任务没有下发到CANN，需定位客户脚本任务下发的问题。

CANN内部函数来源于CANN软件安装目录下的库文件，CANN软件默认安装目录为“/usr/local/Ascend”。

-  如果plog运行日志中有“watchdog timeout”关键字，说明可能算子在线编译时间长导致进程卡住，需要联系技术支持进一步定位问题。

plog运行日志（即${HOME}/err_log_info/log/run/plog/plog-pid_*.log日志）示例片段如下： [INFO][pid:2241703][awatchdog_monitor.c:145](tid:2245407) watchdog timeout, dogId 65584, timeout : 3s 若由于算子编译时长问题导致进程超时退出，或由上层业务框架终止进程，这时可以通过trace日志确认是否存在算子编译时间太长导致进程卡住：

```
# 在trace日志目录下，查找记录算子编译信息的日志文件
find <trace日志目录> -name "schedule_tracer_FE_Global_Trace.txt"
find <trace日志目录> -name "schedule_tracer_FE_Statistics_Trace.txt"
find <trace日志目录> -name "schedule_tracer_FE_CompileTd_*.txt"
trace日志中的关键字说明：
```

– schedule_tracer_FE_Global_Trace.txt用于记录算子初始化&销毁、缓存老化等全局性的设置&状态、时间点信息。

该日志中存在“Compile process status.”关键字表示算子在编译中，存在 “Finish subgraph compile”关键字表示算子编译结束。若某个算子停留在 “Compile process status.”状态，还需要结合 schedule_tracer_FE_CompileTd_*.txt日志查看该算子具体处理哪个处理阶段。

日志片段示例如下：

```
atrace/trace_160081_160353_20240614161350257811/
schedule_event_160353_20240614161504656402/schedule_tracer_FE_Global_Trace.txt
2024-06-14 16:13:53.548.098 Begin to initialize TeFusion.
2024-06-14 16:13:53.549.392 Dfx manager has been initialized.
2024-06-14 16:13:58.854.521 CannKb has been initialized.
2024-06-14 16:13:58.890.273 Multi process has been checked.
2024-06-14 16:13:58.892.068 Cache manager has been initialized.
2024-06-14 16:13:59.785.505 TbeCompiler has been initialized.
2024-06-14 16:14:00.399.061 Parallel Compilation has been initialized.
2024-06-14 16:14:00.399.368 PythonApiCall has been initialized.
2024-06-14 16:14:00.400.672 TeFusion has been initialized successfully.
2024-06-14 16:14:38.536.555 Compile process status. ThreadId:139857490806528|Total task
count:1|Finished task count:1|Waiting task count:0
2024-06-14 16:14:38.536.718 ThreadId:139857490806528|SingleOp:Assign_2|Task wait second:12
2024-06-14 16:14:38.536.753 Finish subgraph compile. ThreadId:139857490806528|Total task
count:1
2024-06-14 16:15:19.548.089 Compile process status. ThreadId:139857456973568|Total task
count:6|Finished task count:2|Waiting task count:4
2024-06-14 16:15:19.548.229 ThreadId:139857456973568|SingleOp:Sub_18|Task wait second:14
2024-06-14 16:15:40.628.425 Compile process status. ThreadId:139857456973568|Total task
count:6|Finished task count:4|Waiting task count:2
2024-06-14 16:15:40.628.583 ThreadId:139857456973568|SingleOp:GatherV2_10|Task wait
second:6
2024-06-14 16:16:01.959.390 Compile process status. ThreadId:139857456973568|Total task
count:6|Finished task count:6|Waiting task count:0
2024-06-14 16:16:01.959.541 ThreadId:139857456973568|SingleOp:Pow_16|Task wait second:7
2024-06-14 16:16:01.959.579 Finish subgraph compile. ThreadId:139857456973568|Total task
count:6
2024-06-14 16:16:32.408.784 Compile process status. ThreadId:139857456973568|Total task
count:2|Finished task count:2|Waiting task count:0
2024-06-14 16:16:32.408.943 ThreadId:139857456973568|SingleOp:Pow_2|Task wait second:12
2024-06-14 16:16:32.409.027 Finish subgraph compile. ThreadId:139857456973568|Total task
count:2
2024-06-14 16:16:43.550.284 PreBuildManager has been finalized.
2024-06-14 16:16:43.550.286 Begin to finalize TeFusion.
2024-06-14 16:16:43.559.052 ParallelCompilation has been finalized.
2024-06-14 16:16:43.591.007 Files under kernel meta dir and kernel meta temp dir has been
removed.
2024-06-14 16:16:43.808.544 CannKb has been finalized.
2024-06-14 16:16:43.808.737 Python object has been reset.
2024-06-14 16:16:43.823.564 TeFusion has been finalized successfully.
–
schedule_tracer_FE_CompileTd_*.txt用于记录当前正在编译的算子状态及变
更
```

一般来说，若算子的状态停留在“init disk cache”状态，表示算子编译卡住，若进入“reuse task cache”、“dispatch online compile”、“reuse disk cache”、“reuse binary”状态，表明算子编译正常进行中。

日志片段示例：

```
cat atrace/trace_160081_160353_20240614161350257811/
schedule_event_160353_20240614161504666001/schedule_tracer_FE_CompileTd_8.txt
2024-06-14 16:14:35.340.781 Compile process detail:Thread Id:139857456973568|Op Id:10|Op
Type:GatherV2|get mutex lock
2024-06-14 16:14:35.340.846 Compile process detail:Thread Id:139857456973568|Op Id:10|Op
Type:GatherV2|get gil lock
2024-06-14 16:14:35.340.876 Compile process detail:Thread Id:139857456973568|Op Id:10|Op
Type:GatherV2|init disk cache
2024-06-14 16:14:35.346.571 Compile process detail:Thread Id:139857456973568|Op Id:10|Op
Type:GatherV2|dispatch online compile
......
2024-06-14 16:15:52.991.561 Compile process detail:Thread Id:139857456973568|Op Id:4|Op
Type:Xdivy|get mutex lock
2024-06-14 16:15:52.991.674 Compile process detail:Thread Id:139857456973568|Op Id:4|Op
Type:Xdivy|get gil lock
2024-06-14 16:15:52.991.706 Compile process detail:Thread Id:139857456973568|Op Id:4|Op
Type:Xdivy|init disk cache
2024-06-14 16:15:52.996.765 Compile process detail:Thread Id:139857456973568|Op Id:4|Op
Type:Xdivy|reuse binary
算子编译各阶段的状态一般包括：
```

– schedule_tracer_FE_Statistics_Trace.txt用于记录整体算子的编译状态，有缓存未使用、更新缓存失败

日志片段示例：

```
atrace/trace_160081_160353_20240614161350257811/
schedule_event_160353_20240614161504656977/schedule_tracer_FE_Statistics_Trace.txt
2024-06-14 16:16:43.550.032 Disk cache statistics:match times:9|reuse fail times:9|copy times:8|
copy success times:7|copy fail times:1
2024-06-14 16:16:43.550.043 Disk cache statistics:cache not existed times:9
2024-06-14 16:16:43.550.044 Online compile statistics:compile task submit times:7
2024-06-14 16:16:43.550.044 Binary reuse statistics:match times:9|reused times:3|reuse fail
times:1|reuse check fail times:7
2024-06-14 16:16:43.550.044 Binary reuse statistics:simple key mismatch times:1
```

-  如果栈信息中有“SendTask”关键函数，说明卡在CANN任务下发阶段，需联系技术支持定位任务下发代码逻辑问题。

栈信息片段示例如下：

```
[stack]
Thread 1 (3491807)
#00 0x0000ffff32ccfd84 0x0000ffff32992000 /usr/local/Ascend/8.3.RC1/aarch64-linux/lib64/
libruntime_v100.so (_ZN3cce7runtime16DirectHwtsEngine11TaskReclaimEjbRj)
#01 0x0000ffff32ccdedc 0x0000ffff32992000 /usr/local/Ascend/8.3.RC1/aarch64-linux/lib64/
libruntime_v100.so (_ZN3cce7runtime16DirectHwtsEngine11SendingWaitEPNS0_6StreamERh)
#02 0x0000ffff32bf30e8 0x0000ffff32992000 /usr/local/Ascend/8.3.RC1/aarch64-linux/lib64/
libruntime_v100.so (_ZN3cce7runtime6Engine8SendTaskEPNS0_15tagTaskInfoStruERtPj)
#03 0x0000ffff32cce49c 0x0000ffff32992000 /usr/local/Ascend/8.3.RC1/aarch64-linux/lib64/
libruntime_v100.so (_ZN3cce7runtime16DirectHwtsEngine10SubmitSendEPNS0_15tagTaskInfoStruEPj)
#04 0x0000ffff32bf3ec8 0x0000ffff32992000 /usr/local/Ascend/8.3.RC1/aarch64-linux/lib64/
libruntime_v100.so (_ZN3cce7runtime6Engine16SubmitTaskNormalEPNS0_15tagTaskInfoStruEPj)
#05 0x0000ffff32bf4d28 0x0000ffff32992000 /usr/local/Ascend/8.3.RC1/aarch64-linux/lib64/
libruntime_v100.so (_ZN3cce7runtime6Engine10SubmitTaskEPNS0_15tagTaskInfoStruEPji)
```

-  如果栈信息中有“Synchronize”关键函数，说明卡在任务执行阶段，需跳转到步骤2继续追溯卡住任务。

栈信息片段示例如下：

```
[stack]
Thread 1 (332418, rtstest_host)
#00 0x00007fe235f255cb 0x00007fe235e11000 /usr/lib/x86_64-linux-gnu/libc-2.31.so (ioctl)
#01 0x00007fe1f06456f5 0x00007fe1f0570000 /usr/local/Ascend/driver/lib64/driver/libascend_hal.so
(trs_dev_ioctl)
#02 0x00007fe1e9bcc5ca 0x00007fe1e97b3000 /usr/local/Ascend/8.5.0/x86_64-linux/lib64/
libruntime_v200.so
(_ZN3cce7runtime9NpuDriver15LogicCqReportV2ERKNS0_15LogicCqWaitInfoEPhjRj)
#03 0x00007fe1e9b2a417 0x00007fe1e97b3000 /usr/local/Ascend/8.5.0/x86_64-linux/lib64/
libruntime_v200.so (_ZN3cce7runtime8SyncTaskEPNS0_6StreamEji)
#04 0x00007fe1e9b28ae7 0x00007fe1e97b3000 /usr/local/Ascend/8.5.0/x86_64-linux/lib64/
libruntime_v200.so (_ZN3cce7runtime18SubmitTaskPostProcEPNS0_6StreamEjbi)
#05 0x00007fe1e9ad849d 0x00007fe1e97b3000 /usr/local/Ascend/8.5.0/x86_64-linux/lib64/
libruntime_v200.so (_ZN3cce7runtime20ProcStreamRecordTaskEPNS0_6StreamEi)
#06 0x00007fe1e9b68fc6 0x00007fe1e97b3000 /usr/local/Ascend/8.5.0/x86_64-linux/lib64/
libruntime_v200.so (_ZN3cce7runtime11DavidStream16SubmitRecordTaskEi)
#07 0x00007fe1e9b4c723 0x00007fe1e97b3000 /usr/local/Ascend/8.5.0/x86_64-linux/lib64/
libruntime_v200.so (_ZN3cce7runtime6Stream16StarsWaitForTaskEjbi)
#08 0x00007fe1e9b550f2 0x00007fe1e97b3000 /usr/local/Ascend/8.5.0/x86_64-linux/lib64/
libruntime_v200.so (_ZN3cce7runtime6Stream11SynchronizeEbi)
#09 0x00007fe1e9982895 0x00007fe1e97b3000 /usr/local/Ascend/8.5.0/x86_64-linux/lib64/
libruntime_v200.so (_ZN3cce7runtime7ApiImpl17StreamSynchronizeEPNS0_6StreamEi)
```

步骤2 查看日志，找到卡住的流，确定卡住的任务。

1. 根据收集的trace日志，查看ERROR报错处的流信息。

trace日志（schedule_tracer_*.txt文件）报错示例如下：

```
[ERROR] TSCH(-1,null):2024-02-08-01:41:14.977.406 3986 (dieid:0,cpuid:0) stars_timewheel.c:90
stars_wait_sqe_is_timeout: Timeout: sq_pid=80029, sq_id=3, is_need_process=1, exe_time=16,
time_out=10, stream_id=3, task_id=47, cur_head=47, wait_sqe_head=47.
[ERROR] TSCH(-1,null):2024-02-08-01:41:14.977.431 3987 (dieid:0,cpuid:0) stars_interrupt.c:1221
stars_proc_wait_timeout: wait task timeout, rtsq_id=3, type=5, sq_pid=80029
```

2. 在trace日志（schedule_tracer_*.txt文件）中根据stream_id查找dump出来的流信息，例如执行grep -rn "stream_id=3"命令搜索关键字。

日志示例及解析如下：

– stream 3的sq_en状态是1，表示流为激活状态；

– head用于标识流上当前正在执行的任务，head的值为47，表示任务索引为 47，表示任务执行持续停留在任务47上；

– pos表示具体要执行的任务，由于任务执行持续停留在任务47上，因此 pos[47]就是卡住的任务。

```
################################################################
stream_id=3, rtsq_id=3, sq_fsm=0x9, cur_wait_time=16, head=47, tail=49, is_model=0,
model_id=65535, exe_times=65535, sq_en=1, swap_in=0, cq_head=10, cq_tail=10, pid=80029, vf_id=0,
is_mc2_sq=0
stream_id=3, overflow_en=0, ge_op_tag=4294967295, has_overflow=0
swapbuff[0] 0x 59080000 0000001f 000d001f 00030201 00000000 0001389d 010007ff 00000000
swapbuff[8] 0x 3e5c8000 00000007 000107ff 00000000 00000000 0000d555 00000052 00000000
sqe[0] 0x 00004003 00278003 0000ffff 00fe0000 00000000 00000000 00000000 00000000
sqe[8] 0x 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000
pos=39: stream_id=32771, task_id=39, sqe_type=3, post_p=0
sqe[0] 0x 00010000 00280003 00001000 00fe0000 40400000 00001241 00000000 00000004
sqe[8] 0x c00197c0 00001240 8000a000 00001241 00000000 00000000 00000000 00000000
pos=40: stream_id=3, task_id=40, sqe_type=0, FFTS
sqe[0] 0x 00000004 00290003 00000008 00fe0000 00000000 00000000 00000000 00000000
sqe[8] 0x 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000
pos=41: stream_id=3, task_id=41, sqe_type=4, Event Record, event_id=8, isSync=0
sqe[0] 0x 00010000 002a0003 00001000 00fe0000 40400000 00001241 00000000 00000004
sqe[8] 0x c00197c0 00001240 8000a800 00001241 00000000 00000000 00000000 00000000
pos=42: stream_id=3, task_id=42, sqe_type=0, FFTS
sqe[0] 0x 00000005 002b0003 00000009 00ff0000 00000000 0000000a 00000000 00000000
sqe[8] 0x 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000
pos=43: stream_id=3, task_id=43, sqe_type=5, Event Wait, event_id=9
sqe[0] 0x 00010000 002c0003 00001000 00fe0000 40400000 00001241 00000000 00000004
sqe[8] 0x c00197c0 00001240 8000b000 00001241 00000000 00000000 00000000 00000000
pos=44: stream_id=3, task_id=44, sqe_type=0, FFTS
sqe[0] 0x 00010000 002d0003 00001000 00fe0000 40400000 00001241 00000000 00000004
sqe[8] 0x c00197c0 00001240 8000b400 00001241 00000000 00000000 00000000 00000000
pos=45: stream_id=3, task_id=45, sqe_type=0, FFTS
sqe[0] 0x 00010000 002e0003 00001000 00fe0000 40400000 00001241 00000000 00000004
sqe[8] 0x c00197c0 00001240 8000b800 00001241 00000000 00000000 00000000 00000000
pos=46: stream_id=3, task_id=46, sqe_type=0, FFTS
sqe[0] 0x 00000005 002f0003 0000000b 00ff0000 00000000 0000000a 00000000 00000000
sqe[8] 0x 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000
pos=47: stream_id=3, task_id=47, sqe_type=5, Event Wait, event_id=1
sqe[0] 0x 00004003 00308003 0000ffff 00fe0000 00000000 00000000 00000000 00000000
sqe[8] 0x 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000
pos=48: stream_id=32771, task_id=48, sqe_type=3, post_p=0
################################################################
```

3. 排查卡住的原因是本任务执行异常，还是其它任务执行异常导致。

– 如果卡住任务的任务类型是wait任务（日志有Event Wait关键字，同时日志中会打印event_id），则说明该任务是在等待另一个任务的执行结果，另一个任务可能执行异常，需跳转到步骤2.4继续排查；

– 对于非wait任务，任务类型可能为计算任务，则需联系技术支持进一步定位问题。

4. 梳理流间依赖关系，排查任务卡住的原因。

在trace日志（schedule_tracer_*.txt文件）中通过event_id，例如执行grep -rn "event_id=1"命令搜索关键字，找到下发Event Record任务的流，该流的record 任务没执行，导致另一条流的event wait任务卡住。定位到任务卡住的原因后，需联系技术支持进一步排查软件问题或用户调用逻辑问题。

日志示例及解析如下：通过event_id=1，找到对应的event_record任务所在的 stream 2，通过日志中的信息发现stream 2上的任务执行停留在任务0（即pos[0] 任务），导致任务卡住，这是因为该流的event_record任务（即pos[1]）没有执行，进而导致其它流卡住。

----结束

2.4.3 收集进程卡住问题信息

支持用户手动收集、工具自动收集两种方式。

-  用户手动收集：收集Host、Device日志和文件，仅收集最小集信息。

-  工具自动收集：在Host服务上，使用asys工具收集所有故障相关信息，包括安装版本信息、Device健康状态信息、dump文件、算子编译信息、全量日志文件等。

注意：asys工具使用场景有限，集群、容器、虚拟机、云场景不支持asys工具一键式收集故障信息。

用户手动收集方法：

收集应用类日志、trace日志等，详细步骤如下：

1. 在Host服务器规划一个存放日志的目录，例如${HOME}/err_log_info/。

2. 应用类日志的默认路径为Host服务器的${HOME}/ascend/log目录。将日志文件移动至err_log_info目录下: mv ${HOME}/ascend/log ${HOME}/err_log_info/

3. trace日志的默认路径为Host服务器的$HOME/ascend/atrace/目录。将日志文件移动至err_log_info目录下:

mv $HOME/ascend/atrace ${HOME}/err_log_info/

关于日志级别、日志路径以及日志文件的详细介绍请参见《日志参考》。

工具自动收集方法

asys工具的使用约束请参见3.1.1 asys工具功能及约束，在使用asys工具前需先安装、 配置asys工具，请先参见3.1.2 asys工具环境准备处的前提条件说明。

asys工具命令示例如下，执行asys collect命令，收集故障信息：

asys collect --output="path"

output表示收集信息所存放的目录，详细参数说明及约束请参见3.1.3 故障信息收集。

2.4.4 典型案例

2.4.4.1 fork 方式创建子进程导致应用进程卡死

问题现象

多卡训练场景下，出现训练进程卡死，或者出现训练超时、用户dataloader卡死等现象。

原因分析

步骤1 查看Python堆栈，堆栈信息中包含fork关键字。

使用pyspy工具查看Python堆栈信息的命令示例如下。

使用pyspy命令前，需要安装gdb和py-spy。若环境中未安装gdb，可通过包管理（如 apt-get install gdb命令、yum install gdb命令）进行安装，详细安装步骤及使用方法请参见GDB官方文档；若环境中未安装py-spy，可使用pip3 install py-spy命令安装（若安装时提示pip版本低，例如You are using pip version 19.2.3, however version
24.0 is available，这时可按照提示使用pip3 install --upgrade pip命令升级pip即可）。

```
# 将指定进程的堆栈信息导出到指定文件中，pid表示卡住的用户进程ID，pyspy.log表示存放堆栈信息的文件，请
根据实际情况替换
py-spy dump -p pid > pyspy.log
```

堆栈信息示例如下（xxxx表示目录名称、trainApp表示训练程序，由实际业务情况决定，此处仅为示例）：

```
1 Process 16203: /train/xxxx/xxxx/xxxx/python3.8 -u -m trainApp --config-dir
2 Python  v3.8.19 (/train/xxxx/xxxx/xxxx/python3.8)
3
4 Thread 0xFFFF9CF35B50 (active): "MainThread"
5    poll (multiprocessing/popen_fork.py:27)
6    wait (multiprocessing/popen_fork.py:47)
7    join (multiprocessing/process.py:149)
8    _terminate_pool (multiprocessing/pool.py:729)
9    __call__ (multiprocessing/util.py:224)
10   _scale_down_hw (datasets/datasets.py:96)
11   __init__ (datasets/datasets.py:73)
......
```

步骤2 查看C/C++堆栈，堆栈信息中包含acquire_lock关键字。

通过gdb命令观察卡住进程的调用栈信息，若环境中未安装gdb，则需要安装gdb，可通过包管理（如apt-get install gdb、yum install gdb）进行安装，详细安装步骤及使用方法请参见GDB官方文档。
\# 先执行gdb命令,pid表示卡住的用户进程ID，请根据实际情况替换 gdb -p pid
\# 再查看调用栈 (gdb)bt

堆栈信息示例如下：

```
#0 0x0000ffffa9b2b268 in do_futex_wait.constprop () from /lib/aarch64-linux-gnu/libpthread.so.0
#1 0x0000ffffa9b2b39c in   new_sem_waut_slow.constprop.0 () from /lib/aarch64-linux-gnu/libpthread.so.0
#2 0x0000ffffa9e96eb8 in PyThread_acquire_lock_timed () from /usr/local/lib/libpython3.8.so.1.0
#3 0x0000ffffa9e865a8 in _PyThreadState_DeleteExcept () from /usr/local/lib/libpython3.8.so.1.0
#4 0x0000ffffa9eb94ac in _PyOS_AfterFork_Child () from /usr/local/lib/libpython3.8.so.1.0
#5 0x0000ffffa9eb9638 in ?? () from /usr/local/lib/libpython3.8.so.1.0
......
```

步骤3 通过Python堆栈的fork关键字以及C++堆栈的acquire_lock关键字，确认训练进程卡

死是因为用fork方式启进程触发Python的bug而导致的问题。

在Python3.8~Python3.11版本中如果不指定创建进程的方式，或者显式指定为fork 时，在创建子进程时可能会复制主进程的锁状态，而在子进程里再触发获取锁时，就会导致死锁，进而导致业务进程卡死。

Python社区也有相关说明：python社区有相同问题的issue：https://github.com/python/cpython/issues/74580

----结束

解决方法

两种解决方式，由用户根据业务情况选用：

-  方式一：按照Python官网的指导，升级Python3.8~Python3.11版本的补丁。

在Python官网，针对Python3.8~Python3.11版本都出了补丁版本，解决fork方式引起的bug。

在这些补丁版本中，也有针对fork问题的相应说明，如下：

-  方式二：修改客户业务代码，显式使用forkserver或者spawn方式。

注意事项：如果涉及修改fork的地方比较多或工作量比较大，建议采用方式一， 防止修改遗漏。

a. 找到Python安装目录

执行pip show torch命令查找Python安装目录，查询结果示例如下：

b. 在Python安装目录下执行find -name popen_fork.py命令找到 popen_fork.py文件，在fork启进程的地方都增加触发堆栈的代码。

在_launch(self,process_obj)函数内添加代码，目的是走fork的子进程都触发堆栈：

例如，在上图70行的位置增加如下代码，用于在fork启进程的地方触发堆栈消息打印：

```
import traceback
import time
timestamp = time.time()
timestamp_str = str(int(timestamp))
file_name = f"stack_{timestamp_str}.txt"
with open("/home/{}.txt".format(file_name),"a") as f:
    traceback.print_stack(file=f)
```

c. 复跑训练业务，再次查看Python堆栈。

在堆栈信息中，先忽略CANN相关的堆栈，只要修改客户业务的fork，切换为 “spawn”或“forkserver”启动方式。关于启动方式的详细使用说明，请参见Python官网文档（此处可根据所用的Python版本，选择对应版本的文档）。

---

## 3.1 asys工具使用指导

3.1 asys 工具使用指导

3.1.1 asys 工具功能及约束

功能介绍

为提高系统故障维测效率，提供故障信息收集工具asys一键式收集信息。该工具仅支持在Ascend EP形态下使用。

工具支持以下功能：

-  故障信息收集：不复跑业务，仅收集故障信息，例如软硬件信息、日志等。

-  业务复跑+故障信息收集：复跑业务后再收集故障信息，例如软硬件信息、日志等。

-  软硬件、Device状态信息展示：收集安装包版本信息、Device温度、功率等。

-  健康检查：检查所有Device或指定Device的健康状态（若不健康，会展示报错信息）。

-  综合检测：涉及压力检测、HBM硬件检测、CPU检测等功能。

-  组件检测：当前只支持AI Vector组件检测，不支持并行执行 。

-  trace文件解析/coredump文件解析/stackcore文件解析/coretrace文件解析：解析各类文件，以便后续定位问题。

-  实时堆栈导出：该功能适用于业务进程卡住场景，以便导出堆栈信息定位问题。

-  环境配置：获取或恢复指定配置。

-  AI Core Error故障信息解析：执行业务时，若日志文件或屏幕打印信息中包含AI Core Error报错（例如“there is an aivec error exception”或“there is an aicore error exception”），可使用AI Core Error故障信息解析功能，快速定位AI Core Error问题的原因，提高排查效率。

-  性能数据采集：采集关键性能数据，辅助用户分析性能问题。

表3-1 asys 工具支持收集的信息列表

| 分类 | 描述 |
| --- | --- |
| 软件信息 | 涉及软件包版本，环境变量，软件依赖，系统信息。 |
| 日志信息 | 包括以下信息：; • Host侧CANN软件栈日志。; • Host侧message日志。; • Device侧固件日志：device-*日志（需root权限）。; • Device侧系统日志：message日志，device-os日志（需 root权限）。; • 黑匣子、stackcore文件、coretrace文件（需root权限）。; • 任务打印日志。; • run包安装日志（需run包安装用户与应用程序执行用户一致才可收集）。 |
| dump信息 | 包括以下信息：; • GE dump图。; • TF Adapter dump图。; • 发生AI Core Error时生成的dump文件。 |
| 算子编译*.o、*.json文件 | - |
| 算子编译过程信息文件 | 仅支持在业务复跑时收集算子编译过程信息文件，文件内容包括编译成功失败、编译结果是复用的缓存/在线编译/二进制等。 asys工具是否能收集到算子编译过程信息，取决于用户是否设置NPU_COLLECT_PATH环境变量（用于设置故障信息的保存路径），若设置，则系统会在该环境变量设置的目录下新建子目录/extra-info/ops/，在子目录下新建 op_compile_stats.log，将算子编译过程信息写入log文件， 此时asys工具则可以收集到算子编译过程信息文件；若不设置，则系统不会生成对应的log文件，因此asys工具也不会收集该文件。 |

| 分类 | 描述 |
| --- | --- |
| 自定义算子配置信息 （*.json文件） | asys工具是否能收集到自定义算子配置信息，取决于用户是否设置以下环境变量：; • 若用户设置ASCEND_OPP_PATH环境变量（用于设置算子库的安装路径），则asys工具会根据${ASCEND_OPP_PATH}/vendors/config.ini文件 load_priority字段，收集${ASCEND_OPP_PATH}/vendors目录下的自定义算子配置信息（即config/*.json 文件）；否则，asys工具不收集。; • 若用户设置ASCEND_CUSTOM_OPP_PATH环境变量 （用于设置自定义算子包安装路径），则收集${ASCEND_CUSTOM_OPP_PATH}目录下的自定义算子配置信息（即confgi /*.json文件）；否则，asys工具不收集。 |
| 用户用例执行的命令信息 | - |
| 调试版本的二进制信息 | 即${ASCEND_OPP_PATH}/debug_kernel目录下的信息， 但需提前配置环境变量ASCEND_OPP_PATH（用于设置算子库的安装路径）。若未配置ASCEND_OPP_PATH环境变量或该环境变量配置不正确，则默认不收集调试版本的二进制信息。 |

说明

环境变量的详细配置说明请参见《环境变量参考》。

使用约束

1. 不支持在Ascend RC形态下使用。

2. 相同用户、相同时间段内，同机器同时作业时，收集到的数据会有交叉。

3. 非root用户，获取到的数据范围会受限，具体限制参考功能介绍处的权限要求。

4. 集群、容器、虚拟机、云场景不支持一键式工具收集故障信息。

5. asys工具涉及大量维测信息的收集，因此涉及内存占用，不建议多进程并行执行，否则可能导致asys工具执行出错或环境异常。

6. asys工具会检索trace日志所在的目录，若trace日志文件过多，可能会导致asys工具执行时间长。

trace日志默认存放路径为$HOME/ascend/atrace/，关于trace日志的详细介绍请参见《日志参考》中的“查看trace日志”。

3.1.2 asys 工具环境准备

已在CANN运行环境上安装Toolkit软件包。详细安装请参见《CANN 软件安装》。

安装CANN软件后，使用CANN运行用户进行编译、运行时，需要以CANN运行用户登录环境，执行source ${INSTALL_DIR}/set_env.sh命令设置环境变量。${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。以root用户安装为例，安装后文件默认存储路径为：/usr/local/Ascend/cann。

设置环境变量后，可直接输入asys命令符使用asys工具，无需进入asys工具所在的目录。

3.1.3 故障信息收集

功能说明

不复跑业务，仅收集故障信息，例如软硬件信息、日志等。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

命令格式

asys collect --task_dir=path1 --tar="True" --output=path2

参数说明

-  task_dir：可选参数，用于指定收集算子编译文件（包括.o、.json等文件）和 dump文件（包括GE dump图、TF Adapter dump图、exception dump等文件） 的目录。如果没有指定task_dir参数或从task_dir参数指定的目录下没有收集到， 则asys工具会从环境上自动收集。

自动收集会受环境变量影响，因此执行asys命令收集时，环境变量值需与业务运行时的值保持一致，否则可能收集到的信息不准确。涉及的环境变量如下： ASCEND_PROCESS_LOG_PATH、NPU_COLLECT_PATH、 DUMP_GRAPH_PATH、ASCEND_WORK_PATH、ASCEND_CACHE_PATH、 ASCEND_CUSTOM_OPP_PATH，各环境变量的详细说明及约束，请参见《环境变量参考》。

-  tar：可选参数，是否将asys工具的结果输出目录压缩为*.tar.gz文件，默认不压缩，该参数值为T或True时，压缩为*.tar.gz文件且不保留原目录；参数值为F或 False时，不压缩为*.tar.gz文件。参数值不区分大小写。

-  output：可选参数，其值作为asys工具的结果输出目录的路径前缀，即最终输出目录为{output}/asys_output_timestamp。命令行中不带output参数时，输出结果存放在命令行执行目录下；若output指定值为空、无效字符串、或指定路径目录无写权限、或创建目录失败，则asys工具退出执行并报错。

使用示例和输出说明

asys collect --task_dir=$HOME/cache_path --tar="True" --output=$HOME/dfx_info

执行完命令后，在{output}/asys_output_timestamp路径下的故障信息文件目录如下所示：

```
├── asys_output_timestamp
   ├── software_info.txt            // 安装包版本、环境变量、依赖软件、系统信息
   ├── hardware_info.txt            // 收集了host和device侧硬件信息，host信息包括内核版本信息、CPU型号、
内存和硬盘使用情况等， device信息包括设备个数、aicpu个数等
   ├── status_info.txt              // 收集device的信息，包含芯片型号、CPU和AI Core利用率等
   ├── health_result.txt            // 收集device健康信息，包括故障码和故障信息
   └── dfx
       ├── bbox                     // Device侧的黑匣子信息
       ├── data-dump                // L0发生AI Core Error时，生成L0 exception dump文件
       ├── graph                    // dump图信息，包含GE与TF Adapter的dump图，L0 exception dump不收集该
信息
       ├── ops                      // 算子编译信息，包括算子编译*.o和*.json文件、自定义算子配置信息
等
       ├── stackcore                // 报错触发coredump时的core文件信息
       ├── atrace                   // trace落盘信息，包括trace二进制文件解析的明文文件
       └── log
           ├── device
           │     ├──dev-os-{id}
           │           ├── firmware      // 固件生成的日志
           │           ├── slogd         // 日志相关进程的维测日志
           │           ├── application   // 业务进程产生的非EVENT级别应用日志
           │           └── system        // 常驻进程生成的日志
           └── host
                ├── message         // message/syslog日志
                ├── install         // 包历史安装情况的日志
                ├── cann            // 应用类日志
                └── driver          // Host侧驱动日志
```

其中，用户可根据需求自行定义software_info.txt文件中收集的第三方依赖软件的版本信息。在asys工具目录下的“ascend_system_advisor/conf/dependent_package.csv”文件中，增加或删除配置项，每行对应一个配置项，逗号分割依赖项名字和查询指令，逗号后无空格。示例片段如下：

```
make,make --version
cmake,cmake --version
unzip,unzip -v
zlib1g,dpkg -l zlib1g| grep zlib1g| grep ii
zlib1g-dev,dpkg -l zlib1g-dev| grep zlib1g-dev| grep ii
libsqlite3-dev,dpkg -l libsqlite3-dev| grep libsqlite3-dev| grep ii
openssl,dpkg -l openssl| grep openssl| grep ii
libssl-dev,dpkg -l libssl-dev| grep libssl-dev| grep ii
libffi-dev,dpkg -l libffi-dev| grep libffi-dev| grep ii
```

3.1.4 业务复跑+故障信息收集

功能说明

复跑业务后再收集故障信息，例如软硬件信息、日志等。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

注意事项

-  业务复跑默认开启算子编译文件、GE dump图和TF Adapter dump图收集功能。

-  asys launch命令执行时会自动开启NPU_COLLECT_PATH、 ASCEND_PROCESS_LOG_PATH、ASCEND_HOST_LOG_FILE_NUM、 ASCEND_WORK_PATH环境变量临时存放收集到的信息，asys launch命令执行结束时会自动关闭这些环境变量，若用户在执行asys launch命令前手动设置了这些环境变量，则用户设置的这部分环境变量会被覆盖、不生效；若复跑的用户任务脚本中涉及NPU_COLLECT_PATH、ASCEND_PROCESS_LOG_PATH、 ASCEND_HOST_LOG_FILE_NUM、ASCEND_WORK_PATH这些环境变量，则可能导致asys工具设置的环境变量被覆盖、不生效，进而导致无法收集对应的信息。各环境变量的详细说明及约束，请参见《环境变量参考》。

-  asys launch命令会拉起子进程执行业务命令，若用户主动终止launch命令，业务子进程可能未退出，这时需要用户自行终止业务子进程。

命令格式

asys launch --task="sh ../app_run.sh" --tar="True" --output=path

参数说明

-  task：必选参数，为复跑业务的执行命令，需要填写完整的命令，例如"sh ../app_run.sh"，sh为执行任务的命令，../app_run.sh为要执行的任务脚本。

不支持原有执行脚本内部直接后台执行的方式。例如：原有用例通过命令行执行 sh cmd.sh来拉起用例，而cmd.sh的实现里执行python3 test.py &，用后台的方式执行，此种任务由于无法感知结束点，暂不支持使用。

-  tar：可选参数，是否将asys工具的结果输出目录压缩为*.tar.gz文件，默认不压缩，该参数值为T或True时，压缩为*.tar.gz文件且不保留原目录；参数值为F或 False时，不压缩为*.tar.gz文件。参数值不区分大小写。

-  output：可选参数，其值作为asys工具的结果输出目录的路径前缀，即最终输出目录为{output}/asys_output_timestamp。命令行中不带output参数时，输出结果存放在命令行执行目录下；若output指定值为空、无效字符串、或指定路径目录无写权限、或创建目录失败，则asys工具退出执行并报错。

使用示例和输出说明

1. （可选）修改业务复跑相关的配置项，如果不修改，则采用默认配置。

默认配置如下，可通过修改asys工具目录下的“ascend_system_advisor/asys/conf/asys.ini”文件中的参数，从而打开或关闭开启算子编译文件和dump图收集等功能：

```
[launch]
graph = TRUE                    // 控制是否收集Graph图信息，取值范围：TRUE收集、FALSE不收集，若设置
为FALSE，则dump_ge_graph、dump_graph_level配置不生效
ops = TRUE                      // 控制是否收集算子编译信息，取值范围：TRUE收集、FALSE不收集
dump_ge_graph = 2               // 控制dump图的内容多少，取值为2，不含有权重等数据的基础版dump，
对应环境变量DUMP_GE_GRAPH
dump_graph_level = 3            // 控制dump图的数量，取值为3，dump最后阶段的生成图，对应环境变量
DUMP_GRAPH_LEVEL
log_level = INFO                // 应用类日志的全局日志级别及各模块日志级别，对应环境变量
ASCEND_GLOBAL_LOG_LEVEL
log_event_enable = TRUE         // 应用类日志是否开启Event日志，取值范围：TRUE开启、FALSE不开
启，对应环境变量ASCEND_GLOBAL_EVENT_ENABLE
log_print_to_stdout = FALSE     // 是否开启在终端屏幕打印日志，取值范围：TRUE开启、FALSE不开启，
对应环境变量ASCEND_SLOG_PRINT_TO_STDOUT
```

asys工具启动时，环境变量默认使用该文件里的配置值，但如果复跑任务脚本中将这些环境变量配置为其它值，则会发生环境变量覆盖，以复跑任务脚本中设置的值为准。因此，可能造成收集到的维测信息不满足定位需求。

2. 执行业务复跑+故障信息收集命令。 asys launch --task="sh ../run.sh" --tar="True" --output=$HOME/dfx_info

执行完命令后，在{output}/asys_output_timestamp路径下的故障信息文件目录如下所示：

```
├── asys_output_timestamp
   ├── software_info.txt            // 安装包版本、环境变量、依赖软件、系统信息
   ├── hardware_info.txt            // 收集了host和device侧硬件信息，host信息包括内核版本信息、CPU型
号、内存和硬盘使用情况等， device信息包括设备个数、aicpu个数等
   ├── status_info.txt              // 收集device的信息，包含芯片型号、CPU和AI Core利用率等
   ├── health_result.txt            // 收集device健康信息，包括故障码和故障信息
   └── dfx
       ├── bbox                     // Device侧的黑匣子信息
       ├── data-dump                // 发生Aicore err时，生成的dump文件
       ├── graph                    // dump图信息，包含GE与TF Adapter的dump图
       ├── ops                      // 算子编译信息，包括算子编译*.o和*.json文件、算子编译过程信息、自定义
算子配置信息等
       ├── stackcore                // 报错触发coredump时的core文件信息
       ├── atrace                   // trace落盘信息，包括trace二进制文件解析的明文文件
       └── log
           ├── device
           │     ├──dev-os-{id}
           │           ├── firmware      // 固件生成的日志
           │           ├── slogd         // 日志相关进程的维测日志
           │           ├── application   // 业务进程产生的非EVENT级别应用日志
           │           └── system        // 常驻进程生成的日志
           └── host
                ├── message         // message/syslog日志
                ├── install         // 包历史安装情况的日志
                ├── cann            // 应用类日志
                ├── driver          // Host侧驱动日志
                ├── screen.txt      // 打印到终端屏幕的日志（如果内容为空，则可能应用任务中设置了重定
向。）
                └── user_cmd        // 用户执行任务的命令
```

其中，用户可根据需求自行定义software_info.txt文件中收集的第三方依赖软件的版本信息。在asys工具目录下的“ascend_system_advisor/conf/dependent_package.csv”文件中，增加或删除配置项，每行对应一个配置项，逗号分割依赖项名字和查询指令，逗号后无空格。示例片段如下：

```
make,make --version
cmake,cmake --version
unzip,unzip -v
zlib1g,dpkg -l zlib1g| grep zlib1g| grep ii
zlib1g-dev,dpkg -l zlib1g-dev| grep zlib1g-dev| grep ii
libsqlite3-dev,dpkg -l libsqlite3-dev| grep libsqlite3-dev| grep ii
openssl,dpkg -l openssl| grep openssl| grep ii
libssl-dev,dpkg -l libssl-dev| grep libssl-dev| grep ii
libffi-dev,dpkg -l libffi-dev| grep libffi-dev| grep ii
```

3.1.5 软硬件、Device 状态信息展示

功能说明

收集安装包版本信息、Device温度、功率等。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

命令格式

asys info -r="status" -d=deviceId

参数说明

-  r：必选参数，指定需展示的信息类型，支持如下取值：

– status：显示device的信息，包含芯片型号、温度、健康状态、CPU和AI Core信息等。

– software：显示Host的软件信息，包含系统和内核版本、CANN包版本等信息。

– hardware：显示Host和Device的硬件信息，包括Host的CPU型号&核数、内存容量和硬盘容量，Device的NPU个数&型号，AI CPU/AI Core/AI Vector个数等信息。

-  d：可选参数，指定需要展示信息的deviceId，不设置该参数，默认展示device 0 的信息, 仅-r=status时有效。

使用示例和输出说明

asys info -r="status" -d=0

```
各产品型号的输出信息有所不同，请以实际输出信息为准。
 +----------------------------------+------------------------+
 | Device ID: 0                     | INFORMATION            |
 +==================================+========================+
 | Chip Name                        | Ascend xxxxxxxxxx      |
 | Power (W)                        | 1021                   |
 | Temperature (C)                  | 55                     |
 | health                           | Healthy                |
 +--- CPU Information --------------+------------------------+
 | AI CPU Count                     | 6                      |
 | AI CPU Usage (%)                 | 0                      |
 | Control CPU Count                | 1                      |
| Control CPU Usage (%)            | 1                      |
 | Control CPU Frequency (MHZ)      | 2000                   |
 +--- AI Core Information ----------+------------------------+
 | AI Core Count                    | 20                     |
 | AI Core Usage (%)                | 0                      |
 | AI Core Frequency (MHZ)          | 800                    |
 | AI Core Voltage (MV)             | 900                    |
 +--- Memory Information -----------+------------------------+
 | HBM Total (MB)                   | 65536                  |
 | HBM Used (MB)                    | 3382.52                |
 | HBM Bandwidth Usage (%)          | 0                      |
 | HBM Frequency (MHZ)              | 1600                   |
 +----------------------------------+------------------------+
```

3.1.6 健康检查

功能说明

检查所有Device或指定Device的健康状态（若不健康，会展示报错信息）。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

命令格式

asys health -d=deviceId

参数说明

d：可选参数，指定需要显示健康状态的deviceId。不指定device时，显示所有device 的健康状态；指定device时，若device有异常，则在终端屏幕上显示故障码和故障信息，仅显示前5组故障，在3.1.3 故障信息收集和3.1.4 业务复跑+故障信息收集时会将所有故障码和故障信息写入health_result.txt文件。

使用示例和输出说明

```
●
不指定device，所有device都正常，此处以双卡为例：
asys health
 +------------------------+------------------------------+
 | Group of 2 Device      | Overall Health: Healthy      |
 +========================+==============================+
 | Device ID: 0           | Healthy                      |
 +------------------------+------------------------------+
 | Device ID: 1           | Healthy                      |
 +------------------------+------------------------------+
●
指定device，device正常，此处以device 0为例：
asys health -d=0
 +-------------------+------------------------------+
 | Device ID: 0      | Overall Health: Healthy      |
 |                   | ErrorCode Num: 0             |
 +===================+==============================+
●
指定device，device异常，此处以device 0为例：
asys health -d=0
 +-------------------+------------------------------+
 | Device ID: 0      | Overall Health: Warning      |
 |                   | ErrorCode Num: 1             |
 +===================+==============================+
 | 0xa419321c        | lp pmbus error               |
 +-------------------+------------------------------+
```

您可以单击《黑匣子异常错误码信息列表》和《健康管理故障定义》获取对应版本的手册，查阅故障码的详细描述，其中故障级别与asys health命令返回的健康状态对应关系为：提示-Healthy（没有问题、正常状态也会显示Healthy），次要-Warning，重要-Alarm，紧急-Critical，未知-Unknown。

3.1.7 综合检测

功能说明

包括压力检测、HBM硬件检测、CPU检测等功能。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | ☓ |
| Atlas 推理系列产品 | ☓ |
| Atlas 训练系列产品 | ☓ |

注意事项

综合检测相关命令必须在物理机且root用户下执行。

命令格式

```
# AI Core压力检测，可能需要时间较长
asys diagnose -r=stress_detect -d=deviceId --output=path
# HBM检测
asys diagnose -r=hbm_detect -d=deviceId --timeout=num --output=path
# CPU检测
asys diagnose -r=cpu_detect -d=deviceId --timeout=num --output=path
```

参数说明

-  r：必选参数，检测模式，取值如下：

– stress_detect：AI Core压力检测

该功能涉及执行算子，因此环境中需提前安装算子二进制包（包名为Ascend-cann-*-ops-*.run）。

AICore压力检测涉及到对device侧部分电压调整，当压力检测正常结束时， 可自行恢复；但部分压力检测异常退出时，存在电压不能自行恢复，这时用户可以根据asys环境配置功能手动恢复电压。建议在执行AI Core压力检测前、后，用户可以分别获取电压，用于判断电压是否异常、以及是否需要恢复电压。获取及恢复电压请参见3.1.15 环境配置。

显示检测结果时：
-  不指定device但device只有一个时，仅显示这个device的状态。
-  显示所有device的检测结果时，若所有device的状态都为Pass、Warn， 则直接显示Pass - All、Warn - All。
-  若一个或多个device状态不一致时，则依次显示每个device的状态，例如 4个device时，显示Pass, Warn, Warn, Warn。
-  若检测结果为Warn，表示检测失败，可查看Host侧plog日志（默认路径为$HOME/ascend/log/run|debug/plog/plog-pid_*.log），根据关键字“[ERROR] AML”查看日志信息，并根据其中的错误码定位并排除问题：1开头的错误码表示用例执行失败、任务下发失败等；2开头的错误码表示精度比对失败；3开头的错误码表示硬件问题。
-  若检测结果为Pass，表示检测成功。

– hbm_detect：HBM检测

显示检测结果时：
-  不指定device但device只有一个时，仅显示这个device的状态。
-  显示所有device的检测结果时，若所有device的状态都为Pass、Warn， 则直接显示Pass - All、Warn - All。
-  若一个或多个device状态不一致时，则依次显示每个device的状态，例如 4个device时，显示Pass, Warn, Warn, Warn。
-  若检测结果为Warn，表示检测失败，可查看Host侧plog日志（默认路径为$HOME/ascend/log/run|debug/plog/plog-pid_*.log），根据关键字“[ERROR] AML”查看日志信息，并根据其中的错误码定位并排除问题：1开头的错误码表示用例执行失败、任务下发失败等；4开头的错误码表示硬件问题。
-  若检测结果为Pass，表示检测成功。针对hbm检测，若返回的数值>0， 该数值表示检测后新增ECC错误的个数，用于提前激发风险地址报错并隔离，保证后续业务正常运行。

– cpu_detect：CPU检测

显示检测结果时：
-  不指定device但device只有一个时，仅显示这个device的状态。

-  显示所有device的检测结果时，若所有device的状态都为Pass、Warn、 Fail，则直接显示Pass - All、Warn - All、Fail - All。
-  若一个或多个device状态不一致时，则依次显示每个device的状态，例如 4个device时，显示Pass, Warn, Warn, Fail。
-  若检测结果为Fail，表示检测出硬件故障，需联系技术支持。
-  若检测结果为Warn，表示检测过程中任务调度出现问题。可查看Host 侧plog日志（默认路径为$HOME/ascend/log/run|debug/plog/plog-pid_*.log）中的详细信息定位问题，可先根据关键字“[ERROR] AML” 筛选日志信息。
-  若检测结果为Pass，表示检测成功。

-  d：可选参数，指定待检测的deviceId，不设置该参数，默认显示所有device的检测结果。Pass表示正常，Warn表示异常。

-  timeout：可选参数，指定硬件检测时间，单位秒。不传默认检测600秒。仅 HBM检测、CPU检测时生效，HBM检测时取值范围：[0, 604800]，设置为0时表示仅执行一轮HBM检测；CPU检测时取值范围：[1, 604800]。

-  output：可选参数，其值作为检测结果文件diagnose_result_{time_stamp}.txt的保存目录。命令行中不带output参数时，输出结果不落盘仅在终端屏幕显示；若 output指定值为空、无效字符串、或指定路径目录无写权限、或创建目录失败， 则asys工具退出执行并报错。

使用示例和输出说明

```
●
不指定device，所有device正常，此处以四卡为例：
asys diagnose -r=stress_detect
 +------------------------+ -----------------------+
 | Group of 4 Device      | Diagnostic Result      |
 +========================+ =======================+
 +--- Performance --------+ -----------------------+
 | Stress Detect          | Pass - All             |
 +------------------------+ -----------------------+
asys diagnose -r=hbm_detect --timeout=3000
 +------------------------+------------------------+
 | Group of 4 Device      | Diagnostic Result      |
 +========================+========================+
 +--- Hardware -----------+------------------------+
 | HBM Detect             | Pass - All             |
 |                        | (0, 9, 0, 0)           |
 +------------------------+------------------------+
asys diagnose -r=cpu_detect --timeout=3000
 +------------------------+------------------------+
 | Group of 4 Device      | Diagnostic Result      |
 +========================+========================+
 +--- Hardware -----------+------------------------+
 | CPU Detect             | Pass - All             |
 +------------------------+------------------------+
●
不指定device，部分device正常，此处以四卡为例：
asys diagnose -r=stress_detect
 +------------------------+ -----------------------+
 | Group of 4 Device      | Diagnostic Result      |
 +========================+ =======================+
 +--- Performance --------+ -----------------------+
 | Stress Detect          | Pass, Warn, Pass, Warn |
 +------------------------+ -----------------------+
asys diagnose -r=hbm_detect
 +------------------------+ -----------------------+
 | Group of 4 Device      | Diagnostic Result      |
+========================+ =======================+
 +--- Hardware -----------+ -----------------------+
 | HBM Detect             | Pass, Warn, Pass, Warn |
 |                        | (9, 0, 5, 0)           |
 +------------------------+ -----------------------+
asys diagnose -r=cpu_detect
 +------------------------+------------------------+
 | Group of 4 Device      | Diagnostic Result      |
 +========================+========================+
 +--- Hardware -----------+------------------------+
 | CPU Detect             | Pass, Warn, Pass, Fail |
 +------------------------+------------------------+
●
指定device，此处以device 0为例：
asys diagnose -d=0 -r=stress_detect
 +--------------------+------------------------+
 | Device ID: 0       | Diagnostic Result      |
 +====================+========================+
 +--- Performance ----+------------------------+
 | Stress Detect      | Pass                   |
 +--------------------+------------------------+
asys diagnose -d=0 -r=hbm_detect
 +------------------------+------------------------+
 | Device ID: 0           | Diagnostic Result      |
 +========================+========================+
 +--- Hardware -----------+------------------------+
 | HBM Detect             | Pass(9)                |
 +------------------------+------------------------+
asys diagnose -d=0 -r=cpu_detect
 +------------------------+------------------------+
 | Device ID: 0           | Diagnostic Result      |
 +========================+========================+
 +--- Hardware -----------+------------------------+
 | CPU Detect             | Pass                   |
 +------------------------+------------------------+
```

3.1.8 组件检测

功能说明

组件检测，当前只支持AI Vector组件检测，不支持并行执行 。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

命令格式

asys diagnose -r=component -d=deviceId --output=path

参数说明

-  r：必选参数，检测模式，此处设置为component，表示组件检测。

显示检测结果时：

– 不指定device但device只有一个时，仅显示这个device的状态。

– 显示所有device的检测结果时，若所有device的状态都为Pass、Fail，则直接显示Pass - All、Fail - All。

– 若一个或多个device状态不一致时，则依次显示每个device的状态，例如4个 device时，显示Pass, Pass, Fail, Fail。

– 若检测结果为Fail，可查看debug_info.txt日志定位问题。

-  d：可选参数，指定待检测的deviceId。不设置该参数，默认显示所有device的检测结果。Pass表示正常，Warn表示异常。

-  output：可选参数，其值作为检测结果文件diagnose_result_{time_stamp}.txt的保存目录。命令行中不带output参数时，输出结果不落盘仅在终端屏幕显示；若 output指定值为空、无效字符串、或指定路径目录无写权限、或创建目录失败， 则asys工具退出执行并报错。

使用示例和输出说明

```
●
不指定device，所有device正常，此处以四卡为例：
 asys diagnose -r=component
 +------------------------+------------------------+
 | Group of 4 Device      | Diagnostic Result      |
 +========================+========================+
 +--- Component ----------+------------------------+
 | AI Vector              | Pass - All             |
 +------------------------+------------------------+
●
不指定device，部分device正常，此处以四卡为例：
asys diagnose -r=component
 +------------------------+------------------------+
 | Group of 4 Device      | Diagnostic Result      |
 +========================+========================+
 +--- Component ----------+------------------------+
 | AI Vector              | Pass, Fail, Pass, Fail |
 +------------------------+------------------------+
●
指定device，此处以device 0为例：
asys diagnose -d=0 -r=component
 +------------------------+------------------------+
 | Device ID: 0           | Diagnostic Result      |
 +========================+========================+
 +--- Component ----------+------------------------+
 | AI Vector              | Pass                   |
 +------------------------+------------------------+
```

3.1.9 trace 文件解析

功能说明

解析trace文件。

若需获取trace文件（*.bin格式），请参见《日志参考》中的“查看trace日志”。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

命令格式

asys analyze -r=trace --file=filename --output=path

参数说明

-  r ： 必选参数，解析模式，此处设置为trace，用于将trace日志文件（*.bin文件） 解析为.txt格式的文件，使用asys工具的环境版本要与产生trace日志的环境版本保持一致。

-  file：用于解析单个文件，此处设置为包含路径的文件名，trace模式必选。

-  output：可选参数，其值作为asys工具的结果输出目录的路径前缀，即最终输出目录为{output}/asys_output_timestamp。命令行中不带output参数时，输出结果存放在命令行执行目录下；若output指定值为空、无效字符串、或指定路径目录无写权限、或创建目录失败，则asys工具退出执行并报错。

使用示例和输出说明

asys analyze -r=trace --file=schedule_tracer_demo.bin --output=$HOME/dfx_info

解析后的txt文件内容示例：

```
2024-05-09 19:08:12.408.800 demo0: tid0[0], count0[0], tag0[struct0 tag], streamId0[0], deviceIdArray0[0,
1], hostIdArray0[1, 2, 3, 4]
2024-05-09 19:08:12.408.804 demo1: tag1[struct1 tag], streamId1[0], deviceIdArray1[0, 1], hostIdArray1[1,
2, 3, 4]
```

3.1.10 coredump 文件解析

功能说明

解析coredump文件。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

注意事项

coredump解析功能依赖gdb，需提前安装gdb，可通过包管理（如apt-get install gdb、yum install gdb）进行安装，详细安装步骤及使用方法请参见GDB官方文档。

命令格式

```
asys analyze -r=coredump --exe_file=filename --core_file=filename --reg=reglevel --symbol=value --
output=path
```

参数说明

-  r ：必选参数，解析模式，此处设置为coredump。在执行任务过程中进程中断退出，软件在退出时会报Segmentation fault等错误，可以使用该功能解析 coredump生成的core文件，获取stackcore格式的堆栈文件（*.txt文件），供后续定位使用。

-  exe_file：程序coredump时的可执行文件，此处设置为包含路径的文件名， coredump模式必选，需要保证与core_file相匹配，否则解析结果错误。

-  core_file：程序coredump时生成的core文件，此处设置为包含路径的文件名， coredump模式必选，需要保证与exe_file相匹配，否则解析结果错误。

-  reg：coredump功能添加寄存器数据的模式，只支持0、1和2，默认为0， coredump模式可选。

– 0：不添加寄存器数据。

– 1：每个线程加一条寄存器数据。

– 2：线程的所有栈都添加寄存器数据（占用Host资源较多，比较耗时）。

-  symbol：coredump功能解析模式，只支持0和1，默认为0，coredump模式可选，地址不存在或栈溢出可能导致asys工具无法解析。

– 0：将所有带地址行解析成stackcore格式的文件，其他行显示Ignore，表示跳过不解析。

– 1：只解析in ?? () 行，其他行保留gdb堆栈的原数据

-  output：可选参数，其值作为asys工具的结果输出目录的路径前缀，即最终输出目录为{output}/asys_output_timestamp。命令行中不带output参数时，输出结果存放在命令行执行目录下；若output指定值为空、无效字符串、或指定路径目录无写权限、或创建目录失败，则asys工具退出执行并报错。

使用示例和输出说明

-  将symbol指定为0（解析所有地址行） asys analyze -r=coredump --exe_file=atrace_test --core_file=core_atrace_test_001 --symbol=0 --output=$HOME/dfx_info

解析后的stackcore格式文件示例如下，后续可以使用asys工具的stackcore文件解析功能进一步解析。

```
[process]
crash reason: SIGABRT
crash pid: 37246
crash tid: 37246
[stack]
Thread 1 (37246)
#00 0x00007fbad83792bf 0x00007fbad830b000 /usr/local/python3.7.5/lib/libpython3.7m.so.1.0
#01                                       Ignore
#02 0x00007fbad83d8c22 0x00007fbad830b000 /usr/local/python3.7.5/lib/libpython3.7m.so.1.0
#03 0x00007fbad83e9648 0x00007fbad830b000 /usr/local/python3.7.5/lib/libpython3.7m.so.1.0
......
[maps]
    Start Addr           End Addr       Size     Offset objfile
0x562677ed1000     0x562677ed2000     0x1000        0x0 /usr/local/python3.7.5/bin/python3.7
0x562677ed2000     0x562677ed3000     0x1000     0x1000 /usr/local/python3.7.5/bin/python3.7
0x562677ed3000     0x562677ed4000     0x1000     0x2000 /usr/local/python3.7.5/bin/python3.7
0x562677ed4000     0x562677ed5000     0x1000     0x2000 /usr/local/python3.7.5/bin/python3.7
......
```

-  将symbol指定为1（只解析in ?? () 行） asys analyze -r=coredump --exe_file=atrace_test --core_file=core_atrace_test_002 --symbol=1 --output=$HOME/dfx_info

解析后的stackcore格式文件示例如下，后续可以使用asys工具的stackcore文件解析功能进一步解析。

```
[process]
crash reason: SIGABRT
crash pid: 37246
crash tid: 37246
[stack]
Thread 1 (37246)
#00 0x00007fbad83792bf in lookdict_unicode (value_addr=0x7ffea1e917e8, hash=<optimized out>,
key=<optimized out>, mp=0x7fba98907fa0) at Objects/dictobject.c:811
#01 lookdict_unicode (mp=0x7fba98907fa0, key=<optimized out>, hash=<optimized out>,
value_addr=0x7ffea1e917e8) at Objects/dictobject.c:783
#02 0x00007fbad83d8c22 in PyDict_GetItem (op=op@entry=0x7fba98907fa0,
key=key@entry=0x7fba9a15b570) at Objects/dictobject.c:1327
#03 0x00007fbad83e9648 in _PyObject_GenericGetAttrWithDict (obj=obj@entry=0x7fba989083b0,
name=name@entry=0x7fba9a15b570, dict=0x7fba98907fa0, dict@entry=0x0,
suppress=suppress@entry=0) at Objects/object.c:1268
......
[maps]
    Start Addr           End Addr       Size     Offset objfile
0x562677ed1000     0x562677ed2000     0x1000        0x0 /usr/local/python3.7.5/bin/python3.7
0x562677ed2000     0x562677ed3000     0x1000     0x1000 /usr/local/python3.7.5/bin/python3.7
0x562677ed3000     0x562677ed4000     0x1000     0x2000 /usr/local/python3.7.5/bin/python3.7
0x562677ed4000     0x562677ed5000     0x1000     0x2000 /usr/local/python3.7.5/bin/python3.7
......
```

3.1.11 stackcore 文件解析

功能说明

解析stackcore文件。

stackcore文件有多种获取来源：

-  Host侧stackcore文件（stackcore_tracer_*.txt），请参见《日志参考》中的“查看trace日志”章节获取stackcore文件。

-  Device侧stackcore文件，请参见《msnpureport 工具》中的“导出Device侧系统类日志和其他维测信息 > 单次导出Device侧系统类日志和其他维测信息”章节导出stackcore文件。

-  使用asys工具的coredump文件解析功能获得的stackcore文件。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

注意事项

stackcore解析功能依赖readelf进行文件信息的获取、依赖addr2line进行堆栈函数名和行号的解析，两者都是linux系统自带工具，请确保readelf、addr2line已安装且执行该脚本的用户有权限执行。

需在获取stackcore文件的环境中执行stackcore文件解析命令，否则可能导致解析结果不准确。

命令格式

asys analyze -r=stackcore --file=filename --symbol_path=path1,path2 --output=path3

或

asys analyze -r=stackcore --path=directory --symbol_path=path1,path2 --output=path3

参数说明

-  r ： 必选参数，解析模式，此处设置为stackcore，用于解析stackcore格式的文件 （*.txt文件），供后续定位使用。

-  file：用于解析单个文件，此处设置为包含路径的文件名，stackcore模式必选。

-  path：指定目录，用于解析指定目录及其子目录下的多个文件，stackcore模式下选择path参数、file参数中的一个，两者不能同时存在。

-  symbol_path：stackcore模式解析所需要的动态库目录，可传多个目录，用逗号隔开，symbol_path只扫描当前目录下的动态库，先找路径1，再找路径2，不扫描子目录，为防止误解析建议将相关动态库放在一个路径下。stackcore模式可选，不指定symbol_path参数时从stackcore文件中获取所需要的动态库路径，为防止找不到动态库文件，建议仅在发生coredump错误的环境上使用。

-  output：可选参数，其值作为asys工具的结果输出目录的路径前缀，即最终输出目录为{output}/asys_output_timestamp。命令行中不带output参数时，输出结

果存放在命令行执行目录下；若output指定值为空、无效字符串、或指定路径目录无写权限、或创建目录失败，则asys工具退出执行并报错。

使用示例和输出说明

```
asys analyze -r=stackcore --file=stackcore_tracer_test.txt --symbol_path=$HOME/test1,$HOME/test2 --
output=$HOME/dfx_info
```

解析后的txt文件示例如下，其中，线程信息以"Thread num (线程id，线程名)"开头， 线程名获取失败则显示"unknown"：

```
[process]
crash reason:6
crash pid:37246
crash tid:37246
crash stack base:0x00007ffea1e96000
crash stack top:0x00007ffea1e91770
[stack]
Thread 1 (37246, python3.7)
#00 0x00007fbad83792bf lookdict_unicode in dictobject.c:811 from libpython3.7m.so.1.0
#01                    lookdict_unicode in dictobject.c:783 from libpython3.7m.so.1.0
#02 0x00007fbad83d8c22 PyDict_GetItem in dictobject.c:1328 from libpython3.7m.so.1.0
#03 0x00007fbad83e9648 _PyObject_GenericGetAttrWithDict in object.c:1269 from libpython3.7m.so.1.0
#04 0x00007fbad83e6729 module_getattro in moduleobject.c:704 from libpython3.7m.so.1.0
#05 0x00007fbad83e937b _PyObject_GetMethod in object.c:1137 from libpython3.7m.so.1.0
......
[maps]
e0000380000-e0000381000 rw-p 00000000 00:00 0
e00003c0000-e00003c1000 rw-p 00000000 00:00 0
562677ed1000-562677ed2000 r--p 00000000 fd:00 13113992                   /usr/local/python3.7.5/bin/
python3.7
562677ed2000-562677ed3000 r-xp 00001000 fd:00 13113992                   /usr/local/python3.7.5/bin/
python3.7
562677ed3000-562677ed4000 r--p 00002000 fd:00 13113992                   /usr/local/python3.7.5/bin/
python3.7
......
```

-  解析后的txt文件如果存在?这个字符，可能存在以下原因：

– 编译选项：该动态库文件编译时没有使用 -g选项，以在文件中保留调试信息

– 未添加链接参数：未使用-rdynamic来通知链接器将所有符号添加到动态符号表中

– 未找到动态库：未找到相匹配的动态库

-  stackcore解析函数名和行号时，部分动态库解析出的行号会有少许偏差，原因如下：

– 编译选项： 不同的编译选项，特别是与调试信息相关的选项，可能会造成影响。

– 优化级别：较高的优化级别可能会导致代码的重组和优化，从而使行号与原始源代码的对应关系发生了偏差。

3.1.12 coretrace 文件解析

功能说明

解析coretrace文件。

若需获取coretrace文件，请参见《msnpureport 工具》中的“导出Device侧系统类日志和其他维测信息 > 单次导出Device侧系统类日志和其他维测信息”章节导出 coretrace文件。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | ☓ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | ☓ |
| Atlas 200I/500 A2 推理产品 | ☓ |
| Atlas 推理系列产品 | ☓ |
| Atlas 训练系列产品 | ☓ |

注意事项

coretrace解析功能依赖addr2line进行堆栈函数名和行号的解析，这是linux系统自带工具，请确保addr2line已安装且执行该脚本的用户有权限执行。

需在获取coretrace文件的环境中执行coretrace文件解析命令，否则可能导致解析结果不准确。

命令格式

asys analyze -r=coretrace --file=filename --symbol_path=path1,path2 --output=path3

或

asys analyze -r=coretrace --path=directory --symbol_path=path1,path2 --output=path3

参数说明

-  r ： 必选参数，解析模式，此处设置为coretrace，用于解析coretrace格式的文件 （coretrace.*文件），供后续定位使用。

-  file：用于解析单个文件，此处设置为包含路径的文件名，coretrace模式必选。

-  path：指定目录，用于解析指定目录及其子目录下的多个文件，coretrace模式下选择path参数、file参数中的一个，两者不能同时存在。

-  symbol_path：coretrace模式解析所需要的动态库目录，可传多个目录，用逗号隔开，symbol_path只扫描当前目录下的动态库，先找路径1，再找路径2，不扫描子目录，为防止误解析建议将相关动态库放在一个路径下。coretrace模式可选，不指定symbol_path参数时从coretrace文件中获取所需要的动态库路径，为防止找不到动态库文件，建议仅在发生coredump错误的环境上使用。

-  output：可选参数，其值作为asys工具的结果输出目录的路径前缀，即最终输出目录为{output}/asys_output_timestamp。命令行中不带output参数时，输出结果存放在命令行执行目录下；若output指定值为空、无效字符串、或指定路径目录无写权限、或创建目录失败，则asys工具退出执行并报错。

使用示例和输出说明

```
asys analyze -r=coretrace --file=coretrace.log-daemon.12335.11.1749181305 --symbol_path=$HOME/
test1,$HOME/test2 --output=$HOME/dfx_info
```

解析后的文件示例如下，其中，线程信息以"PID num (线程id，线程名)"开头，解析后的内容按“{地址} {函数名} {二进制名}”格式输出，例如：“0xdfffcac78a68

0x00000000000b4a68: clock_nanosleep at ??:? /usr/lib64/libc.so.6”。若函数名获取失败，则显示解析过程中自动计算出来的十六进制值，此时需检查symbol_path配置目录是否正确以及该目录下的动态库文件是否正确。

```
Signal 11 pid 12335
PID 12335 TGID 12335 comm log-daemon
0xdfffcac78a68    0x00000000000b4a68: clock_nanosleep at ??:?    /usr/lib64/libc.so.6
0xdfffcac7dc4c    0x00000000000b9c48: __nanosleep at ??:?    /usr/lib64/libc.so.6
0xdfffcaca6d88    0x00000000000e2d84: usleep at ??:?    /usr/lib64/libc.so.6
0xaaaad1e22dec    0x0000000000012de8: ToolSleep at log_system_api.c:704    /var/log-daemon
0xaaaad1e1cb58    0x000000000000cb54: main at log_daemon.c:217    /var/log-daemon
0xdfffcabef040    0x000000000002b03c: __libc_init_first at ??:?    /usr/lib64/libc.so.6
0xdfffcabef118    0x000000000002b114: __libc_start_main at ??:?    /usr/lib64/libc.so.6
0xaaaad1e1c680    0x000000000000c67c: $x at start.os:?    /var/log-daemon
PID 12356 TGID 12335 comm adx_get_file_th
0xdfffcaca550c    0x00000000000e150c: ioctl at ??:?    /usr/lib64/libc.so.6
0xdfffcbc413fc    0x00000000000543f8: HiIam::AppIoctl(int, unsigned long, void*, unsigned int&, bool)
at ??:?    /usr/lib64/libiam.so.0.1.0.0
0xdfffcbc415ec    0x00000000000545e8: ioctl at ??:?    /usr/lib64/libiam.so.0.1.0.0
0xdfffcb2d61ec    0x000000000006f1e8: mmIoctl at hdc_pcie_drv.c:?    /usr/lib64/libascend_hal.so
0xdfffcb2d678c    0x000000000006f788: hdcIoctl at hdc_pcie_drv.c:?    /usr/lib64/libascend_hal.so
0xdfffcb2d8550    0x000000000007154c: hdcPcieEpollWait at ??:?    /usr/lib64/libascend_hal.so
0xdfffcb2dabf4    0x0000000000073bf0: drvHdcPcieEpollWait at hdc_pcie_epoll.c:?    /usr/lib64/
libascend_hal.so
0xdfffcb2da7f4    0x00000000000737f0: drvHdcEpollWait at ??:?    /usr/lib64/libascend_hal.so
0xaaaad1e6dc60    0x000000000005dc5c: Adx::AdxHdcEpoll::EpollWait(std::vector<Adx::EpollEvent,
std::allocator<Adx::EpollEvent> >&, int, int) at ??:?    /var/log-daemon
0xaaaad1e6c51c    0x000000000005c518: Adx::AdxServerManager::ComponentWaitEvent() at :?    /var/log-
daemon
0xaaaad1e6c780    0x000000000005c77c: Adx::AdxServerManager::Run() at ??:?    /var/log-daemon
0xaaaad1e6ea0c    0x000000000005ea08: Adx::Runnable::Process(void*) at ??:?    /var/log-daemon
0xdfffcac46168    0x0000000000082164: pthread_condattr_setpshared at ??:?    /usr/lib64/libc.so.6
0xdfffcacad8dc    0x00000000000e98d8: clone at ??:?    /usr/lib64/libc.so.6
......
```

-  解析后的文件如果存在?这个字符，可能存在以下原因：

– 编译选项：该动态库文件编译时没有使用 -g选项，以在文件中保留调试信息

– 未添加链接参数：未使用-rdynamic来通知链接器将所有符号添加到动态符号表中

– 未找到动态库：未找到相匹配的动态库

-  coretrace解析函数名和行号时，部分动态库解析出的行号会有少许偏差，原因如下：

– 编译选项： 不同的编译选项，特别是与调试信息相关的选项，可能会造成影响。

– 优化级别：较高的优化级别可能会导致代码的重组和优化，从而使行号与原始源代码的对应关系发生了偏差。

3.1.13 UB 文件解析

功能说明

解析UB维测信息文件。

若需获取UB（Unified Bus）文件，请参见《msnpureport 工具》中的“导出Device 侧系统类日志和其他维测信息 > 单次导出Device侧系统类日志和其他维测信息”章节导出UB文件。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

命令格式

asys analyze -r=ub --path=directory --output=path

参数说明

-  r ： 必选参数，解析模式，此处设置为ub，用于解析二进制格式的UB维测信息采集文件，供后续定位使用。

-  path：指定目录，用于解析指定目录下的二进制文件，ub模式下必选。asys会读取path路径下的以下二进制文件并解析为同名的txt文件。

– ubnl_dfx_config_item.bin：UB网络层配置表项

– ubnl_dfx_statistic.bin：UB网络层统计信息

– ubnl_dfx_ssu_schedule.bin：UB网络层SSU（System Scheduling Unit）调度队列统计和队列丢包统计

– ubmem_daw.bin：UB memory各配置表项

– ubtpl_acl_src.bin：UB Transport层关键表项和配置

– sl_to_vl.bin：UB QOS（Quality of Service）配置&表项

-  output：可选参数，其值作为asys工具的结果输出目录的路径前缀，即最终输出目录为{output}/asys_output_timestamp。命令行中不带output参数时，输出结果存放在命令行执行目录下；若output指定值为空、无效字符串、或指定路径目录无写权限、或创建目录失败，则asys工具退出执行并报错。

使用示例及输出说明

asys analyze -r=ub --path=/home/test/msnpureport/device-0/ub

执行命令后，用户可根据终端界面提示的路径获取解析后的txt文件，示例如下：

```
2026-02-12 14:23:10,020 [ASYS] [INFO]: asys start.
2026-02-12 14:23:10,021 [ASYS] [INFO]: asys output directory: /home/test/asys_output_20260212142310021
2026-02-12 14:23:10,032 [ASYS] [INFO]: Conversion successful! /home/test/msnpureport/device-0/ub/
ubnl_dfx_statistic.bin has been converted to text file /home/test/asys_output_20260212142310021/
ubnl_dfx_statistic.txt
......
2026-02-12 14:23:10,049 [ASYS] [INFO]: analyze task execute finish.
2026-02-12 14:23:10,049 [ASYS] [INFO]: asys finish.
```

3.1.14 实时堆栈导出

功能说明

该功能适用于训练、推理业务进程卡住场景，以便导出堆栈信息定位问题。在业务未卡死时，执行实时堆栈导出，可能有：信号发送失败、bin文件生成超时、bin文件解析失败等异常，无法正常导出堆栈信息。另外，不支持对同一个卡住进程并行导出堆栈信息，否则可能执行命令失败。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

注意事项

导出实时堆栈信息时，asys工具会检索trace日志所在的目录，若trace日志文件过多， 可能会导致asys工具执行时间长，因此建议先清理trace日志（trace日志默认存放路径为$HOME/ascend/atrace/），再执行asys工具导出实时堆栈信息。关于trace日志的详细介绍请参见《日志参考》中的“查看trace日志”。

命令格式

asys collect -r=stacktrace --remote=pid --all --quiet

参数说明

-  r ： 必选参数，此处设置为stacktrace，用于实时导出堆栈信息，供后续定位使用。若不设置本参数，则表示执行故障信息收集功能，但此时不能与--remote、--all、--quiet参数混用。

命令执行成功后，根据终端屏幕提示获取导出的文件。

-  remote：指定卡住进程的进程ID，在-r=stacktrace时必选。ID取值要求大于或等于2，若此处传入的进程ID不存在，asys命令报错退出。

-  all：设置该参数表示导出卡住进程中所有线程的堆栈信息，在-r=stacktrace时必选。

-  quiet：可选参数，导出堆栈信息过程中，设置该参数关闭与用户交互的开关，不设置该参数则默认开启交互，需用户确认当前服务器上是否打开trace处理的信号集（将ASCEND_COREDUMP_SIGNAL设置为非none的其他值，或未设置该环境变量）。在-r=stacktrace时可选择使用本参数。

由于导出实时堆栈信息时，需要向指定进程发送信号35，如果关闭trace处理的信号集，则会终止卡住进程，无法导出堆栈信息。

关于ASCEND_COREDUMP_SIGNAL环境变量及trace处理的信号集的详细说明请参见《环境变量参考》。

使用示例和输出说明

asys collect -r=stacktrace --remote=468625 --all --quiet

```
输出示例：
2025-04-01 02:59:10,344 [ASYS] [INFO]: asys start.
2025-04-01 02:59:10,370 [ASYS] [WARNING]: This command sends signal 35 to the process:468625. If the
process is executed to disable signal receiving through the environment variable
ASCEND_COREDUMP_SIGNAL=none, the process:468625 will be killed. Are you sure that signal reception is
not disabled? (Y/N)
2025-04-01 02:59:11,151 [ASYS] [INFO]: stackcore file path: /home/test/atrace/
trace_468625_468625_20250401025858603877/stackcore_event_468625_20250401025910399626/
stackcore_tracer_35_468625_atrace_test_20250401025910399934.txt
2025-04-01 02:59:11,151 [ASYS] [INFO]: collect task execute finish.
2025-04-01 02:59:11,151 [ASYS] [INFO]: asys finish.
```

3.1.15 环境配置

功能说明

获取或恢复指定配置。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | ☓ |
| Atlas 推理系列产品 | ☓ |
| Atlas 训练系列产品 | ☓ |

注意事项

环境配置相关命令必须在物理机且root用户下执行。

命令格式

```
# 查询压测相关配置
asys config -d=deviceId --get --stress_detect
# 恢复压测相关配置
asys config -d=deviceId --restore --stress_detect
```

参数说明

-  d：可选参数，指定待操作的deviceId，不设置该参数，默认获取或恢复device 0 的配置。

-  get：获取指定配置。

-  restore：恢复指定配置。

-  stress_detect：表示压测相关配置。get和stress_detect配合使用，用于获取压测相关配置；restore和stress_detect配合使用，用于恢复压测相关配置。

使用示例和输出示例

```
各产品型号的输出信息有所不同，请以实际输出信息为准。
# 获取压测配置
asys config -d=0 --get --stress_detect
+--------------------------------+---------------------------------+
| Device ID: 0                   | CURRENT CONFIGURATION           |
+================================+=================================+
| AI Core Voltage (MV)           | 850                             |
| Bus Voltage (MV)               | 850                             |
+--------------------------------+---------------------------------+
# 恢复压测配置
asys config -d=0 --restore --stress_detect
[ASYS] [INFO]: Configuration successfully restore, on device 0.
```

3.1.16 AI Core Error 故障信息解析

功能说明

执行业务时，若日志文件或屏幕打印信息中包含AI Core Error报错（例如“there is an aivec error exception”或“there is an aicore error exception”），可使用AI Core Error故障信息解析功能，快速定位AI Core Error问题的原因，提高排查效率。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

注意事项

1. 为保证解析数据的准确性，在复现AI Core Error问题前，建议先清理一下日志。

2. 避免循环拷贝，--output目录不能为--path目录或者其子目录。

命令格式

```
# 以下命令中aic_err_info_timestamp为存放AI Core Error问题信息的目录，请根据实际情况替换
asys analyze -r=aicore_error -d=deviceId --path=${HOME}/aic_err_info_timestamp
```

参数说明

-  r ：必选参数，解析模式，此处设置为aicore_error。

-  d：可选参数，指定待操作的deviceId，不设置该参数，默认device 0的配置。

-  path：可选参数，存放日志和dump文件等故障信息的目录，如何收集AI Core Error的故障信息请参见2.1.3 收集AI Core Error问题信息。

如果不配置该参数，asys工具会自动收集这些故障信息。自动收集会受环境变量影响，因此执行asys命令时，环境变量值需与业务运行时的值保持一致，否则可能收集到的信息不准确。涉及的环境变量如下： ASCEND_PROCESS_LOG_PATH、NPU_COLLECT_PATH、 DUMP_GRAPH_PATH、ASCEND_WORK_PATH、ASCEND_CACHE_PATH、 ASCEND_CUSTOM_OPP_PATH，各环境变量的详细说明及约束，请参见《环境变量参考》。如果这些环境变量都不存在，会从执行asys命令的当前目录下收集故障信息。

-  output：可选参数，其值作为asys工具的结果输出目录。命令行中不带output参数时，输出结果存放在命令行执行目录下；若output指定值为空、无效字符串、 或指定路径目录无写权限、或创建目录失败，则asys工具退出执行并报错。

使用示例和输出说明

```
# 以下命令中aic_err_info_timestamp为存放AI Core Error问题信息的目录，请根据实际情况替换
asys analyze -r=aicore_error --path=${HOME}/aic_err_info_timestamp
```

执行命令后，用户根据终端界面提示的info.txt文件所在的路径，通过info.txt文件中的提示信息进行问题分析和定位，重点关注表2-1中的内容。若收集的信息中存在多个AI Core Error问题，则本工具按日志时间解析第一次出现的AI Core Error问题。

3.1.17 性能数据采集

功能说明

采集性能数据。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | ☓ |
| Atlas 推理系列产品 | ☓ |
| Atlas 训练系列产品 | ☓ |

命令格式

asys profiling -r=aicore -p=time -d=deviceId --output=./ --aic_metrics=PipeUtilization

参数说明

-  r ：必选参数，采集类型，类型为字符串枚举，取值如下，支持输入多个枚举类型，以英文逗号分隔。

– dvpp：采集dvpp的性能数据，例如执行时间、利用率等。

– aicore：采集AI Core的性能数据，例如cube及vector类型指令耗时和占比、 计算单元和搬运单元耗时占比等。

– os：采集系统内存数据、AI CPU利用率、Ctrl CPU利用率等。

– memory：采集内存读取速率和带宽数据，包括片上内存、三级缓存等。

– link：采集带宽数据，例如集合通信带宽、PCIe带宽等。

– power：采集低功耗数据。

-  p：必选参数，采集间隔，单位为秒，最小值为1，最大值30*24*3600。

-  d：可选参数，指定待操作的deviceId，仅支持输入单个deviceId，默认值为0。

-  output：可选参数，其值作为asys工具的结果输出目录的路径前缀，即最终输出目录为{output}/asys_profiling_result_timestamp。命令行中不带output参数时， 输出结果存放在命令行执行目录下。若output指定值为空、无效字符串、或指定路径目录无写权限、或创建目录失败，则asys工具退出执行并报错。

结果文件的详细解释请参见《性能调优工具》中的性能数据文件参考。

-  aic_metrics：可选参数，AI Core PMU（performance monitor unit，性能监测单元）类型，当采集类型包含aicore时该参数生效。

取值范围：

– PipeUtilization：默认值，计算单元和搬运单元耗时占比。

– ArithmeticUtilization：cube及vector类型指令耗时和占比。

– Memory：内存读写带宽速率。

– MemoryL0：L0读写带宽速率。

– MemoryUB：UB读写带宽速率。

– ResourceConflictRatio：资源冲突占比。

– L2Cache：L2Cache命中率。

– MemoryAccess：算子在AI Core上的访存带宽数据量。

使用示例和输出说明

```
# 采集AI Core的性能数据
asys profiling -r=aicore -p=10 -d=0 --output=./ --aic_metrics=PipeUtilization
```

命令执行成功后，会提示如下信息，并在{output}/asys_profiling_result_timestamp目录下生成采集结果文件：

```
2025-11-27 20:15:45,141 [ASYS] [INFO]: asys start.
2025-11-27 20:15:45,141 [ASYS] [INFO]: Start run: msprof --output=./ --sys-period=10 --sys-devices=0 --ai-
core=on --aic-mode=sample-based --aic-metrics=PipeUtilization, please wait about 10 seconds.
2025-11-27 20:16:04,335 [ASYS] [INFO]: Succeeded in running aicore profiling, [INFO] Start profiling....
[INFO] Start export data in PROF_000001_20251127201545157_03062849EPFNHDPB.
......
[INFO] Query all data in PROF_000001_20251127201545157_03062849EPFNHDPB done.
[INFO] Profiling finished.
[INFO] Process profiling data complete. Data is saved in /xxx/ascend_system_advisor/asys/
asys_profiling_result_20251127201545110/PROF_000001_20251127201545157_03062849EPFNHDPB
2025-11-27 20:16:04,336 [ASYS] [INFO]: profiling task execute finish.
2025-11-27 20:16:04,336 [ASYS] [INFO]: asys finish.
```

3.1.18 FAQ

业务复跑报错FAQ

-  问题现象

先使用ctrl+z中止业务复跑task，接着再次拉起业务复跑task，屏显日志显示业务复跑task错误，如下图所示。

图3-1 业务复跑报task occurred error

-  可能原因

执行ctrl+z操作等导致任务异常终止，但还存在任务进程残留（且还进行重定向写文件操作等操作），与后面新启动的asys复跑任务相互冲突，导致复跑异常。

-  处理方法

在asys复跑前查询是否存在运行中的推理/训练进程id，需要手工kill相关进程，然后再重新asys复跑。

asys 工具导出实时堆栈超时报错FAQ

-  问题现象

使用asys工具导出实时堆栈时，存在部分场景下导出超时报错，报错如下：

```
[ASYS] [ERROR]: Generating the stackcore bin file timeout. For details, see the related description in
the document.
```

-  可能原因&解决方法

a. 实时堆栈导出功能还未初始化完成。

这时，需等待初始化完成后，可根据plog日志（默认路径为$HOME/ascend/log/run|debug/plog/plog-pid_*.log）中的attr init success关键字判断初始化已完成，再尝试导出实时堆栈信息。

b. ASCEND_COREDUMP_SIGNAL环境变量被设置为none，关闭了部分信号集，导致实时堆栈导出功能不可用。

这时，可根据plog日志（默认路径为$HOME/ascend/log/run|debug/plog/plog-pid_*.log）中的close the signal capture function关键字判断信号集被关闭了，需设置ASCEND_COREDUMP_SIGNAL环境变量，打开信号集。关于ASCEND_COREDUMP_SIGNAL环境变量及trace处理的信号集的详细说明请参见《环境变量参考》。

c. 用户业务执行完成，实时堆栈导出功能相关的资源已释放。

这时，可根据plog日志（默认路径为$HOME/ascend/log/run|debug/plog/plog-pid_*.log）中的unregister all signal handlers, can not capture

signal关键字判断实时堆栈导出功能相关的资源已释放，需再次执行用户业务，才可以导出实时堆栈信息。

d. 实时堆栈导出功能异常。

这时，可在plog日志（默认路径为$HOME/ascend/log/run|debug/plog/plog-pid_*.log）中搜ERROR关键字，查看具体报错信息，联系技术支持。单击Link联系技术支持。

---

## 3.2 msaicerr工具使用指导

3.2 msaicerr 工具使用指导

3.2.1 msaicerr 工具功能及约束

msaicerr工具可用于分析AI Core Error问题、解析Dump文件、转换Dump文件数据类型、检查环境。

1. 该工具仅支持本地分析使用，即部署该工具的环境应该和日志所在环境为同一环境（运行环境）。

2. 该工具依赖python3.7.5或以上版本，在安装该工具的环境中需提前安装 python。

3. 该工具不支持在Ascend RC形态下使用。

4. 该工具暂不支持分析以下算子的AI Core Error问题：

– MatmulAllReduce类算子

– MatmulAllReduceAddRmsNorm

– MatmulAllReduceInplaceAddRmsNorm

– AllGatherMatmul

– MatmulReduceScatter

– GroupedMatmulAllReduce

– MemSet

– NonMaxSuppressionBucketize

3.2.2 msaicerr 工具环境准备

已在CANN运行环境上安装Toolkit软件包。详细安装请参见《CANN 软件安装》。

安装CANN软件后，使用CANN运行用户进行编译、运行时，需要以CANN运行用户登录环境，执行source ${INSTALL_DIR}/set_env.sh命令设置环境变量。${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。以root用户安装为例，安装后文件默认存储路径为：/usr/local/Ascend/cann。

使用msaicerr工具前，需先进入到msaicerr.py脚本所在的目录“${install_path}/tools/msaicerr”。

3.2.3 分析AI Core Error 问题

功能说明

分析AI Core Error问题的故障信息，辅助定位AI Core Error问题。

执行业务时，若日志文件或屏幕打印信息中包含如下AI Core Error报错，此时，需要先获取AI Core Error问题相关的故障信息（可参见2.1.3 收集AI Core Error问题信

息），再配合使用msaicerr分析AI Core Error问题的故障信息，辅助定位AI Core Error 问题。

```
# 报错示例
there is an xx aicore error
# 或报错示例
there is an xx aivec error
```

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

注意事项

在收集到的故障信息中，请提前检查dfx/data-dump目录下是否存在dump文件、是否存在异常算子编译信息（算子编译*.o和*.json文件），检查dfx/log/host/cann目录下是否存在日志文件，若不存在，则无法使用msaicerr工具提取AI Core Error信息。

命令格式

python3 msaicerr.py -p path1 -out path2 -dev 0

参数说明

-  -p或--report_path：必选参数，分析AI Core Error问题时用于指定AI Core Error 故障信息所在的目录。不能进入-p参数指定的目录或子目录下执行msaicerr工具，否则，会出现工具解析卡住或失败的情况。

-  -out或--output_path：可选参数，指定解析结果文件的存放路径，如果不指定， 则解析结果默认存放在执行命令的当前路径下。-out参数指定的目录不能为-p参数指定的目录或子目录，否则，会出现工具解析卡住或失败的情况。若-out参数指定值为空或无效字符串、或指定目录无写权限、或创建目录失败，则msaicerr 工具退出并报错。

-  -dev或--device_id：可选参数，指定运行内置算子样例的Device ID，不设置该参数时，默认Device ID为0。在分析AI Core Error问题时，msaicerr工具会运行一个内置算子样例，用于检查软硬件环境是否正常。

使用示例和输出说明

python3 msaicerr.py -p $HOME/aic_err_info -out $HOME/result

执行命令后，用户根据终端界面提示的info.txt文件所在的路径，通过info.txt文件中的提示信息进行问题分析和定位，info.txt文件示例及各类问题的分析方法请参见2.1.4 使

用msaicerr工具分析AI Core Error问题。若故障信息中存在多个AI Core Error问题， 则msaicerr工具按日志时间解析第一次出现的AI Core Error问题。

在执行msaicerr.py工具后，在执行msaicerr.py工具的同级目录下，会生成 “debug_info.txt”或“info_{时间戳}/debug_info.txt”文件，用于记录工具执行过程中的日志信息。

3.2.4 解析Dump 文件

功能说明

将Dump文件解析成.bin或.npy文件，文件中记录算子的输入、输出、workspace等信息。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

命令格式

python3 msaicerr.py -d path1 -out path2

参数说明

-  -d或--data：必选参数，解析Dump文件时用于指定Dump文件路径，包含文件名。

-  -out或--output_path：可选参数，指定解析结果文件的存放路径，如果不指定， 则解析结果默认跟Dump文件存放在同一路径下。

使用示例和输出说明

python3 msaicerr.py -d /demo/extra-info/data-dump/0/exception_info.2.1.20250611171538370

```
输出示例如下：
[INFO] The dump file directory will be used to as the output directory of the parsed results.
[INFO] Parse dump file finished, result path is: /demo/dfx/data-dump/0
```

根据提示，获取解析结果文件。

在执行msaicerr.py工具后，在执行msaicerr.py工具的同级目录下，会生成 debug_info.txt文件，用于记录工具执行过程中的日志信息。若debug_info.txt中提示 Can not read with dtype xxx，则表示存在工具不能识别的数据类型，需由用户自行安装第三方库文件，例如，若提示Can not read with dtype bfloat16，则需安装 bfloat16ext库。

3.2.5 转换Dump 文件数据类型

功能说明

转换*.bin格式的Dump文件中的数据类型。

*.bin格式的Dump文件可从3.2.4 解析Dump文件中获取。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

命令格式

python3 msaicerr.py -d path1 -out path2 -dtype int8

参数说明

-  -d或--data：必选参数，指定*.bin格式的Dump文件路径，包含文件名。

-  -out或--output_path：可选参数，指定.npy结果文件的存放路径，如果不指定， 则结果文件默认跟Dump文件存放在同一路径下。

-  -dtype或--dest_dtype：必选参数，指定待转换Dump文件中的数据类型。如果指定的数据类型与源Dump文件中的数据类型不一致，则执行解析命令时，会给出Warning提示，并按用户指定的数据类型解析。

取值范围：float32, float16, float64, int8, int16, int32, int64, uint8, uint16, uint32, uint64, bool, bfloat16

使用示例和输出说明

```
python3 msaicerr.py -d /demo/extra-info/data-dump/0/exception_info.2.1.20250611171538370.input.0.bin -
dtype int8
输出示例如下：
[INFO] The dump file directory will be used to as the output directory of the parsed results.
[INFO] Success convert bin to npy: /demo/extra-info/data-dump/0/
exception_info.2.1.20250611171538370.input.0.bin -> /demo/extra-info/data-dump/0/
exception_info.2.1.20250611171538370.input.0.int8.npy
```

根据提示，获取转换结果文件。

在执行msaicerr.py工具后，在执行msaicerr.py工具的同级目录下，会生成 debug_info.txt文件，用于记录工具执行过程中的日志信息。

3.2.6 检查环境

功能说明

运行内置算子样例检查软硬件环境。

产品支持情况

| 产品 | 是否支持 |
| --- | --- |
| Atlas 350 加速卡 | √ |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | √ |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | √ |
| Atlas 200I/500 A2 推理产品 | √ |
| Atlas 推理系列产品 | √ |
| Atlas 训练系列产品 | √ |

命令格式

python3 msaicerr.py -e -dev 0

参数说明

-  -e或--env：必选参数，表示检查环境。

-  -dev或--device_id：可选参数，指定运行内置算子样例的Device ID，不设置该参数，默认Device ID为0。msaicerr工具会运行一个内置算子样例，用于检查软硬件环境是否正常。

使用示例和输出说明

python3 msaicerr.py -e

```
输出示例如下：
[INFO] Total device count: 1
[INFO] Valid device_id 0
[INFO] Get soc_version: xxxxxxx
[INFO] Start to test env with golden op.
[INFO] The build-in sample operator runs successfully, The environment is normal.
```

在执行msaicerr.py工具后，在执行msaicerr.py工具的同级目录下，会生成 debug_info.txt文件，用于记录工具执行过程中的日志信息。

---

## 4.1 通过Device日志获取故障ID并排查RAS硬件故障

4.1 通过Device 日志获取故障ID 并排查RAS 硬件故障

RAS硬件故障是指与硬件的可靠性（Reliability）、可用性（Availability）和可服务性 （Serviceability）有关的故障。此处可通过日志中的“event_id”的值（即RAS硬件故障码），在对应版本的故障码手册中查找解决方法。

图4-1 排查流程

步骤1 在Host侧服务器上，通过msnpureport工具导出Device侧系统类日志和其他维测信

息，包括slog日志、syslog日志、event日志、黑匣子等。

在某个有读、写、执行权限的目录（如“/var/log/npu/report”，下文以此路径为例）下执行msnpureport工具。

msnpureport工具命令示例如下： msnpureport -f

导出的日志和文件默认存放在/var/log/npu/report目录下。

步骤2 从步骤1中收集的event日志（slog/dev-os-id/run/event/event_*.log）中找到发生问题

附近时间、对应Device的日志内容，检查日志中是否存在“event_id”关键字，若不存在，则跳转到步骤3继续排查；若存在，则单击《健康管理故障定义》获取对应版本的手册并查阅其中的解决方法。

如果slog日志中的时间与发生问题的时间相距较远，则旧日志可能已经被覆盖或清理，这种场景也会导致搜不到问题相关的“event_id”。

此时，还可以使用npu-smi命令查询指定芯片健康状态，若存在RAS故障，则最多可以查询到最近8次故障的event id，可作为定位问题时参考：

npu-smi命令示例如下（id表示设备ID，chip_id表示芯片ID，可以先使用npu-smi info命令获取设备ID和芯片ID）：

npu-smi info -t health -i id -c chip_id

查询结果示例如下：

步骤3 从步骤1中收集的黑匣子日志中，在hisi_logs/device-id/*/bbox目录下找到发生问题附

近时间、对应Device的黑匣子日志，检查日志中是否存在“Hardware Error”关键字，若不存在，则表示暂未识别到硬件故障；若存在，表示未知硬件问题，需联系技术支持进一步定位处理。您可以获取日志后单击Link联系技术支持。

----结束

---

## 4.2 通过Device日志查看资源占用过高的信息

4.2 通过Device 日志查看资源占用过高的信息

有些业务程序运行异常的情况可能由于Device的内存被耗尽、CPU占用率过高、文件句柄数达到上限、进程数达到上限等问题引起，因此在定位问题时，我们可以通过日志中的一些关键信息排查这部分问题。

步骤1 在Host侧服务器上，在某个有读、写、执行权限的目录（如“/var/log/npu/

report”，下文以此路径为例）下执行msnpureport工具，通过msnpureport工具导出 Device侧系统类日志和其他维测信息。

msnpureport工具命令示例如下： msnpureport -f

Device侧系统进程产生的运行日志默认在/var/log/npu/report/*/slog/device-os-id/run/device-os/目录下，其中，*表示时间戳，device-os-id中的id表示Device ID。

步骤2 在Device侧系统进程产生的运行日志中，通过SYSMONITOR模块的日志查看资源占用

情况，包括内存占用率、CPU占用率、文件句柄数、僵尸进程数。

-  查看内存占用率

memory usage alarm：出现了内存占用率超过阈值上限（90%）的告警。

memory usage stat：一个周期（一小时）结束时，如果周期内有告警事件，打印该周期的统计结果。

```
[INFO] SYSMONITOR(2150,log-daemon):1970-01-01-08:00:09.728.115 [sys_monitor_frame.c:60]
[tid:2168] system resource monitor start, period: 10000ms
[INFO] SYSMONITOR(2150,log-daemon):2024-04-26-16:22:03.421.505 [sys_memory_monitor.c:233]
[tid:2168] memory usage alarm: 93.7%
[INFO] SYSMONITOR(2150,log-daemon):2024-04-26-16:22:07.581.257 [sys_memory_monitor.c:225]
[tid:2168] PID VSZ %VSZ COMMAND
[INFO] SYSMONITOR(2150,log-daemon):2024-04-26-16:22:07.741.422 [sys_memory_monitor.c:225]
[tid:2168] 2112 950m 2.1 /usr/bin/mdc/base-plat/aosservice/iammgr
[INFO] SYSMONITOR(2150,log-daemon):2024-04-26-16:22:07.741.519 [sys_memory_monitor.c:225]
[tid:2168] 2096 969m 2.1 /var/slogd
[INFO] SYSMONITOR(2150,log-daemon):2024-04-26-16:22:07.741.529 [sys_memory_monitor.c:225]
[tid:2168] 2142 734m 1.6 /var/resource_mgr
[INFO] SYSMONITOR(2150,log-daemon):2024-04-26-16:22:07.741.537 [sys_memory_monitor.c:225]
[tid:2168] 2088 726m 1.6 /usr/bin/mdc/base-plat/process-manager/process-manager
[INFO] SYSMONITOR(2150,log-daemon):2024-04-26-16:22:07.741.544 [sys_memory_monitor.c:225]
[tid:2168] 2150 622m 1.4 /var/log-daemon
[INFO] SYSMONITOR(2150,log-daemon):2024-04-26-16:22:07.741.550 [sys_memory_monitor.c:225]
[tid:2168] 2241 522m 1.1 /var/tsdaemon
[INFO] SYSMONITOR(2150,log-daemon):2024-04-26-16:22:07.741.558 [sys_memory_monitor.c:225]
[tid:2168] 2195 510m 1.1 /usr/bin/mdc/base-plat/process-manager/proc_launcher
[INFO] SYSMONITOR(2150,log-daemon):2024-04-26-16:22:07.741.564 [sys_memory_monitor.c:225]
[tid:2168] 2155 486m 1.0 /var/dmp_daemon
[INFO] SYSMONITOR(2150,log-daemon):2024-04-26-16:22:07.741.570 [sys_memory_monitor.c:225]
[tid:2168] 2222 284m 0.6 /var/hdcd
[INFO] SYSMONITOR(2150,log-daemon):2024-04-26-16:22:07.741.576 [sys_memory_monitor.c:225]
[tid:2168] 2211 284m 0.6 /var/hdcd
[INFO] SYSMONITOR(2150,log-daemon):2024-04-26-17:17:33.503.564 [sys_memory_monitor.c:251]
[tid:2168] memory usage stat: minUsage= 2.3%, maxUsage=93.7%, avgUsage= 2.6%, alarmNum=1,
resumeNum=1, duration=10000ms
```

-  查看CPU占用率

cpu usage alarm：某个cpu占用率超过阈值上限（90%）时，会将Device上所有 cpu的占用率都打印出来。

cpu usage stat：一个周期（一小时）结束时，如果周期内有告警事件，打印该周期的统计结果。

```
[INFO] SYSMONITOR(4722,log-daemon):2025-07-07-21:45:48.906.045 [sys_cpu_monitor.c:216]
[tid:4739] cpu usage alarm, total: 17.6%, cpu0: 100.0%, cpu1:  5.6%, cpu2: 13.4%, cpu3: 17.6%,
cpu4:  1.0%, cpu5:  0.7%, cpu6:  0.7%, cpu7:  0.7%
[INFO] SYSMONITOR(4722,log-daemon):2025-07-07-21:45:49.049.508 [sys_cpu_monitor.c:199]
[tid:4739]   PID  PPID USER     STAT   VSZ %VSZ CPU %CPU COMMAND
[INFO] SYSMONITOR(4722,log-daemon):2025-07-07-21:45:49.049.543 [sys_cpu_monitor.c:199]
[tid:4739]   492     2 root     RW       0  0.0   0  9.3 [kcompactd32]
[INFO] SYSMONITOR(4722,log-daemon):2025-07-07-21:45:49.049.551 [sys_cpu_monitor.c:199]
[tid:4739]  7623  4989 HwHiAiUs S<   14.0t22939.3   0  3.4 aicpu_scheduler --deviceId=0 --
pid=2547436 --pidSign=000000000000000000000000000000000000000000000000 --profilingMode=0
--vfId=0 --logLevelInPid=103 --ccecpuLogLevel= --aicpuLogLevel= --deviceMode=0 --
aicpuSchedMode=0 --groupNameList= --groupNameNum=0 --hostProcName=
[INFO] SYSMONITOR(4722,log-daemon):2025-07-07-21:45:49.049.557 [sys_cpu_monitor.c:199]
[tid:4739]  7645  4989 HwHiAiUs S<    553m  0.8   0  2.3 hccp_service.bin --deviceId=0 --pid=2547436
--pidSign=000000000000000000000000000000000000000000000000 --logLevelInPid=103 --
hdcType=18
[INFO] SYSMONITOR(4722,log-daemon):2025-07-07-21:45:49.049.562 [sys_cpu_monitor.c:199]
[tid:4739] 30582 30581 HwHiAiUs R    11632  0.0   0  1.1 top -bn1
[INFO] SYSMONITOR(4722,log-daemon):2025-07-07-21:45:49.049.567 [sys_cpu_monitor.c:199]
[tid:4739]  4989  4659 HwHiAiUs S<   2196m  3.4   0  0.0 /var/tsdaemon
[INFO] SYSMONITOR(4722,log-daemon):2025-07-07-21:45:49.049.572 [sys_cpu_monitor.c:199]
[tid:4739]  4726  4659 HwDmUser S<   1675m  2.6   0  0.0 /var/dmp_daemon -I -U 8087
[INFO] SYSMONITOR(4722,log-daemon):2025-07-07-21:45:49.049.577 [sys_cpu_monitor.c:199]
[tid:4739]  4667  4659 HwHiAiUs S    1541m  2.4   0  0.0 /var/slogd -n
[INFO] SYSMONITOR(4722,log-daemon):2025-07-07-21:45:49.049.582 [sys_cpu_monitor.c:199]
[tid:4739]  4926  4659 HwHiAiUs S<   1261m  1.9   0  0.0 /var/hdcd 3
[INFO] SYSMONITOR(4722,log-daemon):2025-07-07-21:45:49.049.587 [sys_cpu_monitor.c:199]
[tid:4739]  4659     1 root     S     884m  1.3   0  0.0 /usr/bin/mdc/base-plat/process-manager/process-
manager /etc/mdc/base-plat/process-manager/startup_procmgr.yaml
[INFO] SYSMONITOR(4722,log-daemon):2025-07-07-21:45:49.049.591 [sys_cpu_monitor.c:199]
[tid:4739]  4722  4659 HwHiAiUs S     876m  1.3   0  0.0 /var/log-daemon -n
[INFO] SYSMONITOR(4722,log-daemon):2025-07-07-22:17:17.503.564 [sys_cpu_monitor.c:184]
[tid:4739] cpu usage stat: minUsage= 1.8%, maxUsage=100%, avgUsage= 3.6%, alarmNum=1,
resumeNum=1, duration=10000ms
```

-  查看文件句柄数

fd usage alarm：出现了文件句柄使用率超过阈值上限（90%）的告警。

fd usage stat： 一个周期（一小时）结束时，如果周期内有告警事件，打印该周期的统计结果。

```
[INFO] SYSMONITOR(2170,log-daemon):2024-05-15-03:17:43.820.774 [sys_fd_monitor.c:156]
[tid:2187] fd total: 4454775, used: 4445866, fd usage alarm: 99.8%
[INFO] SYSMONITOR(2170,log-daemon):2024-05-15-03:17:43.820.865 [sys_fd_monitor.c:126]
[tid:2187] sysmonitor fd process top three
[INFO] SYSMONITOR(2170,log-daemon):2024-05-15-03:17:43.933.536 [sys_fd_monitor.c:147]
[tid:2187] pid: 12170 , fd used: 4445532
[INFO] SYSMONITOR(2170,log-daemon):2024-05-15-03:17:43.933.641 [sys_fd_monitor.c:147]
[tid:2187] pid: 2271 , fd used: 28
[INFO] SYSMONITOR(2170,log-daemon):2024-05-15-03:17:43.933.650 [sys_fd_monitor.c:147]
[tid:2187] pid: 2116 , fd used: 26
[INFO] SYSMONITOR(2170,log-daemon):2024-05-15-03:27:43.856.787 [INFO] SYSMONITOR(2170,log-
daemon):2024-05-15-03:27:43.856.787 [sys_fd_monitor.c:162][tid:2187] fd usage stat: minUsage=
0.0%, maxUsage= 99.8%, avgUsage= 87.3%, alarmNum=1, resumeNum=1, duration=80000ms
```

-  查看僵尸进程数

zombie process count alarm：出现了僵尸进程数超过阈值上限（5）的告警。

zombie process count stat：一个周期（一小时）结束时，如果周期内有告警事件，打印该周期的统计结果。

```
[INFO] SYSMONITOR(2166,log-daemon):2024-05-15-00:01:24.019.292 [sys_zp_monitor.c:119]
[tid:2195] zombie process count alarm: 98
[INFO] SYSMONITOR(2166,log-daemon):2024-05-15-00:01:24.019.356 [sys_zp_monitor.c:134]
[tid:2195] zombie process count stat: minCount=0, maxCount=98, avgCount=98, alarmNum=1,
resumeNum=0, duration=120000ms
```

----结束

---

## 4.3 通过Device日志确认Host进程的拉起与结束时间

4.3 通过Device 日志确认Host 进程的拉起与结束时间

问题定位时往往需要先初步定界到问题发生的大致时间点，再根据出错时间的详细日志继续定位。这时，可以通过查找Device日志的ringbuffer关键字，来判断业务进程的拉起与结束时间，定界到问题发生的时间点。

Ringbuffer是上报error信息的一片共享内存，任务拉起时会进行create ringbuffer操作，任务结束时会进行delete ringbuffer操作，所以可以通过ringbuffer日志确认任务的拉起和结束时间，详细操作如下：

Ascend EP 形态

步骤1 登录Host侧服务器。

步骤2 通过msnpureport工具导出Device侧系统类日志和其他维测信息。

在某个有读、写、执行权限的目录（如“/var/log/npu/report”，下文以此路径为例）下执行msnpureport工具。

msnpureport工具命令示例如下： msnpureport -f

步骤3 在导出的Device侧非Control CPU上的系统类日志根目录下，查询进程创建与销毁相关

的日志。

例如，在/var/log/npu/report/*/slog/device-os-0/[run|debug]/device-0目录下查询 device-0上进程拉起与结束的日志信息，*表示该日志文件创建时的时间戳，命令示例如下：

grep -rn ringbuffer

日志片段举例如下：

```
device-0_20231201062601524.log:23102:[EVENT] TSCH(-1,null):2023-12-02-14:29:25.780.720 17641
(dieid:0,cpuid:0) ringbuffer.c:177 delete_ringbuffer: pid=3299758, vf_id=0
device-0_20231201062601524.log:23103:[EVENT] TSCH(-1,null):2023-12-02-14:29:25.780.756 17642
(dieid:0,cpuid:0) ringbuffer.c:134 create_ringbuffer: pid=3299758, vf_id=0, buffer_len=10, runtime ver=2,
offset=276096, ringbuffer_addr=0x1f7dc00000.
device-0_20231201062601524.log:23104:[EVENT] TSCH(-1,null):2023-12-02-14:29:25.780.774 17643
(dieid:0,cpuid:0) ringbuffer.c:163 create_ringbuffer: last_Id=21, vf_id=0, pid=3299758
device-0_20231204114303693.log:23503:[EVENT] TSCH(-1,null):2023-12-04-11:44:15.752.017 47266
(dieid:0,cpuid:0) ringbuffer.c:177 delete_ringbuffer: pid=3299758, vf_id=0
```

如上图所示：

-  日志中“create_ringbuffer”关键字表示进程拉起，因此上图中device-0上ID为 “3299758”的进程创建时间为“2023-12-02-14:29:25”。

为了避免重复创建，每一次创建ringbuffer前都会进行ringbuffer删除操作，所以创建的日志包括“delete_ringbuffer”和“create_ringbuffer”。

日志中，若对于同一个进程，有多个“create_ringbuffer”，则其中包含 ringbuffer_addr关键字的日志时间表示该进程的拉起时间。

-  日志中“delete_ringbuffer”关键字表示进程结束，因此上图中device-0上ID为 “3299758”的进程销毁时间为“2023-12-04-11:44:15”。

日志中，若对于同一个进程，有多个“delete_ringbuffer”，则最后一次 “delete_ringbuffer”的日志时间表示该进程的结束时间。

----结束

Ascend RC 形态

步骤1 登录板端环境。

步骤2 查看Device日志。

例如，在“/var/log/npu/slog/[run|debug]/device-0”目录下查询device-0上进程拉起与结束的日志信息，命令示例如下：

grep -rn ringbuffer

日志举例如下：

```
device-0_20231201062601524.log:23102:[EVENT] TSCH(-1,null):2023-12-02-14:29:25.780.720 17641
(dieid:0,cpuid:0) ringbuffer.c:177 delete_ringbuffer: pid=3299758, vf_id=0
device-0_20231201062601524.log:23103:[EVENT] TSCH(-1,null):2023-12-02-14:29:25.780.756 17642
(dieid:0,cpuid:0) ringbuffer.c:134 create_ringbuffer: pid=3299758, vf_id=0, buffer_len=10, runtime ver=2,
offset=276096, ringbuffer_addr=0x1f7dc00000.
device-0_20231201062601524.log:23104:[EVENT] TSCH(-1,null):2023-12-02-14:29:25.780.774 17643
(dieid:0,cpuid:0) ringbuffer.c:163 create_ringbuffer: last_Id=21, vf_id=0, pid=3299758
device-0_20231204114303693.log:23503:[EVENT] TSCH(-1,null):2023-12-04-11:44:15.752.017 47266
(dieid:0,cpuid:0) ringbuffer.c:177 delete_ringbuffer: pid=3299758, vf_id=0
```

如上图所示：

-  日志中“create_ringbuffer”关键字表示进程拉起，因此上图中device-0上ID为 “3299758”的进程创建时间为“2023-12-02-14:29:25”。

为了避免重复创建，每一次创建ringbuffer前都会进行ringbuffer删除操作，所以创建的日志包括“delete_ringbuffer”和“create_ringbuffer”。

日志中，若对于同一个进程，有多个“create_ringbuffer”，则其中包含 ringbuffer_addr关键字的日志时间表示该进程的拉起时间。

-  日志中“delete_ringbuffer”关键字表示进程结束，因此上图中device-0上ID为 “3299758”的进程销毁时间为“2023-12-04-11:44:15”。

日志中，若对于同一个进程，有多个“delete_ringbuffer”，则最后一次 “delete_ringbuffer”的日志时间表示该进程的结束时间。

----结束

---

## 4.4 如何查看Python、C&C++应用程序的堆栈

4.4 如何查看Python、C&C++应用程序的堆栈

查看Python 应用程序的堆栈

此处以pyspy工具查看Python堆栈信息为例说明。

使用pyspy命令前，需要安装gdb和py-spy。若环境中未安装gdb，可通过包管理（如 apt-get install gdb命令、yum install gdb命令）进行安装，详细安装步骤及使用方法请参见GDB官方文档；若环境中未安装py-spy，可使用pip3 install py-spy命令安装（若安装时提示pip版本低，例如You are using pip version 19.2.3, however version
24.0 is available，这时可按照提示使用pip3 install --upgrade pip命令升级pip即可）。

```
# 将指定进程的堆栈信息导出到指定文件中，pid表示卡住的用户进程ID，pyspy.log表示存放堆栈信息的文件，请
根据实际情况替换
py-spy dump -p pid > pyspy.log
```

堆栈信息示例如下（xxxx表示目录名称、trainApp表示训练程序，由实际业务情况决定，此处仅为示例）：

```
1 Process 16203: /train/xxxx/xxxx/xxxx/python3.8 -u -m trainApp --config-dir
2 Python  v3.8.19 (/train/xxxx/xxxx/xxxx/python3.8)
3
4 Thread 0xFFFF9CF35B50 (active): "MainThread"
5    poll (multiprocessing/popen_fork.py:27)
6    wait (multiprocessing/popen_fork.py:47)
7    join (multiprocessing/process.py:149)
8    _terminate_pool (multiprocessing/pool.py:729)
9    __call__ (multiprocessing/util.py:224)
10   _scale_down_hw (datasets/datasets.py:96)
11   __init__ (datasets/datasets.py:73)
......
```

查看C/C++应用程序的堆栈

通过gdb命令观察卡住进程的调用栈信息，若环境中未安装gdb，则需要安装gdb，可通过包管理（如apt-get install gdb、yum install gdb）进行安装，详细安装步骤及使用方法请参见GDB官方文档。
\# 先执行gdb命令,pid表示卡住的用户进程ID，请根据实际情况替换 gdb -p pid
\# 再查看调用栈 (gdb)bt

堆栈信息示例如下：

```
#0 0x0000ffffa9b2b268 in do_futex_wait.constprop () from /lib/aarch64-linux-gnu/libpthread.so.0
#1 0x0000ffffa9b2b39c in   new_sem_waut_slow.constprop.0 () from /lib/aarch64-linux-gnu/libpthread.so.0
#2 0x0000ffffa9e96eb8 in PyThread_acquire_lock_timed () from /usr/local/lib/libpython3.8.so.1.0
#3 0x0000ffffa9e865a8 in _PyThreadState_DeleteExcept () from /usr/local/lib/libpython3.8.so.1.0
#4 0x0000ffffa9eb94ac in _PyOS_AfterFork_Child () from /usr/local/lib/libpython3.8.so.1.0
#5 0x0000ffffa9eb9638 in ?? () from /usr/local/lib/libpython3.8.so.1.0
......
```

---

## 5.1 案例集说明

5.1 案例集说明

本章收集了推理、训练、算子执行等场景下的典型或高频问题，并针对这些问题给出现象描述、定位思路以及解决方法。

由于软件在持续优化中，新旧版本之间的日志信息可能存在差异，本章中各案例的日志片段举例仅供参考。

更多案例请参见故障案例库。

---

## 5.2 运行时资源异常问题

5.2 运行时资源异常问题

5.2.1 内存未释放导致内存泄漏

问题现象描述

测试用例长稳运行时，出现内存泄漏的现象，内存占用持续上升。如图5-1所示。

图5-1 内存占用持续上升

可能原因

分析上述信息，可能存在以下故障原因：

系统存在只申请内存不释放内存的问题，正常情况下，内存申请与释放必须成对出现。

处理步骤

针对分析的故障可能原因，可以参考下面步骤处理：

排查所有的内存申请和释放的地方，保证申请与释放一一对应。例如aclrtMalloc与 aclrtFree，aclrtMallocHost与aclrtFreeHost、aclrtCreateStream与 aclrtDestroyStream等。

5.2.2 Event 数量超过上限导致aclrtRecordEvent 接口返回失败

问题现象描述

调用aclrtRecordEvent接口在Stream中记录一个Event时，日志中的报错如下，红框中是关键日志信息，提示Event申请失败。由于软件版本在持续优化中，新旧版本的日志不同，如下所示：

```
●
新版本日志示例如下：
275:[INFO] ASCENDCL(234708,acltest_host):2024-07-17-23:57:52.402.011
[acl_event_testcase.cpp:173]234708 acl_event_testcase.cpp:173 ACL_EVENT_0213:create events, the
latest event can be created, but eventRecord failed, return ACL_ERROR_RT_DRV_INTERNAL_ERROR !
69718:[ERROR] RUNTIME(234708,acltest_host):2024-07-18-00:06:16.739.666 [event.cc:378]234708
Record:report error module_type=0, module_name=EE9999
69719:[ERROR] RUNTIME(234708,acltest_host):2024-07-18-00:06:16.739.680 [event.cc:378]234708
Record:Event id alloc error, deviceId=0, tsId=0, retCode=0x7020019!
70241:[ERROR] RUNTIME(234708,acltest_host):2024-07-18-00:06:16.749.305 [stream.cc:1751]234708
ReleaseTimeline:report error module_type=0, module_name=EE9999
70242:[ERROR] RUNTIME(234708,acltest_host):2024-07-18-00:06:16.749.307 [stream.cc:1751]234708
ReleaseTimeline:Release timeline failed, base=0 is invalid, valid value=0x10a8c0
70244:[ERROR] RUNTIME(234708,acltest_host):2024-07-18-00:06:16.749.322 [api_error.cc:888]234708
EventRecord:Record event failed.
70245:[ERROR] RUNTIME(234708,acltest_host):2024-07-18-00:06:16.749.330 [api_c.cc:716]234708
rtEventRecord:ErrCode=207007, desc=[driver error:no event resource], InnerCode=0x7020019
70246:[ERROR] RUNTIME(234708,acltest_host):2024-07-18-00:06:16.749.332
[error_message_manage.cc:53]234708 FuncErrorReason:report error module_type=3,
module_name=EE8888
70247:[ERROR] RUNTIME(234708,acltest_host):2024-07-18-00:06:16.749.335
[error_message_manage.cc:53]234708 FuncErrorReason:rtEventRecord execute failed, reason=[driver
error:no event resource]
70249:[ERROR] ASCENDCL(234708,acltest_host):2024-07-18-00:06:16.749.348 [event.cpp:101]234708
aclrtRecordEvent: record event failed, runtime result = 207007
```

-  旧版本日志示例如下：

可能原因

分析上述日志信息，可能存在以下故障原因：Event ID的数量超过上限。

处理步骤

多Stream之间同步等待的场景下，Event ID的资源是可以复用的，复用Event ID的流程是：在调用aclrtRecordEvent接口+aclrtStreamWaitEvent接口后，若指定的Event已完成，则需要及时调用aclrtResetEvent接口释放Event资源。

需要用户按照复用Event ID的流程优化代码逻辑。

5.2.3 进程异常退出后重新执行任务失败

问题现象描述

进程异常退出时，包括强行终止任务（如ctrl + c或者kill命令终止进程）的场景，然后重新启动任务失败。

可能原因

进程异常退出时，只能依赖系统检测到程序退出后才进行资源释放，释放资源最长需要一分钟的执行时间。如果在未执行完资源释放前执行新的任务，可能导致新执行的任务失败。

处理步骤

进程异常退出后需要等待一分钟，才能保证下一次重新执行任务成功。

5.2.4 进程异常，下一次执行任务报错“unbind model stream failed”

问题现象描述

用户捕获异常退出信号，并在信号处理函数中释放已申请资源，下一次执行时会报执行失败。此时查看日志，会发现unbind model stream failed报错。

```
device-0_20200904215108557.log:482494:[ERROR] TSCH(-1,null):2020-09-04-21:51:13.452.762 63696
(cpuid:0) task_scheduler_engine.c:707 proc_model_stream_unbind: unbind model stream failed, stream is
running. stream->model_id=512, model_id=512, task.sq_id=514, task.task_id=3
```

可能原因

进程异常时，Host侧内核态驱动会自动检测并发起对应进程Device侧资源释放的流程，不需要用户捕获进程异常的信号并主动完成清理。若用户主动释放，会影响到系统的资源释放流程。

处理步骤

用户无需关注进程异常退出信号，不要对异常退出信号做处理。

5.2.5 用户进程异常退出后重启进程失败

问题现象描述

用户进程卡住或者用户强制退出进程后，再次重启，重启后发现进程无法正常启动。 类似的日志信息如下：

acl接口的报错信息：aclrtProcessReport failed

aclrtProcessReport failed, ret = 107012

Runtime日志信息：halResourceIdAlloc xxx failed

```
[ERROR] RUNTIME(2086,rtstest_host):2021-06-09-02:14:46.034.380 [npu_driver.cc:285]2086 StreamIdAlloc:
[driver interface] halResourceIdAlloc streamid failed: device_id=0, tsId=0, drvRetCode=48!
[ERROR] RUNTIME(2086,rtstest_host):2021-06-09-02:14:46.034.401 [stream.cc:448]2086 Setup:Failed to
alloc stream id, retCode=0x702001a.
[ERROR] RUNTIME(2086,rtstest_host):2021-06-09-02:14:46.034.416 [context.cc:1251]2086
StreamCreate:Setup stream failed, retCode=0x702001a.
[ERROR] RUNTIME(2086,rtstest_host):2021-06-09-02:14:46.034.440 [logger.cc:211]2086
StreamCreate:Create stream failed, priority=7 ,flags=0.
[ERROR] RUNTIME(2086,rtstest_host):2021-06-09-02:14:46.034.458 [api_c.cc:461]2086
rtStreamCreateWithFlags:ErrCode=207008, desc=[driver error:no stream resource], InnerCode=0x702001a
[ERROR] RUNTIME(2086,rtstest_host):2021-06-09-02:14:46.034.469 [error_message_manage.cc:26]2086
ReportFuncErrorReason:rtStreamCreateWithFlags execute failed, reason=[driver error:no stream resource]
```

可能原因

通过日志分析无法正常重启的原因可能是public taskid、stream id、eventid等资源申请不到引起的：

-  资源已经被其他进程占用完。

-  上一个进程退出时还未完全释放完资源。

处理步骤

针对上述可能原因，可以按以下方式处理：

-  等待一分钟后再重新启动进程，保证上一个进程资源释放完成。

-  停止其他进程或者等其他进程执行完成后再启动进程。

-  如果通过上述方式处理后仍然申请失败，建议检查是否超过了可用的资源上限， 如果未超上限，则需要重启环境强行释放资源、恢复环境。

5.2.6 AI 应用进程未退出，导致休眠唤醒失败

问题现象描述

休眠失败。

查看应用类日志，系统内部的任务分发模块hwts正处于busy状态，检查发现不满足休眠条件，日志片段示例如下：

```
[ERROR] TSCH(-1,null):2023-01-01-02:53:45.850.781 1 (dieid:0,cpuid:0) device_management_plat.c:563
suspend_ack: suspend pre check fail, hwts is busy
[EVENT] TSCH(-1,null):2023-01-01-02:53:45.850.803 2 (dieid:0,cpuid:0) device_management.c:411
process_low_power_cmd: ts suspend ack ret=1.
```

原因分析

根据休眠唤醒的流程，休眠前AI应用进程必须先退出，相关硬件资源处于idle态，才允许休眠。不满足休眠条件，会有相关报错，本案例中因为AI应用进程未退出，在休眠唤醒时检测到hwts处于busy状态，因此休眠失败。

解决办法

用户需要确保AI应用进程已经运行结束或者优雅退出，推荐使用kill -2 PID退出相关进程，PID需替换为实际进程ID。

5.2.7 内存申请失败，出现OOM

问题现象描述

内存申请失败，Host侧日志提示EL9999返回码，有如下打印信息：

```
[ERROR] DRV(2936187,python3):2022-04-21-14:19:39.429.481 [curpid: 2936187, 2969960][drv][devmm]
[devmm_alloc_managed 182]<errno:12, 6> Heap_alloc_managed out of memory. (temp_ptr=0x1;
bytesize=8592031776)
[ERROR] RUNTIME(2936187,python3):2022-04-21-14:19:39.429.491 [npu_driver.cc:780]2969960
DevMemAllocHugePageManaged:report error module_type=1, module_name=EL9999
[ERROR] RUNTIME(2936187,python3):2022-04-21-14:19:39.429.495 [npu_driver.cc:780]2969960
DevMemAllocHugePageManaged:[driver interface] halMemAlloc failed: device_id=1, size=8592031776,
type=0, env_type=3, drvRetCode=6!
```

可能原因

根据日志信息分析，判断为内存申请失败。可能原因：

1. 网络并行运行，导致内存不足。

2. 网络运行需要内存过大，导致内存申请失败。

处理步骤

步骤1 查看运行网络时是否存在并行情况。

步骤2 查询网络运行需要内存大小或者减少batchsize，查看网络是否可以正常运行。

----结束

5.2.8 异步拷贝调用查询接口报错

问题现象描述

通过event实现H2D或D2H异步拷贝任务的同步等待时，在调用aclrtQueryEventStatus 确认任务完成后，先调用aclrtFreeHost释放Host内存再调用aclrtDestroyEvent接口， 可能会有如下报错信息打印：

```
[Event] DRV(78295,python):2023-01-10-11:21:48.757.930 [ascend] [curpid: 78295, 78295][drv][common]
[share_log_read 544][ascend] [ERROR] [devmm] <python:3960,3960> Set free error. (ref_lock=1; ref_free=0;
ref_count=3)
[ascend] [ERROR] [devmm] <python:3960,3960> Oper address failed. (va=0x120043200000;
ref_flag=0x108; ref_lock=0; ref_free=0; ref_count=3; convert=1; async=0)
[ascend] [ERROR] [devmm] <python:3960,3960> Vaddress can not oper. (cmd=Ox42204d04; cmd_id=Ox4;
ret=-22)
[ERROR] DRV(78295,python):2023-01-10-11:21:48,757,946 [ascend][curpid: 78295, 78295][drv][devmm]
[devmm_ioctl_free_pages 138]<errno:26, 17> Ioctl device error. (ret=17)
[ERROR] DRV(78295,python):2023-01-10-11:21:48,757,951 [ascend][curpid: 78295, 78295][drv][devmm]
[devmm_virt_heap_free_pages 294]<errno:26, 17> Devmm_iotcl_free failed. (ptr=0x120043200000;
heap_type=4025417729)
[ERROR] DRV(78295,python):2023-01-10-11:21:48,757,956 [ascend][curpid: 78295, 78295][drv][devmm]
[devmm_free_phymem_heap_oper 323]<errno:26, 17> Heap ops failed. (ret=17; va=0x120043200000)
[ERROR] DRV(78295,python):2023-01-10-11:21:48,757,962 [ascend][curpid: 78295, 78295][drv][devmm]
[devmm_free_nocache_mem_process 992]<errno:26, 17> Free error. (va=Ox120043200000; size=123731968;
total=123731968; ret=17)
[ERROR] DRV(78295,python):2023-01-10-11:21:48,757,970 [ascend][curpid: 78295, 78295][drv][devmm]
[devmm_free_to_normal_heap 704]<errno:26, 17> Virt_heap_free_mem failed. (ret=17;
va=Ox120043200000)
[ERROR] RUNTIME(78295,python):2023-01-10-11:21:48.758.013 [npu_driver.cc:1531]78295 HostMemFree:
[FINAL][FINAL]report error module_type=1, module_name=EL9999
[ERROR] RUNTIME(78295,python):2023-01-10-11:21:48.758.021 [npu_driver.cc:1531]78295 HostMemFree:
[FINAL][FINAL] [drv api] halMemFree failed: drvRetCode=17!
[ERROR] RUNTIME(78295,python):2023-01-10-11:21:48.758.073 [logger.cc:388]78295 HostFree:[FINAL]
[FINAL]Free host memory failed.
[ERROR] RUNTIME(78295,python):2023-01-10-11:21:48.758.097 [api_c.cc:1077]78295 rtFreeHost:[FINAL]
[FINAL]ErrCode=507899, desc=[driver error:internal error], InnerCode=0x7020022
[ERROR] RUNTIME(78295,python):2023-01-10-11:21:48.758.102 [error_message_manage.cc:49]78295
FuncErrorReason:[FINAL][FINAL]report error module_type=3, module_name=EE8888
[ERROR] RUNTIME(78295,python):2023-01-10-11:21:48.758.110 [error_message_manage.cc:49]78295
FuncErrorReason:[FINAL][FINAL]rtFreeHost execute failed, reason=[driver error:internal error]
[ERROR] ASCENDCL(78295,python):2023-01-10-11:21:48.758.133 [memory.cpp:242]78295 aclrtFreeHost:
[FINAL][FINAL]free host memory failed, runtime result = 507899
```

可能原因

报错是因为使用了异步拷贝任务之后下发了一个event record任务，期望使用 aclrtQueryEventStatus查询到event record任务是否完成，从而判断异步拷贝任务是否完成，而后释放内存调用aclrtFreeHost。

实际上aclrtQueryEventStatus查询到的是Device执行完任务，并未透传到Host侧，所以此时释放内存，未先销毁Event会有时序问题导致报错。

处理步骤

处理该问题可以参考以下方案：

方案一：使用aclrtSynchronizeStream接口判断任务是否执行完成。

方案二：使用aclrtQueryEventStatus接口时，先调用aclrtDestroyEvent接口，再调用 aclrtFreeHost接口，保证无时序问题。

5.2.9 低版本内核使用asan 导致算子执行失败

问题现象描述

执行算子时，算子输入数据正确，但输出数据异常，全为0，Host侧plog日志中的报错示例如下：

```
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.036.721 [stars_engine.cc:1321]2082291
ProcLogicCqReport:[INIT][DEFAULT]Task run failed, device_id=0, stream_id=2, task_id=1, sqe_type=0(ffts),
errType=0x1(task exception), sqSwStatus=0
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.049.079 [device_error_proc.cc:1218]2082291
ProcessStarsCoreErrorInfo:[INIT][DEFAULT]report error module_type=5, module_name=EZ9999
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.049.115 [device_error_proc.cc:1218]2082291
ProcessStarsCoreErrorInfo:[INIT][DEFAULT]The error from device(chipId:3, dieId:0), serial number is 20,
there is an aivec error exception, core id is 4, error code = 0, dump info: pc start: 0x12c0c001406c, current:
0x12c0c00140fc, vec error info: 0x600ed4063d, mte error info: 0x8d0600008c, ifu error info:
0x70f016e068500, ccu error info: 0x28000037, cube error info: 0, biu error info: 0, aic error mask:
0x6500020bd00028c, para base: 0x12c0803e5000.
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.049.300 [device_error_proc.cc:1230]2082291
ProcessStarsCoreErrorInfo:[INIT][DEFAULT]report error module_type=5, module_name=EZ9999
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.049.321 [device_error_proc.cc:1230]2082291
ProcessStarsCoreErrorInfo:[INIT][DEFAULT]The extend info: errcode:(0, 0x200000000000000, 0) errorStr: The
MPU address access is invalid. fixp_error0 info: 0x600008c, fixp_error1 info: 0x8d fsmId:1, tslot:3, thread:0,
ctxid:0, blk:0, sublk:0, subErrType:4.
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.049.519 [stream.cc:3084]2082291
EnterFailureAbort:[INIT][DEFAULT]stream_id=2 enter failure abort.
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.049.558 [davinic_kernel_task.cc:1321]2082291
SetStarsResultForDavinciTask:[INIT][DEFAULT]AIV Kernel happen error, retCode=0x31.
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.050.340 [davinic_kernel_task.cc:1219]2082291
PreCheckTaskErr:[INIT][DEFAULT]report error module_type=5, module_name=EZ9999
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.050.365 [davinic_kernel_task.cc:1219]2082291
PreCheckTaskErr:[INIT][DEFAULT]Kernel task happen error, retCode=0x31, [vector core exception].
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.050.474 [stream.cc:1079]2082291 GetError:
[INIT][DEFAULT]Stream Synchronize failed, stream_id=2, retCode=0x31, [vector core exception].
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.050.496 [stream.cc:1082]2082291 GetError:
[INIT][DEFAULT]report error module_type=5, module_name=EZ9999
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.050.517 [stream.cc:1082]2082291 GetError:
[INIT][DEFAULT]AIV Kernel happen error, retCode=0x31.
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.050.941 [davinic_kernel_task.cc:1143]2082291
PrintErrorInfoForDavinciTask:[INIT][DEFAULT]Aicore kernel execute failed, device_id=0, stream_id=2,
report_stream_id=2, task_id=1, flip_num=0, fault
kernel_name=Add_ee98c6628030785f610b924ab1557b31_high_performance_210000000, fault kernel info
ext=none, program id=0, hash=3838710036602041089.
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.051.013
[davinic_kernel_task.cc:1082]2082291 GetArgsInfo:[INIT][DEFAULT][AIC_INFO] args(0 to 9) after
execute:0, 0, 0, 0, 0, 0, 0, 0, 0,
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.051.046 [davinic_kernel_task.cc:1085]2082291
GetArgsInfo:[INIT][DEFAULT]tilingKey = 210000000, print 1 Times totalLen=(9*8)Bytes, argsSize=72,
blockDim=1
[ERROR] RUNTIME(2082291,python3):2024-07-04-14:14:25.051.088 [davinic_kernel_task.cc:1147]2082291
PrintErrorInfoForDavinciTask:[INIT][DEFAULT][AIC_INFO] after execute:args print end
```

可能原因

用户程序编译选项中启动了地址消毒（-lasan），但低版本内核（5.10以下版本，不含 5.10）不支持使用asan工具，导致执行算子时拷贝输出数据异常。

可使用uname -r命令查看内核版本。

处理步骤

-  解决方法1：升级内核版本到5.10或更高版本。

-  解决方法2：在用户程序编译选项中去掉地址消毒（-lasan）。

5.2.10 析构函数中调用去初始化接口aclFinalize 导致应用进程 coredump

问题现象描述

应用程序运行过程中出现core dump，应用程序异常终止。

原因分析

1. 生成coredump文件。

– 物理机场景，执行ulimit -c unlimited命令，表示在程序崩溃时生成 coredump文件：

完成问题定位后，如果不需要生成coredump文件，可执行ulimit -c 0命令。

– Docker场景，在Docker启动命令中增加--ulimit core=-1设置。

2. 运行应用程序，若进程崩溃，即可在当前目录下生成coredump文件。

3. 使用gdb工具调试core文件、打印堆栈信息。

进入gdb模式，调试coredump文件，命令示例如下。其中，main表示产生 coredump文件的可执行程序名称，可根据实际情况修改；coredump文件名需根据实际文件名称修改。

gdb main core*.* 执行命令后，gdb工具会将发生异常的代码、其所在的函数、文件名和所在文件的行数打印到屏幕，堆栈信息的最上面是最底层的调用栈信息，方便定位问题。堆栈信息举例如下：

```
Thread 1 "main" received signal SIGSEGV, Segmentation fault.
0x0000ffffa70747c8 in ge::PluginManager::~PluginManager() () from ******/lib64/libge_common.so
(gdb) bt
#0 0x0000ffffa70747c8 in ge::PluginManager::~PluginManager() () from ******/lib64/libge_common.so
#1 0x0000ffffa707c900 in ge::RuntimePluginLoader::Finalize() () from ******/lib64/libge_common.so
#2 0x0000ffffa29485d0 in ge::GeExecutor::FinalizeEx() () from ******/lib64/libge_executor.so
#3 0x0000ffffb06fabc in aclFinalize() from ******/lib64/libascendcl.so
#4 0x0000ffffbd5a98ec in ResourceManager::~ResourceManager() () from ******/envs/gly/lib/
pythons3.7/site-packages/mindspore/_c_dataengine.cpython-37m-aarch64-linux-gnu.so
#5 0x0000ffffbd5a9f80 in std::Sp_counted_ptr<ResourceManager*,
(__gnu_cxx::Lock_policy)2>::_M_dispose() () from ******/envs/gly/lib/pythons3.7/site-packages/
mindspore/_c_dataengine.cpython-37m-aarch64-linux-gnu.so
#6 0x0000ffffbd5a97f0 in std::shared_ptr<ResourceManager>::~shared_ptr() () from ******/envs/gly/lib/
pythons3.7/site-packages/mindspore/_c_dataengine.cpython-37m-aarch64-linux-gnu.so
```

注意，调试coredump文件、打印堆栈信息要在出现问题的运行环境中，如果换一套环境，可能导致调试的堆栈信息不准确。

若环境中未安装gdb，则需要安装gdb，可通过包管理（如apt-get install gdb、 yum install gdb）进行安装，详细安装步骤及使用方法请参见GDB官方文档。

4. 分析堆栈信息。

生成coredump文件、检查打印的堆栈信息后，发现应用程序在调用aclFinalize接口后异常退出，因此初步判断可能是aclFinalize接口使用问题。

5. 排查应用程序代码中aclFinalize接口的调用逻辑。

排查代码逻辑，发现该aclFinalize接口在析构函数中被调用，但该接口存在使用约束：不建议在析构函数中调用aclFinalize接口，否则在进程退出时可能由于单例析

构顺序未知而导致进程异常退出的问题。因此判断是由于在析构函数中调用 aclFinalize接口导致应用进程coredump。

处理步骤

优化应用程序的代码逻辑，不能在析构函数中调用aclFinalize接口，下文给出正确、错误的代码示例。

```
●
aclFinalize接口的正确调用示例如下：
int main() {
  // 初始化
  // 此处的..表示相对路径，相对可执行文件所在的目录，例如，编译出来的可执行文件存放在out目录下，
此处的..就表示out目录的上一级目录
  const char *aclConfigPath = "../src/acl.json";
  aclError ret = aclInit(aclConfigPath);
// 业务处理代码
// 去初始化，没有退出main函数，所有资源都可用
  ret = aclFinalize();
  return 0;
}
●
aclFinalize接口的错误调用示例如下，使用单例析构去初始化：
class ResourceManager {
 public:
  ResourceManager() = default;
  // 单例析构
  ~ResourceManager() {
    // 去初始化
    (void) aclFinalize();
  }
  // 单例构造
  static ResourceManager &Instance() {
    static ResourceManager instance;
    return instance;
  }
  aclError Init() {
    // 初始化
    // 此处的..表示相对路径，相对可执行文件所在的目录，例如，编译出来的可执行文件存放在out目录
下，此处的..就表示out目录的上一级目录
    const char *aclConfigPath = "../src/acl.json";
    return aclInit(aclConfigPath);
  }
};
int main() {
  // 初始化
  aclError ret = ResourceManager::Instance().Init();
  // 业务处理代码
  // 没有显式去初始化，最后ResourceManager单例析构时调用aclFinalize
  // 由于单例析构是在main函数退出后才执行，单例析构和进程依赖so的卸载顺序无法控制
  // 会出现aclFinalize访问的一些资源所在so已经被卸载，从而导致进程退出异常
  return 0;
}
●
aclFinalize接口的错误调用示例如下，使用全局变量析构去初始化：
class ResourceManager {
 public:
  ResourceManager() = default;
  // 全局变量析构
  ~ResourceManager() {
    // 去初始化
    (void) aclFinalize();
  }
  aclError Init() {
    // 初始化
    // 此处的..表示相对路径，相对可执行文件所在的目录，例如，编译出来的可执行文件存放在out目录
下，此处的..就表示out目录的上一级目录
const char *aclConfigPath = "../src/acl.json";
    return aclInit(aclConfigPath);
  }
};
// 全局变量构造
ResourceManager g_resource_manager;
int main() {
  // 初始化
  aclError ret = g_resource_manager.Init();
  // 业务处理代码
  // 没有显式去初始化，最后ResourceManager全局变量析构时调用aclFinalize
  // 由于全局变量析构是在main函数退出后才执行，全局变量析构和进程依赖so的卸载顺序无法控制
  // 会出现aclFinalize访问的一些资源所在so已经被卸载，从而导致进程退出异常
  return 0;
}
```

---

## 5.3 模型推理问题

5.3 模型推理问题

5.3.1 使用dump 功能未获取dump 结果

问题现象描述

日志显示正确执行了Dump功能，但在Dump结果路径下没有Dump的结果。日志信息包含了以下关键字：

```
[INFO] ASCENDCL ****** "HandleDumpConfig end in HandleDumpConfig."
[INFO] ASCENDCL ****** "set HandleDumpConfig success in aclInit"
```

可能原因

分析上述日志信息，可能存在以下故障原因：Dump配置的模型名与实际的模型名不匹配。

处理步骤

针对分析的故障可能原因，可以参考下面步骤处理：

检查Dump配置文件acl.json，确保Dump配置文件合法，例如model_name是否配置正确。示例如下：

```
{
    "dump":{
        "dump_list":[
             {
                "model_name":"ResNet-50",
                  "layer":[
                             "conv1conv1_relu"
                          ]
             },
             {
                "model_name":"mxnet-model"
             }
        ],
        "dump_mode":"output",
        "dump_path":"/home/test/output/dump"
    }
}
```

通过ATC命令生成模型的json文件，在json文件中查找“name”字段对应值，查找模型名称和算子名称，模型名称在"graph"字段外、算子名称在"graph"字段内。

5.3.2 动态shape 推理申请内存失败

问题现象描述

模型推理过程中，申请了大小为0的内存，日志报错信息中包含以下关键信息：

```
[INFO] ASCENDCL ****** start to execute aclrtMalloc, size = 0
[ERROR] ASCENDCL ****** malloc size must be greater than zero
```

可能原因

模型为动态shape模型，模型的输出shape中含有-1，所以直接调用 aclmdlGetOutputSizeByIndex接口取到的size为0。

然后申请了大小为0的内存，导致失败。

处理步骤

在aclmdlGetOutputSizeByIndex取到size为0时，用户需要预估一块较大的内存。

5.3.3 注册算子数超过最大规格

问题现象描述

推理过程中，用户load model出现报错。

日志中包含ProgramRegister:Program register failed, program out of xxx和Register binary failed关键信息，日志示例如下：

```
[ERROR] RUNTIME(3093,rtstest_host):2021-06-09-02:30:34.400.124 [runtime.cc:967]3093
ProgramRegister:Program register failed, program out of 40000000
[ERROR] RUNTIME(3093,rtstest_host):2021-06-09-02:30:34.400.155 [logger.cc:23]3093
DevBinaryRegister:Register binary failed.
[ERROR] RUNTIME(3093,rtstest_host):2021-06-09-02:30:34.400.182 [api_c.cc:127]3093
rtDevBinaryRegister:ErrCode=507032, desc=[program register num out of use], InnerCode=0x7090007
[ERROR] RUNTIME(3093,rtstest_host):2021-06-09-02:30:34.400.185 [error_message_manage.cc:26]3093
ReportFuncErrorReason:rtDevBinaryRegister execute failed, reason=[program register num out of use]
```

可能原因

通过日志分析报错的原因可能是一个进程内算子等资源注册超过最大规格。

处理步骤

针对上述可能原因，可以按以下方式处理：

-  分析model，简化模型或者降低动态batch档次。

-  算子数是进程资源，model太大的情况下建议一个进程open一个device。

-  避免同一算子在不同模型中反复注册。

-  注册算子数不超过最大规格。

5.3.4 动态shape 模型用户输入和模型推导结果不匹配

问题现象描述

场景1：模型执行报错，日志信息中包含以下关键信息：

```
[INFO] GE(2284607, ir_build):2021-11-08-19:31:33.920.888 [task_context.cc:257]2284607 AllocateOutput:
To allocate output for node: add2. index = 0, tensor desc = [TensorDescl DataType = 6 , Format = 2 · Shape
= [50, ]
[ERROR] GE(2284607, ir_build):2021-11-08-19:31:33.920.900 [task_context.cc:257]2284607 AllocateOutput:
ErrorNo: 50331649() [LOAD][LOAD][Check][Size] add2(Add) index[0] mem size out of range! Expected
size: 128, but given input size: 2.
```

场景2：单算子场景执行报错，日志信息中包含以下关键信息：

```
[INFO] GE(130191,python):2021-09-27-17:23:17.922.047 [single op.cc:161]131511 ValidateArgs:lnput [1],
aligned_size:96, inputs.length:40, input_sizes_:96
[INFO] GE(130191,python):2021-09-27-17:23:17.922.054 [single op.cc:186]131511 ValidateArgs:Output [0],
aligned_size:3145760, outputs.length:3145728, input_sizes_:18446744073709551615
[ERROR] GE(130191,python):2021-09-27-17:23:17,922.095 [single op.cc:161]131511 ValidateArgs: ErrorNo:
145000(Parameter invalid.) [FINALI][FlNALl][CheCkl][Param.Outputs]Output Size mismatch. index = 0,
model expect  18446744073709551615, but given ....
[ERROR] ASCENDCL(130191,python):2021-09-27-17:23:17,922.213 [op_executor.cpp:68]131511
DoExecteAsync:  [FINALI][FlNALl][Exec][Op]Execute op failed. ge result = 145000
```

可能原因

场景1：

此处为模型执行时，校验用户分配的output_buffer大小和模型经过一层层infershape 后得到的模型输出的output_buffer大小不匹配。

场景2：

此处为单算子场景执行时，校验用户分配的output_buffer大小和单算子编译时 infershape推出的output_size大小不匹配。

解决措施

针对分析的故障可能原因，可以参考下面步骤处理：

针对场景1：

若发生该错误，用户需要检查分配的output_buffer大小是否正确，应该与模型推导的大小保持一致。建议用户分配的output_buffer按照上报的ERROR中提示的大小进行分配。

针对场景2：

若发生该错误，用户需检查分配的output_buffer大小和算子infershape提示的size大小是否一致，建议按照报错提示的大小进行分配。

5.3.5 动态shape 模型输入大小校验失败

问题现象描述

动态shape模型输入大小校验失败，plog日志信息中包含以下关键信息：tensor size mismatches. expected: ..., but given ...

```
17480:[ERROR] GE(187626,python3):2021-10-11-14:39:37:270.942 [execution_engine.cc:450]191154
ValidInputTensor:ErrorNo: 1343225860(Internal errors) [EXEC][EXEC][Check][Size] for
[PartitionedCall_14(PartitionedCall)] Input[40]:tensor size mismatches.expected: 768032, but given 32.
```

可能原因

动态shape场景每个node都会在执行时对shape进行推导，该故障现象可能为算子的 shape校验不合法。

解决措施

针对分析的故障可能原因，应根据模型中的连接关系，对shape的来源进行排查，找出不合理的shape推导。

开启DEBUG级别的日志，再次运行应用后，可搜索执行plog日志查看关键词：

"before_infershape when running"：显示算子shape推导前的输入、输出shape等信息。

"after_infershape when running"：显示算子shape推导后的输入、输出shape等信息。

从报错节点的输入、输出shape开始进行排查， 检查当前节点shape推导结果是否正确 （即判定根据输入shape推出的输出shape是否符合预期）， 如果是输入shape存在问题，则按照相同方法继续排查输入节点的shape推导。

说明

执行export ASCEND_GLOBAL_LOG_LEVEL=0命令开启DEBUG日志，调试完成后，再执行 export ASCEND_GLOBAL_LOG_LEVEL=3命令将日志级别设置成ERROR，关于日志级别的详细说明请参见《日志参考》。

---

## 5.4 算子执行问题

5.4 算子执行问题

5.4.1 算子插件未注册报错

问题现象

查看日志， 存在报错某个算子类型不支持：

Check op[%s]'s type[%s] failed, it is not supported.

或者

进行模型转换的时候，某个算子类型转换不符合预期，被转换成了frameworkop类型。

可能原因

-  算子插件so未加载成功。

-  算子未注册映射关系，或者未编译到算子的插件so中。

解决方法

步骤1 确认算子插件so是否加载成功。

-  算子插件so加载成功打印类似信息： plugin load ******/opp/built-in/framework/onnx/libops_all_onnx_plugin.so success.

-  加载失败的告警关键信息： dlopen failed, plugin name:%s. Message(%s).

步骤2 如果算子插件so加载成功，则需要继续确认算子注册的映射关系是否编译进加载的插

件so中了。

使用nm命令查看so符号表，如果没有注册，则需要注册该算子插件，可以参考 《TBE&AI CPU算子开发》中的“算子开发过程 > 算子适配”章节内容实现。

说明

nm -D命令可查看so文件符号表。

步骤3 如果算子插件so未加载成功，参考失败告警中Message提示内容处理。

----结束

5.4.2 算子原型未注册报错

问题现象

查看日志， 存在报错某个算子没有原型定义：

op[%s] type[%s] have no ir factory.

或者

IR for op[%s] optype[%s] is not registered.

说明

op[%s] type[%s]中的%s分别表示具体的算子名称和算子类型。

可能原因

-  算子原型so未加载成功。

-  算子未定义注册该类型算子，并编译到算子的原型so中。

解决方法

步骤1 确认算子原型so是否加载成功。

-  算子原型so加载成功打印类似信息： OpsProtoManager plugin load ******/opp/built-in/op_proto/libopsproto.so success.

-  加载失败的告警关键信息： OpsProtoManager dlopen failed, plugin name:%s. Message(%s).

步骤2 如果算子原型so加载成功，需要确认算子原型定义是否编译进加载的so中了。

使用nm查看so符号表，如果没有注册，则需要注册该算子原型，可以参考《TBE&AI CPU算子开发》中的“算子开发过程 > 算子原型定义”章节内容实现。

说明

nm -D命令可查看so文件符号表。

步骤3 如果算子原型so未加载成功，参考失败告警中Message提示内容处理。

----结束

5.4.3 AI Core 算子执行报错

问题现象

Runtime执行报错，在应用程序运行日志中Runtime打印了类似fault kernel_name和 func_name的关键信息。

Ascend EP形态，应用程序运行日志默认在$HOME/ascend/log/[run|debug]/plog路径下，日志文件为plog-pid_*.log。

Ascend RC形态，应用程序运行日志默认在$HOME/ascend/log/[run|debug]/device-app-pid路径下，日志文件为device-app-pid_*.log。

```
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.403.262 [engine.cc:1103]4150867
ReportExceptProc:[EXEC][DEFAULT]Task exception! device_id=0, stream_id=20, task_id=1, type=13,
retCode=0x91, [the model stream execute failed].
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.423 [device_error_proc.cc:495]4150867
PrintCoreErrorInfo:[EXEC][DEFAULT]The error from device(0), serial number is 193, there is an aicore error,
core id is 8, error code = 0x800000, dump info: pc start: 0x800120080047000, current: 0x1200800471cc, vec
error info: 0x7cafc4e, mte error info: 0x3000052, ifu error info: 0xc33f87bd7a80, ccu error info:
0xffd2bbd5005fe9d7, cube error info: 0x84, biu error info: 0, aic error mask: 0x65000200d000288, para base:
0x120080016300, errorStr: The DDR address of the MTE instruction is out of range.
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.443 [device_error_proc.cc:526]4150867
PrintCoreErrorInfo:[EXEC][DEFAULT]report error module_type=5, module_name=EZ9999
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.449 [device_error_proc.cc:526]4150867
PrintCoreErrorInfo:[EXEC][DEFAULT]The extend info from device(0), serial number is 193, there is aicore
error, core id is 8, aicore int: 0x10, aicore error2: 0, axi clamp ctrl: 0, axi clamp state: 0x1717, biu status0:
0x101d14000000000, biu status1: 0x80000201020000, clk gate mask: 0, dbg address: 0, ecc en: 0, mte ccu
ecc 1bit error: 0x2e80000000000000, vector cube ecc 1bit error: 0, run stall: 0x1, dbg data0: 0, dbg data1: 0,
dbg data2: 0, dbg data3: 0, dfx data: 0x8b
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.607 [task.cc:1021]4150867 PrintErrorInfo:
[EXEC][DEFAULT]Aicore kernel execute failed, device_id=0, stream_id=23, report_stream_id=20,
task_id=24, flip_num=0, fault kernel_name=16805736118314619649-1_0_1_Add_35,
func_name=te_add_729e2a87c649f49de98ac1a6fd491b3262ee7db9c1c2d6f4add7d7439aa3d22e_1__kernel0,
 program id=22, hash=3338199064661472585.
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.618 [task.cc:3275]4150867 ReportErrorInfo:
[EXEC][DEFAULT]model execute error, retCode=0x91, [the model stream execute failed].
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.624 [task.cc:3247]4150867 PrintErrorInfo:
[EXEC][DEFAULT]model execute task failed, device_id=0, model stream_id=20, model task_id=1, flip_num=0,
model_id=3, first_task_id=65535
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.714 [stream.cc:929]4150867 GetError:[EXEC]
[DEFAULT]Stream Synchronize failed, stream_id=20, retCode=0x91, [the model stream execute failed].
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.742 [model.cc:581]4150867
SynchronizeExecute:[EXEC][DEFAULT]Fail to synchronize forbidden stream_id=20, retCode=0x7150050!
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.748 [model.cc:605]4150867
GetStreamToSyncExecute:[EXEC][DEFAULT]report error module_type=0, module_name=EE9999
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.753 [model.cc:605]4150867
GetStreamToSyncExecute:[EXEC][DEFAULT]Model synchronize execute failed, model_id=3!
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.774 [logger.cc:856]4150867 ModelExecute:
[EXEC][DEFAULT]Execute model failed.
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.787 [api_c.cc:2063]4150867 rtModelExecute:
[EXEC][DEFAULT]ErrCode=507011, desc=[the model stream execute failed], InnerCode=0x7150050
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.793 [error_message_manage.cc:49]4150867
FuncErrorReason:[EXEC][DEFAULT]report error module_type=3, module_name=EE8888
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.801 [error_message_manage.cc:49]4150867
FuncErrorReason:[EXEC][DEFAULT]rtModelExecute execute failed, reason=[the model stream execute failed]
```

可能原因

从日志报错可知，AI Core算子执行失败，可能算子本身代码问题：数据输入不匹配、 访问越界、计算溢出等异常。

查阅plog日志，根据fault kernel_name和func_name可获取报错算子名称和报错函数名称。

```
[ERROR] RUNTIME(4150867,msame):2022-09-22-09:27:46.404.607 [task.cc:1021]4150867 PrintErrorInfo:
[EXEC][DEFAULT]Aicore kernel execute failed, device_id=0, stream_id=23, report_stream_id=20, task_id=24,
flip_num=0, fault kernel_name=16805736118314619649-1_0_1_Add_35,
func_name=te_add_729e2a87c649f49de98ac1a6fd491b3262ee7db9c1c2d6f4add7d7439aa3d22e_1__kernel0,
 program id=22, hash=3338199064661472585.
```

解决方法

该类型错误，需要联系技术支持定位排查。

可能导致的故障

模型下沉场景下，该问题可能导致acl接口报错Execute model failed，并打印在plog日志中。

```
[ERROR] ASCENDCL(4150867,msame):2022-09-22-09:27:46.404.834 [model.cpp:699]4150867
ModelExecute: [EXEC][DEFAULT][Exec][Model]Execute model failed, ge result[507011], modelId[1]
[ERROR] ASCENDCL(4150867,msame):2022-09-22-09:27:46.404.857 [model.cpp:1547]4150867
aclmdlExecute: [EXEC][DEFAULT][Exec][Model]modelId[1] execute failed, result[507011]
```

非模型下沉场景下，该问题可能导致算子执行失败，acl接口报错get op desc failed， Runtime报错Aicore kernel execute failed，并打印在plog日志中。

```
[ERROR] RUNTIME(2856615,xaclfk):2022-09-15-11:36:47.817.465 [task.cc:1058]2856939 PreCheckTaskErr:
[EXEC][DEFAULT]Kernel task happen error, retCode=0x26, [aicore exception].
[ERROR] RUNTIME(2856615,xaclfk):2022-09-15-11:36:47.817.538 [task.cc:1029]2856939 PrintErrorInfo:
[EXEC][DEFAULT]Aicore kernel execute failed, device_id=0, stream_id=0, report_stream_id=0, task_id=615,
flip_num=0, fault kernel_name=12646006_1663210912148832_-1_0_while/transformer_0/decoder/
layer_0/rnn/rnn/while/Select,
func_name=te_select_7b314df6791292127cb82df985d04ddaf6d069cb31aaccec00e0b8ee2e997f20_1__kernel
0, program id=131, hash=14736095126365135477.
[ERROR] GE(2856615,xaclfk):2022-09-15-11:36:47.818.283 [graph_execute.cc:557]2856939 GetOpDescInfo:
ErrorNo: 4294967295(failed) [EXEC][DEFAULT][Get][OpDescInfo] failed, device_id:0, stream_id:0,
task_id:615.
[ERROR] GE(2856615,xaclfk):2022-09-15-11:36:47.818.308 [ge_executor.cc:1332]2856939 GetOpDescInfo:
ErrorNo: 4294967295(failed) [EXEC][DEFAULT][Get][OpDescInfo] failed, device_id:0, stream_id:0,
task_id:615.
[ERROR] ASCENDCL(2856615,xaclfk):2022-09-15-11:36:47.818.315 [model.cpp:2216]2856939
aclmdlCreateAndGetOpDesc: [EXEC][DEFAULT][Get][OpDescInfo]get op desc failed, ge result[-1],
deviceId[0], streamId[0], taskId[615]
```

5.4.4 AI CPU 算子Kernel 执行报错

问题现象

Runtime执行报错，在应用程序运行日志中Runtime打印了PrintAicpuErrorInfo的错误信息。

Ascend EP形态，应用程序运行日志默认在$HOME/ascend/log/[run|debug]/plog路径下，日志文件为plog-pid_*.log。

Ascend RC形态，应用程序运行日志默认在$HOME/ascend/log/[run|debug]/device-app-pid路径下，日志文件为device-app-pid_*.log。

```
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.791.865 [engine.cc:1103]16282
ReportExceptProc:Task exception! device_id=0, stream_id=7, task_id=2, type=1, retCode=0x2a, [aicpu
exception].
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.793.489 [device_error_proc.cc:669]16282
ProcessAicpuErrorInfo:report error module_type=0, module_name=E39999
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.793.498 [device_error_proc.cc:669]16282
ProcessAicpuErrorInfo:An exception occurred during AICPU execution, stream_id:7, task_id:2, errcode:5,
msg:aicpu execute failed.
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.793.932 [task.cc:1050]16282
PreCheckTaskErr:report error module_type=5, module_name=EZ9999
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.793.941 [task.cc:1050]16282
PreCheckTaskErr:Kernel task happen error, retCode=0x2a, [aicpu exception].
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.793.981 [task.cc:759]16282
PrintAicpuErrorInfo:report error module_type=0, module_name=E39999
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.793.990 [task.cc:759]16282
PrintAicpuErrorInfo:Aicpu kernel execute failed, device_id=0, stream_id=7, task_id=2.
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.116 [task.cc:777]16282
PrintAicpuErrorInfo:Aicpu kernel execute failed, device_id=0, stream_id=7, task_id=2, flip_num=0, fault
so_name=, fault kernel_name=, fault op_name=Unique, extend_info=(info_type:4, info_len:6,
msg_info:Unique).
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.384 [stream.cc:929]16243 GetError:[EXEC]
[DEFAULT]Stream Synchronize failed, stream_id=7, retCode=0x2a, [aicpu exception].
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.407 [stream.cc:932]16243 GetError:[EXEC]
[DEFAULT]report error module_type=0, module_name=E39999
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.419 [stream.cc:932]16243 GetError:[EXEC]
[DEFAULT]Aicpu kernel execute failed, device_id=0, stream_id=7, task_id=2, flip_num=0, fault so_name=,
fault kernel_name=, fault op_name=Unique, extend_info=(info_type:4, info_len:6, msg_info:Unique)
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.482 [logger.cc:305]16243 StreamSynchronize:
[EXEC][DEFAULT]Stream synchronize failed, stream = 0x5643fe3e28d0
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.510 [api_c.cc:661]16243 rtStreamSynchronize:
[EXEC][DEFAULT]ErrCode=507018, desc=[aicpu exception], InnerCode=0x715002a
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.519 [error_message_manage.cc:49]16243
FuncErrorReason:[EXEC][DEFAULT]report error module_type=3, module_name=EE8888
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.532 [error_message_manage.cc:49]16243
FuncErrorReason:[EXEC][DEFAULT]rtStreamSynchronize execute failed, reason=[aicpu exception]
```

可能原因

从日志报错可知，AI CPU算子执行失败，可能算子本身代码问题：数据输入不匹配 （例如数据格式、广播维度等）、访问越界、AI CPU线程挂死、算子执行超时（默认不超过30秒）等问题。

说明

对于广播维度约束：部分基于TensorFlow实现的算子，其连续需要广播的轴和连续不需要广播的轴合并之后的维度要求小于6，否则会执行报错。

举例：

-  若a.shape=(5, 1, 5, 1, 5, 1)，b.shape=(5, 5, 5, 5, 5, 5)，没有需要合并的轴，最后维度为 6，广播报错。

-  若a.shape=(5, 1, 5, 5, 1, 1)，b.shape=(5, 5, 5, 5, 5, 5)，在第2和3维都不需要广播，4和5维都需要广播，分别连续合并，合并后的维度为4，广播成功。

比如通过查阅AI CPU的日志，排查具体报错原因。

Ascend EP形态，日志默认在$HOME/ascend/log/[run|debug]/device-id路径下，日志格式为device-pid_*.log。

Ascend RC形态，日志默认在$HOME/ascend/log/[run|debug]/device-app-pid路径下，日志文件为device-app-pid_*.log。

```
●
样例1：UniqueExt算子输入数据维度不符合要求。
[ERROR] CCECPU(2309,aicpu_scheduler):2022-09-22-11:27:00.733.218 [aicpu_tf_kernel.cc:348]
[tid:2317][TFAdapter] AICPUKernelAndDevice::Run failure, kernel_id=0, op_name=Unique,
op_type=UniqueExt, error=Invalid argument: unique expects a 1D vector.
[ERROR] CCECPU(2309,aicpu_scheduler):2022-09-22-11:27:00.733.242 [tf_adpt_session_mgr.cc:74]
[tid:2317][TFAdapter] [sessionID:0] Failed to Run kernel, kernel_id=0.
[ERROR] CCECPU(2309,aicpu_scheduler):2022-09-22-11:27:00.733.261 [tf_adpt_session_mgr.cc:434]
[tid:2317][TFAdapter] [sessionID:0] Run kernel on session failed.
[ERROR] CCECPU(2309,aicpu_scheduler):2022-09-22-11:27:00.733.277 [tf_adpt_api.cc:85][tid:2317]
[TFAdapter] [sessionID:0] Invoke TFOperateAPI failed.
[ERROR] CCECPU(2309,aicpu_scheduler):2022-09-22-11:27:00.733.296 [ae_kernel_lib_fwk.cc:229]
[TransformKernelErrorCode][tid:2317][AICPU_PROCESSER] Call tf api return failed:5, input param to
tf api:0x124040017004
[ERROR] CCECPU(2309,aicpu_scheduler):2022-09-22-11:27:00.733.366
[aicpusd_event_process.cpp:1325][ExecuteTsKernelTask][tid:2317] Aicpu engine process failed,
result[5].
```

-  样例2：BitwiseXor算子输入数据维度大于6维，不支持广播规则。

已知a.shape=[15,15,8,18,15,7,14]，b.shape=[3,15,1,8,1,1,7,14]，报错原因如下：

a. 根据广播规则，首先a需要向b维度看齐，左侧补1，结果为 a_new.shape[1,15,15,8,18,15,7,14]。

b. 根据TensorFlow广播规则，a_new和b的第4和5维需要广播、第6和7维不需要广播，分别连续合并，合并后的维度为6，广播失败。

```
[ERROR] CCECPU(12226,aicpu_scheduler):2024-09-25-10:56:20.250.270 [aicpu_tf_kernel.cc:363]
[ProcessKernelRunOutput][tid:12236][TFAdapter]AICPUKernelAndDevice::Run failure,
kernel_id=10000, op_name=BitwiseXor, op_type=BitwiseXor, error=UNIMPLEMENTED: Broadcast
between [15,15,8,18,15,7,14] and [3,15,1,8,1,1,7,14] is not supported yet.
[ERROR] CCECPU(12226,aicpu_scheduler):2024-09-25-10:56:20.250.315 [aicpu_tf_kernel_cache.cc:273]
[RunKernel][tid:12236][TFAdapter]Failed to Run kernel, kernel_id=10000.
[ERROR] CCECPU(12226,aicpu_scheduler):2024-09-25-10:56:20.250.324 [tf_adpt_api.cc:86]
[APIInternalImpl][tid:12236][TFAdapter][sessionID:18446744073709551535] Invoke TFOperateAPI
failed.
[ERROR] CCECPU(12226,aicpu_scheduler):2024-09-25-10:56:20.250.334 [ae_kernel_lib_fwk.cc:352]
[TransformKernelErrorCode][tid:12236][AICPU_PROCESSER] Call tf api return failed:5, returncode:5,
input param to tf api:0x12c100340004
[ERROR] CCECPU(12226,aicpu_scheduler):2024-09-25-10:56:20.250.346
[aicpusd_event_process.cpp:1690][PostProcessTsKernelTask][tid:12236] Aicpu engine process failed,
result[5], opName[BitwiseXor].
●
样例3：RealDiv算子执行时间超时。
[ERROR] CCECPU(21711,aicpu_scheduler):2024-05-31-20:14:39.806.495 [aicpusd_monitor.cpp:437]
[HandleTaskTimeout][tid:21724] Send timeout to tsdaemon, tsdaemon will kill aicpu-sd process,
thread index[2], op name[RealDiv], serialNo=279, stream_id=7, task_id=6812,
nowTick:1846897065957, startTick:1845482875742, timeOut:1400000000, tickFreq:50000000.
```

解决方法

根据报错信息检查算子代码是否正确，包括检查输入的数据维度/格式、是否越界、是否超时等。

若仍无法解决， 您可以获取日志后单击Link联系技术支持。

5.4.5 AI CPU 算子维度超过8 维报错

问题现象

GE执行报错，在应用程序运行日志中GE打印了ReportErrMessage的错误信息，且提示“shape dim num should be less than 8”。

Ascend EP形态，应用程序运行日志默认在$HOME/ascend/log/[run|debug]/plog路径下，日志文件为plog-pid_*.log。

Ascend RC形态，应用程序运行日志默认在$HOME/ascend/log/[run|debug]/device-app-pid路径下，日志文件为device-app-pid_*.log。

```
[ERROR] OP(1491846,main):2024-09-27-10:49:20.272.060 [aicpu_ext_info_handle.cpp:290][NNOP]
[UpdateShape][1491965] errno[561000] OpName:[aclnnGatherV2_0_GatherV2AiCPU] shape dim num
should be less than 8, but got [9].
[INFO] GE(1491846,main):2024-09-27-10:49:20.272.133 [error_manager.cc:411]1491965
ReportErrMessage:report error_message, error_code:EZ9999, work_stream_id:149186091965, error_mode:0.
[ERROR] OP(1491846,main):2024-09-27-10:49:20.272.448 [aicpu_ext_info_handle.cpp:290][NNOP]
[UpdateShape][1491965] errno[561000] OpName:[aclnnGatherV2_0_GatherV2AiCPU] shape dim num
should be less than 8, but got [9].
[INFO] GE(1491846,main):2024-09-27-10:49:20.272.473 [error_manager.cc:411]1491965
ReportErrMessage:report error_message, error_code:EZ9999, work_stream_id:149186091965, error_mode:0.
[ERROR] OP(1491846,main):2024-09-27-10:49:20.272.491 [aicpu_ext_info_handle.cpp:101][NNOP]
[AppendExtInfoShape][1491965] errno[561000] OpName:[aclnnGatherV2_0_GatherV2AiCPU] Assert
((UpdateShape(shape, &inputs[index])) == OK) failed
```

可能原因

AI CPU算子输入/输出参数的维度超过最大维度限制（8维）。

解决方法

根据报错信息修改算子参数输入/输出维度，确保不超过8维。

若仍无法解决， 您可以获取日志后单击Link联系技术支持。

5.4.6 AI CPU 算子执行超时报错

问题现象

算子执行过程中，如果遇到下面任意一种报错，均属于算子执行超时报错。

-  现象1

a. 当Runtime执行报错E39999，Host侧plog日志中Runtime打印了 PrintAicpuErrorInfo错误信息，且提示“ErrCode=507018, desc=[aicpu exception]”.

b. 进一步查看AI CPU的Device日志发现提示HandleTaskTimeout错误信息。

该现象与5.4.4 AI CPU算子Kernel执行报错中“可能原因 > 样例3”日志报错信息一样。

-  现象2

当Runtime执行报错，在应用程序日志中Runtime打印了PrintAicpuErrorInfo的错误信息，且提示“ErrCode=507017, desc=[aicpu timeout]”。

Ascend EP形态，应用程序运行日志默认在$HOME/ascend/log/[run|debug]/plog 路径下，日志文件为plog-pid_*.log。

Ascend RC形态，应用程序运行日志默认在$HOME/ascend/log/[run|debug]/device-app-pid路径下，日志文件为device-app-pid_*.log。

```
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.510 [api_c.cc:661]16243
rtStreamSynchronize:[EXEC][DEFAULT]ErrCode=507017, desc=[aicpu timeout],
InnerCode=0x715002a
```

可能原因

-  算子的输入/输出Shape太大导致算子执行缓慢。

-  硬件性能不足导致无法支持大量复杂算子的计算。

解决方法

该类型的错误，可尝试使用aclrtSetOpExecuteTimeOut接口，适当调大算子执行的超时时间。

接口原型定义如下:

aclError aclrtSetOpExecuteTimeOut(uint32_t timeout)      // timeout单位为秒

若仍无法解决， 您可以获取日志后单击Link联系技术支持。

5.4.7 AI CPU 算子输入标量执行报错

问题现象

Host侧Runtime执行报错，在应用程序运行日志中Runtime打印了PrintAicpuErrorInfo 错误信息。

Ascend EP形态，应用程序运行日志默认在$HOME/ascend/log/[run|debug]/plog路径下，日志文件为plog-pid_*.log。

```
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.791.865 [engine.cc:1103]16282
ReportExceptProc:Task exception! device_id=0, stream_id=7, task_id=2, type=1, retCode=0x2a, [aicpu
exception].
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.793.489 [device_error_proc.cc:669]16282
ProcessAicpuErrorInfo:report error module_type=0, module_name=E39999
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.793.498 [device_error_proc.cc:669]16282
ProcessAicpuErrorInfo:An exception occurred during AICPU execution, stream_id:7, task_id:2, errcode:5,
msg:aicpu execute failed.
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.793.932 [task.cc:1050]16282
PreCheckTaskErr:report error module_type=5, module_name=EZ9999
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.793.941 [task.cc:1050]16282
PreCheckTaskErr:Kernel task happen error, retCode=0x2a, [aicpu exception].
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.793.981 [task.cc:759]16282
PrintAicpuErrorInfo:report error module_type=0, module_name=E39999
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.793.990 [task.cc:759]16282
PrintAicpuErrorInfo:Aicpu kernel execute failed, device_id=0, stream_id=7, task_id=2.
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.116 [task.cc:777]16282
PrintAicpuErrorInfo:Aicpu kernel execute failed, device_id=0, stream_id=7, task_id=2, flip_num=0, fault
so_name=, fault kernel_name=, fault op_name=Unique, extend_info=(info_type:4, info_len:6,
msg_info:Unique).
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.384 [stream.cc:929]16243 GetError:[EXEC]
[DEFAULT]Stream Synchronize failed, stream_id=7, retCode=0x2a, [aicpu exception].
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.407 [stream.cc:932]16243 GetError:[EXEC]
[DEFAULT]report error module_type=0, module_name=E39999
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.419 [stream.cc:932]16243 GetError:[EXEC]
[DEFAULT]Aicpu kernel execute failed, device_id=0, stream_id=7, task_id=2, flip_num=0, fault so_name=,
fault kernel_name=, fault op_name=Unique, extend_info=(info_type:4, info_len:6, msg_info:Unique)
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.482 [logger.cc:305]16243 StreamSynchronize:
[EXEC][DEFAULT]Stream synchronize failed, stream = 0x5643fe3e28d0
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.510 [api_c.cc:661]16243 rtStreamSynchronize:
[EXEC][DEFAULT]ErrCode=507018, desc=[aicpu exception], InnerCode=0x715002a
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.519 [error_message_manage.cc:49]16243
FuncErrorReason:[EXEC][DEFAULT]report error module_type=3, module_name=EE8888
[ERROR] RUNTIME(16243,msame):2022-09-22-11:27:01.794.532 [error_message_manage.cc:49]16243
FuncErrorReason:[EXEC][DEFAULT]rtStreamSynchronize execute failed, reason=[aicpu exception]
```

同时Device侧执行报错，查阅具体的AI CPU日志，这里以GatherV2算子报错为例，其输入参数Shape Size报错。

Ascend EP形态，日志默认在$HOME/ascend/log/[run|debug]/device-id路径下，日志格式为device-pid_*.log。

Ascend RC形态，应用程序运行日志默认在$HOME/ascend/log/[run|debug]/device-app-pid路径下，日志文件为device-app-pid_*.log。

```
[ERROR] AICPU(28880,aicpu_scheduler):2025-03-05-17:32:22.832.371 [gatherv2.cc:157][GetInputAndCheck]
[tid:28891]Shape must be at least rank [1] but is rank [0]
[ERROR] AICPU(28880,aicpu_scheduler):2025-03-05-17:32:22.832.384 [gatherv2.cc:173][Compute]
[tid:28891]GetInputAndCheck failed
[ERROR] CCECPU(28880,aicpu_scheduler):2025-03-05-17:32:22.832.408 [ae_kernel_lib_aicpu.cc:300]
[TransformKernelErrorCode][tid:28891][AICPU_PROCESSER] call aicpu api RunCpuKernel in
libcpu_kernels.so failed, ret:4294967295.
[ERROR] CCECPU(28880,aicpu_scheduler):2025-03-05-17:32:22.832.425 [aicpusd_event_process.cpp:666]
[PostProcessTsKernelTask][tid:28891] Aicpu engine process failed, result[4294967295], opName[GatherV2],
streamId[2], taskId[0].
```

可能原因

部分AI CPU算子输入不支持零维Tensor（即标量）。

解决方法

将算子输入的标量按照1维Tensor创建。

若仍无法解决， 您可以获取日志后单击Link联系技术支持。

5.4.8 单算子匹配失败

问题现象

单算子执行过程中，出现匹配失败，日志显示如下类似信息。

离线加载执行场景：

```
EH9999 [Match][OpModel]failed to match model, opName = xxx Has not been compiled or loaded, Please
make sure the op executed and the op compiled is matched, you can check the op type, op inputs number,
outputs number, input format, origin format, datatype, memtype, attr, dim range, and so on.
```

在线加载执行场景：

```
EH9999 [Match][OpModel]MatchOpModel fail from static map or dynamic map. Please make sure the op
executed and the op compiled is matched, you can check the op type, op inputs number, outputs number,
input format, origin format, datatype, memtype, attr, dim range, and so on.
```

可能原因

-  离线场景：算子om文件未出现在aclSetModelDir中指定的路径下。

-  在线场景：一些特殊的匹配规则未适配，导致算子匹配失败。

解决方法

-  离线场景：重新编译缺少的算子，并复制到aclSetModelDir中指定的路径下，余下步骤按离线单算子推理步骤进行。

-  在线场景：根据报错信息检查前后两次编译的算子的opType、dataType、format 等信息是否一致。

5.4.9 执行单算子产生coredump 的定位处理

问题现象

单算子执行结束，出现重复释放内存，导致coredump，屏幕显示关键日志信息：

double free or corruption(!prev)

可能原因

分析屏显日志信息，可能存在以下故障原因：代码中出现重复释放内存的操作。

解决方法

步骤1 gdb挂载可执行文件。

步骤2 执行gdb调试。

步骤3 查看调用栈。

步骤4 如果该问题非用户代码问题，您可以获取日志后单击Link联系技术支持。

----结束

5.4.10 算子库包版本问题导致加载单算子失败

问题现象

加载单算子报错失败，日志显示如下类似信息：

```
E19999: Inner Error
E19999 The opp version of the model does not match the current opp run package, Model is
[6.4.T11.0.B300], opp run package is [7.0.T3.0.B107], try to convert the om again!
```

可能原因

动态Shape算子场景下或者昇腾虚拟化实例场景下，单算子模型数据加载环境中的算子库包安装版本（包名为Ascend-cann-toolkit_{version}_linux-{arch}.run）与om模型文件编译环境的算子库包安装版本不一致，导致加载算子时会报错。

解决方法

动态Shape算子场景下或者昇腾虚拟化实例场景下，单算子模型数据加载环境中的算子库包安装版本需与om模型文件编译环境的算子库包安装版本保持一致，出现该报错后，需排查安装版本，选择更换算子加载环境的opp包版本或更换编译算子om文件环境的opp包版本，若选择更换后者，则需要重新转换模型。

5.4.11 网络问题导致Moe Dispatch/Combine 算子执行报错

问题现象

Atlas A3 训练系列产品/Atlas A3 推理系列产品场景下，Host侧Runtime执行报错，在应用程序运行日志中Runtime打印了fault kernel_name和func_name的关键信息，其中fault kernel_name为MoeDistributeDispatchV2、MoeDistributeCombineV2算子， 报错Error为“ errcode:(0x800000, 0, 0) errorStr: The DDR address of the MTE instruction is out of range”。

Ascend EP形态，应用程序运行日志默认在$HOME/ascend/log/[run|debug]/plog路径下，日志文件为plog-pid_*.log。

```
[ERROR] RUNTIME(1254,ker_DP25_EP25):2025-12-19-15:50:05.598.128 [stars_engine.cc:1502]1254
ProcLogicCqReport:Task run failed, device_id=9, stream_id=3, task_id=5981, sqe_type=7(notify wait),
errType=0x20(sq sw status error), sqSwStatus=0x16620324
[ERROR] RUNTIME(1254,ker_DP25_EP25):2025-12-19-15:50:05.598.682 [device_error_core_proc.cc:333]1254
ProcessStarsCoreErrorInfo:report error module_type=5, module_name=EZ9999
[ERROR] RUNTIME(1254,ker_DP25_EP25):2025-12-19-15:50:05.598.690 [device_error_core_proc.cc:333]1254
ProcessStarsCoreErrorInfo:The error from device(chipId:4, dieId:1), serial number is 1, there is an exception
of fftsplus aivector error, core id is 18, error code = 0x800000, dump info: pc start: 0x12c0c6ce5000, current:
0x12c0c6ce5a6c, vec error info: 0xc3117b71b5, mte error info: 0x960700006b, ifu error info:
0x77688bb0aec0, ccu error info: 0x7ccdbee64ba3149b, cube error info: 0, biu error info: 0, aic error mask:
0x6500020bd00028c, para base: 0x12c0c86c2a98.
[ERROR] RUNTIME(1254,ker_DP25_EP25):2025-12-19-15:50:05.598.722 [device_error_core_proc.cc:353]1254
ProcessStarsCoreErrorInfo:report error module_type=5, module_name=EZ9999
[ERROR] RUNTIME(1254,ker_DP25_EP25):2025-12-19-15:50:05.598.725 [device_error_core_proc.cc:353]1254
ProcessStarsCoreErrorInfo:The extend info: errcode:(0x800000, 0, 0) errorStr: The DDR address of the
MTE instruction is out of range. fixp_error0 info: 0x700006b, fixp_error1 info: 0x96, fsmId:1, tslot:7,
thread:0, ctxid:0, blk:1, sublk:0, subErrType:4.
[ERROR] RUNTIME(1254,ker_DP25_EP25):2025-12-19-15:50:06.805.237 [device_error_core_proc.cc:246]1254
HasMemUceErr:Get isSmmuFault is 0.
[ERROR] RUNTIME(1254,ker_DP25_EP25):2025-12-19-15:50:06.805.245 [device_error_core_proc.cc:369]1254
ProcessStarsCoreErrorInfo:mte error, devId=9, streamId=1634, taskId=804, errorCode=546.
[ERROR] RUNTIME(1254,ker_DP25_EP25):2025-12-19-15:50:06.805.263 [stream.cc:3285]1254
EnterFailureAbort:stream_id=3 enter failure abort.
[ERROR] RUNTIME(1254,ker_DP25_EP25):2025-12-19-15:50:06.805.281 [stream.cc:1188]1254
GetError:Stream Synchronize failed, stream_id=3, retCode=0x222, [suspect remote error].
[ERROR] RUNTIME(1254,ker_DP25_EP25):2025-12-19-15:50:06.805.285
[model_execute_task_info.cc:593]1254 ReportErrorInfoForModelExecuteTask:model execute error,
retCode=0x91, [the model stream execute failed].
[ERROR] RUNTIME(1254,ker_DP25_EP25):2025-12-19-15:50:06.805.324
[model_execute_task_info.cc:551]1254 PrintErrorInfoForModelExecuteTask:stream_id=3, task_id=5980,
sqVirtualAddr=0, head equal tail flag=0.
[ERROR] RUNTIME(1254,ker_DP25_EP25):2025-12-19-15:50:06.805.326
[model_execute_task_info.cc:507]1254
PrintErrorModelExecuteTaskFuncCall:funcCallSvmMem=0x1252011a9000, funCallMemSize=816.
[ERROR] RUNTIME(1254,ker_DP25_EP25):2025-12-19-15:50:06.805.764 [davinci_kernel_task.cc:1471]1254
PrintErrorInfoForDavinciTask:Aicore kernel execute failed, device_id=9, stream_id=1634, report_stream_id=3,
task_id=804, flip_num=0, fault
kernel_name=te_moedistributecombinev2_2dec9514b32cf64e557fcc584b62d9e99571340395f19b500a6362e
b101348634ff5f1847bfbf56fb634f3ea4a8c75f0fc95d46f8ac4af1a2420c2bb85b154c9_static_bin, fault kernel
info
ext=te_moedistributecombinev2_2dec9514b32cf64e557fcc584b62d9e99571340395f19b500a6362eb1013486
3, program id=213, hash=12167788236099877968.
[ERROR] GE(1254,ker_DP25_EP25):2025-12-19-15:50:06.805.807 [error_tracking.cc:113]1254
ErrorTrackingCallback: ErrorNo: 4294967295(failed) Error happened, origin_op_name
[MoeDistributeCombineV2_48], op_name [MoeDistributeCombineV2_48], task_id 804, stream_id 1634.
```

可能导致的故障

该问题会导致流同步失败，acl接口报错“Execute model failed”，并记录在plog日志中，最终可能会导致推理服务中断。

```
[ERROR] ASCENDCL(4150867,msame):2022-09-22-09:27:46.404.834 [model.cpp:699]4150867
ModelExecute: [EXEC][DEFAULT][Exec][Model]Execute model failed, ge result[507011], modelId[1]
[ERROR] ASCENDCL(4150867,msame):2022-09-22-09:27:46.404.857 [model.cpp:1547]4150867
aclmdlExecute: [EXEC][DEFAULT][Exec][Model]modelId[1] execute failed, result[507011]
```

可能原因

-  原因1：如果该问题是服务启动后必定出现的问题，请检查EP域的组成Rank是否跨越了超节点：MTE方案依赖HCCS链路，算子执行Rank的通信域必须在一个超节点内。

-  原因2：（长稳时高优排查）检查报错时间点是否出现网络交换机故障，例如网络闪断、交换机故障、光链路问题导致超时代答等。灵渠网络的超时代答机制会使跨卡通信算子以error code为0x800000的“MTE out of range”报错形式表现。

-  原因3：（长稳时高优排查）排查EP域其他卡上的服务进程有无异常退出：远端进程退出会导致映射至本端的远端进程地址资源释放，本端通信访问远端时会表现为算子error code为0x800000的“MTE out of range”报错，需要找到远端进程退出原因，可优先确认是否有core文件产生。

-  原因4：如果所有卡都存在报错，请确认报错时间点，优先排查最先报错的几张卡 ERROR（实例被推理服务主动释放退出时，其他卡可能来不及报错，plog无报错信息）。

-  原因5：若上述表现均正常，可以梳理进程退出的先后顺序，找到最先退出的进程，分析该进程退出的原因。

解决方法

步骤1 收集所有Rank的plog日志，并按照可能原因进行环境、日志排查确认。

步骤2 在plog日志中搜索关键字fault_kernel_name，确认所有卡是否存在算子报错。

-  场景1：如果plog日志有报错信息，参见步骤4，按报错时间顺序分析，先查看首报错日志信息。

-  场景2：如果EP域Rank对应的plog日志无报错信息，检查对应Rank有无Host CoreDump现象，并优先确认coreDump问题。若无Host异常，参见步骤3，通过 Device系统日志确认业务退出时间点。

步骤3 基于msnpureport工具收集Server端Device系统日志（实例跨多Server时都要收集），

进入slog目录，全局搜索关键字“app exit begin”并按照时间排序，确认首报错Rank 再进行步骤4。详细的处理过程可参见故障示例。

步骤4 对首报错信息进行排序。

若首报错卡plog日志的op_type为MoedistributeDispatch或MoeDistributeCombine， 且错误为“The DDR address of the MTE instruction is out of range”，请检查报错时间点是否存在网络交换机故障；否则EP域内的“The DDR address of the MTE instruction is out of range”报错为首报错进程异常所导致，需进一步检查Rank在退出时间点的HOST、plog日志，检查是否有其他异常行为。

步骤5 若仍未解决问题，您可以获取日志后单击Link联系技术支持。

----结束

故障示例

本示例通过Device系统类日志找到最早退出的进程，并确认其属于上述的场景1或场景 2。

1. 登陆Server物理机自带的msnpureport工具，执行如下命令收集Device系统类日志。

说明

工具的获取和参数介绍参见《msnpureport 工具》。

msnpureport -f 执行完后，在当前路径下生成以时间戳命名的文件夹，假设为 “2025-12-20-19-11-27”。

2. 进入Device日志slog目录，全局搜索"app exit begin"关键字并按时间排序。 cd 2025-12-20-19-11-27/slog grep -rn "app exit begin" | grep 2025-12-19-15 | awk -F"):" '{print $2}' | awk '{print $1}' | sort

输出行数取决于单Device（die）上进程数量，如单die只有1个进程，应该会有16 条（对应16个die）；如果单die有2进程，会有32条，依此类推。输出按时间从小到大排序，第一行为最早退出时间。

跨Server的decode实例，需将同个EP域内另外一个Server一并查看，如两机 32die。

3. 根据最早时间搜索并确认是哪张卡。

例如确认最早的时间戳是 “15:50:03.650.471“，执行如下命令，确认最早退出的device为device-1。

grep -rn "app exit begin" | grep 2025-12-19-15 | grep "15:50:03.650.471"

说明

Atlas A3 训练系列产品/Atlas A3 推理系列产品：该产品为双die架构，两个die共用os， dev-os-0内包含了device-0和device-1。

4. 分析device-1进程退出前有无报错以及报错的直接原因。

打开device-1进程log文件，查看对应报错时间点的"app exit begin"上下文，检查进程退出前有无报错和报错的直接原因。 vi dev-os-0/debug/device-1/device-1_20251219114418919.log

通过日志发现device-1在“app exit begin”前（即退进程动作开始前）发生了 task error。这个error导致了进程退出，具体表现为device-1的plog中Moe通信算子执行报错。因此，基本可以确认该报错是引发实例异常的直接原因。

---

## 5.5 DVPP处理图片/视频问题

5.5 DVPP 处理图片/视频问题

5.5.1 DVPP 驱动引擎异常返回码

问题现象描述

视频解码失败，Device日志提示-512返回码：[dvpp_ioct1_vpc 845] call proc failed:-512, engine_id:1，如下所示。

```
[ERROR] KERNEL(1200,sklogd):2019-11-29-21:42:07.421.714 [8078.067669] [dvpp] [dvpp_print_vpc_job
156] outctl out2_select:0
[ERROR] KERNEL(1200,sklogd):2019-11-29-21:42:07.421.740 [8078.067672] [dvpp] [dvpp_print_vpc_job
184] OUT
[ERROR] KERNEL(1200,sklogd):2019-11-29-21:42:07.421.764 [8078.067673] [dvpp] [dvpp_print vpc_job
185] out use_flag:1
[ERROR] KERNEL(1200,sklogd):2019-11-29-21:42:07.421.789 [8078.067675] [dvpp] [dvpp_print_vpc_job
186] wr0 addr_frame_start:ffff35a00000
[ERROR] KERNEL(1200,sk1ogd):2019-11-29-21:42:07.421.823 [8078.067677] [dvpp] [dvpp_print_vpc_job
187] wr1 addr_frame_start:ffff35aca800
[ERROR] KERNEL(1200,sk1ogd):2019-11-29-21:42:07.421.853 [8078.067679] [dvpp] [dvpp_print_vpc_job
188] wr2 addr_frame_start:0
[ERROR] KERNEL(1200,sk1ogd):2019-11-29-21:42:07.421.880 [8078.067680] [dvpp] [dvpp_print_vpc_job
189] wr3 addr_frame_start:0
[ERROR] KERNEL(1200,sk1ogd):2019-11-29-21:42:07.421.905 [8078.067693] [dvpp] [dvpp_ioctl_vpc 845]
call proc failed:-512, engine_id:1
```

可能原因

根据日志信息，判断为VPC引擎返回的异常码，再根据-512返回码可以判断为等待视频解码异常中断。可能原因：用户态进程退出，导致等待解码时被异常中断。

解决方法

查看Host侧的日志文件，检查用户态进程异常退出原因。

其他异常码参考

除样例VPC引擎返回的-512异常码外，DVPP驱动引擎还有其他引擎及各自的返回码， 如表5-1所示。

您可以参考上述样例的方法，根据自身业务类型及Device日志文件中记录的异常返回码信息，先判断返回异常码的引擎类型，再根据返回码数值获取对应的返回码说明， 初步判断故障原因。

表5-1 DVPP 驱动引擎异常返回码

| 引擎类型 | 驱动IOCTL 返回码 | 返回码说明 | 常见错误日志参考 |
| --- | --- | --- | --- |
| JPEGE | -22 | 参数错误或者不支持 | 常见错误打印：; • 返回值-35：日志 “JPEGE time wait, engine_id:xx”编码超时（执行器输入编码参数不对等导致）。; • 返回值-512：日志 “Signal interrupted, engine_id:xx”编码错误（编码被异常中断）。 |
|  | -11 | 引擎处理异常， 需要重试 |  |
|  | -14 | 拷贝用户态数据时地址异常或者释放引擎失败 |  |
|  | -16 | 申请引擎失败 |  |
|  | -35 | 编码超时 |  |
|  | -5 | 编码失败且复位成功 |  |
|  | 5 | 编码失败且复位失败 |  |
|  | -512 | 等待编码时被异常中断 |  |

| 引擎类型 | 驱动IOCTL 返回码 | 返回码说明 | 常见错误日志参考 |
| --- | --- | --- | --- |
| PNGD | -22 | 参数错误或者不支持 | 常见错误打印：; • 返回值5/-5：日志1 “Time out: wait failed xx”解码超时 （图片格式不正确等码流异常等导致）。; • 返回值5/-5：日志2 “Signal interrupted:xx, engine_id:xx”解码时被异常中断。 |
|  | -14 | 拷贝用户态数据时地址异常或者释放引擎失败 |  |
|  | -16 | 申请引擎失败 |  |
|  | -5 | 解码失败且复位成功 |  |
|  | 5 | 解码失败且复位失败 |  |
| JPEGD | -22 | 参数错误或者不支持或者解码成功但是重置寄存器失败 | 常见错误打印：; • 返回值-1/-23：日志 “Decode abnormal, abnormal status:xx decode error! engine id:xx”硬件上报异常中断（图片格式不正确等码流异常导致）。; • 返回值-2/-24：日志 “Decode abnormal, abnormal status:xx decode over time!, engine id:xx”解码超时（总线繁忙，系统缺页等导致）。 |
|  | -14 | 拷贝用户态数据时地址异常或者释放引擎失败 |  |
|  | -16 | 申请引擎失败 |  |
|  | -1 | 解码失败且复位成功 |  |
|  | -2/-3 | 解码超时且复位成功 |  |
|  | -23 | 解码失败并且复位失败 |  |
|  | -24/-25 | 解码超时并且复位失败 |  |
| VPC | -22 | 参数错误或者不支持 | 常见错误打印：; • 返回值-35：日志 “dvpp_vpc_engine_p roc pipe wait time out: engine id:xx”解码超时（总线繁忙、异常缺页等导致）。; • 返回值-32：日志 “Hardware process failed, engine id:xx” 解码错误（码流异常等导致）。 |
|  | -11 | 引擎处理异常， 需要重试 |  |
|  | -14 | 拷贝用户态数据时地址异常或者释放引擎失败 |  |
|  | -16 | 申请引擎失败 |  |
|  | -35 | 解码超时 |  |
|  | -512 -32 | 等待解码时被异常中断 硬件解码失败驱动捕捉到异常 |  |
| VPC_cmdlist | -22 -11 -14 -16 -35 -512 -32 | 参数错误或者不支持 引擎处理异常， 需要重试 拷贝用户态数据时地址异常或者释放引擎失败 申请引擎失败 解码超时 等待解码时被异常中断 硬件解码失败 | 常见错误打印：; • 返回值-35：日志 “dvpp_vpc_engine_p roc pipe wait time out: engine id:xx”解码超时（总线繁忙、异常缺页等导致）。; • 返回值-32：日志 “Hardware process failed, engine id:xx” 解码错误（码流异常等导致）。 |
| VENC | -22 -11 -14 -16 -35 -61 | 参数错误或者不支持 引擎处理异常， 需要重试 拷贝用户态数据时地址异常或者释放引擎失败 申请引擎失败 未等到完成中断，编码失败 上报编码超时中断 | 常见错误打印：; • 返回值-35：日志 “wait timeout, Ret value is xx”未等到完成中断，编码失败（执行器配置参数错误或者总线繁忙等导致）。; • 返回值-61：日志 “venc err interrupt state = xx, wait_time_remain = xx”编码失败（执行器配置参数错误）。 |

| 引擎类型 | 驱动IOCTL 返回码 | 返回码说明 | 常见错误日志参考 |
| --- | --- | --- | --- |
| VDEC | -22 | 参数错误或者不支持 | 常见错误打印：; • 返回值-35：日志 “VDM wait time out,wait_time_remain = xx ,engine_id:xx”解码超时（码流异常、总线繁忙等导致）。; • 返回值=-61：日志 “wait_time_remain = xx,have vdm_error,p_vdm_bac kup_state->VdmState=xx ,engin e_id:xx”上报解码错误中断（码流异常等导致）。 |
|  | -11 | 引擎处理异常， 需要重试 |  |
|  | -14 | 拷贝用户态数据时地址异常或者释放引擎失败 |  |
|  | -16 | 申请引擎失败 |  |
|  | -35 | 解码超时 |  |
|  | -61 | 上报解码错误中断 |  |
|  | -4 | 等待解码被异常中断 |  |

5.5.2 两个版本的DVPP 接口混用导致应用程序报错退出

问题现象描述

使用媒体数据处理V1接口（接口名以acldvpp开头）创建了通道，同时又使用媒体数据处理V2接口（接口名以hi_mpi开头）接口创建通道，后者创建通道时失败。

日志示例如下：

acl and himpi mode is incompatible, please check! used channel-num: 10

原因分析

媒体数据处理V1接口（接口名以acldvpp开头）与媒体数据处理V2接口（接口名以 hi_mpi开头）不兼容，多进程或者多线程使用的时候，只能选择其中一个，否则DVPP 会进行拦截、报错退出应用程序。

解决方法

排查业务代码流程，检查V1、V2两套接口混用的情形，目前无论是多线程还是多进程场景，均不支持两套接口混用。

5.5.3 VPC 图片处理

5.5.3.1 调用错误的内存申请接口，导致内存地址校验出错

问题现象描述

调用VPC接口，返回HI_ERR_VPC_BADADDR （0xA0078011）错误码，同时日志中有错误提示，不同版本的报错日志可能存在差别：

-  日志示例1 device 0, vpc address is illegal, please make sure it has been allocated with hi_mpi_dvpp_malloc or acldvppMalloc.

-  日志示例2 dvpp_check_mem_usable [Line]:85 mem:0x****f000****4020 is not usable, please check:1. mem not allocated or has been freed;2. make sure mem actual size should be:8017920

可能原因

根据日志提示，是由于没有使用指定的接口申请内存。

解决方法

检查代码，是否使用媒体数据处理V1版本中的acldvppMalloc接口/媒体数据处理V2版本中的hi_mpi_dvpp_malloc接口申请存放VPC输入或输出数据的内存。

5.5.3.2 使用正确的内存申请接口，但内存大小传值错误

问题现象描述

不同版本的报错日志可能存在差别：

-  日志示例1 buffer size(3110400) is smaller than need buffer size(4147200) when format is 3.

-  日志示例2 device 0, vpc end address is illegal, check allocated buffer size: configured buffer size: 3110400, current pic: format 3 width_stride 1920 height_stride 1080.

-  日志示例3 dvpp_check_mem_usable [Line]:85 mem:0x****f000****4020 is not usable, please check:1. mem not allocated or has been freed;2. make sure mem actual size should be:8017920

可能原因

1. 代码中申请的内存大小小于该格式所需的输入或输出内存大小;

2. VPC任务接口传入的buffer size正常，与输入格式匹配，但是超出了实际申请的内存长度，所以校验出来结束地址非法。

解决方法

1. 检查代码，根据《应用开发 (C&C++)》中的“DVPP媒体加速库 > 媒体数据处理 V1 API > VPC图像处理功能”或“DVPP媒体加速库 > 媒体数据处理V2 API > VPC 图像处理功能”，检查对应格式的内存大小要求;

2. 在代码中增加打印内存长度的日志，检查VPC任务接口传入的buffer size是否与实际申请的内存长度一致。

5.5.3.3 读/写内存地址无效，导致异常中断

问题现象描述

Device侧内核态日志报错VPC异常（不同版本的报错日志可能存在差别）：

-  日志1： vpc get err int: vpc_cvdr_axi_rd_resp_err

-  日志2： vpc get err int: vpc_cvdr_axi_wr_resp_err

可能原因

-  cvdr_axi_rd_resp_err表示读地址越界，可能申请的输入内存太小或内存地址无效，AI处理器执行读操作时访问到了无效地址。

-  cvdr_axi_wr_resp_err表示写地址越界，可能申请的输出内存太小或内存地址无效，AI处理器执行写操作时访问到了无效地址。

解决方法

1. 在申请DVPP内存的接口处、以及在VPC异常任务接口处增加日志打印，检查申请的输入\输出内存大小与实际使用的输入\输出内存大小是否一致；

2. 在释放DVPP内存的接口处增加打印日志，检查VPC任务完成之前是否存在内存被提前释放的情况。

5.5.3.4 VPC 调用失败

问题现象描述

VPC模块调用失败（不同版本的报错日志可能存在差别），查看日志有类似如下报错信息：

日志信息（1）：

RoiNum(0), inputArea rightOffset is 1918, it should be odd!

日志信息（2）：

Output bufferSize(65536) should not be smaller than widthStride(256) * heightStride(256) * 3 / 2 = 98304

日志信息（3）：

Input widthStride(300) is not right, it should be 16 aligned! Input widthStride(16) is not right, it should not be smaller than 32!

日志信息（4）：

bareDataAddr(0xaaaadeccdcd0), bareDataBufferSize(3133440) should be allocated by acldvppMalloc!

日志信息（5）：

```
Both RoiNum(1) outputAddr(0xaaaadeccdcd0) and first roi outputAddr(0xffff00002000) should be
allocated by acldvppMalloc!
```

日志信息（6）：

RoiNum(0): inputConfigure cropArea, leftOffset(26) should be smaller than rightOffset(25)! RoiNum(0): inputConfigure cropArea, upOffset(80) should be smaller than downOffset(79)! RoiNum(0): inputConfigure cropArea, cropWidth(1931) should not be bigger than width(1920)!

RoiNum(0): inputConfigure cropArea, cropHeight(1270) should not be bigger than height(1088)! RoiNum(0): inputConfigure cropArea, cropWidth(9) should be between [10, 8192]! RoiNum(0): inputConfigure cropArea, cropHeight(4) should be between [6, 8192]! RoiNum(0): inputConfigure cropArea, rightOffset(1921) should be smaller than width(1920)! RoiNum(0): inputConfigure cropArea,
downOffset(1089) should be smaller than height(1088)!

日志信息（7）：

RoiNum(0): scale must be in [1/32, 16], cropWidth(1920), pasteWidth(10)! RoiNum(0): scale must be in [1/32, 16], cropHeight(6), pasteHeight(100)!

可能原因

针对上面日志信息分析，可能存在以下对应原因：

-  日志信息（1）：VPC抠图区域右偏移坐标需是奇数，日志信息里1918是偶数，不符合要求。

-  日志信息（2）：当输出内存大小应该大于等于宽stride*高stride*3/2，日志信息显示不满足这个条件。

-  日志信息（3）：输入图片的宽stride（即每行图像占用的内存大小）必须是16倍数、且最小值32。日志信息里宽stride是300，不满足16倍数的要求，需要将图像做对齐后，并将宽stride设置成对齐后的值。

-  日志信息（4）：VPC的输入内存需要使用acldvppMalloc接口申请。

-  日志信息（5）：VPC的输出内存需要使用acldvppMalloc接口申请。

-  日志信息（6）：VPC的抠图区域不符合约束要求，因此报错。

-  日志信息（7）：VPC的缩放范围为[1/32, 16]。日志信息提示了缩放范围，并且显示了抠图宽为1920，输出区域的宽为10，通过计算可以得到：10/1920 < 1/32，因此报错。

定位思路

1. 根据日志描述的错误信息，找到VPC对应的配置参数，根据提示进行修改。

2. 根据日志描述的错误信息，参考《应用开发 (C&C++)》中的“DVPP媒体加速库 > 媒体数据处理V1 API > VPC图像处理功能”或“DVPP媒体加速库 > 媒体数据处理V2 API > VPC图像处理功能”章节的约束修改。

解决方法

根据提示的错误信息进行修改：

步骤1 如果为日志信息（1），说明输入图片抠图区域的右偏移错误，应该设置为奇数。

步骤2 如果为日志信息（2），说明输入内存的大小不正确，应该检查申请输入内存的代码，

申请内存大小应该为1920*1088*3/2，并且bareDataBufferSize这个值也要填写为 1920*1088*3/2。

步骤3 如果为日志信息（3），说明输入图片的stride值不符合要求，需设置为16的倍数。

步骤4 如果为日志信息（4）和日志信息（5），代码中申请内存时，需要使用acldvppMalloc

接口申请。

步骤5 如果为日志信息（6），需要修改抠图宽度。

步骤6 如果为日志信息（7），需要修改缩放范围。

----结束

5.5.3.5 VPC 参数校验失败

问题现象描述

调用VPC功能接口返回0xA0078003，即HI_ERR_VPC_ILLEGAL_PARAM，参数超出合法范围。查看日志有类似如下报错信息，不同版本的报错日志可能存在差别：

-  VPC缩放宽大于输出宽日志信息（1）： resize width (224) is greater than output width (120)

或

width should be in [10, 32768], width is 654321

-  VPC抠图宽大于输入宽日志信息（2）： crop width 120 cannot be greater than input width 100

-  输入的缩放算法不正确日志信息（3）： resize interpolation [8] is not supported

或

flip mode[5] not supported, support mode [0, 1, 2]

-  图片内存大小不够日志信息（4）： buffer size(50176) is smaller than need buffer size(95264) when format is 1

或

buffer size(50176) is smaller than need buffer size(95264) when format is 1

-  图片地址校验失败日志信息（5）： on device 0, num 0 input addr (start 0x100020003000 end 0x100020004000) is illegal

或

buffer address is null

-  VPC抠图的输出宽大于输入宽或者输出高大于输入高日志信息（6）： crop width[300] or height[300] is greater than input width[224] or height[224]

可能原因

针对上面日志信息分析，可能存在以下对应原因：

-  日志信息（1）：VPC缩放宽大于输出宽

-  日志信息（2）：VPC抠图宽大于输入宽

-  日志信息（3）：输入的缩放算法不正确

-  日志信息（4）：图片内存大小不够

-  日志信息（5）：图片地址校验失败

-  日志信息（6）：VPC抠图的输出宽大于输入宽或者输出高大于输入高

定位思路

1. 根据日志描述的错误信息，找到VPC对应的配置参数，根据提示进行修改。

2. 根据日志描述的错误信息，参考《应用开发 (C&C++)》中的“DVPP媒体加速库 > 媒体数据处理V1 API > VPC图像处理功能”或“DVPP媒体加速库 > 媒体数据处理V2 API > VPC图像处理功能”章节的约束修改。

解决方法

根据提示的错误信息进行修改：

步骤1 如果为日志信息（1），修改resize宽，使其小于等于输出宽。

步骤2 如果为日志信息（2）和（6），修改抠图宽，使其小于输入宽。

步骤3 如果为日志信息（3），修改缩放算法为当前版本支持的类型。

步骤4 如果为日志信息（4），需要按照格式申请足够的内存，并正确配置buffer_size。

步骤5 如果为日志信息（5），使用hi_mpi_dvpp_malloc或acldvppMalloc申请图片地址。

----结束

5.5.3.6 VPC 创建通道失败

问题现象描述

调用hi_mpi_vpc_create_chn创建通道返回错误码HI_ERR_VPC_EXIST，查看日志有如下类似错误信息，不同版本的报错日志可能存在差别：

device 0, chn 0 has already been created!

或

dev 0 chnl 0 is busy

可能原因

对于VPC模块，调用hi_mpi_vpc_create_chn指定通道号，创建通道，任何情况下通道号不能重复。原因是该通道已存在了。

定位思路

检查代码，查看通道号的使用。

解决方法

1、规划通道号，hi_mpi_vpc_create_chn创建时传入未被使用的通道号。

2、或者使用hi_mpi_vpc_sys_create_chn，调用完成后系统会分配一个未被使用过的通道号。

5.5.3.7 VPC 获取结果失败

问题现象描述

调用hi_mpi_vpc_get_process_result，返回HI_ERR_VPC_ILLEGAL_PARAM，查看日志信息，不同版本的报错日志可能存在差别：

this channel doesn't have taskID 8845!, Channel id 0

或

taskId:8845 does not exist

可能原因

调用hi_mpi_vpc_get_process_result传入一个非法的task id。

解决方法

调用hi_mpi_vpc_get_process_result传入的task id，必须是功能接口中传出的。

将功能接口中传出的task id传入hi_mpi_vpc_get_process_result。

5.5.3.8 VPC 输出图片存在花屏/绿边等

问题现象

输出图片存在花屏、绿边等。

示例图片如下所示，图片右侧存在绿边：

可能原因

1. 由于硬件约束，vpc对输出图片的宽、高有对齐要求，且不同版本的硬件其对齐要求不同，这个绿边可能是无效的对齐数据。例如，若VPC要求输出图片宽16对齐，但当前输出图片宽为100，不满足16对齐，因此用户需配置对齐后的宽，比如128，这时多出来的28就是无效的对齐数据，会导致输出图片存在绿边。

2. 如果使用抠图缩放贴图功能，当抠图缩放大小与输出图片不一致时，如下图所示，在贴图时最终蓝色的底图部分可能为输出内存里的随机值，这部分随机值会导致花屏。

解决方法

1. 检查代码中配置的输出图片宽、输出图片对齐后的宽分别是多少，如果绿边为对齐的数据，则需要用户按输出图片宽逐行写文件，剔除对齐数据。

可参见vpc_sample中的样例代码。

2. 如果使用抠图缩放贴图功能，当抠图缩放大小与输出图片不一致时，需检查输出内存是否提前做过memset_s，通过初始化内存去除随机值的影响。

5.5.4 JPEGD 图片解码/VDEC 视频解码

5.5.4.1 调用错误的内存申请接口，导致内存地址校验出错

问题现象描述

日志报错如下：

```
address check failed ret 0x3, please check: 1. use hi_mpi_dvpp_malloc or aclDvppMalloc to alloc dvpp
memory; 2. current buffer size 3110400 may be larger than actually allocated.
```

可能原因

根据日志提示，可能由于：

1. 没有使用指定的DVPP内存申请接口;

2. 接口传入的buffer size小于实际申请的内存大小。

处理步骤

检查代码：

1. 是否使用媒体数据处理V1版本中的acldvppMalloc接口/媒体数据处理V2版本中的 hi_mpi_dvpp_malloc接口申请存放JPEGD图片解码/VDEC视频解码输入或输出数据的内存;

2. 对于DVPP内存申请接口，增加日志打印内存大小及地址，检查接口 hi_mpi_vdec_get_frame/aclvdecSendFrame/acldvppJpegDecodeAsync送入的 buffer size是否超出了实际申请的内存区域。

5.5.4.2 内存被提前释放，导致解码数据花屏

问题现象描述

原始H264/H265每一帧视频流正常，解码过程无异常（无异常日志），仅输出图片有异常。

可能原因

解码过程无异常，说明送入的码流非异常码流，仅输出被破坏，可能由于：

1. 输出内存被别人复用，被踩或者被提前释放;

2. 解码需要的输出内存比实际申请的内存大。

处理步骤

1. 对于DVPP内存申请接口，增加日志打印内存大小及地址，检查VDEC输出内存， 检查申请的内存大小是否与实际使用的一致，比如典型的错误场景，VDEC解码输出格式预期是RGB，实际仍按照YUV420sp申请内存。

2. 在DVPP内存释放接口处、以及hi_mpi_vdec_get_frame/aclvdecCallback/acldvppJpegDecodeAsync接口处，增加内存大小及地址的打印日志，确认内存释放时序，是否存在内存地址解码完成前被提前释放的情况。

5.5.4.3 JPEGD 图像解码进程超时退出

问题现象描述

用户进程退出。

查看应用类日志，发现类似ERROR日志“task timeout, userData= ..., timeout=30, duration=…”和WARNING日志“frames statistic: ACL receive(n), send(n-1)”，n 表示处理任务数量，需根据实际情况确定。

日志片段举例如下：

```
[ERROR] AICPU(pid,pName):DateTimeMS [dvpp_timeout_manager.cc:33][OnPulse][tid:2581]
[DVPP_KERNELS] WaitId[10] task timeout, userData=0xe7ffe0001280, timeout=30, duration=30.930062.
[INFO] AICPU(pid,pName):DateTimeMS [dvpp_kernel_base.cc:222][SendTaskCompleteToTs][tid:2581]
[DVPP_KERNELS] Send task complete to ts success, taskId=2, streamId=44, errorCode=1.
[WARNING] DVPP(pid,pName):DateTimeMS [JpegdAsyncManager.cpp:405][API] [PrintFrameCount:405]
[T208] DFX[JPEGD]: frames statistic: ACL receive(16), send(15)
```

可能原因

多路并发解码JPEG图片场景下，如果每一路解码的JPEG图片中，都包含带旋转信息的大分辨率图片，例如3840*2160分辨率及以上的图片，则可能导致图片解码时间过长，从而导致用户进程超时退出。

处理步骤

步骤1 确定大分辨率的图片是否包含旋转信息。

使用JPEG码流分析工具（例如JPEGsnoop）解析大分辨率的图片，查看其是否包含旋转信息，若Orientation信息为1，则表示不旋转；否则，都带有一定角度的旋转，例如下图解析出来的Orientation信息为8，表示顺时针旋转270°。

步骤2 如果确定这些图片是带旋转的大分辨率图片，则建议用户先调用第三方库（例如

OpenCV）进行解码。

----结束

5.5.4.4 JPEGD 图片解码失败

问题现象描述

JPEGD模块解码失败，查看日志有类似如下报错信息：

日志信息（1）：

```
just support jpeg with YUV 444 422 420 400
do not support progressive mode
do not support arithmetic code, support huffman code only
```

日志信息（2）：

EOI segment of the stream is invalid

可能原因

分析上面日志信息，可能存在以下可能原因：

1. 数据格式不支持

JPEGD只支持huffman编码(colorspace: yuv, subsample: 444/422/420/400 )，不支持算术编码，不支持渐进编码，不支持jpeg2000格式。

2. 图像数据不完整

处理步骤

针对上述可能原因，请按以下方式处理：

步骤1 针对目前不支持的超规格图像格式，建议用户自行使用第三方软件解码。

步骤2 针对图像数据不完整，根据报错提示，通过第三方软件查看原图像二进制进行确认。

例如“EOI segment of the stream is invalid”或“EOI segment of the stream is invalid, it should be FFD9. Try software decoding.”报错，表示图像缺失最后的EOI 结束符，对应图像二进制类似下图所示。正常JPEG图片最后应该由标记码FF D9结束， 该数据最后缺失FF D9标记码。

如果确认原图数据不完整，报错属于正常现象，需更换数据。

步骤3 如果原图像数据完整，可能数据在传输过程中存在损坏，需要在调用图片编码之前，

通过fwrite函数将传输给JPEGD的码流保存下来，与原图进行二进制比较。如果不一致，传输过程出现数据缺失，需自行进一步定位传输过程数据缺失问题。

----结束

5.5.4.5 VDEC 视频解码丢帧/丢包

问题现象描述

视频解码丢帧，出现重影或不连续现象。查看Device日志，发现日志中存在以下几个报错的内容信息中的一个或多个，不同版本日志信息可能有所不同。

```
●
H264码流缺少IDR帧日志报错信息（1）
[HiDvpp][A618] [Vfmw]:ppssps_check [Line]:6803 pps with this pic_parameter_set_id = %d haven't
decode
[HiDvpp][A618] [Vfmw]:process_slice_header_first_part [Line]:7401 PPS or SPS of this slice not valid
[HiDvpp][A618] [Vfmw]:h264_dec_slice [Line]:7915 sliceheader dec err
```

或

```
[ERROR] DVPP:2020-12-31-23:51:51.339.518 [VDEC][PPSSPSCheckTmpId:7065][T3]
PPSSPSCheckTmpId: pps with this pic_parameter_set_id = 0 haven't decode
[ERROR] DVPP:2020-12-31-23:51:51.339.616 [VDEC][ProcessSliceHeaderFirstPart:7627][T3]  PPS or
SPS of this slice not valid
[ERROR] DVPP:2020-12-31-23:51:51.339.678 [VDEC][InquiresSlceProperty:10582][T3]  sliceheader dec
err
●
H264码流缺少I帧日志报错信息（2）
[HiDvpp][A618] [Vfmw]:h264_dec_slice [Line]:7983 init pic err, find next recover point or next valid
sps, pps, or exit
[HiDvpp][A618] [Vfmw]:h264_dec_slice [Line]:3716 dec list error, ret=-1
[HiDvpp][A618] [Vfmw]:receive_packet [Line]:10676 nal_release_err
```

或

```
[ERROR] DVPP:2020-12-31-20:51:51.318.218 [VDEC][InitPic:6039][T3]  line 6039: frame gap(=48) >
dpb size(=2)
[ERROR] DVPP:2020-12-31-20:51:51.318.266 [VDEC][H264_DecSlice:8238][T3]  init pic err, find next
recover point or next valid sps, pps, or exit
[ERROR] DVPP:2020-12-31-20:51:51.318.336 [VDEC][H264_DecOneNal:10077][T3]  DecList error,
ret=-1
[ERROR] DVPP:2020-12-31-20:51:51.318.392 [VDEC][ReceivePacket:10400][T3]  nal_release-err
●
H264码流缺少P帧日志报错信息（3）
[HiDvpp][A618] [Vfmw]:init_list_x [Line]:4829 for P slice size of list equal 0.ctx-
>dpb.ref_frames_in_buffer:0.
[HiDvpp][A618] [Vfmw]:dec_list [Line]:5068 init list error.
[HiDvpp][A618] [Vfmw]:h264_dec_list [Line]:4829 dec_list error, ret=-1
[HiDvpp][A618] [Vfmw]:h264_dec_one_nal [Line]:10298 slice_check failed, clear current slice.
```

或

```
[ERROR] DVPP:2020-12-31-20:30:22.188.008 [VDEC][InitListX:4513][T3]  for P slice size of list equal 0.
[ERROR] DVPP:2020-12-31-20:30:22.188.056 [VDEC][DecList:4832][T3] line: 4832 InitListX failed
[ERROR] DVPP:2020-12-31-20:30:22.188.128 [VDEC][H264_DecSlice:8260][T3] DecList error, ret=-1
[ERROR] DVPP:2020-12-31-20:30:22.188.199 [VDEC][H264_DecOneNal:10077][T3] Decoder Slice
failed
●
H264码流缺少B帧日志报错信息（4）
[HiDvpp][A618] [Vfmw]:init_list_x [Line]:4865 for B slice size of two list all equal 0.
[HiDvpp][A618] [Vfmw]:dec_list [Line]:5068 init list error.
[HiDvpp][A618] [Vfmw]:h264_dec_list [Line]:4829 dec_list error, ret=-1
```

或

```
[ERROR] DVPP:2020-12-31-10:20:28.528.090 [VDEC][InitListX:4653][T3] for B slice size of two list all
equal 0.
[ERROR] DVPP:2020-12-31-10:20:28.528.168 [VDEC][DecList:4830][T3] line: 4832 InitListX failed
[ERROR] DVPP:2020-12-31-10:20:28.528.266 [VDEC][H264_DecSlice:8257][T3] DecList error, ret=-1
●
H265码流缺少IDR帧日志报错信息（5）
[HiDvpp][A618] [Vfmw]:hevc_vps_sps_pps_check [Line]:7300 pps with this pic_parameter_set_id = 0
haven't be decoded
[HiDvpp][A618] [Vfmw]:hevc_dec_slice_segment_header [Line]:3857 hevc_vps_sps_pps_check !=
HEVC_DEC_NORMAL
[HiDvpp][A618] [Vfmw]:hevc_inquire_slice_property [Line]:9004 hevc_dec_slice_segment_header dec
err
[HiDvpp][A618] [Vfmw]:hevc_dec_decode_packet[Line]:9004 hevc_inquire_slice_property error.
```

或

```
[ERROR] DVPP:2020-12-31-10:30:22.130.500 [VDEC][HEVC_VpsSpsPpsCheck:8084][T10] pps with this
pic_parameter_set_id = 0 haven't be decoded
[ERROR] DVPP:2020-12-31-10:30:22.130.598 [VDEC][HEVC_DecSliceSegmentHeader:2793][T10]
HEVC_VpsSpsPpsCheck != HEVC_DEC_NORMAL
[ERROR] DVPP:2020-12-31-10:30:22.130.686 [VDEC][HEVC_InquireSliceProperty:10169][T10]
HEVC_DecSliceSegmentHeader dec err
[ERROR] DVPP:2020-12-31-10:30:22.130.789 [VDEC][HEVCDEC_DecodePacket:753][T10]
HEVC_InquireSliceProperty error.
●
H265码流缺少I帧或者P帧日志报错现象（6）
[HiDvpp][A618] [Vfmw]:hevc_ref_pic_process [Line]:3474 ref frame(poc 15) lost.
[HiDvpp][A618] [Vfmw]:hevc_create_lost_picture [Line]:5839 DPB no suited fs for lost pic.
[HiDvpp][A618] [Vfmw]:hevc_create_lost_picture [Line]:5847 take poc(17) to create lost poc(15).
```

或

```
[ERROR] DVPP:2020-12-31-11:22:28.800.158 [VDEC][HEVC_RefPicProcess:2480][T10] Ref frame(poc
15) lost.
[ERROR] DVPP:2020-12-31-11:22:28.800.236 [VDEC][HEVC_CreateLostPicture:6392][T10] DPB no
suited fs for lost pic.
[ERROR] DVPP:2020-12-31-11:22:28.800.352 [VDEC][HEVC_RefPicProcess:2480][T10] Ref frame(poc
18) lost.
[ERROR] DVPP:2020-12-31-11:22:28.800.426 [VDEC][HEVC_CreateLostPicture:6392] [T10] DPB no
suited fs for lost pic.
[ERROR] DVPP:2020-12-31-11:22:28.800.522 [VDEC][HEVC_RefPicProcess:2480] [T10] Ref frame(poc
18) lost.
●
H265码流缺少I帧或者B帧日志报错信息（7）
[ERROR] DVPP:2020-12-31-11:56:35.038.109 [VDEC][HEVC_RefPicProcess:2480] [T56] Ref frame(poc
15) lost.
[ERROR] DVPP:2020-12-31-11:56:35.038.283 [VDEC][HEVC_CreateLostPicture:6392] [T56] Take
poc(17) to create lost poc(15).
[ERROR] DVPP:2020-12-31-11:56:35.038.502 [VDEC][FSP_SetRef:934] [T56] check condition:
pstLogicFs->IsDummyFs == 0 fail
[ERROR] DVPP:2020-12-31-11:56:35.038.801 [VDEC][FSP_SetRef:934] [T56] check condition:
pstLogicFs->IsDummyFs == 0 fail
[ERROR] DVPP:2020-12-31-11:56:35.039.128 [VDEC][FSP_SetRef:934] [T56] check condition:
pstLogicFs->IsDummyFs == 0 fail
```

可能原因

分析上述日志报错信息现象，分别可能存在以下可能原因：

-  日志报错信息（1）可能原因：H264码流缺少IDR帧

-  日志报错信息（2）可能原因：H264码流缺少I帧

-  日志报错信息（3）可能原因：H264码流缺少P帧

-  日志报错信息（4）可能原因：H264码流缺少B帧

-  日志报错信息（5）可能原因：H265码流缺少IDR帧

-  日志报错信息（6）可能原因：H265码流缺少I帧或者P帧

-  日志报错信息（7）可能原因：H265码流缺少I帧或者B帧

处理步骤

针对可能原因分析，参考以下步骤处理：

步骤1 检查输入的源码流是否有问题。

使用第三方工具（如：eseye u）对输入码流进行检查，查看码流是否异常。

步骤2 若查看的源码流结果为正常，则可能码流在传输给设备侧VDEC的过程中遭到破坏，需

要在调用发送码流接口之前，通过fwrite函数将输送给VDEC的码流保存下来。

-  使用第三方工具对保存的码流进行检查，如果码流异常，用户需自行排查将码流送进去之前是否有送流问题。

-  通过对应版本的sample，解码这段保留下来的码流，验证码流是否正常或VDEC是否支持该格式。

如果sample解码正常，那就是开发代码有问题，可以参考VDEC示例代码，找到对应的视频解码的代码参考优化。

----结束

5.5.4.6 VDEC 视频解码花屏

问题现象描述

输入码流给VDEC进行解码，得到的解码数据不正确，产生花屏现象，如图5-2所示。 并且日志中存在类似“decode error”、“input stream error, can't decode, report to user”、“num_ref_idx_l0_active(30) out of range(0,16)”、 “dvpp_vdec_vdm_process failed”、“Chan 0 ErrRatio = 44”信息。

图5-2 视频花屏

可能原因

输入的码流中某些帧数据不完整、存在坏帧，导致硬件解码产生花屏。

处理步骤

针对可能原因分析，参考以下步骤处理：

步骤1 检查输入的源码流是否有问题。

使用第三方工具（如：eseye u等）对输入码流进行解码播放，查看是否存在花屏，若不花屏则进行步骤2；若花屏则替换输入码流。

步骤2 若查看的源码流结果为正常，则可能码流在传输给设备侧VDEC的过程中遭到破坏，需

要在调用发送码流接口之前，通过fwrite函数将输送给VDEC的码流保存下来。

-  使用第三方工具对保存的码流进行检查，如果码流异常，用户需自行排查将码流送进去之前是否有送流问题。

-  通过对应版本的sample，解码这段保留下来的码流，验证码流是否正常或VDEC是否支持该格式。

如果sample解码正常，那就是开发本身的代码逻辑有问题，可以参考《应用开发 (C&C++)》中的“专用加速器 > 媒体数据处理（DVPP）> 媒体数据处理V1 >VDEC视频解码”或“专用加速器 > 媒体数据处理（DVPP）> 媒体数据处理V2 >VDEC视频解码”章节优化代码逻辑。

----结束

5.5.4.7 VDEC 视频解码性能问题

问题现象描述

VDEC解码性能下降，小于VDEC对外发布的性能规格，导致发生卡顿等现象。

可能原因

分析VDEC性能下降导致的卡顿故障，可能原因有：

-  视频解码回调函数中耗时过长，影响解码性能。

-  输入码流中I帧比例过大，解码I帧耗时比解码P帧耗时长，影响解码性能。

-  输入码流中存在异常帧，影响解码性能。

处理步骤

针对上述可能的故障原因，可以参考以下方式进行处理：

步骤1 在回调函数中打点测试耗时，查看耗时是否过长。

回调函数允许的最大耗时和帧率相关，计算公式为：最大耗时=1/帧率，例如帧率 =30fps，则最大耗时=1/（30fps）=0.033s

步骤2 使用第三方工具打开输入码流，查看I帧比例是否过大。一般GOP值为30(即I帧间隔为

30)，如果I帧比例过大，则需要替换成正常码流进行性能测试。

步骤3 使用第三方工具打开输入码流，查看是否存在异常帧（如用第三方工具打开显示花屏

或解码报错），如果存在异常帧，会造成不满足规格的现象。

----结束

5.5.4.8 输入码流不符合要求导致VDEC 视频解码失败

问题现象描述

视频解码失败，日志中打印如下所示的异常信息，不同版本日志信息可能有所不同：

-  日志信息：Invalid width or height [HiDvpp][A618] [Vfmw] vdec_drv_check_video_wh [Line]:127 device 0 chn 0 type(255) pic size(32x32) is out of range[128,128]x[4096,4096]. 或

```
[ERROR] DVPP:2020-12-31-20:50:51.318.218 [VDEC][IsValidResolution:639][T56] Invalid width or
height, valid range (w:128~4096) (h:128~4096), current width = 32, height = 32, realWidth = 18,
realHeight = 18
[ERROR] DVPP:2020-12-31-20:50:51.318.365 [VDEC][upgrade_picture_info_in_detail:679][T56] check
condition: ret == OMX_ErrorNone fail
[ERROR] DVPP:2020-12-31-20:50:51.318.429 [VDEC][EventHandLer:386][T56] Dynamic Resources
Unavailable now
[ERROR] DVPP:2020-12-31-20:50:51.368.106 [VDEC][handle_release_instance:1352][T56] wait
Component Exit Message Thread
●
日志信息：bit_depth_luma(*) not equal *
[HiDvpp][A618] [Vfmw] process_sps [Line]:8994 bit_depth_luma(%d) not equal 8.
[HiDvpp][A618] [Vfmw] hevc_process_sps [Line]:1462 chn 0, bit_depth_luma(9) is not supported,
hevc only support 8 or 10 bit depth.
```

或

```
[ERROR] DVPP(13757,dvpp_performance):2020-12-31-21:18:26.998.657 [VDEC][ProcessSPS:9055]
[T26] bit_depth_luma(10) not equal 8.
[ERROR] DVPP(13757,dvpp_performance):2020-12-31-21:18:26.998.763 [VDEC][ProcessSPS:9070]
[T26] bit_depth_chroma(10) not equal 8.
```

可能原因

针对上述日志分析，可能存在输入码流规格不符合软硬件约束。

处理步骤

根据《应用开发 (C&C++)》中的“acl API参考>媒体数据处理V1”或“acl API参考> 媒体数据处理V2”章节下的VDEC功能约束，使用第三方工具（如：eseye u等）对输入码流进行检查，查看码流类型、码流宽高等信息是否符合要求。如果码流不满足要求，请替换符合要求的码流。

5.5.4.9 VDEC 视频帧解码失败不触发回调函数

问题现象描述

用户输入码流给VDEC解码，某些帧或所有帧都没有触发回调函数，用户收不到解码结果。

可能原因

码流中某些帧是坏帧，导致语法解析不出这些帧的含义，或者解码这些帧失败，从而不调用回调函数。

处理步骤

针对分析的可能原因，请参考以下步骤进行处理：

步骤1 查看日志中是否有VDEC视频解码丢帧/丢包中的日志报错信息，若有，则是因为异常

帧解码失败导致没有回调。

步骤2 若没有VDEC视频解码丢帧/丢包中的日志报错信息，则调整DVPP模块或全局日志级别

为info，查看下述三条日志打印的总次数是否和输入的帧数相等。

-  （1）"The queue is empty, so call the non-intelligent pointer callback interface."

-  （2）"The queue is not empty, so call the smart pointer callback interface."

-  （3）"The queue is not empty, but hiai_data_sp is nullptr."

生成上述3种日志信息的场景如下：

-  未使用hiai_data_sp，成功解码返回，打印（1）日志，然后调用用户注册的回调函数。

-  每一帧对应设置一个hiai_data_sp，成功解码返回，打印（2）日志，然后调用用户注册的回调函数。

-  N帧对应设置一个hiai_data_sp，第1帧成功解码返回，打印（2）日志，然后调用用户注册的回调函数；其他N-1帧，成功解码后打印（3）日志信息，并调用用户注册的回调函数。

不论上述场景中哪一种，均会调用用户注册的回调函数，即只要调用一次用户回调函数就说明解码返回一帧。所以上述三条日志出现的次数总和与用户输入总帧数相等， 则说明无解码丢帧，用户需排查自身接收解码结果的统计是否有误。

----结束

5.5.4.10 VDEC 视频解码异常导致进程卡死，无法退出

问题现象描述

用户进程卡死，无法退出。

查看应用类日志，一直重复提示信息“fault kernel_name=DvppSendVdecFrame”、“Kernel task happen error, retCode=0x28, [aicpu timeout]”，表示AI CPU异常，无法处理VDEC解码任务，导致任务超时。

日志片段举例如下：

```
[ERROR] RUNTIME(pid,pName):DateTimeMS [task.cc:878]1827 PreCheckTaskErr:[DVPP][DEFAULT]Kernel
task happen error, retCode=0x28, [aicpu timeout].
[ERROR] RUNTIME(pid,pName):DateTimeMS [task.cc:676]1827 PrintAicpuErrorInfo:[DVPP][DEFAULT]Aicpu
kernel execute failed, device_id=0, stream_id=177, task_id=4, fault so_name=libdvpp_kernels.so, fault
kernel_name=DvppSendVdecFrame, fault op_name=, extend_info=.
[ERROR] RUNTIME(pid,pName):DateTimeMS [task.cc:878]1831 PreCheckTaskErr:[DVPP][DEFAULT]Kernel
task happen error, retCode=0x28, [aicpu timeout].
[ERROR] RUNTIME(pid,pName):DateTimeMS [task.cc:676]1831 PrintAicpuErrorInfo:[DVPP][DEFAULT]Aicpu
kernel execute failed, device_id=0, stream_id=170, task_id=8, fault so_name=libdvpp_kernels.so, fault
kernel_name=DvppSendVdecFrame, fault op_name=, extend_info=.
[ERROR] RUNTIME(pid,pName):DateTimeMS [engine.cc:960]1766 ReportExceptProc:[DVPP][DEFAULT]Task
exception! device_id=0, stream_id=107, task_id=8, type=1, retCode=0x28.
[ERROR] RUNTIME(pid,pName):DateTimeMS [engine.cc:960]1773 ReportExceptProc:[DVPP][DEFAULT]Task
exception! device_id=0, stream_id=130, task_id=4, type=1, retCode=0x28.
```

可能原因

Device内存不足，AI CPU无法处理VDEC解码任务，导致任务超时。

处理步骤

步骤1 在使用媒体数据处理V1版本的VDEC视频解码功能前，可查看《应用开发 (C&C++)》

中的“acl API参考>媒体数据处理V1”或“acl API参考>媒体数据处理V2”章节下的 VDEC功能约束，参考“每路VDEC解码的内存消耗计算公式”，预估需使用的Device 内存，并合理规划Device上的内存。

步骤2 优化应用程序的代码逻辑，增加异常处理机制，获取VDEC解码异常信息，强制退出进

程。

在调用aclinit接口之后，定义异常回调函数，并调用aclrtSetExceptionInfoCallback接口设置异常回调函数，用于获取任务异常信息，以便在异常分支中根据任务异常信息来判断是否退出应用进程。

基本接口调用逻辑如下：

1. 定义并实现异常回调函数fn(aclrtExceptionInfoCallback类型)，回调函数原型为： typedef void (*aclrtExceptionInfoCallback)(aclrtExceptionInfo *exceptionInfo)

在异常回调函数fn内调用aclrtGetDeviceIdFromExceptionInfo、 aclrtGetStreamIdFromExceptionInfo、aclrtGetTaskIdFromExceptionInfo接口分别获取Device ID、Stream ID、Task ID。

根据Stream ID、Task ID判断Device是否异常，若异常，则强制退出进程。

异常回调函数实现示例如下：

```
void dvpp_callback(aclrtExceptionInfo * exception_info)
{
    uint32_t taskId = aclrtGetTaskIdFromExceptionInfo(exception_info);
    uint32_t streamId = aclrtGetStreamIdFromExceptionInfo(exception_info);
    uint32_t deviceId = aclrtGetDeviceIdFromExceptionInfo(exception_info);
if(taskId == 0xffffffff) || (streamId == 0xffffffff) {
        //Device异常，强制退出进程
    } else {
        //任务异常，如果频繁出现（例如，统计1秒内触发异常回调函数的次数），进程退出
    }
    return;
}
```

2. 调用aclrtSetExceptionInfoCallback接口设置异常回调函数。

3. 执行VDEC解码。

----结束

5.5.4.11 retCode 返回值设置错误，导致VDEC 视频解码异常

问题现象描述

调用aclvdecSendFrame接口发送一帧码流后，继续复用output输出图片描述信息，进行后续帧码流的解码操作，结果反复出现解码不成功、解码异常的情况。

日志片段举例如下：

```
Channel[0]: success to aclvdecSendFrame, loop=1, count=7
get frame success, totalCount=7
packet.size is 26084.
Channel[0]: begin to send frame, loop=1, count=8
acldvppGetPicDescRetCode, retCode: 2.
Vdec ERROR!!!!!!!!!!!!!!!!
errCount is 3. total count is 3.
!!!!!!!!!!!!!!!!!!acldvppGetPicDescRetCode, retCode: 2.right_count:0,fail_count:3,total_count:3
Channel[0]: success to aclvdecSendFrame, loop=1, count=8
get frame success, totalCount=8
packet.size is 27927.
Channel[0]: begin to send frame, loop=1, count=9
acldvppGetPicDescRetCode, retCode: 2.
Vdec ERROR!!!!!!!!!!!!!!!!
errCount is 4. total count is 4.
!!!!!!!!!!!!!!!!!!acldvppGetPicDescRetCode, retCode: 2.right_count:0,fail_count:4,total_count:4
```

可能原因

根据日志中的提示，通过acldvppGetPicDescRetCode接口获取到的retCode为2， retCode为非0值时，表示解码异常。

再查看代码逻辑时，发现由于前一帧码流解码失败，retCode被置为2，在复用output 输出图片描述信息时，retCode也继承了前一帧解码失败的状态值2，导致在解码后续帧时，获取到retCode值为2，就一直判断解码是失败。

处理步骤

如果存在复用output输出图片描述信息的场景，需先调用acldvppSetPicDescRetCode 设置为0，防止前一帧解码异常的状态影响后续解码。

5.5.4.12 VDEC 视频解码无报错，但无解码结果数据、CPU 占用率高

问题现象描述

查看应用类日志，无ERROR报错、无解码结果数据输出，另外，在运行应用程序的 Linux服务器上执行top命令，该应用进程的cpu占用率持续升高。

可能原因

1. 无ERROR、无解码结果数据输出，判断可能是因为解码发帧接口 aclvdecSendFrame调用正常，但未触发回调函数，无法获取解码结果数据。

2. 检查触发回调函数的代码逻辑。

按照VDEC视频解码的接口调用逻辑：由用户提前创建一个单独的线程，并自定义线程函数，在线程函数内调用aclrtProcessReport接口，通过该接口配置超时时间，等待指定的超时时间后，触发回调函数，获取解码结果数据。

```
void *ThreadFunc(aclrtContext sharedContext)
{
    if (sharedContext == nullptr) {
        ERROR_LOG("sharedContext can not be nullptr");
        return ((void*)(-1));
    }
    INFO_LOG("use shared context for this thread");
    aclError ret = aclrtSetCurrentContext(sharedContext);
    if (ret != ACL_SUCCESS) {
        ERROR_LOG("aclrtSetCurrentContext failed, errorCode = %d", static_cast<int32_t>(ret));
        return ((void*)(-1));
    }
INFO_LOG("thread start ");
    while (runFlag) {
        // Notice: timeout 1000ms
        (void)aclrtProcessReport(1000);
    }
    return (void*)0;
}
3.
如果触发回调函数的接口调用逻辑正确，则在aclrtProcessReport接口处增加日志
打印，判断应用运行过程中线程是否成功调用了aclrtProcessReport接口，只有成
功调用aclrtProcessReport接口，才会触发回调函数。
```

示例代码如下：

```
while (runFlag) {
        // Notice: timeout 1000ms
        aclError ret = aclrtProcessReport(1000);
        printf("aclrtProcessReport failed, ret=%d.\n", ret);
}
```

4. 修改代码后，重新编译运行应用。

在终端屏幕重复出现以下打印信息，表示调用aclrtProcessReport接口失败：

aclrtProcessReport failed, ret = 107012

查阅该接口的返回值说明，107012表示线程未订阅或重复订阅。

5. 检查代码逻辑，检查是否调用aclvdecSetChannelDescThreadId接口绑定用户新建的线程，按照VDEC视频解码的接口调用逻辑，只有调用该接口绑定用户线程，才可以触发调用aclrtProcessReport接口，进而触发回调函数。

6. 修改代码后，重新编译运行应用，VDEC视频解码正常，正常输出解码结果数据， 同时cpu占用率下降。

解决办法

参考Link上的VDEC功能样例开发VDEC功能。

其中，需关注以下注意点：

-  创建新线程，并自定义线程函数，在线程函数内调用aclrtProcessReport接口，等待指定时间后，触发回调函数。

-  需调用aclvdecSetChannelDescThreadId接口绑定用户创建的新线程。

-  释放资源时，依次销毁通道、销毁通道描述信息后，才可以销毁用户创建的新线程。

5.5.4.13 复用输出图片描述类型，VDEC 视频解码报错，提示有不支持的图片格式

问题现象描述

循环调用aclvdecSendFrame接口解码视频中的每一帧码流时，在遇到异常帧之后，解码下一帧就会报错，退出应用进程。

分别查看Host日志、Device日志，发现Device日志中提示the out format 0 is not supported，日志片段如下：

-  Device日志：

```
[ERROR] KERNEL(2234,sklogd):2023-06-13-19:21:22.987.969 [klogd.c:246][652145.056916] [HiDvpp]
[A618] [Vdec]:vdec_check_resize_param [Line]:6768 pid 23973 usr chn 0 device 0 chn 0 the out format 0 is
not supported.
```

-  Host日志：

```
[ERROR] RUNTIME(17174,AIMCDemo):2023-06-13-19:21:23.664.211 [api_c.cc:721]17184
rtStreamSynchronize:[DVPP][DEFAULT]ErrCode=507018, desc=[aicpu exception], InnerCode=0x715002a
[ERROR] RUNTIME(17174,AIMCDemo):2023-06-13-19:21:23.664.215 [error_message_manage.cc:49]17184
FuncErrorReason:[DVPP][DEFAULT]report error module_type=3, module_name=EE8888
[ERROR] RUNTIME(17174,AIMCDemo):2023-06-13-19:21:23.664.221 [error_message_manage.cc:49]17184
FuncErrorReason:[DVPP][DEFAULT]rtStreamSynchronize execute failed, reason=[aicpu exception]
[INFO] GE(17174,AIMCDemo):2023-06-13-19:21:23.664.227 [error_manager.cc:252]17184
ReportInterErrMessage:report error_message, error_code:EE8888, work_stream_id:1717417184
[ERROR] ASCENDCL(17174,AIMCDemo):2023-06-13-19:21:23.664.234
[video_processor_v200.cpp:1089]17184 aclvdecSendFrame: [DVPP][DEFAULT][Sync][Stream]vdec fail to
synchronize sendFrameStream, runtime errorCode = 507018, channelId = 0.
```

原因分析

检查应用代码，发现循环解码视频中的每一帧码流时，复用aclvdecSendFrame接口的输出图片描述类型acldvppPicDesc，但在下一次解码前没有重新设置输出图片 format、width、height、widthStride、heightStride，这时，如果前一帧解码失败，

acldvppPicDesc的参数format、width、height、widthStride、heightStride变成默认值0，width、height、widthStride、heightStride为0时，vdec会以实际图片宽高解码输出，但format为0，表示YUV400格式，vdec不支持解码输出该格式，会导致下一帧参数不合法解码失败。

解决方法

优化应用代码逻辑，复用输出图片描述类型acldvppPicDesc时，在下一次解码前需重新设置输出图片format、width、height、widthStride、heightStride。

```
正例代码片段：
aclError ret;
int restLen = 10;
uint32_t inBufferSize = 0;
void *g_picOutBufferDev;
void *inBufferDev = nullptr;
acldvppPicDesc *picOutputDesc;
size_t dataSize = (INPUT_WIDTH * INPUT_HEIGHT * 3) / 2;
// 申请一个picOutputDesc,每帧复用
picOutputDesc = acldvppCreatePicDesc();
// read file to device memory
ReadFileToDeviceMem(filePath.c_str(), inBufferDev, inBufferSize);
while (restLen > 0) {
        // 等待前一个使用picOutputDesc解码帧结束，重新复用picOutputDesc,并针对这一帧重新设置Format、
width、height、widthStride、heightStride参数值
        ret = acldvppSetPicDescFormat(picOutputDesc, static_cast<acldvppPixelFormat>(1)); // 1：YUV420
semi-planner（nv12）
        ret = acldvppSetPicDescWidth(picOutputDesc, 1920);
        ret = acldvppSetPicDescHeight(picOutputDesc, 1080);
        ret = acldvppSetPicDescWidthStride(picOutputDesc, 1920);
        ret = acldvppSetPicDescHeightStride(picOutputDesc, 1080);
        ret = acldvppMalloc(&g_picOutBufferDev, dataSize);
        ret = acldvppSetPicDescData(picOutputDesc, g_picOutBufferDev);
        ret = acldvppSetPicDescSize(picOutputDesc, dataSize);
        ret = aclvdecSendFrame(vdecChannelDesc, streamInputDesc, picOutputDesc, nullptr, nullptr);
        restLen = restLen - 1;
}
```

反例代码片段：

```
aclError ret;
int restLen = 10;
uint32_t inBufferSize = 0;
void *g_picOutBufferDev;
void *inBufferDev = nullptr;
acldvppPicDesc *picOutputDesc;
size_t dataSize = (INPUT_WIDTH * INPUT_HEIGHT * 3) / 2;
// 申请一个picOutputDesc，每帧复用，且对Format、width、height、widthStride、heightStride参数值只设置
了一次
picOutputDesc = acldvppCreatePicDesc();
ret = acldvppSetPicDescFormat(picOutputDesc, static_cast<acldvppPixelFormat>(1)); // 1：YUV420 semi-
planner（nv12）
ret = acldvppSetPicDescWidth(picOutputDesc, 1920);
ret = acldvppSetPicDescHeight(picOutputDesc, 1080);
ret = acldvppSetPicDescWidthStride(picOutputDesc, 1920);
ret = acldvppSetPicDescHeightStride(picOutputDesc, 1080);
// read file to device memory
ReadFileToDeviceMem(filePath.c_str(), inBufferDev, inBufferSize);
while (restLen > 0) {
        // 等待前一个使用picOutputDesc解码帧结束，重新复用picOutputDesc,但没有重新设置Format、width、
height、widthStride、heightStride参数值
    // 如果前一帧解码失败，picOutputDesc_的参数Format、width、height、widthStride、heightStride变成默
认值0，
    // width、height、widthStride、heightStride为0时，vdec会以实际图片宽高解码输出，但Format为0，表示
YUV400格式，vdec不支持解码输出该格式，会导致本帧参数不合法解码失败
ret = acldvppMalloc(&g_picOutBufferDev, dataSize);
        ret = acldvppSetPicDescData(picOutputDesc, g_picOutBufferDev);
        ret = acldvppSetPicDescSize(picOutputDesc, dataSize);
        ret = aclvdecSendFrame(vdecChannelDesc, streamInputDesc, picOutputDesc, nullptr, nullptr);
        restLen = restLen - 1;
    }
```

5.5.4.14 异常码流导致VDEC 视频解码失败

问题现象描述

调用hi_mpi_vdec_get_frame接口成功，返回的解码结果为失败(frame_info->v_frame.frame_flag = 1)，表示可能由于输入码流异常、设置的码流格式与实际码流不一致等问题导致解码失败。

常见语法解析日志报错示例如下：

-  日志示例1 pid 0 usr chn 0 device 0 chn 0, input stream error, can't decode, report to user

-  日志示例2 ppssps_check_tmp_id: pps is null with this pic_parameter_set_id = 1 haven't decode

-  日志示例3 PPS or SPS of this slice not valid

-  日志示例4 sliceheader dec err

-  日志示例5 H264DEC inquire_slice_property error

-  日志示例6 hevc_inquire_slice_property error

-  日志示例7 ref frame(poc 15) lost

-  日志示例8 SH hevc_dec_short_term_ref_pic_set error

-  日志示例9 p_temp_r_pset->num_negative_pics(66) out of range(0,15)

原因分析

frame_flag = 1解码失败，一般是由于送给VDEC视频解码模板的输入码流存在异常， 或者网络不稳定导致播包丢帧导致码流异常，所以解码会报错失败，针对这种情况， 可以通过保存输入码流来进行判断输入码流是否异常。

解决方法（Ascend RC 形态）

```
1.
在调用hi_mpi_vdec_send_stream接口成功之后，将输入码流进行写文件保存，可
参考如下代码。
    ret = hi_mpi_vdec_send_stream(chn, stream, vdec_pic_info, milli_sec);
    if (ret == HI_SUCCESS) {
        FILE *fd = NULL;
        fd = fopen("input_stream", "a+");
        fwrite(stream->addr, stream->len, 1, fd);
        fclose(fd);
    }
```

2. 使用第三方工具查看保存下来的input_stream码流，检查是否存在异常，例如花屏、报错提示等。

解决方法（Ascend EP 形态）

1. 在调用hi_mpi_vdec_send_stream接口成功之后，将输入码流进行写文件保存，可参考如下代码。

```
需要先将码流数据从Host传输至Device，再发送解码码流。
     aclrtMemcpy(stream->addr, stream->len, buf, size, ACL_MEMCPY_HOST_TO_DEVICE);
    ret = hi_mpi_vdec_send_stream(chn, stream, vdec_pic_info, milli_sec);
    if (ret == HI_SUCCESS) {
        FILE *fd = NULL;
        fd = fopen("input_stream", "a+");
        fwrite(buf, size, 1, fd);
        fclose(fd);
    }
```

2. 使用第三方工具查看保存下来的input_stream码流，检查是否存在异常，例如花屏、报错提示等。

5.5.4.15 非annex-B 格式的码流导致VDEC 视频解码失败

问题现象描述

解码失败。

日志示例如下：

pid 0 usr chn 0 device 0 video format unsupport at event chn 0

或

pid 0 usr chn 0 device 0 chn 0, input stream error, can't decode, report to user

原因分析

VDEC视频解码模块目前只支持annex-B格式的裸码流，不支持其它格式（例如AVCC格式）的裸码流。

解决方法

annex-B格式裸码流，码流样式如下，固定以0x00000001开始（以H264为例），建议用户使用第三方工具打开码流，以16进制方式查看码流并排查格式。

5.5.4.16 不支持的协议字段0x31 导致JPEGD 图片解码结果异常

问题现象描述

JPEGD图片解码的结果数据都是0，查看日志，有报错“Unsupported marker type 0x31”，日志示例如下：

```
[ERROR] KERNEL(1234,sklogd):2023-10-27-00:39:44.324.726 [701889.574406]  [dvpp]
[dvpp_check_decode_status 954] decode unfinish, image height:1440, the decoded line num:1424
[ERROR] KERNEL(1234,sklogd):2023-10-27-00:39:44.324.752 [701889.574946]  [dvpp]
[dvpp_jpegd_engine_proc 412] jpegd_done_config failed! errcode:-1, engine id:1
[ERROR] KERNEL(1234,sklogd):2023-10-27-00:39:44.324.777 [701889.575016]  [dvpp] [jpegd_res_off 653]
engine 1 decode error, no need to turn off decoder clock
[ERROR] KERNEL(1234,sklogd):2023-10-27-00:39:44.324.804 [701889.575020]  [dvpp] [dvpp_ioctl_jpegd
794] call proc failed:-1, engine_id:1
[ERROR] DVPP(14577,graph_1):2023-10-27-00:39:44.411.853 [JPEGD] [SoftwareProcess:267] [T87]
tjDecompressToYUV2 fail: Unsupported marker type 0x31
[ERROR] DVPP(14577,graph_1):2023-10-27-00:39:44.411.977 [JPEGD] [Process:312] [T87] Jpeg hardware
and software decode are both failed!
```

原因分析

存在JPEGD图片解码模块不支持的协议字段0x31，导致硬解和软解都失败，因此没有输出解码数据，即内存中数据都是默认值0。

以下是常用标记的标记代码和表示的意义：

| 标记 | 标记代码 | 意义 |
| --- | --- | --- |
| SOI | 0xFFD8 | 图像开始 |
| APP0 | 0xFFE0 | 应用程序保留标记0 |
| DQT | 0xFFDB | 定义量化表 |
| SOF0 | 0xFFC0 | 帧图像开始 |
| DHT | 0xFFC4 | 定义哈夫曼表 |
| SOS | 0xFFDA | 扫描开始 |
| EOI | 0xFFD9 | 图像结束 |

解决方法

1. 建议用户使用第三方工具打开图片码流，检查码流中的标记。

2. 如果存在0x31的标记，则更换图片，重新解码。

5.5.4.17 码流大小校验失败导致VDEC 视频解码失败

问题现象描述

调用hi_mpi_vdec_send_stream接口返回错误码HI_ERR_VDEC_ILLEGAL_PARAM，查看应用类日志，有报错“stream len can't be zero!”，日志示例如下：

[Vdec]:vdec_check_send_stream [Line]:6563 pid 578 usr chn 64 device 0 chn 64 stream len can't be zero!

原因分析

查看日志中报错stream len can't be zero!，被VDEC代码参数校验拦截，建议排查传入的参数stream->len或stream->addr是否合法。

解决方法

检查代码中的stream->len参数值，发现len为0，修改参数赋值代码逻辑。

5.5.4.18 实际码流类型与接口中设置的解码器类型不一致导致VDEC 视频解码失败

问题现象描述

每一帧解码都失败。

Device日志示例如下：

```
temporal_id(-1) is not supported.
sps id 2 is larger than 2.
pid 2487 usr chn 4 device 0 video format unsupport at event chn 4
```

说明

Ascend EP形态下，运行解码进程后，登录Host，在有读、写、执行权限的目录下执行 msnpureport -a命令，可导出Device的日志信息。

Ascend RC形态下，登录板端环境，执行cat /proc/umap/vdec命令，可导出解码相关信息。

原因分析

创建VDEC视频解码通道时，需设置解码协议类型，VDEC视频解码涉及HI_PT_H264、 HI_PT_H265两种类型，若设置的解码协议类型与实际解码码流的类型不一致时，会出现以上解码失败问题。

解决方法

需排查hi_mpi_vdec_create_chn接口传入的入参，attr->type是HI_PT_H264还是 HI_PT_H265，并和码流实际类型做对比。

5.5.4.19 多帧码流当一帧送入解码导致VDEC 视频解码异常

问题现象描述

解码发生丢帧，有ERROR日志。

Device日志示例如下：

User send more than one stream data, but only send one outbuf

说明

EP模式下，运行解码进程后，登录Host，在有读、写、执行权限的目录下执行msnpureport -a 命令，可导出Device的日志信息。

RC模式下，登录板端环境，执行cat /proc/umap/vdec命令，可导出解码相关信息。

原因分析

VDEC视频解码当前仅支持按帧发送模式，因此调用hi_mpi_vdec_send_stream接口时，要求用户每次送入独立的一帧码流数据以及对应的输出buffer，当用户一次送入多帧数据（即输入码流内存中有多帧码流数据），这时VDEC视频解码时除了第一帧解码成功外，其余帧都会被丢弃，同时打印ERROR日志。

解决方法

需排查代码逻辑，检查hi_mpi_vdec_send_stream接口的输入码流内存（stream->addr参数）中是否一次读入多帧数据，若是则需调整代码逻辑。

5.5.4.20 送帧太快，VDEC 视频解码发生OOM

问题现象描述

进行多路解码时，送帧间隔设置太短，导致发帧过快，出现OOM现象，解码卡住。

Device日志示例如下：

OOM_NOTIFIER: oom type 2

说明

EP模式下，运行解码进程后，登录Host，在有读、写、执行权限的目录下执行msnpureport -a 命令，可导出Device的日志信息。

RC模式下，登录板端环境，执行cat /proc/umap/vdec命令，可导出解码相关信息。

原因分析

每送一帧数据都需要申请一个输出buffer，当送帧间隔设置太短时，远远超过解码帧率时，则需申请大量的输出buffer，占用大量的内存，导致产生OOM。

解决方法

参见《应用开发 (C&C++)》中的“acl API参考>媒体数据处理V1”或“acl API参考> 媒体数据处理V2”章节下的VDEC性能指标数据，自行调整送帧间隔。

5.5.4.21 解码器帧存大小以及参考帧个数设置过小，VDEC 视频解码卡住

问题现象描述

解码卡住，日志中提示无法申请帧存的相关错误。

Device日志示例如下：

```
pid 0 usr chn 0 device 0 chn 0, user set frame buffer size(1000 Byte) and ref frame num(5) is not enough
for actual frame buffer size(2000 Byte) and actual ref frame num(7), pic width = 1280, height = 720,
bit_width =8
```

说明

EP模式下，运行解码进程后，登录Host，在有读、写、执行权限的目录下执行msnpureport -a 命令，可导出Device的日志信息。

RC模式下，登录板端环境，执行cat /proc/umap/vdec命令，可导出解码相关信息。

原因分析

解码器内部需要申请一定个数的帧存，在进行帧存自适应时，如果用户创建通道时设置的帧存大小*帧存个数小于实际所需要的帧存大小*帧存个数，则解码时会失败。

解决方法

在调用hi_mpi_vdec_create_chn接口创建解码通道时，调整传入的帧存大小和帧存个数的值，即attr->frame_buf_size、attr->frame_buf_cnt参数，或者直接这两个参数设置为0，由解码器内部自适应。

5.5.4.22 昇腾虚拟化实例场景使用不含DVPP 的算力模板时，创建VDEC 通道失败

问题现象描述

无法创建VDEC视频解码通道。

Device日志示例如下：

pid 0 usr chn 0 device 0 chn 0 vf_id 1 has created chn num(0) is full, max chn num = 0

说明

EP模式下，运行解码进程后，登录Host，在有读、写、执行权限的目录下执行msnpureport -a 命令，可导出Device的日志信息。

RC模式下，登录板端环境，执行cat /proc/umap/vdec命令，可导出解码相关信息。

原因分析

从报错日志提示，可见昇腾虚拟化实例场景下最大通道数为0，怀疑算力模板中不含 DVPP，因为若算力模板中不含DVPP，则表示该算力下无DVPP能力，才会导致创建 VDEC通道失败，这种情况下的报错属于正常情况。

解决方法

1. 查询算力模板资源信息。

Ascend EP形态下，登录Host，在有读、写、执行权限的目录下执行 msnpureport -a命令导出Device的日志信息，按导出时间，进入对应时间戳的目录下，打开“module_info\dev-os-0\dvpp\dvpp_proc.log”日志查看对应vf 1下有几个vdec core。

Ascend RC形态下，登录板端环境，执行”cat /proc/umap/sys”，查看对应vf 1 下有几个vdec core。

如下图所示，vf 1下没有分配vdec core，才会导致创建VDEC通道失败，这种情况下的报错属于正常情况。

2. 若需要使用DVPP能力，可使用含DVPP能力的算力模板，算力模板信息如下所示。

表5-2 昇腾虚拟化实例配置表（Atlas 推理系列产品）

| name （切分名称） | 切分规格 | AIC 核数 （ 算力资源中的 aic ore 数量配置 ） | 内存容量 (GB) | AICPU （算力资源中的 device_aicpu 数量配置） | VPC | JPE GD | JPE GE | VE NC | VDE C |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 总资源 | 1 | 8 | 等于通过 dsmi_get_memory_info 接口获取的 memo ry_siz e取值。 | 7 | 12 | 16 | 8 | 3 | 12 |
| vir04 | 1/2 | 4 | memo ry_siz e/2 | 4 | 6 | 8 | 4 | 2 | 6 |
| vir04_3c | 1/2 | 4 | memo ry_siz e/2 | 3 | 6 | 8 | 4 | 1 | 6 |
| vir04_4c_dvpp | 1/2 | 4 | memo ry_siz e/2 | 4 | 12 | 16 | 8 | 3 | 12 |
| vir04_3c_ndvpp | 1/2 | 4 | memo ry_siz e/2 | 3 | 0 | 0 | 0 | 0 | 0 |
| vir02 | 1/4 | 2 | memo ry_siz e/4 | 2 | 3 | 4 | 2 | 1 | 3 |
| vir02_1c | 1/4 | 2 | memo ry_siz e/4 | 1 | 3 | 4 | 2 | 0 | 3 |
| vir01 | 1/8 | 1 | memo ry_siz e/8 | 1 | 1 | 2 | 1 | 0 | 1 |

说明

Atlas 推理系列产品的2P场景下，p0对应的算力模板名称如上表所示，p1对应的算力模板名称均多了p1的标记，比如：p1_vir04。

5.5.4.23 昇腾虚拟化实例场景下VDEC 通道数量达到上限，无法创建通道

问题现象描述

创建一定数量的通道后，无法继续创建vdec通道。

Device日志示例如下：

pid 0 usr chn 0 device 0 chn 0 vf_id 1 has created chn num(27) is full, max chn num = 27

说明

EP模式下，运行解码进程后，登录Host，在有读、写、执行权限的目录下执行msnpureport -a 命令，可导出Device的日志信息。

RC模式下，登录板端环境，执行cat /proc/umap/vdec命令，可导出解码相关信息。

原因分析

不同的算力模板有不同的总通道数上限，超过通道上限就无法继续创建通道。

解决方法

1. 根据所使用的算力模板查询该模板中的VDEC资源信息。

表5-3 昇腾虚拟化实例配置表（Atlas 推理系列产品）

| name （切分名称） | 切分规格 | AIC 核数 （ 算力资源中的 aic ore 数量配置 ） | 内存容量 (GB) | AICPU （算力资源中的 device_aicpu 数量配置） | VPC | JPE GD | JPE GE | VE NC | VDE C |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 总资源 | 1 | 8 | 等于通过 dsmi_get_memory_info 接口获取的 memo ry_siz e取值。 | 7 | 12 | 16 | 8 | 3 | 12 |
| vir04 | 1/2 | 4 | memo ry_siz e/2 | 4 | 6 | 8 | 4 | 2 | 6 |
| vir04_3c | 1/2 | 4 | memo ry_siz e/2 | 3 | 6 | 8 | 4 | 1 | 6 |
| vir04_4c_dvpp | 1/2 | 4 | memo ry_siz e/2 | 4 | 12 | 16 | 8 | 3 | 12 |
| vir04_3c_ndvpp | 1/2 | 4 | memo ry_siz e/2 | 3 | 0 | 0 | 0 | 0 | 0 |
| vir02 | 1/4 | 2 | memo ry_siz e/4 | 2 | 3 | 4 | 2 | 1 | 3 |
| vir02_1c | 1/4 | 2 | memo ry_siz e/4 | 1 | 3 | 4 | 2 | 0 | 3 |
| vir01 | 1/8 | 1 | memo ry_siz e/8 | 1 | 1 | 2 | 1 | 0 | 1 |

2. 根据VDEC资源信息计算通道总数上限。

解码通道总数上限=(JPEGD + VDEC) / (16 + 12) * 256.

例如vir01模板，解码通道总数上限=(2 + 1) / (16 + 12) * 256 = 27

5.5.5 JPEGE 图片编码/VENC 视频编码

5.5.5.1 调用错误的内存申请接口，导致内存地址校验出错

问题现象描述

日志报错如下：

-  日志1 device:0 chan 0, venc or jpege input buffer is invalid, make sure it has been allocated with hi_mpi_dvpp_malloc or aclDvppMalloc.

-  日志2 device:0 chan 0, venc or jpege output buffer is invalid, make sure it has been allocated with hi_mpi_dvpp_malloc or aclDvppMalloc.

-  日志3 device:0 chan 0, jpege input buffer is invalid, make sure it has been allocated with hi_mpi_dvpp_malloc or aclDvppMalloc.

-  日志4 device:0 chan 0, jpege output buffer is invalid, make sure it has been allocated with hi_mpi_dvpp_malloc or aclDvppMalloc.

可能原因

根据日志提示，是由于没有使用指定的接口申请内存。

处理步骤

使用媒体数据处理V1版本中的acldvppMalloc接口/媒体数据处理V2版本中的 hi_mpi_dvpp_malloc接口申请DVPP内存，存放JPEGE图片编码/VENC视频编码输入或输出数据。

5.5.5.2 使用正确的内存申请接口，但内存大小传值错误

问题现象描述

日志报错如下：

device:0 chan 0, output terminal address is invalid, maybe outBufSize:3110400 is invalid.

可能原因

传入的buffer size太大，超出了实际申请的buffer范围，导致内部结束地址校验出错。

处理步骤

如果内存申请接口使用正常，业务流程中dvpp内存申请接口增加地址及长度日志，检查接口hi_mpi_venc_send_frame/hi_mpi_venc_send_jpege_frame/aclvencSendFrame/acldvppJpegEncodeAsync传入buffer长度是否一致。

5.5.5.3 内存被提前释放，导致VENC 编码数据花屏

问题现象描述

编码出来的数据花屏，其他无异常日志信息。

可能原因

VENC输入内存是YUV图片数据，输入内存被踩或者被提前释放。

处理步骤

在DVPP内存释放接口处、以及hi_mpi_venc_get_stream/aclvencCallback/acldvppJpegEncodeAsync接口处，增加内存大小及地址的打印日志，确认内存释放时序，是否存在输入内存在编码完成前被提前释放的情况。

5.5.5.4 VENC 创建通道失败

问题现象描述

调用VENC创建通道的接口hi_mpi_venc_create_chn返回值非0，通道创建失败。

可能原因

导致创建通道失败可能原因有以下：

-  用户传入的通道ID超出了规定的合法范围，VENC规定通道ID在[0,255]总共256个通道。

-  用户传入的通道属性参数不在规定的合理范围内或设置了暂不支持的参数。

-  用户试图创建已经存在的通道，比如开始创建了通道号为0的通道，在这个通道还没销毁的情况下，又去创建通道号为0的通道。

处理步骤

针对分析的可能原因，请参考以下方法处理：

-  首先确定hi_mpi_venc_create_chn接口失败时返回的错误码是多少。

-  如果是0xa0088002，则说明用户传入的通道ID超出了规定的合法范围，需要用户修改通道ID在[0,255]内。

-  如果是0xa0088003或0xa0088008，则说明用户传入的通道属性参数不在规定的合理范围内或设置了暂不支持的参数，

具体是哪个参数传入有问题可以进一步查看内核日志打印，如下图所示，是传入的分辨率不正确。

[Venc]:venc_drv_check_resolution [Line]:342 max picture width (0) err! should in [128,4096]!

常见原因：

a. 入参的结构体没有进行memset初始化，导致有些参数如果没有主动设置就会是一些随机值；

b. 头文件不匹配，导致枚举类型传入和预期不符合;

c. 参数支持范围不了解，各个参数的支持范围可以详细查看《应用开发 (C&C+ +)》中的媒体数据处理接口说明。

-  如果是0xa0088004，则说明用户试图创建已经存在的通道，比如开始创建了通道号为0的通道，在这个通道还没销毁的情况下，又去创建通道号为0的通道 [Venc]:venc_create_chn [Line]:2449 device:0 chnl:0 had been created!

这种情况建议用户排查代码逻辑：（1）创建通道后是否销毁；（2）是否使用同一个通道ID创建通道。

5.5.5.5 VENC 送入待编码图像帧失败

问题现象描述

调用VENC发送帧的接口hi_mpi_venc_send_frame返回值非0，发送失败。

可能原因

导致发送帧失败可能原因有以下：

-  用户传入的图像帧参数不在规定的合理范围内或设置了暂不支持的参数。

-  用户送帧的频率太快，大于了性能的规格。

处理步骤

针对分析的可能原因，请参考以下方法处理：

-  如果是0xa0088003或0xa0088008，则说明用户传入的图像帧参数不在规定的合理范围内或设置了暂不支持的参数，

具体是哪个参数传入有问题可以进一步查看内核日志打印，如下图所示，是传入的YUV格式不正确。

[Venc]:hevc_check_pixel_format [Line]:1110 H.265 don't support format 5,should be NV12(1) or NV21(2) 常见原因：

a. 入参的结构体没有进行memset初始化，导致有些参数如果没有主动设置就会是一些随机值；

b. 头文件不匹配，导致枚举类型传入和预期不符合;

c. 参数支持范围不了解，各个参数的支持范围可以详细查看《应用开发 (C&C+ +)》中的媒体数据处理接口说明。

-  如果是0xa008800d，则说明VENC的输入空闲队列已满，此时无法再继续往内部送入数据帧，这种问题一般是由于用户送帧的频率太快，大于了芯片处理的速度，导致输入队列堆积，VENC的输入空闲队列长度为6帧，只要堆积到了6帧再继续往里送就会出现这个报错。这种情况建议用户控制调用 hi_mpi_venc_send_frame的时间间隔，比如编码帧率30fps，调用的间隔可以控制在33ms一帧。

5.5.5.6 buf_size 参数设置不合理导致视频编码异常

视频编码场景下，需通过hi_venc_attr结构体中buf_size参数值来设置编码缓冲区的内存大小，buf_size参数值设置得不合理，可能会导致视频编码耗时长或编码失败。

现象及可能原因（Ascend RC）

视频编码耗时长或编码失败的场景下，使用proc命令排查问题，proc查询结果中关键信息含义如下：EncStart表示启动编码的帧数，EndSuccessed表示成功编码的帧数， Lost和Disc（discard）表示编码失败的帧数，Recode表示重编的次数。

1. 编码进程运行过程中，登录Device。

2. 执行命令cat /proc/umap/h265e或者cat /proc/umap/h264e。

– 出现类似下面红框的现象：Lost和Disc的数量为0或很低，但是Recode的数量比较大，表示大部分帧能够编码成功，但是重编次数太多。

当实际的编码结果大小大于编码缓冲区中的可用内存大小时，编码模块会自动调整参数重编，减小编码结果数据大小。因此buf_size设置得太小，缓冲帧数少，导致出现重编的概率高，进而导致编码时延增加，帧率变低，性能下降。

– 出现类似下面红框的现象：Lost和Disc的数量比较大，同时Recode的数量也比较大，表示有比较多的帧编码失败了。

当实际的编码结果大小大于编码缓冲区中的可用内存大小时，编码模块会自动调整参数重编，减小编码结果数据大小。如果重编次数全部用完，但是编码结果大小依然大于编码缓冲区中的可用内存大小，此时编码模块会将该帧丢弃。因此buf_size设置得太小，缓冲帧数少，导致出现重编的概率高，丢帧概率高。

现象及可能原因（Ascend EP）

视频编码耗时长或编码失败的场景下，使用dvpp的proc信息排查问题，proc信息中关键信息含义如下：EncStart表示启动编码的帧数，EndSuccessed表示成功编码的帧数，Lost和Disc（discard）表示编码失败的帧数，Recode表示重编的次数。

1. 运行编码进程后，登录Host，在有读、写、执行权限的目录下执行msnpureport -a命令，导出Device的日志信息。

2. 按导出时间，进入对应时间戳的目录下，打开“module_info\dev-os-0\dvpp \dvpp_proc.log”日志：

– 出现类似下面红框的现象：Lost和Disc的数量为0或很低，但是Recode的数量比较大，表示大部分帧能够编码成功，但是重编次数太多。

当实际的编码结果大小大于编码缓冲区中的可用内存大小时，编码模块会自动调整参数重编，减小编码结果数据大小。因此buf_size设置得太小，缓冲帧数少，导致出现重编的概率高，进而导致编码时延增加，帧率变低，性能下降。

– 出现类似下面红框的现象：Lost和Disc的数量比较大，同时Recode的数量也比较大，表示有比较多的帧编码失败了。

当实际的编码结果大小大于编码缓冲区中的可用内存大小时，编码模块会自动调整参数重编，减小编码结果数据大小。如果重编次数全部用完，但是编码结果大小依然大于编码缓冲区中的可用内存大小，此时编码模块会将该帧丢弃。因此buf_size设置得太小，缓冲帧数少，导致出现重编的概率高，丢帧概率高。

处理步骤

创建编码通道时，合理设置buf_size参数，具体参见hi_venc_attr结构体中buf_size成员的说明。

5.5.5.7 VENC 编码无输出

问题现象描述

VENC通道创建，发送帧都成功，但调用VENC获取码流的接口 hi_mpi_venc_get_stream返回0xa008800e，获取不到编码后码流数据。

可能原因

可能原因有以下：

-  用户传入的图像帧内存不是使用dvpp内存申请接口hi_mpi_dvpp_malloc申请的。

-  用户传入的图像帧内存和分辨率不匹配。

-  OS内存管理出现问题。

处理步骤

针对分析的可能原因，请参考以下方法处理：

-  查看日志是否有出现看门狗相关的打印，如下图所示，如果出现看门狗，基本可以确认是内存使用存在问题 [Chnl]:chnl_watch_dog_timer_isr [Line]:1141 find VEDU_0  down,now reset it [Chnl]:chnl_watch_dog_blackbox [Line]:1097 vpu_id is 0, venc watchdog fail enter blackbx

-  排查用户代码中输入图像帧的内存申请方式，如果不是使用dvpp内存申请接口 hi_mpi_dvpp_malloc申请的，VENC芯片将无法正常访问该内存，导致编码无输出，需要修改为使用hi_mpi_dvpp_malloc申请输入内存。

-  排查输入图像帧的内存和分辨率是否不匹配，比如NV12或NV21格式的YUV，一帧图像大小为宽x高x1.5，如果实际送给VENC的内存大小比设置的分辨率宽x高 x1.5小的话，会产生访问越界等不可预期的行为，也会导致编码无输出。需要保证申请的内存大小和实际设置的分辨率参数匹配。

-  如果以上排查都不存在问题，可能是OS的内存管理出现问题。您可以获取日志后单击Link联系技术支持。

5.5.5.8 播放VENC 编码的码流，亮暗与原始YUV 不一致

问题现象描述

用户使用第三方播放器播放经过VENC编码的码流，发现编码后的码流亮暗与原始YUV 不一致。

可能原因

由于播放器的渲染效果不可控，播放器在解码、显示码流内容时，播放器的目标像素值域范围与VENC编码时设置的video_full_range_flag标志位不一致，导致发生像素值域映射，进而出现码流亮暗与原始YUV不一致。

关于full_range的原理介绍请参见参考信息。

处理步骤

不建议用播放器验收亮暗效果，因为播放器的渲染效果不可控，建议将VENC码流解码为YUV文件后再与原始YUV对比，同时需确保编码和解码时使用一致的 video_full_range_flag标志位。

1. 在VENC编码时，指定video_full_range_flag参数值。

在Atlas 推理系列产品上，对于H.264、H.265码流，当前VENC编码时 video_full_range_flag默认值为0（表示limited_range）。

在Atlas 200I/500 A2 推理产品上，对于H.265码流，当前VENC编码时 video_full_range_flag默认值为0（表示limited_range）；对于H.264码流，当前 VENC编码时video_full_range_flag默认值为1（表示full_range）。

若默认值不满足要求，用户可以调用hi_mpi_venc_set_h264_vui或 hi_mpi_venc_set_h265_vui接口修改video_full_range_flag参数值。

2. 确认VENC编码后码流的video_full_range_flag标志位。

通过码流分析工具查看SPS字段的video_full_range_flag，flag=1表示原始YUV是 full_range的，flag=0表示是limited_range的。

3. 解码时指定video_full_range_flag，然后再将解码后YUV文件与原始YUV对比亮暗。

不同解码器的video_full_range_flag使用方式不同，此处仅以FFmpeg为例，可以通过-vf参数指定目标输出video_full_range_flag，默认为输出limited_range。

此处以ffmpeg为例，示例指令如下，供参考：

ffmpeg -i ${instream} -pix_fmt nv12 -vf scale=out_range=full/limited -y ${outyuv}

此处举例说明亮暗对比情况。现在的YUV一般都是full_range的，暂时排除源YUV 本身为limited_range的情况，考虑Venc和FFmpeg参数组合4种情况，vui表示 VENC编码时设置的video_full_range_flag，ffmpeg表示FFmpeg解码时设置的 video_full_range_flag：

– vui0_ffmpeg0和vui1_ffmpeg1结果一致，并且对比过源YUV也是一致的， 这是因为vui和ffmpeg参数一致，直接解压输出YUV；

– vui0_ffmpeg1图像“更暗”，这是因为ffmpeg认为需要从limited_range转换为full_range，所以对像素值分布进行了往两侧拉伸，而该场景本身偏暗， 像素值更多地往0值靠拢，表现为变暗；

– vui1_ffmpeg0图像“更亮”，因为ffmpeg做了标准的值域压缩，从0~255压到16~235，图中大量低像素值往中间区间抬升，图像表现为变亮。

参考信息

电视机一般支持240个色阶，从16~255，也就是limited_range，对应YUV值域： Y[16, 235]，UV [16, 240]。

现代电脑显示支持255个色阶，从0~255，也就是full_range，对应YUV值域：YUV[0, 255]。

以下标记等价，是在不同软件或者模块中各自的表达方式：

-  “full range” = “jpeg” = “pc” = “cg” = “high rgb”

-  “limited range” = “mpeg” = “tv” = “broadcast” = “low rgb”

H.265码流中VUI字段的video_full_range_flag = 0表示源YUV是limited_range， video_full_range_flag = 1表示源YUV是full_range。注意这个标记位不影响VENC编码过程，编码生成的码流数据只由输入YUV的实际像素值决定，编码阶段不会发生像素值映射。

例如，ffmpeg解码时会判断源YUV格式和输出YUV格式是否匹配，仅在两者不匹配时触发像素值重映射。当原始YUV是full_range的，此时VENC编码设置了 video_full_range_flag = 1，若ffmpeg解码输出YUV格式是limited_range的，它发现 YUV格式从full_range降为limited_range，于是在解码后对像素值进行了映射，从 [0, 255] 缩小到 [16, 235]，此时就会发现解出来的YUV和原始YUV存在亮暗差异。

---

## 5.6 Camera处理图片问题

5.6 Camera 处理图片问题

5.6.1 Camera 找不到设备

适用场景

-  业务场景：Camera出图

-  适用处理器：Atlas 200I/500 A2 推理产品

-  处理器形态：EP、RC

问题现象描述

显示open ISP device error! 返回错误码0xa01c8040。

可能原因

没有插入isp ko。

处理步骤

步骤1 lsmod检查ko的插入情况。

步骤2 执行以下命令重新插入ao相关的ko。

insmod /var/davinci/driver/drv_isp.ko

步骤3 再次执行Camera业务。

----结束

5.6.2 Camera 不出图

适用场景

-  业务场景：Camera出图

-  适用处理器：Atlas 200I/500 A2 推理产品

-  处理器形态：EP、RC

问题现象描述

取Sensor数据失败，创建ISP失败，日志中有类似的打印信息：

```
[imx477_sensor_ctl.c:121][sensor]viPipe:0, addr:100, data:0
[imx477_sensor_ctl.c:149][sensor]I2C WRITER DATA error!
[imx477_sensor_ctl.c:209][sensor]imx477 vipipe:0, i2caddr:256,i2cval
```

可能原因

sensor没有安装好，或者sensor型号与预期设置不匹配。

处理步骤

步骤1 插拔sensor，或者检查相应配置。

步骤2 如果步骤步骤1无法解决，替换新sensor设备。

步骤3 再次启动Camera。

----结束

5.6.3 Camera 一直丢帧，无图片dump 出来

适用场景

-  业务场景：Camera出图，同时dump raw和yuv图片

-  适用处理器：Atlas 200I/500 A2 推理产品

-  处理器形态：EP、RC

问题现象描述

反复刷屏打印：pipe x chn x get buffer fail,hi_size xxxx!

可能原因

申请的pipe depth小于或者等于dump raw depth，导致无多余buffer送给后端chn。

处理步骤

步骤1 查看相关depth数，修改相关属性，确保pipe depth + chn attr depth - dump_attr

depth大于零即可。

步骤2 再次启动Camera。

----结束

5.6.4 Camera 出图效果不对

适用场景

-  业务场景：Camera出图，dump图片

-  适用处理器：Atlas 200I/500 A2 推理产品

-  处理器形态：EP、RC

问题现象描述

dump图片后发现图片为花图。

可能原因

检查pixel format和看图工具的pixel format是否一致，分辨率大小是否一致。

处理步骤

步骤1 检查pixel format和看图工具的pixel format，例如：YUV420，则选择对应420格式和

分辨率。

步骤2 设置完成后，再次启动Camera。

----结束

---

## 5.7 Audio处理声音问题

5.7 Audio 处理声音问题

5.7.1 无法正常播音

适用场景

-  业务场景：播音

-  适用处理器：Atlas 200I/500 A2 推理产品

-  处理器形态：EP、RC

问题现象描述

在执行播音业务时，不能正常播音，并产生报错，返回错误码0xa0168009。

sample_comm_audio_start_ao: hi_mpi_ao_set_pub_attr(2) failed with 0xa0168009!

可能原因

没有插入播音相关的ko。

处理步骤

步骤1 lsmod检查ko的插入情况。

步骤2 执行以下命令重新插入ao相关的ko。

insmod /var/davinci/driver/drv_ao.ko

步骤3 再次执行播音命令。

----结束

5.7.2 播音属性设置无效

适用场景

-  业务场景：播音

-  适用处理器：Atlas 200I/500 A2 推理产品

-  处理器形态：EP、RC

问题现象描述

在初始化播音相关参数时失败，并产生报错，返回错误码0xa0168003或者 0xa016800c。

sample_comm_audio_start_ao: hi_mpi_ao_set_pub_attr(2) failed with 0xa0168003!

可能原因

播音涉及到的参数设置有误。

处理步骤

步骤1 检查Audio接口中各个输入参数（例如位宽、采样率、声道数等）是否在范围之内，若

这些参数值不在取值范围内，需修改至有效范围内。

步骤2 再次执行播音命令。

----结束

5.7.3 播音音调、语速不对

适用场景

-  业务场景：播音

-  适用处理器：Atlas 200I/500 A2 推理产品

-  处理器形态：EP、RC

问题现象描述

执行播音命令之后，pcm音频文件被成功读取，音乐播放有声音，但速度变慢或者变快，对应的音调变低或变高。

例如：原始pcm为单音正弦波，频率为1kHz。

经过播放之后频率变为2kHz，播放速度变快，音调变高。

可能原因

播音的参数设置与pcm音频文件的格式不一致。由于pcm文件是raw数据，不带文件头，所以无法单从数据中获取声道、位宽、采样率等信息。例如pcm文件是单声道文件，但是以双声道的方式读取文件，那么播放速度就会是正常的两倍，对应的音调也会变高。

处理步骤

步骤1 检查Audio接口中的声道、位宽等参数是否与pcm文件的参数一致。

步骤2 修改位宽、采样率、声道数并设置属性。

步骤3 再次执行播音命令。

----结束

5.7.4 音量调节失效

适用场景

-  业务场景：播音/录音时调节音量

-  适用处理器：Atlas 200I/500 A2 推理产品

-  处理器形态：EP、RC

问题现象描述

在执行播音或者录音的音量调节时，发现音量并无变化，音量调节失败。

可能原因

1. 音量调节超出范围，目前支持对播音、录音的左右声道分别进行音量调节，控制音量的参数范围为0~127，如果超过范围则会报错，音量调节失败。 HI_ACODEC_SET_ADCL_VOLUME failed!

2. 播音时误用录音的音量调节接口，或者在录音时误用播音的音量调节接口。

处理步骤

步骤1 检查Audio接口中的音量调节范围是否配置正确。

步骤2 确认播音时调用的是DAC相关的接口调节音量，录音时调用ADC相关的接口调节音

量。

步骤3 再次执行播音/录音命令。

----结束

---

## 5.8 HDMI显示数据问题

5.8 HDMI 显示数据问题

5.8.1 HDMI OPEN 失败

适用场景

-  业务场景：通过HDMI接口送显

-  适用处理器：Atlas 200I/500 A2 推理产品

-  处理器形态：EP、RC

问题现象描述

在执行HDMI接口送显业务时，在日志中产生如下HDMI OPEN失败的用户态错误：

```
[ERROR] DSS(4808,vo_test_nvr_hdmi_hi_test):1970-01-01-08:31:51.173.346 [mpi_hdmi_com.c:338][lib_hdmi]
[mpi_hdmi_com_open]:HDMI device not init
```

可能原因

调用hi_mpi_hdmi_open接口前没有调用hi_mpi_hdmi_init接口。

处理步骤

步骤1 检查用例中hi_mpi_hdmi_open接口、hi_mpi_hdmi_init接口的调用顺序，修正用例。

步骤2 再次执行hdmi接口送显用例。

----结束

5.8.2 HDMI 与VO 模块多进程时报错

适用场景

-  业务场景：通过vo模块及HDMI接口送显

-  适用处理器：Atlas 200I/500 A2 推理产品

-  处理器形态：EP、RC

问题现象描述

在执行通过VO模块及HDMI接口送显业务时，在日志中产生如下的不支持多进程错误。

```
[ERROR] KERNEL(3720,sklogd):2023-01-01-08:52:26.632.632 [klogd.c:246][3146.786343] [drv_vo][ERR]
[vo_open:433]:VO functions must work in the same pid!!!
[ERROR] KERNEL(3720,sklogd):2023-01-01-08:52:26.632.666 [klogd.c:246][3146.786375] [drv_vo][ERR]
[vo_open:433]:VO functions must work in the same pid!!!
[ERROR] KERNEL(3720,sklogd):2023-01-01-08:52:26.647.470 [klogd.c:246][3146.793796] [drv_vo][ERR]
[vo_open:433]:VO functions must work in the same pid!!!
[ERROR] KERNEL(3720,sklogd):2023-01-01-08:52:26.662.320 [klogd.c:246][3146.801217] [drv_vo][ERR]
[vo_open:433]:VO functions must work in the same pid!!!
[ERROR] KERNEL(3720,sklogd):2023-01-01-08:52:26.662.343 [klogd.c:246][3146.808650] [drv_vo][ERR]
[vo_open:433]:VO functions must work in the same pid!!!
[ERROR] KERNEL(3720,sklogd):2023-01-01-08:52:26.662.353 [klogd.c:246][3146.816065] [drv_vo][ERR][vo
open:433]:VO functions must work in the same pid!!!
[ERROR] DSS(5303,vo test nvr hdmi hi test):2023-01-01-08:52:26.669.726 [mpi hdmi com.c:264][Lib_hdmi]
[mpi hdmi_com_init]:open HDMI err.
[ERROR] KERNEL(3720,sklogd):2023-01-01-08:52:26.678.229 [klogd.c:246][3146.823479] [drv_hdmi][ERR]
[hdmi file open:2750]:HDMI functions must work in the same pid!!!
[ERROR] KERNEL(3720,sklogd):2023-01-01-08:52:38.192.079 [klogd.c:246][3158.345748] [drv_vo][ERR]
[vo_open:433]:VO functions must work in the same pid!!!
[ERROR] KERNEL(3720,sklogd):2023-01-01-08:52:38.192.199 [klogd.c:246][3158.345800] [drv_vo][ERR]
[vo_open:433]:VO functions must work in the same pid!!!
[ERROR] KERNEL(3720,sklogd):2023-01-01-08:52:38.207.148 [klogd.c:246][3158.353257] [drv_vo][ERR]
[vo_open:433]:VO functions must work in the same pid!!!
```

可能原因

有其他调用了VO、HDMI接口的用例在后台执行。

处理步骤

步骤1 检查是否通过mobax等软件开启了多个端口并正在执行调用了VO、HDMI接口的用

例。

步骤2 检查后台是否有其他调用了VO、HDMI接口的用例，命令: ps -elf。

步骤3 关闭其他调用了VO、HDMI接口的用例。

步骤4 再次执行通过VO模块及HDMI接口送显业务用例。

----结束

5.8.3 HDMI 接口无显示

适用场景

-  业务场景：通过HDMI接口送显

-  适用处理器：Atlas 200I/500 A2 推理产品

-  处理器形态：EP、RC

问题现象描述

在执行通过VO模块及HDMI接口送显业务时，HDMI接口不显示，且无报错日志。

可能原因

可能存在以下原因：

-  用例最后没有调用hi_mpi_hdmi_start接口来开启具体的hdmi接口，或者开启错误。

-  用例中设置hdmi属性、信息帧相关参数错误。

-  显示器不支持当前分辨率。

处理步骤

步骤1 检查是否调用了hi_mpi_hdmi_start接口来开启具体的hdmi接口，或者开启错误。

步骤2 排查用例参数，信息帧（avi infoframe）里面的时序信息（video_format），属性

hi_hdmi_attr里面的时序参数（timing_mode）、像素时钟参数（pix_clk）是否与前级 （vo模块）输出不符合。

步骤3 读取当前显示器的edid信息，确认显示器是否支持当前分辨率，如果不支持，需要更

换支持该分辨率的显示器。

步骤4 再次执行通过HDMI接口送显业务用例。

----结束

---

## 5.9 编译/执行AI应用问题

5.9 编译/执行AI 应用问题

5.9.1 编译运行应用样例报错，提示找不到头文件或库文件

问题现象描述

获取samples仓的样例代码（以图片分类应用为例）：

```
●
编译源码时，提示找不到头文件acl.h，报错片段举例如下：
 fatal error: acl/acl.h: No such file or directory
 #include "acl/acl.h"
          ^~~~~~~~~~~
compilation terminated.
CMakeFiles/main.dir/build.make:62: recipe for target 'CMakeFiles/main.dir/main.cpp.o' failed
make[2]: *** [CMakeFiles/main.dir/main.cpp.o] Error 1
CMakeFiles/Makefile2:67: recipe for target 'CMakeFiles/main.dir/all' failed
make[1]: *** [CMakeFiles/main.dir/all] Error 2
Makefile:129: recipe for target 'all' failed
●
编译源码时，提示找不到库文件libascendcl.so（报错中的-lascendcl，-l表示查找
库文件，ascendcl前后分别加上lib和.so组成库文件的名称libascendcl.so），报错
片段举例如下：
/usr/bin/ld: cannot find -lascendcl
collect2: error: ld returned 1 exit status
CMakeFiles/main.dir/build.make:94: recipe for target '/home/HwHiAiUser/sample/
resnet50_firstapp/out/main' failed
make[2]: *** [/home/HwHiAiUser/sample/resnet50_firstapp/out/main] Error 1
CMakeFiles/Makefile2:67: recipe for target 'CMakeFiles/main.dir/all' failed
make[1]: *** [CMakeFiles/main.dir/all] Error 2
Makefile:129: recipe for target 'all' failed
```

原因分析

编译应用源码依赖定义acl接口的头文件和库文件，本样例是通过分别配置 {DDK_PATH}、{NPU_HOST_LIB}环境变量来查找头文件、库文件，当前报错提示找不到头文件、库文件，则可能是{DDK_PATH}、{NPU_HOST_LIB}环境变量配置得不正确。

解决方法

步骤1 登录编译源码的环境，分别使用如下命令查看{DDK_PATH}、{NPU_HOST_LIB}环境变

量的值。

-  查看{DDK_PATH}环境变量的值： echo $DDK_PATH

若无回显信息，则环境变量未配置，跳转到步骤4配置该环境变量。

-  查看{NPU_HOST_LIB}环境变量的值： echo $NPU_HOST_LIB

若无回显信息，则环境变量未配置，跳转到步骤4配置该环境变量。

步骤2 根据步骤1中获取到的{DDK_PATH}环境变量值，检查对应路径下是否存在头文件。

样例中的编译脚本会根据“{DDK_PATH}环境变量值/runtime/include/acl”目录查找编译依赖的头文件，因此可先检查“{DDK_PATH}环境变量值/runtime/include/acl” 路径是否存在，若存在，则检查该路径下的acl.h头文件是否存在；若路径或头文件有一个不存在，则需要重新配置{DDK_PATH}环境变量，跳转到步骤4。

进入到{DDK_PATH}环境变量配置的路径下，命令示例如下： cd $DDK_PATH

步骤3 根据步骤1中获取到的{NPU_HOST_LIB}环境变量值，检查对应路径下是否存在库文

件。

样例中的编译脚本会根据{NPU_HOST_LIB}环境变量指向的路径查找编译依赖的库文件，因此可先检查{NPU_HOST_LIB}环境变量指向的路径是否存在，若存在，则检查该路径下的libascendcl.so库文件是否存在；若路径或库文件有一个不存在，则需要重新配置{NPU_HOST_LIB}环境变量，跳转到步骤4。

进入到{NPU_HOST_LIB}环境变量配置的路径下，命令示例如下： cd $NPU_HOST_LIB

步骤4 配置环境变量。

编译脚本会根据“{DDK_PATH}环境变量值/runtime/include/acl”目录查找编译依赖的头文件，根据{NPU_HOST_LIB}环境变量指向的目录查找编译依赖的库文件。

${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。以root用户安装为例，安装后文件默认存储路径为：/usr/local/Ascend/cann。

-  当开发环境与运行环境的操作系统架构相同时，配置示例如下所示： export DDK_PATH=${INSTALL_DIR} export NPU_HOST_LIB=$DDK_PATH/runtime/lib64/stub

-  当开发环境与运行环境的操作系统架构不同时，配置示例如下所示：

例如，当开发环境为X86架构、运行环境为AArch64架构时，则涉及交叉编译，需在开发环境上安装AArch64架构的软件包，将{DDK_PATH}环境变量的路径指向 AArch64架构的软件包安装目录（如下所示），便于使用与运行环境架构相同的软件包中的头文件和库文件来编译代码。

```
export DDK_PATH=${INSTALL_DIR}/arm64-linux
export NPU_HOST_LIB=$DDK_PATH/runtime/lib64/stub
```

说明

-  您可以登录对应的环境，执行uname -a命令查询其操作系统的架构。

-  如果不清楚头文件acl.h、库文件libascendcl.so所在的路径，也可以使用find -name "filename"命令查找文件路径，再配置环境变量。

----结束

5.9.2 执行应用程序的权限不足导致acl 接口初始化报错

问题现象描述

用户进程报错并退出。

查看应用类日志，提示获取Device信息失败，最终导致初始化失败，日志片段示例如下：

```
[ERROR] RUNTIME(89696,main):2023-03-07-17:13:27.994.635 [runtime.cc:1065]89696 CheckHaveDevice:
[INIT][DEFAULT]Call halGetDeviceInfo failed: drvRet=4, module type=0, info type=1.
[ERROR] ASCENDCL(89696,main):2023-03-07-17:13:27.994.723 [acl.cpp:164]89696 aclInit: [INIT][DEFAULT]
[Init][Version]init soc version failed, ret = 507008
[ERROR] RUNTIME(89696,main):2023-03-07-17:13:27.994.774 [api_impl.cc:3490]89696
GetDevErrMsg:report error module_type=3, module_name=EE8888
[ERROR] RUNTIME(89696,main):2023-03-07-17:13:27.994.798 [api_impl.cc:3490]89696 GetDevErrMsg:ctx is
NULL!
[ERROR] RUNTIME(89696,main):2023-03-07-17:13:27.994.827 [api_impl.cc:3546]89696 GetDevMsg:Failed
to GetDeviceErrMsg, retCode=0x7070001.
[ERROR] RUNTIME(89696,main):2023-03-07-17:13:27.994.849 [logger.cc:1348]89696
GetDevMsg:GetDeviceMsg failed, getMsgType=0.
[ERROR] RUNTIME(89696,main):2023-03-07-17:13:27.994.888 [api_c.cc:3595]89696
rtGetDevMsg:ErrCode=107002, desc=[context pointer null], InnerCode=0x7070001
[ERROR] RUNTIME(89696,main):2023-03-07-17:13:27.994.910 [error_message_manage.cc:49]89696
FuncErrorReason:report error module_type=3, module_name=EE8888
[ERROR] RUNTIME(89696,main):2023-03-07-17:13:27.994.932 [error_message_manage.cc:49]89696
FuncErrorReason:rtGetDevMsg execute failed, reason=[context pointer null]
EL0003: The argument is invalid.
        Solution: Try again with a valid argument.
        TraceBack (most recent call last):
        [Init][Version]init soc version failed, ret = 507008[FUNC:ReportInnerError][FILE:log_inner.cpp]
[LINE:145]
        ctx is NULL![FUNC:GetDevErrMsg][FILE:api_impl.cc][LINE:3490]
        rtGetDevMsg execute failed, reason=[context pointer null][FUNC:FuncErrorReason]
[FILE:error_message_manage.cc][LINE:49]

[ERROR] acl init failed
[ERROR] Sample init resource failed
```

原因分析

可能存在以下原因：

-  Device状态异常，未正常启动。

-  执行应用程序的用户权限不足，无法查询Device信息。

解决办法

1. 首先，确认Device是否正常启动。

a. 以root用户登录安装Driver包的环境，执行以下命令查询其安装路径。 cat /etc/ascend_install.info

在该文件中，Driver_Install_Path_Param表示Driver包的安装路径。

b. 进入Driver安装路径，使用upgrade-tool工具查看下Device侧运行文件系统版本，如果能正常查询，则说明Device侧已经正常启动。 ./upgrade-tool --device_index -1 --system_version

正常查询返回信息类似如下：

2. 其次，检查运行应用程序的用户权限是否正确。

要求运行应用程序的用户，需与Driver运行用户在一个属组内。在“cat /etc/passwd”文件中，可查看用户属组，Driver的默认运行用户为HwHiAiUser。

修改用户属组的命令示例如下：

usermod -g 组名 用户名

3. 如果以上方法解决不了问题，则需要参考如下步骤获取日志，联系技术支持。您可以获取日志后单击Link联系技术支持。

a. 登录到运行应用程序的环境，执行如下命令将日志级别设置为Debug。 export ASCEND_GLOBAL_LOG_LEVEL=0

b. 重新运行应用程序。

c. 从日志存放路径下获取应用类日志。

存放日志的默认路径为“$HOME/ascend/log”。

d. 使用msnpureport工具，获取指定Device上的Debug日志。

命令示例如下，其中deviceID需要设置为指定Device的ID：

msnpureport -g debug -d deviceID

5.9.3 acl 接口执行无输出无报错

问题现象描述

调用acl时，无接口报错，但是没得到预期结果。

可能原因

-  执行acl接口过程中链接到了stub中的so。

-  异步场景下，在拷贝输出数据时没有做流同步。

处理步骤

针对第一种情况：使用ldd命令查看执行文件链接的so是否正确，保证链接了有效的 so。

针对第二种情况：对于异步接口，主机线程调用异步接口后仅代表下发任务，在任务未完成前，异步接口已向主机线程返回成功。用户需要调用显式同步接口（例如 aclrtSynchronizeStream）阻塞主机线程，等待任务完成，否则可能会导致训练或推理等业务异常、Device断链掉卡等未知情况。

5.9.4 APP 使用dvpp 接口编译失败

问题现象描述

编译提示DVPP的相关接口未定义，编译报错，日志关键字包括：undefined reference to ***

原因分析

分析上述日志信息，可能存在以下故障原因：

DVPP相关接口打包到libacl_dvpp.so中，测试用例使用了DVPP的相关接口，但没有链接libacl_dvpp.so。

解决方法

针对分析的可能原因，可以参考下面步骤处理：

排查测试用例是否使用了预处理的接口，但未链接libacl_dvpp.so。如果未链接，需要在编译文件中链接libacl_dvpp.so。

需要排查CmakeLists中的target_link_libraries()选项是否连接了acl_dvpp这个target。

示例：

```
add_executable(main
utils.cpp
main.cpp)
target_link_libraries(main
ascendcl acl_dvpp stdc++)
```

---

## 6.1 使用说明

6.1 使用说明

错误码以6位字符形式体现，例如E10035，其中：

-  第1位表示级别，分为E、W、I，分别表示错误、告警、提示类。

-  第2位表示模块：

– 1：GE

– 2：FE

– 3：AI CPU

– 4：TE Fusion

– 7：Vector算子插件

– 8：Vector算子

– B：TBE Pass编译工具

– C：Auto Tune

– D：RLTune

– E：Runtime

– F：LxFusion&AutoDeploy

– G：AOE

– H：ACL

– I：HCCL

– J：HCCP

– K：Profiling

– L：Driver

– M：队列调度

– N：DVPP

– O：AMCT

– P：Dump

– Z：算子公共错误码和算子API执行接口错误码（例如aclnn类算子API）

-  剩下4位表示错误码，0000~8999为用户类错误，9000~9999为内部错误码。

由于场景不同、用例不同、发生故障的原因不同，造成打印的错误码信息有区别，因此，本文中以[%s]变量形式替代实际的打印日志，[%s]替代的实际日志以屏幕打印为准。例如E10035错误码信息在手册中的表示形式为：

The [--dynamic_batch_size], [--dynamic_image_size], or [--dynamic_dims] argument has [%s] profiles, which is less than the minimum [%s].

用户界面实际报错示例如下，会将[%s]变量替换为实际的信息：

The [--dynamic_batch_size], [--dynamic_image_size], or [--dynamic_dims] argument has [1] profiles, which is less than the minimum [2].

说明

-  异步任务执行场景下，例如连续下发多个算子执行任务，可能会有多个算子报错，错误信息中可能包含多个算子错误，用户需从首报错算子开始排查问题。

-  一般情况下，E*9***表示系统内部错误码，内部错误码需要联系华为进行故障排查。您可以获取日志后单击Link联系技术支持。

-  本文介绍的错误码相关信息已在屏显报错时全部展示，包括可能的原因、解决方案等，因此，本处仅将相关内容罗列供参考。

---

## 6.2 GE Errors

6.2 GE Errors

6.2.1 E10001 Invalid_Argument

Symptom

Value %s for parameter %s is invalid. Reason: %s

Solution

N/A

6.2.2 E10002 Invalid_Argument_Tensor_Input_Shape

Symptom

Value %s for parameter --input_shape is invalid. Reason: %s. The value must be formatted as %s.

Solution

The valid format is input_name1:n1,c1,h1,w1;input_name2:n2,c2,h2,w2. Replace input_name with node names. Ensure that the shape values are integers.

6.2.3 E10003 Invalid_Argument

Symptom

Value %s for parameter --%s is invalid. Reason: %s

Solution

N/A

6.2.4 E10004 Invalid_Argument

Symptom

Value for --%s is empty.

Solution

Set a valid parameter value.

6.2.5 E10005 Invalid_Argument

Symptom

Value %s for parameter --%s is invalid. The value must be either true or false.

Solution

Set a valid parameter value. The parameter value can only be true or false.

6.2.6 E10006 Invalid_Argument

Symptom

Value %s for parameter --%s is invalid. The value must be either 1 or 0.

Solution

Set a valid parameter value. The parameter value can only be 1 or 0.

6.2.7 E10007 Invalid_Argument

Symptom

--%s is required. The value must be %s.

Solution

Set a valid parameter value.

6.2.8 E10008 Invalid_Argument

Symptom

--weight must not be empty when --framework is set to 0 (Caffe).

Solution

1. If the source model framework is Caffe, try again with a valid --weight argument.

2. If the source model framework is not Caffe, try again with a valid --framework argument.

6.2.9 E10009 Invalid_Argument_Tensor_Dynamic_Shape

Symptom

--dynamic_batch_size, --dynamic_image_size, --input_shape_range, and --dynamic_dims are mutually exclusive.

Solution

1. In dynamic shape scenarios, include only one of these options in your command line.

2. In static shape scenarios, remove these options from your command line.

6.2.10 E10010 Invalid_Argument

Symptom

Value %s for parameter --log is invalid.

Solution

Select the value from debug, info, warning, error, and null.

6.2.11 E10011 Invalid_Argument_Tensor_Input_Shape

Symptom

Value %s for parameter --input_shape is invalid. Shape values must be positive integers. The error value in the shape is %s.

Solution

1. In static shape scenarios, set the shape values in --input_shape to positive integers.

2. In dynamic shape scenarios, add the related dynamic-input option in your command line, such as --dynamic_batch_size, --dynamic_image_size, or --dynamic_dims.

6.2.12 E10012 Invalid_Argument_Tensor_Input_Shape

Symptom

--dynamic_batch_size is included, but the dimension count of the dynamic-shape input configured in --input_shape is less than 1.

Solution

1. In static shape scenarios, remove the --dynamic_batch_size option from your command line.

2. In dynamic shape scenarios, set the corresponding axis of the dynamic-shape input in --input_shape to -1.

6.2.13 E10013 Invalid_Argument

Symptom

Value %s for --%s is out of range.

Solution

Run the "atc -h" command to view the usage. For details, see ATC Instructions.

6.2.14 E10014 Invalid_Argument

Symptom

Value %s for parameter --%s is invalid.

Solution

Run the "atc -h" command to view the usage. For details, see ATC Instructions.

6.2.15 E10016 Invalid_Argument_Operator_Name

Symptom

Opname %s specified in --%s is not found in the model. Confirm whether this node name exists, or the node is not split with the specified delimiter ';'.

Solution

Specify the name of an existing node in the graph.

6.2.16 E10017 Invalid_Argument

Symptom

Input Op %s specified in --%s is invalid. The Op type must be Data.

Solution

N/A

6.2.17 E10018 Invalid_Argument_Tensor_Dynamic_Shape

Symptom

Value %s for shape %s is invalid. When --dynamic_batch_size is included, only batch size N can be -1 in --input_shape.

Solution

Try again with a valid --input_shape argument. Make sure that non-batch size axes are not -1.

6.2.18 E10019 Invalid_Argument_Tensor_Input_Shape

Symptom

When --dynamic_image_size is included, only the height and width axes can be -1 in --input_shape.

Solution

Try again with a valid --input_shape argument. Make sure that axes other than height and width are not -1.

6.2.19 E10020 Invalid_Argument

Symptom

Value %s for parameter --dynamic_image_size is invalid.

Solution

The value must be formatted as "imagesize1_height,imagesize1_width;imagesize2_height,imagesize2_width". Make sure that each profile has two dimensions.

6.2.20 E10021 Invalid_Argument

Symptom

Path for parameter --%s is too long. Keep the length within %s.

Solution

The path name exceeds the maximum length. Specify a valid path name.

6.2.21 E10022 Invalid_Argument

Symptom

Path %s for parameter --%s does not include the file name.

Solution

Add the file name to the path.

6.2.22 E10023 Invalid_Argument

Symptom

Value %s for parameter --singleop is invalid.

Possible Cause

The path does not exist or the file name is incorrect.

Solution

Check whether the input file exists.

6.2.23 E10024 Invalid_Argument

Symptom

Failed to open file %s specified by --singleop.

Solution

Check the owner group and permission settings and ensure that the user who runs the ATC command has enough permission to open the file.

6.2.24 E10025 Invalid_Argument

Symptom

File %s specified by --singleop is not a valid JSON file. Reason: %s.

Solution

Check that the file is in valid JSON format.

6.2.25 E10026 Invalid_Argument

Symptom

The Op name is empty in the file specified by --singleop.

Solution

Check that the Op name is not empty in the file.

6.2.26 E10027 Invalid_Argument

Symptom

Attribute %s of %s tensor %s for Op %s is invalid when --singleop is specified.

Solution

Try again with a valid tensor dtype and format.

6.2.27 E10029 Invalid_Argument

Symptom

Attribute name of Op %s is empty in the file specified by --singleop.

Solution

Check that the Op attribute name is not empty in the file.

6.2.28 E10030 Invalid_Argument

Symptom

There is an invalid value for attribute name %s of Op %s in the file specified by --singleop.

Solution

Check that the Op attribute value is valid in the file.

6.2.29 E10031 Invalid_Argument_Tensor_Input_Shape

Symptom

--dynamic_batch_size is included, but none of the nodes specified in --input_shape has a batch size equaling -1.

Possible Cause

As --dynamic_batch_size is included, ensure that at least one of the nodes specified in --input_shape has a batch size equaling -1.

Solution

1. In static shape scenarios, remove the --dynamic_batch_size option from your command line.

2. In dynamic shape scenarios, set the corresponding axis of the dynamic-shape input in --input_shape to -1.

6.2.30 E10032 File_Operation_Error_Parse

Symptom

Parse json file %s failed. Reason: %s.

Solution

Check whether the json file is valid.

6.2.31 E10034 Invalid_Argument

Symptom

Nodes (for example, %s) connected to AIPP must not be of type fp16.

Solution

1. To enable AIPP, remove the nodes connected to AIPP from the --input_fp16_nodes argument.

2. If AIPP is not required, remove the --insert_op_conf option from your ATC command line.

6.2.32 E10035 Invalid_Argument_Tensor_Dynamic_Shape

Symptom

--dynamic_batch_size, --dynamic_image_size, or --dynamic_dims has %s profiles, which is less than the minimum %s.

Solution

Ensure that the number of profiles configured in --dynamic_batch_size, --dynamic_image_size, or --dynamic_dims is at least the minimum.

6.2.33 E10036 Invalid_Argument_Tensor_Dynamic_Shape

Symptom

--dynamic_batch_size, --dynamic_image_size, or --dynamic_dims has %s profiles, which is greater than the maximum %s.

Solution

Ensure that the number of profiles configured in --dynamic_batch_size, --dynamic_image_size, or --dynamic_dims is at most the maximum.

6.2.34 E10037 Invalid_Argument_Tensor_Dynamic_Shape

Symptom

The profiles configured in --dynamic_batch_size, --dynamic_image_size, or --dynamic_dims have inconsistent dimension counts. A profile has %s dimensions while another has %s dimensions.

Solution

Ensure that the profiles configured in --dynamic_batch_size, --dynamic_image_size, or --dynamic_dims have the same dimension count.

6.2.35 E10038 Invalid_Argument_Tensor_Dynamic_Shape

Symptom

Dimension size %s is invalid. The value must be greater than 0.

Solution

Set the shape values of each profile to positive in --dynamic_batch_size, --dynamic_image_size, or --dynamic_dims.

6.2.36 E10039 Invalid_Argument_Tensor_Dynamic_Shape

Symptom

The --dynamic_batch_size, --dynamic_image_size, or --dynamic_dims argument have duplicate profiles.

Solution

Check that the profiles configured in --dynamic_batch_size, --dynamic_image_size, or --dynamic_dims are unique.

6.2.37 E10040 Invalid_Argument_Tensor_Input_Shape

Symptom

As the --dynamic_batch_size, --dynamic_image_size, or --dynamic_dims argument is included, the corresponding nodes specified in --input_shape must have -1 axes and cannot have '~'.

Solution

1. In static shape scenarios, remove the --dynamic_batch_size, --dynamic_image_size or --dynamic_dims option from your command line.

2. In dynamic multi-batch scenarios, set the corresponding axis of the dynamic-shape input in --input_shape to -1.

3. In dynamic shape scenarios, remove the --dynamic_batch_size, --dynamic_image_size or --dynamic_dims option from your command line and set --input_shape to -1 or n1~n2.

6.2.38 E10041 Invalid_Argument_Model

Symptom

Failed to load the model from %s.

Solution

1. Check that the model file is valid.

2. Check that the weight file or path is valid when the model is more than 2 GB.

3. Check that the --framework argument matches the actual framework of the model file.

6.2.39 E10045 Invalid_Argument_Tensor_Dynamic_Shape

Symptom

The number of -1 axes in the --input_shape argument exceeds the dimension count per profile in --dynamic_dims.

Solution

Ensure that the number of -1 axes in the --input_shape argument matches the dimension count per profile in --dynamic_dims.

6.2.40 E10046 Invalid_Argument_Tensor_Dynamic_Shape

Symptom

The total number of -1 axes in the --input_shape argument is greater than the dimension count per profile in --dynamic_dims.

Solution

Ensure that the total number of -1 axes in the --input_shape argument is less than the dimension count per profile in --dynamic_dims.

6.2.41 E10047 Invalid_Argument

Symptom

--%s and --%s are mutually exclusive.

Solution

Remove either of them and try again.

6.2.42 E10048 Invalid_Argument

Symptom

Value %s for parameter --input_shape_range or dynamic_inputs_shape_range is invalid. Reason: %s. The value must be formatted as %s.

Solution

Try again with a valid argument.

6.2.43 E10049 Invalid_Argument_Tensor_Input_Shape

Symptom

Dimension count %s configured in --input_shape does not match dimension count %s of the node.

Solution

Set the dimension count in --input_shape according to the dimension count of the node.

6.2.44 E10050 Invalid_Argument_Tensor_Input_Shape_Range

Symptom

Current dimension size %s is not in the range of %s–%s specified by --input_shape.

Solution

Set the dimension size according to --input_shape.

6.2.45 E10051 Invalid_Argument

Symptom

Value %s for parameter --job_id exceeds the allowed maximum %s.

Solution

Try again with a valid argument.

6.2.46 E10052 Invalid_Argument

Symptom

AIPP configuration is invalid. Reason: %s.

Solution

N/A

6.2.47 E10054 Invalid_Argument

Symptom

The required parameter %s for ATC is empty. Another possible reason is that the values of some parameters are not enclosed by quotation marks (\"\").

Solution

Check whether the command line parameter format is correct.

6.2.48 E10055 Not_Supported

Symptom

The operation is not supported. Reason: %s.

Solution

Check whether the configured parameter or used function is supported.

6.2.49 E10056 Invalid_Argument

Symptom

Cannot configure both parameters %s and %s simultaneously.

Solution

The two parameters cannot be set at the same time. View the parameter descriptions by referring to the documentation.

6.2.50 E10057 Invalid_Argument

Symptom

--%s and --%s can only be used together

Solution

If the value of --mode is 6, it only needs to be used with --om. Please check and try again.

6.2.51 E10058 Invalid_Argument

Symptom

Parameter %s is not configured or is empty.

Solution

N/A

6.2.52 E10059 Invalid_Argument

Symptom

%s failed. Reason: %s.

Solution

N/A

6.2.53 E10060 Invalid_Argument

Symptom

Parameter is invalid. Reason: %s.

Solution

N/A

6.2.54 E10061 Invalid_Argument

Symptom

Value %s for parameter %s is invalid. Expected value: %s.

Solution

N/A

6.2.55 E10401 Invalid_Argument_Operator_Input_Count

Symptom

The number of operator inputs %s exceeds the allowed maximum %s.

Solution

Try again with a valid number of inputs.

6.2.56 E10402 Invalid_Argument_Operator_Input_Buffer

Symptom

Input indexed %s requires a %s buffer, but %s aligned buffer is allocated.

Solution

Check whether the data type, dimensions, and shape are correctly set. For details, see the aclGetTensorDescSize API description in API Reference.

6.2.57 E10403 Invalid_Argument_Operator_Output_Count

Symptom

The number of operator outputs %s exceeds the allowed maximum %s.

Possible Cause

The number of outputs configured for operator execution does not match that described in the operator specifications.

Solution

Check whether the number of elements in numoutputs is correctly set. The aclopCompile, aclopExecuteV2, and aclopCompileAndExecute APIs may be involved. For details, see API Reference.

6.2.58 E10404 Invalid_Argument_Operator_Output_Buffer

Symptom

Output indexed %s requires a %s buffer, but %s aligned buffer is allocated.

Solution

Check whether the data type, dimensions, and shape are correctly set. For details, see the aclGetTensorDescSize API description in API Reference.

6.2.59 E10405 Invalid_Argument

Symptom

The number of input buffers is %s, which does not match the number of input tensors %s.

Solution

Check whether the number of elements in inputDesc and inputs of the operator is correctly set. The aclopExecuteV2 and aclopCompileAndExecute APIs may be involved. For details, see API Reference.

6.2.60 E10406 Invalid_Argument

Symptom

The number of output buffers is %s, which does not match the number of output tensors %s.

Solution

Check whether the number of elements in outputDesc and outputs of the operator is correctly set. The aclopExecuteV2 and aclopCompileAndExecute APIs may be involved. For details, see API Reference.

6.2.61 E10410 File_Operation_Error_File_Not_Exist

Symptom

File %s does not exist.

Possible Cause

The file specified by the --keep_dtype or --compress_weight_conf argument does not exist.

Solution

Try again with a valid file directory.

6.2.62 E10501 Not_Supported_Operator

Symptom

IR for Op %s with optype %s is not registered.

Possible Cause

1. The environment variable ASCEND_OPP_PATH is not configured.

2. IR is not registered.

Solution

1. Check whether ASCEND_OPP_PATH is correctly set.

2. Check whether the operator prototype has been registered. For details, see the operator developer guide.

6.2.63 E11001 Invalid_Argument_Caffe_Model_Data

Symptom

input_dim and input_shape are mutually exclusive in NetParameter for Caffe model conversion.

Solution

Remove either --input_dim or --input_shape from your atc command line.

6.2.64 E11003 Invalid_Argument_Caffe_Model_Data

Symptom

The number of input_dim fields in the model is %s, which is not 4x the input count %s.

Solution

Modify your Caffe model and try again.

6.2.65 E11004 Invalid_Argument_Caffe_Model_Data

Symptom

The number of input shapes is %s, which does not match the number of inputs %s.

Solution

Modify your Caffe model and try again.

6.2.66 E11005 Invalid_Argument_Tensor_Input_Shape

Symptom

The shape is not defined by using --input_shape for input %s.

Solution

Modify your Caffe model, or add the input shape to the --input_shape argument in your atc command line.

6.2.67 E11008 Invalid_Argument_Caffe_Model_Data

Symptom

Optype DetectionOutput is unsupported.

Solution

Modify your Caffe model and replace DetectionOutput operators with FSRDetectionOutput or SSDDetectionOutput.

6.2.68 E11009 Not_Supported_Operator

Symptom

No Caffe parser is registered for Op %s with optype %s.

Solution

Check whether the Caffe plugin of the operator has been registered.

6.2.69 E11012 Invalid_Argument_Caffe_Model_Data

Symptom

Unknown bottom blob %s at layer %s. The bottom blob is indexed %s.

Solution

Modify your Caffe model and try again.

6.2.70 E11014 Invalid_Argument_Caffe_Model_Data

Symptom

Failed to find the top blob for layer %s.

Possible Cause

The top blob has no corresponding node in the source Caffe model.

Solution

Modify your Caffe model and try again.

6.2.71 E11015 Invalid_Argument_Caffe_Model_Data

Symptom

Failed to find the bottom blob for layer %s.

Possible Cause

The bottom blob has no corresponding node in the source Caffe model.

Solution

Modify your Caffe model and try again.

6.2.72 E11016 Invalid_Argument

Symptom

Failed to add Op %s to NetOutput. Op output index %s is not less than %s. NetOutput input_index %s is not less than %s.

Solution

Try again with a valid --out_nodes argument.

6.2.73 E11017 Invalid_Argument

Symptom

Failed to find node %s specified by --out_nodes.

Solution

Try again with a valid --out_nodes argument.

6.2.74 E11018 Invalid_Argument_Caffe_Model_Data

Symptom

Op name %s contains invalid characters.

Solution

Allowed characters include: letters, digits, hyphens (-), periods (.), underscores (_), and slashes (/). Modify the Op name and try again.

6.2.75 E11021 Invalid_Argument_Caffe_Model_Data

Symptom

Model file %s contains "layers" structures, which have been deprecated in Caffe and unsupported by ATC.

Solution

Replace layers with layer.

6.2.76 E11022 Invalid_Argument_Caffe_Model_Data

Symptom

Invalid prototxt file.

Possible Cause

No layer structures are found in the Caffe model.

Solution

Invalid Caffe model. Modify the Caffe model and add the layer field.

6.2.77 E11023 Invalid_Argument_Caffe_Model_Data

Symptom

Weight file contains "layers" structures, which have been deprecated in Caffe and unsupported by ATC."

Solution

Replace layers with layer.

6.2.78 E11024 Invalid_Argument_Caffe_Model_Data

Symptom

Invalid Caffe weight file.

Possible Cause

No layer structures are found in the Caffe weight file.

Solution

Invalid Caffe weight file. Modify the Caffe weight file and add the layer field.

6.2.79 E11027 Invalid_Argument_Caffe_Model_Data

Symptom

Op %s with optype %s in the Caffe model has an input node with shape size 0.

Solution

Invalid Caffe model. Modify the input shape of the node.

6.2.80 E11029 Invalid_Argument_Caffe_Model_Data

Symptom

Op %s exists in model file but not found in weight file.

Solution

Try again with a valid Caffe model or weight file. Ensure that the two files match with each other.

6.2.81 E11032 Invalid_Argument_Caffe_Model_Data

Symptom

Failed to parse message %s. The error field is %s. Reason: %s.

Solution

Check whether the Caffe model supports the field.

6.2.82 E11033 Invalid_Argument_Caffe_Model_Weight

Symptom

Failed to convert the weight file. Blob %s of size %s is invalid. Reason: %s.

Possible Cause

The blob size of the node in the Caffe weight file does not match the number of elements calculated based on its shape.

Solution

Try again with a valid Caffe model or weight file. Ensure that the two files match with each other.

6.2.83 E11035 Invalid_Argument_Caffe_Model_Data

Symptom

The top size of data node %s is not 1 but %s.

Solution

Invalid Caffe model. Change the number of outputs for the data node to 1.

6.2.84 E11036 Invalid_Argument_Caffe_Model_Data

Symptom

Data nodes have duplicate top blobs %s.

Solution

Invalid Caffe model. Make sure the data node has a unique output name.

6.2.85 E11037 Invalid_Argument_Caffe_Model_Data

Symptom

Op %s has zero outputs.

Solution

Nodes in the Caffe model must have at least one output.

6.2.86 E12004 Invalid_Argument_Operator_Input_Index

Symptom

Failed to register the prototype of Op %s. If input index is less than 0, then input index –%s (absolute value) must be less than the input count %s

Solution

When the Const input is converted to an attribute, check whether the input index is correctly set.

6.2.87 E12009 Invalid_Argument_TensorFlow_Model_Data

Symptom

Input %s for Op %s is not found in graph_def.

Possible Cause

The input name of the node is not found in the graph.

Solution

Try again with a valid TensorFlow model.

6.2.88 E12013 Invalid_Argument_TensorFlow_Model_Data

Symptom

Failed to find a subgraph by the name %s.

Solution

1. To use function subgraphs to convert a TensorFlow model, place the subgraph .proto description file in the same directory as the model file and name it graph_def_library.pbtxt.

2. Run the func2graph.py script in the ATC installation directory to save the subgraphs to graph_def_library.pbtxt.

6.2.89 E12029 Invalid_Argument_TensorFlow_Model_Data

Symptom

Failed to find the subgraph library.

Possible Cause

The model to convert contains function subgraphs, but the graph_def_library.pbtxt file is not found.

Solution

1. To use function subgraphs to convert a TensorFlow model, place the subgraph .proto description file in the same directory as the model file and name it graph_def_library.pbtxt.

2. Run the func2graph.py script in the ATC installation directory to save the subgraphs to graph_def_library.pbtxt.

6.2.90 E13000 File_Operation_Error_Invalid_Path

Symptom

Path %s is empty. Reason: %s.

Possible Cause

The file does not exist.

Solution

Try again with a valid directory.

6.2.91 E13001 File_Operation_Error_Open

Symptom

Failed to open file %s. Reason: %s.

Solution

Fix the error according to the error message.

6.2.92 E13002 Directory_Operation_Error_Name_Too_Long

Symptom

Directory %s is too long. Keep the length within %s characters.

Solution

Try again with a valid file directory.

6.2.93 E13003 File_Operation_Error_Read

Symptom

Failed to read file %s. Reason: %s.

Possible Cause

Failed to read the file.

Solution

Fix the error according to the error message.

6.2.94 E13004 File_Operation_Error_Write

Symptom

Failed to write file %s. Reason: %s.

Solution

NA

6.2.95 E13005 File_Operation_Error_Parse

Symptom

Failed to parse file %s.

Solution

Check that a matched Protobuf version is installed and try again with a valid file. For details, see section "--framework" in ATC Instructions.

6.2.96 E13006 File_Operation_Error_Parse

Symptom

Type %s of file %s is incorrect. Expected type: %s.

Solution

NA

6.2.97 E13009 Invalid_Argument_Operator_Name

Symptom

Operator %s already exists in the graph. Ensure that operator names are unique.

Solution

Ensure that the operators in the graph have unique names.

6.2.98 E13010 Not_Supported_Operator

Symptom

No operator plugin is registered for Op: %s, optype: %s.

Solution

1. If the operator is a custom operator, register related deliverables.

2. If the operator is a built-in operator, install the package that supports this operator version.

6.2.99 E13014 Invalid_Argument

Symptom

Value %s of parameter %s for Op %s is invalid. Reason: %s.

Solution

NA

6.2.100 E13015 File_Operation_Error_Invalid_File_Size

Symptom

File %s has a size of %s, which is out of valid range (0, %s].

Solution

NA

6.2.101 E13018 File_Operation_Error_Parse

Symptom

Failed to parse file %s through google::protobuf::TextFormat::Parse.

Possible Cause

The file may not be in valid Protobuf format.

Solution

Check whether the Protobuf file is valid.

6.2.102 E13023 Invalid_Argument_OM_Model_Size

Symptom

Model %s has a size of %s bytes, which exceeds system limit of %s bytes.

Possible Cause

The generated OM model is too large and therefore cannot be dumped to the disk.

Solution

Reduce the model size.

6.2.103 E13024 Config_Error_Invalid_Environment_Variable

Symptom

Value %s for environment variable %s is invalid. Reason: %s.

Solution

Reset the environment variable by referring to the setup guide.

6.2.104 E13025 Invalid_Argument

Symptom

Input tensor is invalid. Reason: %s.

Solution

NA

6.2.105 E13026 File_Operation_Error_Invalid_Path

Symptom

Input path %s is invalid. Reason: %s

Solution

NA

6.2.106 E13027 Invalid_Argument_Network_Connection

Symptom

Failed to connect to the peer address %s.

Possible Cause

The ipaddr, port or token is invalid.

Solution

Check ipaddr, port or token in the configuration file, ensure that the configuration is correct.

6.2.107 E13028 Compilation_Error_Execute_Custom_Fusion_Pass

Symptom

Failed to run custom fusion pass %s. Return code: %s. Reason: %s.

Solution

Check the error log for details and verify whether the fusion logic is correct.

6.2.108 E13029 Compilation_Error_Load_Custom_Fusion_Pass

Symptom

Failed to load custom fusion pass lib %s. Reason: %s.

Solution

Analyze the failure reason mentioned above. Below are some typical solutions for common dlopen failures:

1. Verify that the library path is correct and the file exists.

2. Ensure the library and its dependencies have the correct permissions.

3. Check that all dependencies are available using the 'ldd' command.

6.2.109 E13030 Initialization_Error_Register_Custom_Fusion_Pass

Symptom

Failed to get custom fusion pass func %s. Reason: %s.

Solution

Check that custom pass registration is valid.

6.2.110 E13031 Invalid_Argument

Symptom

Output tensor is invalid. Reason: %s.

Solution

NA

6.2.111 E14001 Invalid_Argument_Operator_Compilation_Parameter

Symptom

Argument %s for Op %s with optype %s is invalid. Reason: %s.

Solution

Check whether the type, input, and output of the operator match the configured parameters.

6.2.112 E14002 Invalid_Argument_Tensor_Attribute

Symptom

In the current process, the attribute of %s must be obtained successfully. Reason: %s.

Solution

The attribute in the error message must be set for the operator.

6.2.113 E16001 Invalid_Argument_ONNX_Model_Data

Symptom

The model has no %s node.

Solution

Check whether the ONNX model contains the input node.

6.2.114 E16002 Invalid_Argument_ONNX_Model_Data

Symptom

No ONNX parser is registered for optype %s.

Solution

Check the version of the installation package and reinstall the package. For details, see the installation reference.

6.2.115 E16004 Invalid_Argument_ONNX_Model_Data

Symptom

ONNX model has no graph.

Solution

Invalid ONNX model. Modify the ONNX model and add the graph information.

6.2.116 E16005 Invalid_Argument_ONNX_Model_Data

Symptom

The model has %s --domain_version fields, but only one is allowed.

Solution

Invalid ONNX model. Modify the ONNX model. If no domain is specified on the operator node, only one domain can be specified on the model.

6.2.117 W11001 Performance_Not_Optimal_Operator

Symptom

Op %s does not hit the high-priority operator information library, which might result in compromised performance.

Possible Cause

The operator does not hit the high-priority operator information library, which might result in compromised performance.

Solution

Submit an issue to request for support at https://gitcode.com/cann.

6.2.118 W11002 Config_Error_Weight_Configuration

Symptom

In the compression weight configuration file %s, some nodes do not exist in graph: %s.

Solution

Check whether the weight file matches the model file.

6.2.119 W11003 Config_Error_Operator_Missing_Implementation

Symptom

Operator %s lacks required %s implementation.

Possible Cause

Incomplete operator implementation.

Solution

Ensure all operator required implementations(e.g., tiling) are provided. See acl API Reference for details.

6.2.120 E19999 Inner_Error

Symptom

Unknown error occurred. Please check the log.

Possible Cause

System terminated abnormally without valid error messages.

Solution

In this scenario, collect the logs generated when the fault occurs and locate the fault based on the logs.

---

## 6.3 FE Errors

6.3 FE Errors

6.3.1 E20001 Compilation_Error

Symptom

Operator %s compilation failed.Optype is %s.

Possible Cause

1. The operator has an invalid argument.

2. The operator implementation logic is abnormal.

Solution

For a custom operator, check the operator implementation and arguments based on the error log. For a Huawei built-in operator, obtain the host log and contact technical support at https://www.hiascend.com/support.

6.3.2 E20002 Config_Error_Invalid_Environment_Variable

Symptom

Value %s for environment variable %s is invalid. Reason: %s.

Solution

Reset the environment variable by referring to the Environment Variable Reference.

6.3.3 E20003 Config_Error

Symptom

Configuration item %s in configuration file %s is invalid. Reason: %s.

Possible Cause

The content or format of the configuration file does not comply with the specifications provided in the documentation.

Solution

Modify the configuration file by referring to the specifications in the user guide.

6.3.4 E20007 Compilation_Error_Execute_Fusion_Pass

Symptom

Graph fusion pass %s failed. The pass type is %s.

Possible Cause

The current scenario is beyond the processing scope of the pass.

Solution

1. If the pass code is custom, check the implementation logic of the pass.

2. If the pass code is not custom, obtain the host log and contact technical support at https://www.hiascend.com/support.

6.3.5 E20101 Invalid_Argument

Symptom

Value %s for parameter %s is invalid. Reason: %s.

Solution

Please adjust the parameter according to the documentation or contact Huawei technical support.

6.3.6 E20103 Invalid_Argument

Symptom

Value %s for parameter %s is invalid. The value must be in the range of (0, %s].

Solution

NA

6.3.7 E21001 File_Operation_Error_Open

Symptom

Failed to open file %s. Reason: %s.

Possible Cause

1. The file does not exist.

2. Insufficient file permissions.

3. Package installation error.

Solution

1. Configure the file path correctly.

2. Configure the file permissions correctly.

3. Reinstall the package.

6.3.8 E21002 File_Operation_Error_Parse

Symptom

Failed to parse file %s. Reason: %s.

Possible Cause

File configuration path does not exist.

Solution

Configure the file path correctly.

6.3.9 E22001 Compilation_Error

Symptom

Compilation result for operator %s not found. Optype is %s.

Possible Cause

A segmentation fault occurred in the compilation thread or the main process.

Solution

Check the process cause of the segmentation fault.

---

## 6.4 AI CPU Errors

6.4 AI CPU Errors

6.4.1 E30003 Not_Supported_Specification

Symptom

The number of started NN processes exceeds the limit.

Possible Cause

The number of processes started in the scheduling queue exceeds the limit. For details about the restrictions, see Processes in https://hiascend.com/document/redirect/CannCommercialCppAppendix.

Solution

Try again 10 seconds after the last training job exits.

6.4.2 E30004 NN_Process_Bin_Error（已废弃）

Symptom

The binary file of the NN process is damaged.

Possible Cause

An ECC memory error occurs on the device.

Solution

Obtain the device log, check whether ECC errors are reported, and contact technical support at https://www.hiascend.com/support.

6.4.3 E30005 Device_Connection_Failure（已废弃）

Symptom

Failed to connect the device.

Possible Cause

1. Heartbeats are missing on the device.

2. The underlying channel is disconnected.

Solution

1. Obtain the device log and contact technical support at https://www.hiascend.com/support.

2. Restart the device.

6.4.4 E30006 Package_Error_Verify_OPP

Symptom

Failed to verify the OPP.

Possible Cause

1. The AI CPU OPP on the host is tampered with.

2. An ECC memory error occurs on the device.

Solution

1. Install the correct OPP.

2. Obtain the device log, check whether ECC errors are reported, and contact technical support at https://www.hiascend.com/support.

6.4.5 E30007 Cgroup_Add_Failure（已废弃）

Symptom

Failed to add the AI CPU scheduler to the Cgroup.

Possible Cause

The Cgroup configuration is incorrect.

Solution

Obtain the device log and contact technical support at https://www.hiascend.com/support.

6.4.6 E30008 Execution_Error_AICPU_Operator_Timeout

Symptom

AI CPU operator execution timed out.

Possible Cause

1. For a GetNext operator, its preprocessing time may be too long.

2. For a custom operator, it contains an ultra-large loop in the implementation logic or its input and output shapes are too large.

3. The input and output shapes of a built-in operator are too large.

Solution

1. For a GetNext operator, check its preprocessing or use the aclrtSetOpExecuteTimeOut interface to adjust the timeout.

2. For a custom operator, ensure that the logic design is proper or modify the shape.

3. If the input and output shapes are too large, modify the shape or use the aclrtSetOpExecuteTimeOut interface to adjust the timeout.

6.4.7 E39001 Invalid_Argument（已废弃）

Symptom

The argument is invalid.

Possible Cause

The argument has an empty value or an invalid length.

Solution

View the host log and check the argument in the error log.

6.4.8 E39002 Inner_Error_Driver_API_Call_Failed

Symptom

Failed to obtain the number of devices and the device list.

Possible Cause

Failed to obtain device information from the device driver.

Solution

Obtain the device log and contact technical support at https://www.hiascend.com/support.

6.4.9 E39004 Inner_Error_AICPU_Scheduler_Init_Failed

Symptom

The AI CPU scheduler process initialization is abnormal.

Possible Cause

The internal processing of the AI CPU scheduler process is abnormal.

Solution

Obtain the device log and contact technical support at https://www.hiascend.com/support.

6.4.10 E39005 Inner_Error_TSDaemon_Process_Abnormal

Symptom

The TSDaemon process initialization is abnormal.

Possible Cause

The internal processing of the TSDaemon process is abnormal.

Solution

Obtain the device log and contact technical support at https://www.hiascend.com/support.

6.4.11 E39006 Inner_Error_Failed_Send_OPP_To_Device

Symptom

Failed to send the OPP to the device.

Possible Cause

1. The HDC link is faulty.

2. The device status is abnormal.

Solution

Obtain the device log and contact technical support at https://www.hiascend.com/support.

6.4.12 E39007 Inner_Error_Device_Subprocess_Startup_Timeout

Symptom

Starting a subprocess on the device timed out.

Possible Cause

1. Failed to start the subprocess.

2. The HDC link is faulty.

Solution

Obtain the device log and contact technical support at https://www.hiascend.com/support.

6.4.13 E39008 Inner_Error_Verify_NN_Process_Binary

Symptom

The binary file of the NN process is damaged.

Possible Cause

An ECC memory error occurs on the device.

Solution

Obtain the device log, check whether ECC errors are reported, and contact technical support at https://www.hiascend.com/support.

6.4.14 E39009 Inner_Error_Device_Status_Abnormal

Symptom

Failed to connect the device.

Possible Cause

1. Heartbeats are missing on the device.

2. The underlying channel is disconnected.

Solution

1. Obtain the device log and contact technical support at https://www.hiascend.com/support.

2. Restart the device.

6.4.15 E39010 Inner_Error_Cgroup_Add_Failed

Symptom

Failed to add the AI CPU scheduler to the Cgroup.

Possible Cause

The Cgroup configuration is incorrect.

Solution

Obtain the device log and contact technical support at https://www.hiascend.com/support.

---

## 6.5 TEFusion Errors

6.5 TEFusion Errors

6.5.1 E40001 Config_Error_Invalid_Environment_Variable

Symptom

Value %s for environment variable %s is invalid when %s. Reason: %s.

Solution

Reset the environment variable by referring to the installation guide.

6.5.2 E40002 Environment_Error_Incorrect_Python_Version

Symptom

Unsupported Python version: %s. Expected: %s or later.

Possible Cause

The current Python version is too old for the system.

Solution

Update Python to a supported version.

6.5.3 E40003 File_Operation_Error_Open

Symptom

Failed to open the JSON file: %s.

Possible Cause

1. The file has been deleted.

2. You do not have the permission to open the file.

3. The file is locked.

Solution

Run your program again in a single-user environment, that is, ensure that no other user accesses the file.

6.5.4 E40020 Environment_Error_Import_Python_Module_Failed

Symptom

Failed to import Python module %s. Reason: %s.

Possible Cause

Some required Python modules are not installed.

Solution

Check that all required components are properly installed and the specified Python path matches the Python installation directory. If the path does not match the directory, run set_env.sh in the installation package.

6.5.5 E40021 Compilation_Error

Symptom

Failed to compile Op %s. oppath is %s and optype is %s.

Solution

See the host log for details, and then check the Python stack where the error log is reported.

6.5.6 E40022 Invalid_Argument

Symptom

Value %s for parameter %s is invalid. The value must be in the range of %s.

Solution

NA

6.5.7 E40023 File_Operation_Error_Invalid_Path

Symptom

Path %s for %s is invalid. Result: %s. Reason: %s.

Solution

NA

6.5.8 E40024 Environment_Error_Call_Python_Function_Failed

Symptom

Failed to call Python Method %s. Reason: %s.

Possible Cause

The Python Method does not exist.

Solution

1. Check that the called function is correct or the Python dependency library is installed.

2. Check the CANN environment variable settings.

3. Reinstall the CANN package.

6.5.9 W40010 Config_Error_Invalid_Environment_Variable

Symptom

Value %s for environment variable %s is invalid. Result: %s. Reason: %s.

Solution

NA

6.5.10 W40011 Directory_Operation_Error_Create_Failed

Symptom

Failed to create disk cache directory %s. Result: %s. Reason: %s.

Possible Cause

You do not have the permission for the directory or the directory name is invalid.

Solution

Modify the permission or directory name and try again.

6.5.11 W40012 Invalid_Argument

Symptom

Value %s for parameter %s is invalid. The value must be in the range of %s and defaults to %s.

Possible Cause

This parameter is not effective in the current value range.

Solution

Modify the parameter according to the effective value range.

---

## 6.6 Vector Operator Plugin Errors

6.6 Vector Operator Plugin Errors

6.6.1 E76002 ONNX_Model_Data_Error

Symptom

No ONNX parser is registered for optype [%s].

Possible Cause

No parser is registered for the optype in ONNX model conversion.

Solution

Submit an issue to request for support at https://gitee.com/ascend, or remove this type of operators from your model.

---

## 6.7 Vector Operator Errors

6.7 Vector Operator Errors

6.7.1 E80001 Invalid_Config_Value

Symptom

The %s information is missing in the %s configuration file of OPP package

Solution

Try to reinstall the OPP package.

---

## 6.8 TBE Pass Compiler Errors

6.8 TBE Pass Compiler Errors

6.8.1 EB0000 Compilation_Error

Symptom

Failed to compile the operator. Reason:%s, %s

Possible Cause

The IR is invalid.

Solution

Check that the Compute and Schedule APIs are used correctly. For details, see the TBE Custom Operator Developer Guide. If the error persists, contact Huawei technical support.

6.8.2 EB1000 Compilation_Error_Invalid_Primitives

Symptom

Primitives check failed. Reason: %s

Possible Cause

1. The Primitives are not properly used or not aligned.

2. Incorrect parameter types are used.

3. The correct primitive is not punched on the corresponding axis.

Solution

Check the schedule and compute statements to ensure that the schedule is correct.

6.8.3 EB3000 Compilation_Error

Symptom

Memory allocation check failed. Reason: %s

Possible Cause

The allocated memory is out of the allowed range.

Solution

Check whether the size of the specified memory is incorrectly calculated.

6.8.4 EB4000 Compilation_Error_Invalid_Emit_Insn

Symptom

Insn check failed. Reason: %s

Possible Cause

The command parameter is incorrect.

Solution

Check whether the offset address of the instruction map is aligned and whether the correct instruction is selected.

6.8.5 EB9000 Compilation_Error

Symptom

Compiler Error check failed. Reason: %s

Possible Cause

The IR is invalid.

Solution

N/A

6.8.6 EB0500 Compilation_Error

Symptom

Compiler Error check failed. Reason: %s

Possible Cause

Please analyze reason according to the ErrMessage.

Solution

Please modify the configuration according to the ErrMessage.

---

## 6.9 Auto Tune Errors

6.9 Auto Tune Errors

6.9.1 EC0000 Communication_Error

Symptom

Failed to connect the remote device IP: %s, port: %s.

Solution

1. Check the IP and port values in the config.json file in the ${install_path}/python/site-packages/auto_tune/estimate/python/ directory.

2. Check whether the remote device is normal.

6.9.2 EC0001 Permission_Error

Symptom

User %s failed to log in to the remote device.

Solution

Check the username or password in the config.json file in the ${install_path}/python/site-packages/auto_tune/estimate/python/ directory.

6.9.3 EC0002 Directory_Operation_Error

Symptom

Remote mount path %s does not exist.

Solution

Try again with a valid NFS mount path.

6.9.4 EC0003 File_Operation_Error_File_Not_Exist

Symptom

File tss/bin/kernel_perf_comm does not exist in remote mount path %s.

Possible Cause

N/A

Solution

N/A

6.9.5 EC0004 Permission_Error

Symptom

The permissions for tss/bin or tss/bin/kernel_perf_comm in the remote mount path %s are insufficient.

Solution

1. Check that the current user has the "rwx" permissions for tss/bin and tss/bin/kernel_perf_comm.

2. Check that the current user is the root user.

6.9.6 EC0005 Invalid_Argument

Symptom

Value for parameter --soc_version is invalid or the config.json is not set correctly.

Possible Cause

The SoC version does not match the device or the config.json is not set correctly.

Solution

N/A

6.9.7 EC0006 Directory_Operation_Error

Symptom

Directory operation failed. Reason: %s.

Possible Cause

N/A

Solution

N/A

6.9.8 EC0007 Config_Error_Invalid_Environment_Variable

Symptom

The environment variable argument is invalid. Value %s for environment variable %s must be less than %s.

Possible Cause

N/A

Solution

N/A

6.9.9 EC0008 Config_Error_Invalid_Environment_Variable

Symptom

Environment variable %s is not set. Use bash command env to check whether the environment variable is missing, and then use the export command to set it correctly.

Possible Cause

N/A

Solution

N/A

6.9.10 EC0009 Resource_Error

Symptom

Computing resources are insufficient. Reason: %s.

Possible Cause

1. Memory resources are insufficient.

2. The number of file handles exceeds the limit.

Solution

1. Check whether the memory usage reaches the upper limit.

2. Check whether the file handle usage reaches the system limit.

6.9.11 EC0010 Environment_Error_Import_Python_Module_Failed

Symptom

Failed to import Python module %s.

Possible Cause

N/A

Solution

Check that all required components are properly installed and the specified Python path matches the Python installation directory. If the path does not match the directory, run set_env.sh in the installation package.

6.9.12 EC0011 Permission_Error_User_Denied

Symptom

The permissions for current user in the custom strategy path %s are insufficient.

Possible Cause

N/A

Solution

Check that the current user has the \"rwx\" permissions in the custom strategy file path or check that the current user is the root user.

6.9.13 EC0012 Config_Error_Invalid_Environment_Variable

Symptom

Value %s for environment variable %s is invalid.

Possible Cause

N/A

Solution

Reset the environment variable by referring to the product documentation.

6.9.14 EC0013 File_Operation_Error

Symptom

File operation failed under %s. Reason: %s.

Solution

NA

---

## 6.10 RLTune Errors

6.10 RLTune Errors

6.10.1 ED0000 Communication_Error

Symptom

Failed to obtain the basic information about the remote device.

Solution

Check that the device is operating normally.

6.10.2 ED0001 Invalid_Argument

Symptom

Value %s for parameter --soc_version is invalid. Reason: The SoC version does not match device %s.

Solution

N/A

6.10.3 ED0002 Config_Error_Invalid_Environment_Variable

Symptom

The environment variable argument is invalid. Value %s for environment variable %s must be less than %s.

Solution

N/A

---

## 6.11 RTS Errors

6.11 RTS Errors

6.11.1 EE1001 Invalid_Argument

Symptom

The argument is invalid.Reason: %s

Solution

1. Check the input parameter range of the function.

2. Check the function invocation relationship.

6.11.2 EE1002 Execution_Error_Stream_Synchronize_Timeout

Symptom

Stream synchronize timeout. %s

Possible Cause

The timeout interval may be improperly set.

Solution

1. Check whether the timeout interval is properly set.

2. Check whether the network is normal.

6.11.3 EE1003 Invalid_Argument

Symptom

%s failed because value %s for parameter %s is invalid. Expected value: %s.

Solution

1. Check the input parameter range of the function.

2. Check the function invocation relationship.

6.11.4 EE1004 Invalid_Argument_Null_Pointer

Symptom

%s failed because %s cannot be a NULL pointer.

Solution

Try again with a correct pointer argument.

6.11.5 EE1005 Not_Supported

Symptom

The current system or device does not support %s.

Solution

NA

6.11.6 EE1006 Not_Supported

Symptom

%s execution failed because %s is not supported.

Solution

NA

6.11.7 EE1007 Resource_Error_Bind_Stream

Symptom

Failed to bind stream with ID %s. Reason: %s.

Solution

Unbind the stream from the already bound model and then rebind it to the current model.

6.11.8 EE1008 Execution_Error_Load_OP_Kernel

Symptom

OP kernel loading failed. Reason: %s.

Solution

NA

6.11.9 EE1009 Execution_Error_Model

Symptom

Failed to execute model with ID %s. Reason: %s.

Solution

NA

6.11.10 EE1010 Execution_Error_Invalid_Context

Symptom

%s execution failed because %s does not belong to the current context.

Solution

NA

6.11.11 EE1011 Invalid_Argument

Symptom

%s failed. Value %s for parameter %s is invalid. Reason: %s.

Solution

1. Check the input parameter range of the function.

2. Check the function invocation relationship.

6.11.12 EE1015 Package_Error_Incorrect_Driver_Version

Symptom

%s failed. Reason: The driver version capacity is insufficient. %s

Solution

Upgrade the driver software version.

6.11.13 EE2002 Config_Error_Invalid_Environment_Variable

Symptom

Value %s for environment variable %s is invalid. Expected value: %s.

Solution

NA

6.11.14 EE4001 Model_Binding_Errors

Symptom

Failed to bind the stream to the model. %s

Possible Cause

The stream has been bound to another model.

Solution

Remove the repeated binding operation on the stream from the code.

6.11.15 EE4002 Model_Unbinding_Errors

Symptom

Failed to unbind the stream to the model. %s

Possible Cause

1. The stream to be unbound is not bound to the model.

2. The model is running.

Solution

1. Check the code to ensure that the stream to be unbound is bound to the model.

2. Ensure that the model is not running.

6.11.16 EE4004 Profiling_Enable_Errors

Symptom

Failed to enable profiling. %s

Solution

Do not enable profiling repeatedly.

---

## 6.12 LxFusion Errors

6.12 LxFusion Errors

6.12.1 EF0000 Directory_Operation_Error_Open_Failed

Symptom

Failed to open the directory where repository file %s is located with read, write and execute permissions.

Solution

Check the existence and permissions of the directory. If the directory does not exist, create one with read, write and execute permissions.

6.12.2 EF0001 Invalid_Argument_SOC_Version

Symptom

soc_version %s is invalid. AOE SGAT is not supported on current platform.

Solution

N/A

6.12.3 EF0003 Config_Error_Invalid_Environment_Variable

Symptom

The environment variable argument is invalid. Value %s for environment variable %s must be %s.

Solution

N/A

6.12.4 WF0000 File_Operation_Error

Symptom

Failed to open config file [%s].

Solution

Check whether the config file exists according to the file path, whether the file is in Json format, and whether the user has the read permission.

6.12.5 WF0001 Invalid_Config_Value

Symptom

Value [%s] for key [%s] is invalid. The value must be in the range of [%s].

Solution

N/A

6.12.6 WF0002 Model_Performance_Not_Optimal

Symptom

Model performance may not be optimal due to changes in UB fusion.

Solution

Re-tune the subgraphs with AOE SGAT.

---

## 6.13 AOE Errors

6.13 AOE Errors

6.13.1 EG0000 Invalid_Argument_Command

Symptom

The command line argument is invalid. Reason: %s.

Solution

Run the aoe -h command to view the usage. For more details, refer to AOE Tool User Guide.

6.13.2 EG0001 Config_Error

Symptom

The configuration argument is invalid. Reason: %s.

Solution

N/A

6.13.3 EG0002 Config_Error_Invalid_Environment_Variable

Symptom

The environment variable argument is invalid. Reason: %s.

Solution

N/A

6.13.4 EG0004 Invalid_Argument_Command

Symptom

The command line argument is invalid. Reason: %s.

Solution

For more details, refer to "AOE Tool User Guide".

6.13.5 EG0010 Directory_Operation_Error

Symptom

Directory operation failed. Reason: %s.

Solution

N/A

6.13.6 EG0011 File_Operation_Error

Symptom

File operation failed. Reason: %s.

Solution

N/A

6.13.7 EG0012 Environment_Error

Symptom

Component loading failed. Reason: %s.

Solution

N/A

6.13.8 EG0013 Invalid_Argument_Device_ID

Symptom

Device operation failed. Reason: %s.

Solution

N/A

6.13.9 EG2000 Communication_Error

Symptom

Network communication failed. Reason: %s.

Solution

N/A

6.13.10 EG2001 Permission_Error_Private_Key_Certificate_Verify_Failed

Symptom

Verification of the private key or certificates failed. Reason: %s.

Solution

N/A

6.13.11 WG0000 Resource_Error_Insufficient_Host_Memory

Symptom

Memory check failed. Reason: %s.

Solution

N/A

---

## 6.14 ACL Errors

6.14 ACL Errors

6.14.1 EH0001 Invalid_Argument

Symptom

Value [%s] for [%s] is invalid. Reason: %s.

Solution

N/A

6.14.2 EH0002 Invalid_Argument_Null_Pointer

Symptom

Argument [%s] must not be null.

Solution

Try again with a correct pointer argument.

6.14.3 EH0003 File_Operation_Error_Invalid_Path

Symptom

Path [%s] is invalid. Reason: %s.

Solution

N/A

6.14.4 EH0004 File_Operation_Error

Symptom

File [%s] is invalid. Reason: %s.

Solution

N/A

6.14.5 EH0005 Invalid_Argument

Symptom

AIPP argument [%s] is invalid. Reason: %s.

Solution

N/A

6.14.6 EH0006 Not_Supported

Symptom

%s is not supported. Reason: %s.

Solution

N/A

---

## 6.15 HCCL Errors

6.15 HCCL Errors

6.15.1 EI0001 Config_Error_Invalid_Environment_Variable

Symptom

Value %s for environment variable [%s] is invalid. Expected value: %s.

Solution

N/A

6.15.2 EI0002 Communication_Error_Timeout

Symptom

An timeout occurs when the Notify register waits for execution. Waiting peer end: %s; task information: %s; communication operator information: %s; communicator: %s.

Possible Cause

1. An exception occurs during the execution on some NPUs in the cluster. As a result, collective communication operation failed.

2. The execution speed on some NPU in the cluster is too slow to complete a communication operation within the timeout interval. (The default timeout interval is 1800s, You can set the interval by using HCCL_EXEC_TIMEOUT.)

3. The number of training samples of each NPU is inconsistent.

4. Packet loss or other connectivity problems occur on the communication link.

Solution

1. If this error is reported on part of these ranks, check other ranks to see whether other errors have been reported earlier.

2. If this error is reported for all ranks, check whether the error reporting time is consistent (the maximum difference must not exceed 1800s). If not, locate the cause or set the HCCL_EXEC_TIMEOUT environment variable to a larger value.

3. Ensure that the number of training samples of each NPU is consistent.

4. Check whether the completion queue element (CQE) of the error exists in the plog(grep -rn 'error cqe'). If so, check the network connection status. For details about the troubleshooting method, search for the keyword \"EI0002\" on https://www.hiascend.com/en/document/.

6.15.3 EI0003 Invalid_Argument_Collective_Communication_Operator

Symptom

Failed to verify parameters of operator %s (operator name). Value %s for parameter %s is invalid. The expected value is %s.

Solution

N/A

6.15.4 EI0004 File_Operation_Error_Parse

Symptom

Failed to parse the ranktable file %s. Reason: %s

Solution

N/A

6.15.5 EI0005 Invalid_Argument

Symptom

The arguments for collective communication are inconsistent between ranks, ccl_op %s, group %s, parameter %s, local end %s, remote end %s.

Solution

N/A

6.15.6 EI0006 Communication_Error_Get_Socket

Symptom

Getting socket times out. Reason: %s

Solution

N/A

6.15.7 EI0007 Resource_Error

Symptom

Failed to allocate resource %s with info %s. Reason: Resources are exhausted.

Solution

N/A

6.15.8 EI0008 Package_Error_Incorrect_HCCL_Version

Symptom

The HCCL versions are inconsistent. The local version is %s, while the remote version is %s.

Solution

Install the same HCCL version.

6.15.9 EI0009 Communication_Error_Initialize_Transport

Symptom

Device %s transport init error. Reason: %s.

Solution

Use the following hccn_tool commands to check whether the port link is down. (The scope of i represents the number of NPUs of each node. 8 is used as an example.) 1. for i in {0..7}; do hccn_tool -i $i -optical -g; done | grep present: Check whether the optical module is in position. 2. for i in {0..7}; do hccn_tool -i $i -ip -g; done. Check whether the IP address is
configured. 3. for i in {0..7}; do hccn_tool -i $i -lldp -g: Check whether the switch is connected.

6.15.10 EI0010 Communication_Error_P2P

Symptom

P2P communication failed. Reason: %s

Solution

Ensure that the NPU card is normal and entering environment variables 'export HCCL_INTRA_ROCE_ENABLE=1'.

6.15.11 EI0011 Resource_Error_Insufficient_Device_Memory

Symptom

Failed to allocate [%s] bytes of NPU memory.

Possible Cause

Allocation failure due to insufficient NPU memory.

Solution

Stop unnecessary processes and ensure the required memory is available.

6.15.12 EI0012 Execution_Error_SDMA

Symptom

SDMA memory copy task exception occurred. Remote rank: [%s]. Base information: [%s]. Task information: [%s]. Communicator information: [%s].

Possible Cause

1. Network connection exception occurred during the SDMA task execution.

2. The peer process exits abnormally.

3. The input or output memory address is not allocated, the actual allocated size is smaller than the input data size, or the memory is freed before the operator execution is complete.

Solution

1. Check whether the network link is abnormal during the execution.

2. Check whether a process in the cluster exits before an error is reported. If yes, locate the cause of the process exit.

3. Check whether the size of the input/output memory passed to the communication operator meets the expectation, and whether the input/output memory or communicator is freed or destroyed before the operator execution is complete.

6.15.13 EI0013 Execution_Error_ROCE_CQE

Symptom

An error CQE occurred during operator execution. Local information: server %s, device ID %s, device IP %s. Peer information: server %s, device ID %s, device IP %s.

Possible Cause

1. The network between two devices is abnormal. For example, the network port is intermittently disconnected.

2. The peer process exits abnormally in advance. As a result, the local end cannot receive the response from the peer end.

Solution

1. Check whether the network devices between the two ends are abnormal.

2. Check whether the peer process exits first. If yes, check the cause of the process exit.

6.15.14 EI0014 Config_Error_Ranktable

Symptom

Value %s for ranktable variable %s is invalid. Expected value: %s.

Possible Cause

Failed to verify the content of the ranktable file, possibly due to inconsistency between the file content and the actual device information.

Solution

Try again with a valid cluster configuration in the ranktable file. Ensure that the configuration matches the operating environment.

6.15.15 EI0015 Communication_Error_Ranktable_Detect

Symptom

Failed to collect cluster information of the communicator based on rootInfo detection. Reason: %s.

Solution

1. Check whether all ranks in the communicator have delivered the communicator creation interface.

2. Check the connectivity between the host networks of all nodes and the server node.

3. Check whether the HCCL_SOCKET_IFNAME environment variable of all nodes is correctly configured.

4. Increase the timeout by configuring the HCCL_CONNECT_TIMEOUT environment variable.

6.15.16 EI0016 Config_Error

Symptom

Value %s for config %s is invalid. Expected value: %s.

Solution

N/A

6.15.17 EI0017 Config_Error_Ranktable

Symptom

Config %s is missing in the ranktable file.

Solution

N/A

6.15.18 EI0018 Execution_Error_UB_CQE

Symptom

An error CQE occurred during operator execution. Local information: server %s, device ID %s, device IP %s. Peer information: server %s, device ID %s, device IP %s.

Possible Cause

1. The network between two devices is abnormal. For example, the network port is intermittently disconnected.

2. The peer process exits unexpectedly in advance. As a result, the local end cannot receive the response from the peer end.

3.The hardware of the HBM or UB chip processing module of either device is abnormal.

Solution

1. Check whether the network devices between the two ends are abnormal. Generally, packet loss occurs due to intermittent disconnection of the port. If the ping test fails, check whether the port is linkdown or the network configuration is incorrect.

2. Check whether the peer process exits first. If yes, check the reason why the process exit.

3.Use the RAS fault check mechanism to check whether the hardware of the HBM or UB chip processing module of either device is abnormal.If the hardware is abnormal, contact Huawei technical support.

6.15.19 EI0019 Communication_Error_Bind_IP_Port

Symptom

Failed to enable listening for the host network adapter socket. Reason: %s

Solution

1. Check whether this port has been occupied by another process. If yes, you can make adjustment using the environment variable HCCL_IF_BASE_PORT and use sysctl -w net.ipv4.ip_local_reserved_ports=****-**** to adjust the scope of reserved ports.

2. Check whether the service process is started multiple times on a device during this service.

6.15.20 EI0020 Communication_Error_Bind_IP_Port

Symptom

Failed to enable listening for the host network adapter socket. Reason: %s

Solution

Check whether the single-card multi-process scenario is used. If yes, configure the port number using the environment variable HCCL_NPU_SOCKET_PORT_RANGE.

---

## 6.16 Profiling Errors

6.16 Profiling Errors

6.16.1 EK0001 Invalid_Argument

Symptom

Value %s for parameter %s is invalid. Reason: %s.

Solution

N/A

6.16.2 EK0002 Invalid_Argument_API_Call_Sequence

Symptom

Call the following APIs in order: %s and %s.

Solution

N/A

6.16.3 EK0003 Config_Error

Symptom

Value %s for %s is invalid. Reason: %s.

Solution

N/A

6.16.4 EK0004 Not_Supported_API

Symptom

The current system or device does not support %s.

Solution

N/A

6.16.5 EK0005 Not_Supported

Symptom

Parameter %s is not supported.

Solution

N/A

6.16.6 EK0006 Invalid_Argument_Null_Pointer

Symptom

%s failed because parameter %s cannot be a null pointer.

Solution

N/A

6.16.7 EK0201 Resource_Error_Insufficient_Host_Memory

Symptom

Failed to allocate host memory for Profiling: %s.

Possible Cause

Allocation failed due to insufficient host memory.

Solution

Stop unnecessary processes and ensure that the required memory is available.

6.16.8 EK9999 System_Terminated

Symptom

An unknown error occurred. Please check the log.

Solution

N/A

---

## 6.17 Driver Errors

6.17 Driver Errors

6.17.1 EL0001 Device_Absent/Abnormal

Symptom

Device not found or invalid.

Possible Cause

Device is not exist or abnormal.

Solution

Check the error messages in the log.

6.17.2 EL0002 Invalid_Device_ID

Symptom

The device ID is invalid.

Solution

N/A

6.17.3 EL0003 Invalid_Argument

Symptom

The argument is invalid.

Solution

Try again with a valid argument.

6.17.4 EL0004 Memory_Allocation_Failure

Symptom

Failed to allocate memory requested by %s module.

Possible Cause

Available memory is insufficient.

Solution

Close applications not in use.

6.17.5 EL0005 Resource_Busy

Symptom

The resources are busy.

Possible Cause

1. The resources have been occupied.

2. The device is being reset.

3. Software is not ready.

Solution

1. Close applications not in use.

2. Wait for a while and try again.

6.17.6 EL0006 Insufficient_Resources

Symptom

The resources are insufficient.

Solution

Close applications not in use.

6.17.7 EL0007 No_Permission

Symptom

You have no permission.

Possible Cause

1. The resources have been occupied.

2. You have no permission on this API.

Solution

1. Close applications not in use.

2. Check that you have the required permission.

6.17.8 EL0008 Insufficient_Event_Resources

Symptom

The event resources are insufficient.

Solution

Close applications not in use.

6.17.9 EL0009 Insufficient_Stream_Resources

Symptom

The stream resources are insufficient.

Solution

Close applications not in use.

6.17.10 EL0010 Insufficient_Notify_Resources

Symptom

The Notify resources are insufficient.

Solution

Close applications not in use.

6.17.11 EL0011 Insufficient_Model_Resources

Symptom

The model resources are insufficient.

Solution

Close applications not in use.

6.17.12 EL0012 Full_Service_Queue

Symptom

The service queue is full.

Possible Cause

Available resources are insufficient due to busy services.

Solution

Reduce service loads.

6.17.13 EL0013 Insufficient_CDQM_Resources

Symptom

The CDQM resources are insufficient.

Possible Cause

Available resources are insufficient due to busy services.

Solution

Reduce service loads.

6.17.14 EL0014 Operation_Unsupported

Symptom

The operation is unsupported.

Solution

N/A

6.17.15 EL0015 Invalid_Device_Access

Symptom

The device access is invalid.

Possible Cause

1. The device has been bound to another container.

2. You have no permission on this device.

Solution

1. Check your configurations.

2. Check whether there are residual container processes.

---

## 6.18 Queue Schedule Errors

6.18 Queue Schedule Errors

6.18.1 EM9001 Inner_Error_Group_Attach_Failed

Symptom

Failed to attach the queue_schedule process to the shared memory group.

Possible Cause

The queue_schedule process is not added to the shared memory group.

Solution

Obtain the device log and contact technical support at https://www.hiascend.com/support.

6.18.2 EM9002 Inner_Error_Queue_Scheduler_Init_Failed

Symptom

Failed to initialize the queue_schedule process.

Possible Cause

The internal processing of the queue_schedule process is abnormal.

Solution

Obtain the device log and contact technical support at https://www.hiascend.com/support.

---

## 6.19 DVPP Errors

6.19 DVPP Errors

6.19.1 EN0001 Invalid_Argument

Symptom

Value %s for %s is invalid. Reason: %s.

Solution

N/A

6.19.2 EN0002 Invalid_Argument

Symptom

Some arguments are invalid. For details, see the description of API %s in the API Reference, the slog of device will display detailed errors.

Solution

N/A

6.19.3 EN0003 Invalid_Argument_Null_Pointer

Symptom

Parameter %s is null.

Solution

Try again with a correct pointer parameter.

6.19.4 EN0004 Not_Supported

Symptom

The operation is not supported. Reason: %s.

Solution

N/A

6.19.5 EN0005 Invalid_Argument_Channel_ID

Symptom

An error occurred on channel resource %s. Reason: %s.

Solution

Check the input channel ID or the number of created channels.

6.19.6 EN0006 Invalid_Argument_Memory_Address

Symptom

The passed memory address is incorrect.

Solution

Use the hi_mpi_dvpp_malloc API to allocate memory.

6.19.7 EN0007 Execution_Error_DVPP_Operator_Timeout

Symptom

%s times out. Reason: %s.

Possible Cause

1. The input timeout interval is improper;

2. The buffer is full;

3. An internal error occurred.

Solution

Set the timeout interval to a proper value.

6.19.8 EN0008 Not_Supported_File_Type

Symptom

The input JPEG picture is not supported. Reason: %s.

Solution

N/A

6.19.9 EN0009 Not_Supported_File_Type

Symptom

The input PNG picture is not supported. Reason: %s.

Solution

N/A

6.19.10 EN0010 Resource_Error_Insufficient_Host_Memory

Symptom

Failed to allocate %s host memory for DVPP.

Possible Cause

Allocation failed due to insufficient host memory.

Solution

Stop unnecessary processes and ensure that the required memory is avaliable.

6.19.11 EN0011 Resource_Error_Insufficient_Host_Memory

Symptom

Failed to allocate host memory by std::make_shared.

Possible Cause

Allocation failed due to insufficient host memory.

Solution

Stop unnecessary processes and ensure that the required memory is avaliable.

6.19.12 EN0012 Resource_Error_Insufficient_Device_Memory

Symptom

Failed to allocate %s device memory for DVPP.

Possible Cause

Allocation failed due to insufficient NPU memory.

Solution

Stop unnecessary processes and ensure that the required memory is avaliable.

6.19.13 EN0013 Resource_Error_Busy

Symptom

The channel resources are busy. Reason: %s.

Solution

N/A

6.19.14 EN0014 Resource_Error_Insufficient_Channel

Symptom

The channel resources are insufficient. The maximum number of channels is %s.

Solution

Close channels that are not in use.

6.19.15 EN0015 Resource_Error

Symptom

The %s has not been initialized. Call %s to initialize the resource first.

Solution

N/A

6.19.16 EN0016 File_Operation_Error_Open

Symptom

Failed to open file %s. Reason: %s.

Possible Cause

1. The file does not exist.

2. Insufficient file permissions.

3. Package installation error.

Solution

1. Configure the file path correctly.

2. Configure the file permissions correctly.

3. Reinstall the package.

6.19.17 EN0017 Invalid_Argument_API_Call_Sequence

Symptom

Call the following APIs in order: %s and %s.

Solution

N/A

---

## 6.20 AMCT Errors

6.20 AMCT Errors

6.20.1 EO0001 Config_Error

Symptom

Value %s for configuration item %s in configuration file %s is invalid. Expected value: %s

Solution

Check and rectify the error based on the error message. For details, see the documentation on the official website.

6.20.2 EO0002 Invalid_Argument

Symptom

Invalid quantization configuration. Reason: %s

Solution

Check and rectify the error based on the error message. For details, see the documentation on the official website.

6.20.3 EO0003 Invalid_Model

Symptom

Invalid model. Reason: %s

Solution

Check and rectify the error based on the error message. For details, see the documentation on the official website.

6.20.4 EO0004 Config_Error

Symptom

The content of configuration item %s in configuration file %s is invalid. Reason: %s

Solution

Check and rectify the error based on the error message. For details, see the documentation on the official website.

6.20.5 EO0005 Config_Error

Symptom

The content of configuration file %s abnormal. Reason: %s

Solution

Check and rectify the error based on the error message. For details, see the documentation on the official website.

6.20.6 EO0006 Config_Error

Symptom

Value %s for configuration item %s in configuration file %s is invalid. Reason: %s

Solution

Check and rectify the error based on the error message. For details, see the documentation on the official website.

6.20.7 EO9999 Inner_Error

Symptom

An unknown error occurred. Check logs.

Solution

Check and rectify the error based on the error message. For details, see the documentation on the official website.

---

## 6.21 DUMP Errors

6.21 DUMP Errors

6.21.1 EP0001 Config_Error

Symptom

The content of configuration item %s in configuration file %s is invalid. Reason: %s.

Solution

N/A

6.21.2 EP0002 Config_Error

Symptom

Value %s for configuration item %s in configuration file %s is invalid. Expected value: %s.

Solution

N/A

6.21.3 EP0003 Config_Error

Symptom

Value %s for configuration item %s in configuration file %s is invalid. Reason: %s.

Solution

N/A

6.21.4 EP0004 File_Operation_Error_Parse

Symptom

Failed to parse file %s. Reason: %s.

Solution

N/A

---

## 6.22 Public Operator Errors

6.22 Public Operator Errors

6.22.1 EZ0001 Invalid_Input_Shape

Symptom

OP[%s] %sth input has incorrect shape[: %s], it should be[: %s].

Solution

1. Check whether the input shape is correct.

2. Dump GE Graph, find error node in graph and check the shape.

如何获取GE Graph以及GE Graph的详细介绍，请参见《ATC离线模型编译工具》 中的“参考 > dump图详细信息”章节。

6.22.2 EZ0002 Invalid_Attr

Symptom

OP[%s] attr[: %s], has incorrect value[: %s], it should be[: %s].

Solution

Check the value of the attribute in this api.

6.22.3 EZ0003 Invalid_Attr_Size

Symptom

OP[%s] attr[: %s], has incorrect size[: %s], it should be[: %s].

Solution

Check the size of the attribute in this api.

6.22.4 EZ0004 Invalid_Input

Symptom

OP[%s] get [%s] failed.

Solution

1. Check the input information of the operator.

2. Dump GE Graph and check the input in graph.

如何获取GE Graph以及GE Graph的详细介绍，请参见《ATC离线模型编译工具》 中的“参考 > dump图详细信息”章节。

6.22.5 EZ0005 Invalid_Input_ShapeSize

Symptom

OP[%s] %sth input has incorrect shape size[: %s], it should be[: %s].

Solution

1. Check input dimensions.

2. Dump GE Graph, find error node in graph and check input dimension.

如何获取GE Graph以及GE Graph的详细介绍，请参见《ATC离线模型编译工具》 中的“参考 > dump图详细信息”章节。

6.22.6 EZ0006 Invalid_Input_Format

Symptom

OP[%s] %s has incorrect format[: %s], it should be %s.

Solution

1. Check input format.

2. Dump GE Graph, find error node in graph and check input format.

如何获取GE Graph以及GE Graph的详细介绍，请参见《ATC离线模型编译工具》 中的“参考 > dump图详细信息”章节。

6.22.7 EZ0007 Invalid_Input_Dtype

Symptom

OP[%s] %s has incorrect dtype[: %s], it should be %s.

Solution

1. Check input dtype.

2. Dump GE Graph, find error node in graph and check input dtype.

如何获取GE Graph以及GE Graph的详细介绍，请参见《ATC离线模型编译工具》 中的“参考 > dump图详细信息”章节。

6.22.8 EZ0501 Unsupported_Operator

Symptom

IR for Op [%s, optype [%s]], is not registered.

Possible Cause

IR for the operator type is not registered.

Solution

Submit an issue to request for support at https://gitee.com/ascend, or remove this type of operators from your model.

6.22.9 EZ3002 Unsupported_Operator

Symptom

Optype [%s] of Ops kernel [%s] is unsupported. Reason: %s.

Possible Cause

The operator type is unsupported in the operator information library due to specification mismatch.

Solution

Submit an issue to request for support at https://gitee.com/ascend, or remove this type of operators from your model.

6.22.10 EZ3003 Unsupported_Operator

Symptom

No supported Ops kernel and engine are found for [%s], optype [%s].

Possible Cause

The operator is not supported by the system. Therefore, no hit is found in any operator information library.

Solution

1. Check that the OPP component is installed properly.

2. Submit an issue to request for the support of this operator type.

6.22.11 EZ9010 Unsupported_Operator

Symptom

No parser is registered for Op [%s, optype [%s]].

Possible Cause

No parser is registered for the operator type.

Solution

Submit an issue to request for support at https://www.hiascend.com/support.

---

## 6.23 AclNN Errors

6.23 AclNN Errors

6.23.1 EZ1001 AclNN_Parameter_Error

Symptom

Parameter validation failed. Please check the log.

Solution

Check whether the aclnn input param is correct.

6.23.2 EZ9903 AclNN_Runtime_Error

Symptom

The error information is not fixed. Check the error information according to the specific prompt.

Solution

In this scenario, collect the plog when the fault occurs and locate the fault based on the plog.

6.23.3 EZ9999 AclNN_Inner_Error

Symptom

The error information is not fixed. Check the error information according to the specific prompt.

Solution

1. Check whether the CANN package is correct.

2. Check whether the environment variable is correct.

---

## 6.24 E*9*** Inner Error

6.24 E*9*** Inner Error

E*9***表示系统内部错误码，请根据报错信息进行问题排查。如果问题仍然存在，请联系技术支持。您可以获取日志后单击Link联系技术支持。

各模块内部错误码如下（模块的介绍请参见6.1 使用说明）：

-  E19999

-  EK9999

-  EO9999

-  EZ9999
