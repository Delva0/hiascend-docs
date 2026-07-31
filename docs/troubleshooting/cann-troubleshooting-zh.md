# CANN 9.1.0 Troubleshooting & Error Codes (ZH)

> Version: `CANN 9.1.0` | Sections: 41 | Source: CANN 9.1.0 Troubleshooting & Error Codes (ZH) (CANN 9.1.0, official PDF)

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
26. 6.6 Auto Tune Errors
27. 6.7 RLTune Errors
28. 6.8 RTS Errors
29. 6.9 LxFusion Errors
30. 6.10 AOE Errors
31. 6.11 ACL Errors
32. 6.12 HCCL Errors
33. 6.13 Profiling Errors
34. 6.14 Driver Errors
35. 6.15 Queue Schedule Errors
36. 6.16 DVPP Errors
37. 6.17 AMCT Errors
38. 6.18 DUMP Errors
39. 6.19 Operator Errors
40. 6.20 Nnopbase Errors
41. 6.21 E*9*** Internal error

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

Device侧系统类日志和其他维测信息需要使用msnpureport工具导出到Host 侧，详细使用方法及约束请参见《msnpureport工具》。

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
EZ9999: Internal error!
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
| 不依赖或不使用PyTorch/MindSpore/TensorFlow 框架的业务，例如离线推理、单算子调用、构图等。 | 需复跑业务用户手动收集部分信息时，需要先设置环境变量、再跑业务，才能收集。例如收集算子exception dump文件时，需要先设置NPU_COLLECT_PATH环境变量。关于 NPU_COLLECT_PATH的详细描述请参见《环境变量参考》中的“故障信息收集 > NPU_COLLECT_PATH”。 关于手动收集信息的详细描述请参见用户手动收集步骤。 若设置了环境变量NPU_COLLECT_PATH，会导致业务变慢，影响性能，不建议长期开启，定位问题之后建议及时关闭。 说明性能敏感、但磁盘资源充足的情况下，后续希望在不复跑业务的情况下自动生成exception dump文件分析AI Core Error问题，可调用aclInit接口开启异常算子Dump配置（即在json文件中配置dump_scene参数）。该方式下，大部分网络，性能影响在1%以下，但开启后，多次AI Core Error问题生成的dump文件会消耗磁盘空间，用户需自行清理历史dump数据。详细接口说明请参见《Runtime运行时 API》中的“初始化和去初始化 > aclInit”章节。 |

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

-  此处收集的dump文件无法通过文本工具直接查看其内容，若需查看dump文件内容，请参见3.2.4 解析Dump文件。

c. 收集Device侧系统类日志和其他维测信息，包括slog日志、syslog日志、黑匣子等。

在Host侧以root用户运行msnpureport工具，将这部分日志导出到Host侧， 然后再移动至aic_err_info目录下：
\# 在Host上有读写权限的目录下（例如${HOME}/ascend/report）执行msnpureport命令 msnpureport -f

\# 移动日志文件到aic_err_info目录 mv ${HOME}/ascend/report aic_err_info/d. 将${HOME}/aic_err_info目录下的信息移动到另一个目录下，目录名上可带上时间戳，便于按时间管理每一次收集的故障信息。 mv ${HOME}/aic_err_info  ${HOME}/aic_err_info_timestamp

-  需复跑业务场景

a. 创建一个空目录（此处以aic_err_info为例），用于统一存放收集到的AI Core Error问题信息。 mkdir ${HOME}/aic_err_info b. 设置环境变量。

```
各环境变量的设置示例如下：
# 在ASCEND_WORK_PATH指定的目录下默认生成plog、atrace目录，分别存放应用类日志、trace日
志
export ASCEND_WORK_PATH=${HOME}/aic_err_info
# 指定存放应用类日志的目录，ASCEND_PROCESS_LOG_PATH环境变量存放应用类日志的优先级更
高
export ASCEND_PROCESS_LOG_PATH=${HOME}/aic_err_info/plog
```

\# 在NPU_COLLECT_PATH指定的目录下默认生成extra-info目录，其子目录data-dump中存放 exception dump文件、异常算子编译信息 export NPU_COLLECT_PATH=${HOME}/aic_err_info/关于环境变量的详细说明及约束，请参见《环境变量参考》中的以下章节：
-  “安装配置相关 > ASCEND_WORK_PATH”
-  “日志 > ASCEND_PROCESS_LOG_PATH”
-  “故障信息收集 > NPU_COLLECT_PATH”

c. 复跑业务，即再次运行用户的业务程序，可从环境变量指定的路径下获取应用类日志、trace日志、exception dump文件、异常算子编译信息。

此处要先检查下环境变量NPU_COLLECT_PATH指定的路径下是否有算子编译信息（*.o和*.json文件），如果没有，则可先从CANN软件默认安装路径为/usr/local/Ascend/cann下查找，再从默认目录${HOME}/atc_data下查找。具体查找方法请参见2.1.6.2 手动收集算子编译信息（算子.o和.json文件）。

d. 收集Device侧系统类日志和其他维测信息的方法与不复跑业务场景下的收集方法相同，请参见c。

e. 将${HOME}/aic_err_info目录下的信息移动到另一个目录下，目录名上可带上时间戳，便于按时间管理。

mv ${HOME}/aic_err_info  ${HOME}/aic_err_info_timestamp

工具自动收集步骤

asys工具的使用约束请参见3.1.1 asys工具功能及约束，在使用asys工具前需先安装、 配置asys工具，请先参见3.1.2 环境准备处的前提条件说明。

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

执行命令后，用户根据终端界面提示的info.txt文件所在的路径，通过info.txt文件中的提示信息进行问题分析和定位，重点关注下表所示的关键信息。若2.1.3 收集AI Core

Error问题信息中收集的信息中存在多个AI Core Error问题，则msaicerr工具按日志时间解析第一次出现的AI Core Error问题。

表2-1 关键信息

| 关键信息 | 问题原因 | 典型案例及处理方法 |
| --- | --- | --- |
| Failed to execute the built-in sample operator. Check the environment. | 环境异常。 | 2.1.5.6 系统环境/硬件问题 |
| Failed to execute the single-operator test case. The operator logic may be incorrect. | 单算子实现异常或编译过程异常。 根据提示信息分析是用户自定义算子，还是 cann内置算子。 查看debug_info.txt文件中的如下提示，表示工具自动生成了单算子用例脚本，您可以执行该脚本复现单算子问题， 根据提示排查问题，如果复现不了问题或者排查不出问题，请联系技术支持。您可以获取日志后单击Link联系技术支持。 Run 'export PYTHONPATH=/usr/local/Ascend/CANN-7.3/tools/msaicerr/:$PYTHONPATH;cd /usr/local/Ascend/CANN-7.3/tools/msaicerr;python3 /home/xxxxxxx/xxx/info_xxxx/aicerror_xxxx/test_single_op.py' can test op! | 2.1.5.7 单算子运行报错 |
| Atomic add has a precision overflow. Check the operator precision. Note that if tasks are concurrently executed on the NPU, a false warning may be reported. | 由于精度问题导致溢出。 | 2.1.5.8 atomic add精度溢出 |

| 关键信息 | 问题原因 | 典型案例及处理方法 |
| --- | --- | --- |
| The input/output memory address of the operator is abnormal (or the original dumped data fails). Check the framework or application. | 算子输入输出数据地址异常。 或者框架分配内存问题，此时需要区分是GE 或其它框架，联系技术支持。您可以获取日志后单击Link联系技术支持。 | 2.1.5.9 算子输入输出数据地址异常; 2.1.5.11 Dump数据失败 |
| If the arguments are inconsistent before and after operator execution, memory access may be out of bounds. You are advised to use the memory error detection model to locate the fault. | 算子输入输出参数异常。 | 2.1.5.10 算子输入args下发前后不一致 |
| The number of AI Cores in the environment is less than that required by the operator. | 环境中的AI Core数量比算子所需的AI Core数量少。 | 请检查使用msaicerr工具的环境与真实出错环境的AI Core数量是否一致，若一致，再联系技术支持处理。您可以获取日志后单击Link联系技术支持。 |
| The memset or atomic_clean operatoris not inserted before this operator in the graph, while memory cleanup is required before operator execution. | 构图异常。 | 联系技术支持处理。您可以获取日志后单击Link联系技术支持。 |
| The set_flag and wait_flag instructionsare not used togetherin the operator code. | set_falg和wait_flag指令不匹配。 | CANN内置算子联系技术支持处理。您可以获取日志后单击 Link联系技术支持。 自定义算子用户需自行排查算子代码。 |

| 关键信息 | 问题原因 | 典型案例及处理方法 |
| --- | --- | --- |
| The single-operator test case is successfully executed. In case of an unknown error mode, you are advised to: (1) check the operator again by using the msSanitizer tool. (2) If out-of-bounds memory access occurson other operators, you are advised to enable memory error detection with op_debug_config=oom and then check the operators. For details: https://www.hiascend.com/zh /document. (3) For details aboutthe framework, contact technical support. | 单算子复现执行成功。 | 联系技术支持处理。您可以获取日志后单击Link联系技术支持。 |
| Internal error. Contact technical support. | 内部错误。 | 联系技术支持处理。您可以获取日志后单击Link联系技术支持。 |
| The maintenance and test information is insufficient or the format is incorrect, contact technical support. | 维测信息不足或格式错误。根据具体报错信息修改维测数据或格式。 | 联系技术支持处理。您可以获取日志后单击Link联系技术支持。 |

若执行msaicerr工具失败：

1. 检查使用工具的前提条件是否满足、2.1.3 收集AI Core Error问题信息中收集的信息是否完整；

2. 再参见2.1.5.12 算子输入args错误排查算子参数问题；

3. 如果无法定位问题，您可以获取日志后单击Link联系技术支持。

msaicerr工具的其它参数及功能请参见3.2.1 msaicerr工具功能及约束。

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
| --- | --- |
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

训练场景下，对于PyTorch框架，请参考《传统模型性能调优指南》调优精度。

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

推理场景：执行ATC模型转换，通过--op_debug_config调测选项开启内存检测功能。

假设开启Global Memory内存检测功能的配置文件名称为gm_debug.cfg，文件内容配置示例如下：

op_debug_config=ccec_O0,ccec_g,oom

将该文件上传到ATC工具所在服务器，例如上传到$HOME/module，使用示例如下：

--op_debug_config=$HOME/module/gm_debug.cfg

训练场景：通过修改NPU默认配置项npu.global_options().op_debug_config开启内存检测功能。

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

在Atlas 训练系列产品上，地址是0x1240开头，如果出现不是0x1240开头的地址则可能异常，需排查。以上报错日志中，在Atlas 训练系列产品上，args after execute处

0x4f453840、0x124201ea7400、0x12420240cc00、0x1241c006dc28等信息，其中第一个参数0x4f453840，非0x1240开头，怀疑该参数地址是Host内存地址而不是 Device内存地址，导致AI Core读取错误。

在Atlas A2 训练系列产品/Atlas A2 推理系列产品上，地址不是0x1240开头，如果出现0x1240开头的地址则可能异常，需排查。

处理方法

需排查训练脚本，对于使用除法的地方，例如使用了cpu_tensor/npu_tensor，由于 cpu_tensor是Host内存地址，而npu_tensor又是Device内存地址，这会导致AI Core读取错误，应将两张都修改为Device内存地址。

2.1.6 参考信息

2.1.6.1 使用msnpureport 工具收集更多AI Core Error 信息

联系技术支持定位一些疑难AI Core Error问题时，除了2.1.3 收集AI Core Error问题信息中收集的信息外，还需借助msnpureport工具获取Device配置信息、设置 TaskSchedule是否自动复位加速器、导出寄存器信息、设置AI Core上任务串联或并行执行、屏蔽指定AI Core或Vector Core上的任务执行等，以便更进一步排查算子问题、 硬件问题。定位问题后，建议恢复配置，以免影响业务性能。

关于msnpureport工具的详细使用方法及约束请参见《msnpureport工具》中的“查询和设置Device维测配置信息”。应用进程运行过程中不支持使用“查询和设置 Device维测配置信息”中的命令，可能会导致应用进程运行异常或本步骤中的命令执行异常，需应用进程退出后才能使用。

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

```
# 在${HOME}/err_log_info目录下创建一个存放日志和文件的目录
cd ${HOME}/err_log_info
mkdir report
# 在report目录下执行msnpureport命令
cd report
msnpureport -f
```

关于日志级别、日志路径以及日志文件的详细介绍请参见《日志参考》。

工具自动收集方法

asys工具的使用约束请参见3.1.1 asys工具功能及约束，在使用asys工具前需先安装、 配置asys工具，请先参见3.1.2 环境准备处的前提条件说明。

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

关键字：host侧用户态plog日志中搜索“DEV_PROC_MEM”，搜索结果示例如下所示： run/plog/plog-4176893_20240629161823165.log:474:[INFO] DRV(4176893,python3.7):2024-06-29-16:19:29.085.761 [ascend][curpid: 4176893, 4185695][drv]

```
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

asys工具的使用约束请参见3.1.1 asys工具功能及约束，在使用asys工具前需先安装、 配置asys工具，请先参见3.1.2 环境准备处的前提条件说明。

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
asys工具命令示例如下，其安装及详细参数说明请参见3.1.2 环境准备。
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

asys工具的使用约束请参见3.1.1 asys工具功能及约束，在使用asys工具前需先安装、 配置asys工具，请先参见3.1.2 环境准备处的前提条件说明。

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

-  trace文件解析/coredump文件解析/stackcore文件解析/coretrace文件解析/UB 文件解析：解析各类文件，以便后续定位问题。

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

3.1.2 环境准备

已在CANN运行环境上安装Toolkit软件包。详细安装请参见《CANN 软件安装》。

安装CANN软件后，使用CANN运行用户进行编译、运行时，需要以CANN运行用户登录环境，执行source ${INSTALL_DIR}/set_env.sh命令设置环境变量。${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。以root用户安装为例，安装后文件默认存储路径为：/usr/local/Ascend/cann。

设置环境变量后，可直接输入asys命令符使用asys工具，无需进入asys工具所在的目录。

3.1.3 故障信息收集

功能说明

不复跑业务，仅收集故障信息，例如软硬件信息、日志等。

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

注意事项

-  业务复跑默认开启算子编译文件、GE dump图和TF Adapter dump图收集功能。

-  asys launch命令执行时会自动开启NPU_COLLECT_PATH、 ASCEND_PROCESS_LOG_PATH、ASCEND_WORK_PATH环境变量临时存放收集到的信息，asys launch命令执行结束时会自动关闭这些环境变量，若用户在执行 asys launch命令前手动设置了这些环境变量，则用户设置的这部分环境变量会被覆盖、不生效；若复跑的用户任务脚本中涉及NPU_COLLECT_PATH、 ASCEND_PROCESS_LOG_PATH、ASCEND_WORK_PATH这些环境变量，则可能导致asys工具设置的环境变量被覆盖、不生效，进而导致无法收集对应的信息。 各环境变量的详细说明及约束，请参见《环境变量参考》。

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
asys工具启动时，环境变量默认使用该文件里的配置值，但如果复跑任务脚本中
将这些环境变量配置为其它值，则会发生环境变量覆盖，以复跑任务脚本中设置
的值为准。因此，可能造成收集到的维测信息不满足定位需求。
```

2. 执行业务复跑+故障信息收集命令。 asys launch --task="sh ../run.sh" --tar="True" --output=$HOME/dfx_info 执行完命令后，在{output}/asys_output_timestamp路径下的故障信息文件目录如下所示：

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

命令格式

asys info -r="status" -d=deviceId

参数说明

-  r：必选参数，指定需展示的信息类型，支持如下取值：

– status：显示device的信息，包含芯片型号、温度、健康状态、CPU和AI Core信息等。

– software：显示Host的软件信息，包含系统和内核版本、CANN包版本等信息。

– hardware：显示Host和Device的硬件信息，包括Host的CPU型号&核数、内存容量和硬盘容量，Device的NPU个数&型号，AI CPU/AI Core/AI Vector个数等信息。

-  d：可选参数，指定需要展示信息的deviceId，不设置该参数，默认展示device 0 的信息, 仅-r=status时有效。

使用示例和输出示例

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

注意事项

综合检测相关命令必须在物理机且root用户下执行。

对于Atlas 200I/500 A2 推理产品、Atlas 推理系列产品、Atlas 训练系列产品，不支持使用综合检测功能。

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

-  将symbol指定为0（解析所有地址行） asys analyze -r=coredump --exe_file=atrace_test --core_file=core_atrace_test_001 --symbol=0 --output=$HOME/dfx_info 解析后的stackcore格式文件示例如下，后续可以使用asys工具的stackcore文件解析功能进一步解析。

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

-  将symbol指定为1（只解析in ?? () 行） asys analyze -r=coredump --exe_file=atrace_test --core_file=core_atrace_test_002 --symbol=1 --output=$HOME/dfx_info 解析后的stackcore格式文件示例如下，后续可以使用asys工具的stackcore文件解析功能进一步解析。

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

-  Device侧stackcore文件，请参见《msnpureport工具》中的“导出Device侧系统类日志和其他维测信息 > 单次导出Device侧系统类日志和其他维测信息”章节导出stackcore文件。

-  使用asys工具的coredump文件解析功能获得的stackcore文件。

注意事项

stackcore解析功能依赖readelf进行文件信息的获取、依赖addr2line进行堆栈函数名和行号的解析，两者都是linux系统自带工具，请确保readelf、addr2line已安装且执行该脚本的用户有权限执行。

需在获取stackcore文件的环境中执行stackcore文件解析命令，否则可能导致解析结果不准确。

命令格式

asys analyze -r=stackcore --file=filename --symbol_path=path1,path2 --output=path3

或

asys analyze -r=stackcore --path=directory --symbol_path=path1,path2 --output=path3

参数说明

-  r： 必选参数，解析模式，此处设置为stackcore，用于解析stackcore格式的文件 （*.txt文件），供后续定位使用。

-  file：用于解析单个文件，此处设置为包含路径的文件名，stackcore模式必选。

-  path：指定目录，用于解析指定目录及其子目录下的多个文件，stackcore模式下选择path参数、file参数中的一个，两者不能同时存在。

-  symbol_path：stackcore模式解析所需要的动态库目录，可传多个目录，用逗号隔开，symbol_path只扫描当前目录下的动态库，先找路径1，再找路径2，不扫描子目录，为防止误解析建议将相关动态库放在一个路径下。stackcore模式可选，不指定symbol_path参数时从stackcore文件中获取所需要的动态库路径，为防止找不到动态库文件，建议仅在发生coredump错误的环境上使用。

-  output：可选参数，其值作为asys工具的结果输出目录的路径前缀，即最终输出目录为{output}/asys_output_timestamp。命令行中不带output参数时，输出结果存放在命令行执行目录下；若output指定值为空、无效字符串、或指定路径目录无写权限、或创建目录失败，则asys工具退出执行并报错。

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

若需获取coretrace文件，请参见《msnpureport工具》中的“导出Device侧系统类日志和其他维测信息 > 单次导出Device侧系统类日志和其他维测信息”章节导出 coretrace文件。

注意事项

-  coretrace解析功能依赖addr2line进行堆栈函数名和行号的解析，这是linux系统自带工具，请确保addr2line已安装且执行该脚本的用户有权限执行。

-  需在获取coretrace文件的环境中执行coretrace文件解析命令，否则可能导致解析结果不准确。

-  仅Ascend 950PR/Ascend 950DT支持使用coretrace文件解析功能。

-  对于Atlas A3 训练系列产品/Atlas A3 推理系列产品、Atlas A2 训练系列产品/Atlas A2 推理系列产品，不支持使用coretrace文件解析功能。

-  对于Atlas 200I/500 A2 推理产品、Atlas 推理系列产品、Atlas 训练系列产品，不支持使用coretrace文件解析功能。

命令格式

asys analyze -r=coretrace --file=filename --symbol_path=path1,path2 --output=path3

或

asys analyze -r=coretrace --path=directory --symbol_path=path1,path2 --output=path3

参数说明

-  r： 必选参数，解析模式，此处设置为coretrace，用于解析coretrace格式的文件 （coretrace.*文件），供后续定位使用。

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

若需获取UB（Unified Bus）文件，请参见《msnpureport工具》中的“导出Device侧系统类日志和其他维测信息 > 单次导出Device侧系统类日志和其他维测信息”章节导出UB文件。

命令格式

asys analyze -r=ub --path=directory --output=path

参数说明

-  r： 必选参数，解析模式，此处设置为ub，用于解析二进制格式的UB维测信息采集文件，供后续定位使用。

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

注意事项

导出实时堆栈信息时，asys工具会检索trace日志所在的目录，若trace日志文件过多， 可能会导致asys工具执行时间长，因此建议先清理trace日志（trace日志默认存放路径为$HOME/ascend/atrace/），再执行asys工具导出实时堆栈信息。关于trace日志的详细介绍请参见《日志参考》中的“查看trace日志”。

命令格式

asys collect -r=stacktrace --remote=pid --all --quiet --timeout=num --output=path

参数说明

-  r： 必选参数，此处设置为stacktrace，用于实时导出堆栈信息，供后续定位使用。若不设置本参数，则表示执行故障信息收集功能，但此时不能与--remote、--all、--quiet参数混用。

命令执行成功后，根据终端屏幕提示获取导出的文件。

-  remote：指定卡住进程的进程ID，在-r=stacktrace时必选。ID取值要求大于或等于2，若此处传入的进程ID不存在，asys命令报错退出。

-  all：设置该参数表示导出卡住进程中所有线程的堆栈信息，在-r=stacktrace时必选。

-  quiet：可选参数，导出堆栈信息过程中，设置该参数关闭与用户交互的开关，不设置该参数则默认开启交互，需用户确认当前服务器上是否打开trace处理的信号集（将ASCEND_COREDUMP_SIGNAL设置为非none的其他值，或未设置该环境变量）。在-r=stacktrace时可选择使用本参数。

由于导出实时堆栈信息时，需要向指定进程发送信号35，如果关闭trace处理的信号集，则会终止卡住进程，无法导出堆栈信息。

关于ASCEND_COREDUMP_SIGNAL环境变量及trace处理的信号集的详细说明请参见《环境变量参考》。

-  timeout：可选参数，指定导出实时堆栈的超时时间，取值范围：[1, 60]，单位秒。不设置该参数，默认10秒。

output：可选参数，其值作为asys工具的结果输出目录的路径前缀，即最终输出目录为{output}/asys_output_timestamp。命令行中不带output参数时，输出结果存放在命令行执行目录下；若output指定值为空、无效字符串、或指定路径目录无写权限、或创建目录失败，则asys工具退出执行并报错。

使用示例和输出说明

asys collect -r=stacktrace --remote=892839 --all --quiet --timeout=10 --output=./

```
输出示例如下：
2026-06-26 03:12:35,573 [ASYS] [INFO]: asys start.
2026-06-26 03:12:35,615 [ASYS] [WARNING]: This command sends signal 35 to the process:892839. If the
process is executed to disable signal receiving through the environment variable
ASCEND_COREDUMP_SIGNAL=none, the process:892839 will be killed.
2026-06-26 03:12:35,615 [ASYS] [INFO]: bin file generate path is /root/ascend/atrace, get from default path.
2026-06-26 03:12:36,236 [ASYS] [INFO]: bin file generated, awaiting stack trace completion.
2026-06-26 03:12:36,988 [ASYS] [INFO]: start parse bin file
2026-06-26 03:12:36,997 [ASYS] [INFO]: stackcore file path: /root/ascend/atrace/
trace_892633_892633_20260626030851615735/stackcore_event_892839_20260626031235677855/
stackcore_tracer_35_892839_aoe_20260626031235677902.txt
2026-06-26 03:12:36,998 [ASYS] [INFO]: Stacktrace output directory: /root/asys_output_20260626031235573
2026-06-26 03:12:36,998 [ASYS] [INFO]: collect task execute finish.
2026-06-26 03:12:36,998 [ASYS] [INFO]: asys finish.
```

3.1.15 环境配置

功能说明

获取或恢复指定配置。

注意事项

环境配置相关命令必须在物理机且root用户下执行。

对于Atlas 200I/500 A2 推理产品、Atlas 推理系列产品、Atlas 训练系列产品，不支持使用环境配置功能。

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

注意事项

1. 为保证解析数据的准确性，在复现AI Core Error问题前，建议先清理一下日志。

2. 避免循环拷贝，--output目录不能为--path目录或者其子目录。

命令格式

```
# 以下命令中aic_err_info_timestamp为存放AI Core Error问题信息的目录，请根据实际情况替换
asys analyze -r=aicore_error -d=deviceId --path=${HOME}/aic_err_info_timestamp
```

参数说明

-  r：必选参数，解析模式，此处设置为aicore_error。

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

注意事项

对于Atlas 200I/500 A2 推理产品、Atlas 推理系列产品、Atlas 训练系列产品，不支持使用环境配置功能。

命令格式

asys profiling -r=aicore -p=time -d=deviceId --output=./ --aic_metrics=PipeUtilization

参数说明

-  r：必选参数，采集类型，类型为字符串枚举，取值如下，支持输入多个枚举类型，以英文逗号分隔。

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

先使用ctrl+z中止业务复跑task，接着再次拉起业务复跑task，屏显日志显示业务复跑task错误，如下所示。

```
[INFO]: launch task start, running:
[WARNING]: task occurred error, output:
Segmentation fault (core dumped)
Process ForkServerPoolWorker-7:
Traceback (most recent call last):
  File "/usr/local/python3.7.5/lib/python3.7/multiprocessing/pool.py", line 127, in worker
put((job, i, result))
......
BrokenPipeError: [Errno 32] Broken pipe
```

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

这时，可根据plog日志（默认路径为$HOME/ascend/log/run|debug/plog/plog-pid_*.log）中的unregister all signal handlers, can not capture signal关键字判断实时堆栈导出功能相关的资源已释放，需再次执行用户业务，才可以导出实时堆栈信息。

d. 实时堆栈导出功能异常。

这时，可在plog日志（默认路径为$HOME/ascend/log/run|debug/plog/plog-pid_*.log）中搜ERROR关键字，查看具体报错信息，联系技术支持。单击Link联系技术支持。

---

## 3.2 msaicerr工具使用指导

3.2 msaicerr 工具使用指导

3.2.1 msaicerr 工具功能及约束

msaicerr工具可用于分析AI Core Error问题、解析Dump文件、检查环境。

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

执行业务时，若日志文件或屏幕打印信息中包含如下AI Core Error报错，此时，需要先获取AI Core Error问题相关的故障信息，再配合使用msaicerr工具分析AI Core Error 问题的故障信息，辅助定位AI Core Error问题。

```
# 报错示例
there is an xx aicore error
# 或报错示例
there is an xx aivec error
```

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

执行命令后，用户根据终端界面提示的info.txt文件所在的路径，通过info.txt文件中的提示信息进行问题分析和定位。若故障信息中存在多个AI Core Error问题，则msaicerr 工具按日志时间解析第一次出现的AI Core Error问题。

在执行msaicerr.py工具后，在执行msaicerr.py工具的同级目录下，会生成 “debug_info.txt”或“info_{时间戳}/debug_info.txt”文件，用于记录工具执行过程中的日志信息。

3.2.4 解析Dump 文件

功能说明

将Dump文件解析成.bin或.npy文件，文件中记录算子的输入、输出、workspace等信息。

命令格式

python3 msaicerr.py -d path1 -out path2

参数说明

-  -d或--data：必选参数，解析Dump文件时用于指定Dump文件路径，包含文件名。

-  -out或--output_path：可选参数，指定解析结果文件的存放路径，如果不指定， 则解析结果默认跟Dump文件存放在同一路径下。

使用示例和输出说明

python3 msaicerr.py -d /demo/extra-info/data-dump/0/exception_info.2.1.20250611171538370

输出示例如下：

```
[INFO] The dump file directory will be used to as the output directory of the parsed results.
[INFO] Parse dump file finished, result path is: /demo/dfx/data-dump/0
```

根据提示，获取解析结果文件。

在执行msaicerr.py工具后，在执行msaicerr.py工具的同级目录下，会生成 debug_info.txt文件，用于记录工具执行过程中的日志信息。若debug_info.txt中提示 Can not read with dtype xxx，则表示存在工具不能识别的数据类型，需由用户自行安装第三方库文件，例如，若提示Can not read with dtype bfloat16，则需安装 bfloat16ext库。

3.2.5 转换Dump 文件数据类型

功能说明

转换*.bin格式的Dump文件中的数据类型。

*.bin格式的Dump文件可从3.2.4 解析Dump文件中获取。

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

5.2.11 EE1023 资源不足问题

问题现象描述

当Runtime向Driver申请Stream、Event、Notify所涉及的硬件调度资源失败时触发 EE1023的报错，表示Device上硬件资源不足。

EE1023报错示例如下：

```
Resource_Error(EE1023): Expanding the capacity failed. Reason: There are too many asynchronous copy
tasks in the ACL Graph. 1. If the value of numBatches for aclrtMemcpyBatchAsync in the ACL Graph is too
large, reduce the value of numBatches. 2. If the value of height for aclrtMemcpy2dAsync in the ACL Graph
is too large, reduce the value of height.
        Solution: For details about the troubleshooting method, search for the keyword "EE1023" on https://
www.hiascend.com/document/.
TraceBack (most recent call last):
......
```

定位思路

1. 确认资源类型。

根据EE1023报错Reason的提示及同一时段的plog日志中的retCode，判断硬件资源不足的类型或场景。plog日志是指Host应用类日志，默认路径“$HOME/ascend/log/[run|debug]/plog/plog-pid_*.log”。

| plog日志中的 retCode | 典型日志关键词 | 资源类型 |
| --- | --- | --- |
| 0x7020023 | Alloc Stream resource failed或resource alloc fail 或Failed to alloc stream id | Stream资源 |
| 0x702001b | Alloc Notify resource failed 或no notify resource | Notify资源 |
| 0x7020019 | Alloc Event resource failed | Event资源 |
| 0x7110019 | The number of async copy tasks reaches the maximum limit | 异步拷贝任务队列资源 |

2. 进一步排查各类资源不足的原因。

各类资源不足的排查方法请参见Stream资源不足现象及解决方法、Notify资源不足现象及解决方法、Event资源不足现象及解决方法、异步拷贝任务队列资源不足现象及解决方法。

不同类型的资源，涉及排查的接口不同，整体思路如下：

a. 检查相关资源的创建和销毁是否配对。对不再使用的资源需及时调用对应的 Destroy接口释放，例如如 aclrtDestroyStream、aclrtDestroyEvent、 aclrtDestroyNotify、aclmdlRIDestroy。

b. 查看设备资源占用。使用npu-smi info命令查看Device资源占用状态，确认是否有其他进程占用资源。

c. 排查多进程。若多进程共用同一Device，需减少并发进程数量。

3. 联系技术支持。

若以上步骤无法解决，您可以获取日志后单击Link联系技术支持。

Stream 资源不足现象及解决方法

\### 问题现象

-  报错示例1：

```
EE1023打屏报错：
Resource_Error(EE1023): Alloc Stream resource failed. Reason: Too many streams are captured to the
ACL graph (model_id=49).
        Solution: For details about the troubleshooting method, search for the keyword "EE1023" on
https://www.hiascend.com/document/.
TraceBack (most recent call last):
        Build SQ/CQ failed, stream_id=47, model_id=49, retCode=0x7020023.
[FUNC:PrepareModelExecute][FILE:capture_model.cc][LINE:352]
        rtModelExecute execution failed, reason=driver error:resource alloc fail[FUNC:FuncErrorReason]
[FILE:error_message_manage.cc][LINE:69]
```

plog日志中的报错：

```
[ERROR] RUNTIME(227839,rtstest_host):2026-07-13-11:39:20.982.549
[capture_model.cc:1078]227839 AllocSqCqProc:sq cq res alloc failed, model_id=63, alloc num=1, total
res num=0, retCode=0x7020023.
[ERROR] RUNTIME(227839,rtstest_host):2026-07-13-11:39:20.982.556
[capture_model.cc:1799]227839 AllocSqCqAndBindInternal:alloc sq resource failed, model_id=63,
required number=1, current available number=0, maximum number=0, retCode=0x7020023.
[ERROR] RUNTIME(227839,rtstest_host):2026-07-13-11:39:20.982.566
[capture_model.cc:1802]227839 AllocSqCqAndBindInternal:Alloc Stream resource failed. Reason: Too
many streams are captured to the ACL Graph. ErrorCode=EE1023.
[ERROR] RUNTIME(227839,rtstest_host):2026-07-13-11:39:20.982.619
[capture_model.cc:1158]227839 BuildSqCq:alloc all sqcq failed, stream_id=61, model_id=63,
retCode=0x7020023.
[ERROR] RUNTIME(227839,rtstest_host):2026-07-13-11:39:20.982.624 [capture_model.cc:352]227839
PrepareModelExecute:Build SQ/CQ failed, stream_id=61, model_id=63, retCode=0x7020023.
[ERROR] RUNTIME(227839,rtstest_host):2026-07-13-11:39:20.982.640 [api_error.cc:3388]227839
ModelExecute:Execute model failed.
[ERROR] RUNTIME(227839,rtstest_host):2026-07-13-11:39:20.982.674 [api_c.cc:1713]227839
rtModelExecute:ErrCode=207005, desc=[driver error:resource alloc fail], InnerCode=0x7020023
[ERROR] RUNTIME(227839,rtstest_host):2026-07-13-11:39:20.982.681
[error_message_manage.cc:69]227839 FuncErrorReason:rtModelExecute execution failed,
reason=driver error:resource alloc fail
```

-  报错示例2：

```
EE1023打屏报错：
Resource_Error(EE1023): Alloc Stream resource failed. Reason: Too many streams are created.
        Solution: For details about the troubleshooting method, search for the keyword "EE1023" on
https://www.hiascend.com/document/.
TraceBack (most recent call last):
        rtStreamCreateWithFlags execution failed, reason=driver error:resource alloc
fail[FUNC:FuncErrorReason][FILE:error_message_manage.cc][LINE:69]
```

plog日志中的报错：

```
[ERROR] RUNTIME(11803,rtstest_host):2026-07-09-21:52:24.482.342 [stream.cc:728]11803
Setup:Alloc sq cq failed, stream_id=2047, retCode=0x7020023.
[ERROR] RUNTIME(11803,rtstest_host):2026-07-09-21:52:24.482.347 [stream.cc:731]11803
Setup:Alloc Stream resource failed. Reason: Too many streams are created. ErrorCode=EE1023.
[ERROR] RUNTIME(11803,rtstest_host):2026-07-09-21:52:24.482.377 [context.cc:1572]11803
StreamCreate:Setup stream failed, retCode=0x7020023.
[ERROR] RUNTIME(11803,rtstest_host):2026-07-09-21:52:24.482.388 [api_impl.cc:1487]11803
StreamCreate:Create stream failed, priority=0, flags=0.
[ERROR] RUNTIME(11803,rtstest_host):2026-07-09-21:52:24.482.402 [api_c_stream.cc:85]11803
rtStreamCreateWithFlags:ErrCode=207005, desc=[driver error:resource alloc fail],
InnerCode=0x7020023
[ERROR] RUNTIME(11803,rtstest_host):2026-07-09-21:52:24.482.405
[error_message_manage.cc:69]11803 FuncErrorReason:rtStreamCreateWithFlags execution failed,
reason=driver error:resource alloc fail
```

\### 原因分析

Device上的硬件资源总量有限，由当前Device上所有进程共享，显式创建的Stream （如通过aclrtCreateStream接口创建）或ACL Graph内部的Stream，均从同一Device 分配。

当已分配的资源不再使用但未及时释放时，可用资源会逐渐减少，最终导致新的申请失败。此外，多个ACL Graph并发执行时，正在执行的ACL Graph所占有的资源在其执行结束前无法被回收，此时其他ACL Graph无法获取资源。

\### 解决方法

1. 检查创建Stream和销毁Stream的接口是否成对调用，例如aclrtCreateStream和 aclrtDestroyStream是否成对调用。另外，对于空闲的Stream，应及时调用 aclrtDestroyStream释放资源。

2. ACL Graph场景下，若单个ACL Graph规格过大，导致所需硬件资源超过当前可用资源，需减小模型规格，降低单个ACL Graph占用的Stream数量。若多个ACL Graph并发执行，需减少并发数量，建议每批ACL Graph执行结束后再执行下一批。

Notify 资源不足现象及解决方法

\### 问题现象

-  报错示例1：

```
EE1023打屏报错：
Resource_Error(EE1023): Alloc Notify resource failed. Reason: Too many ACL graphs are executed
concurrently.
        Solution: For details about the troubleshooting method, search for the keyword "EE1023" on
https://www.hiascend.com/document/.
TraceBack (most recent call last):
        rtStreamEndCapture execution failed, reason=driver error:no notify
resource[FUNC:FuncErrorReason][FILE:error_message_manage.cc][LINE:69]
```

plog日志中的报错：

```
[ERROR] RUNTIME(486565,rtstest_host):2026-07-05-18:26:40.664.341
[context_aclgraph.cc:385]486565 CreateNotify:Notify create failed, setup failed, device_id=0,
retCode=0x702001b. ErrorCode=EE1023.
[ERROR] RUNTIME(486565,rtstest_host):2026-07-05-18:26:40.664.393
[context_aclgraph.cc:532]486565 StreamEndCapture:set notify for add capture stream failed,
device_id=0, origin stream_id=61, capture model_id=21845, stream_id=43694, retCode=0x702001b.
[ERROR] RUNTIME(486565,rtstest_host):2026-07-05-18:26:40.665.908
[api_c_standard_soc.cc:726]486565 rtStreamEndCapture:ErrCode=207009, desc=[driver error:no notify
resource], InnerCode=0x702001b
[ERROR] RUNTIME(486565,rtstest_host):2026-07-05-18:26:40.665.917
[error_message_manage.cc:69]486565 FuncErrorReason:rtStreamEndCapture execution failed,
reason=no notify resource. ErrorCode=EE1023.
```

-  报错示例2：

```
EE1023打屏报错：
Resource_Error(EE1023): Alloc Notify resource failed. Reason: Too many Notify objects are created.
        Solution: For details about the troubleshooting method, search for the keyword "EE1023" on
https://www.hiascend.com/document/.
TraceBack (most recent call last):
        Notify create failed, setup failed, drv devId=0, retCode=0x702001b[FUNC:NotifyCreate]
[FILE:api_impl.cc][LINE:4634]
        rtNotifyCreateWithFlag execution failed, reason=driver error:no notify
resource[FUNC:FuncErrorReason][FILE:error_message_manage.cc][LINE:69]
```

plog日志中的报错：

```
[ERROR] RUNTIME(9521,rtstest_host):2026-07-16-19:24:34.804.811 [api_impl.cc:4631]9521
NotifyCreate:Alloc Notify resource failed. Reason: Too many Notify objects are created.
ErrorCode=EE1023.
[ERROR] RUNTIME(9521,rtstest_host):2026-07-16-19:24:34.804.850 [api_impl.cc:4634]9521
NotifyCreate:Notify create failed, setup failed, drv devId=0, retCode=0x702001b
[ERROR] RUNTIME(9521,rtstest_host):2026-07-16-19:24:34.804.861 [api_error.cc:3681]9521
NotifyCreate:Create notify failed, device id=0.
[ERROR] RUNTIME(9521,rtstest_host):2026-07-16-19:24:34.804.875 [api_c.cc:1936]9521
rtNotifyCreateWithFlag:ErrCode=207009, desc=[driver error:no notify resource], InnerCode=0x702001b
[ERROR] RUNTIME(9521,rtstest_host):2026-07-16-19:24:34.804.879
[error_message_manage.cc:69]9521 FuncErrorReason:rtNotifyCreateWithFlag execution failed,
reason=driver error:no notify resource
[ERROR] RUNTIME(9521,rtstest_host):2026-07-16-19:24:34.809.302 [stars_engine.cc:1569]9540
ProcLogicCqReport:Task run failed, device_id=0, stream_id=60, task_id=0, sqe_type=63(unknown),
errType=0x8(sqe error), sqSwStatus=0
[ERROR] RUNTIME(9521,rtstest_host):2026-07-16-19:24:34.818.379 [device_error_proc.cc:1454]9540
ProcessStarsSqeErrorInfo:The error from device(chipId:0, dieId:0), serial number is 7, sqe error
occurred during task execution, stream_id:60, task_id:0, sq_id:3, sq_head:0.
```

\### 原因分析

Device上的硬件资源总量有限，由当前Device上所有进程共享，通过aclrtCreateNotify 接口创建的Notify，均从同一Device分配。

当已分配的资源不再使用但未及时释放时，可用资源会逐渐减少，最终导致新的申请失败。此外，多个ACL Graph并发执行时，正在执行的ACL Graph所占有的资源在其执行结束前无法被回收，此时其他ACL Graph无法获取资源。

\### 解决方法

1. 检查创建Notify和销毁Notify的接口是否成对调用，确认aclrtCreateNotify和 aclrtDestroyNotify是否成对调用。另外，对于空闲的Notify，应及时调用 aclrtDestroyNotify释放资源。

2. 在ACL Graph场景下，需检查是否存在已执行完毕但尚未销毁的ACL Graph，并及时调用aclmdlRIDestroy释放其内部占用的Notify资源。若多个ACL Graph并发执行，应降低并发数量，以防止多个ACL Graph同时占用大量Notify。

Event 资源不足现象及解决方法

\### 问题现象

```
EE1023打屏报错：
Resource_Error(EE1023): Alloc Event resource failed. Reason: Too many events are created.
        Solution: For details about the troubleshooting method, search for the keyword "EE1023" on https://
www.hiascend.com/document/.
TraceBack (most recent call last):
        rtEventCreateWithFlag execution failed, reason=driver error:no event resource[FUNC:FuncErrorReason]
[FILE:error_message_manage.cc][LINE:69]
```

plog日志中的报错：

```
[ERROR] RUNTIME(277881,rtstest_host):2026-07-13-12:23:44.070.908 [event_david.cc:101]277881
GenEventId:Alloc Event resource failed. Reason: Too many events are created. ErrorCode=EE1023.
[ERROR] RUNTIME(277881,rtstest_host):2026-07-13-12:23:44.071.023 [event_david.cc:104]277881
GenEventId:Failed to allocate event id, device_id=0, tsId=0, retCode=0x7020019.
[ERROR] RUNTIME(277881,rtstest_host):2026-07-13-12:23:44.071.041 [api_impl_david.cc:405]277881
EventCreate:Gen event id failed, device_id=0, tsId=0, retCode=0x7020019
[ERROR] RUNTIME(277881,rtstest_host):2026-07-13-12:23:44.071.053 [api_error.cc:1343]277881
EventCreate:Create event failed.
[ERROR] RUNTIME(277881,rtstest_host):2026-07-13-12:23:44.071.110 [api_c.cc:661]277881
rtEventCreateWithFlag:ErrCode=207007, desc=[driver error:no event resource], InnerCode=0x7020019
[ERROR] RUNTIME(277881,rtstest_host):2026-07-13-12:23:44.071.122
[error_message_manage.cc:69]277881 FuncErrorReason:rtEventCreateWithFlag execution failed,
reason=driver error:no event resource
```

\### 原因分析

Device上的硬件资源总量有限，由当前Device上所有进程共享，通过 aclrtCreateEvent、aclrtCreateEventWithFlag等接口创建的Event，均从同一Device分配。

当已分配的资源不再使用却未及时释放时，可用资源会逐渐减少，最终导致新的申请失败。此外，在循环中频繁创建Event，却未成对调用aclrtDestroyEvent接口来销毁 Event，导致Event资源泄漏，也会导致Event资源申请失败。

\### 解决方法

检查创建Event和销毁Event的接口是否成对调用，例如aclrtCreateEvent和 aclrtDestroyEvent是否成对调用。另外，对于空闲的Event，应及时调用 aclrtDestroyEvent释放资源。

异步拷贝任务队列资源不足现象及解决方法

\### 问题现象

```
EE1023打屏报错：
Resource_Error(EE1023): Expanding the capacity failed. Reason: There are too many asynchronous copy
tasks in the ACL Graph. 1. If the value of numBatches for aclrtMemcpyBatchAsync in the ACL Graph is too
large, reduce the value of numBatches. 2. If the value of height for aclrtMemcpy2dAsync in the ACL Graph
is too large, reduce the value of height.
        Solution: For details about the troubleshooting method, search for the keyword "EE1023" on https://
www.hiascend.com/document/.
TraceBack (most recent call last):
        rtMemcpy2dAsync execution failed, reason=driver error:no stream resource[FUNC:FuncErrorReason]
[FILE:error_message_manage.cc][LINE:69]
```

plog日志中的报错：

```
[ERROR] RUNTIME(830375,rtstest_host):2026-07-22-18:23:32.741.683 [stream_jetty_context.cc:69]830375
ExpandCapacity:Expanding the capacity failed. Reason: There are too many asynchronous copy tasks in the
ACL Graph. 1. If the value of numBatches for aclrtMemcpyBatchAsync in the ACL Graph is too large, reduce
the value of numBatches. 2. If the value of height for aclrtMemcpy2dAsync in the ACL Graph is too large,
reduce the value of height. ErrorCode=EE1023.
[ERROR] RUNTIME(830375,rtstest_host):2026-07-22-18:23:32.741.712 [stream_jetty_handler.cc:115]830375
CreateAndAppendWqe:ExpandCapacity failed, capacity=32768, max_depth=32768, stream_id=59,
device_id=7, retCode=0x7110019.
[ERROR] RUNTIME(830375,rtstest_host):2026-07-22-18:23:32.741.714 [stream_jetty_handler.cc:163]830375
HandleUbDmaTask:Append wqe failed, stream_id=59, retCode=0x7110019.
[ERROR] RUNTIME(830375,rtstest_host):2026-07-22-18:23:32.741.717 [memory_task.cc:60]830375
ConvertAsyncDma2DForSoftWareSq:HandleUbDmaTask failed, device_id=7, stream_id=59,
retCode=0x7110019.
[ERROR] RUNTIME(830375,rtstest_host):2026-07-22-18:23:32.741.719
[memory_memcpy_async_task.cc:496]830375 MemcpyAsyncTaskInitV2:ConvertAsyncDma2D failed,
retCode=0x7110019.
[ERROR] RUNTIME(830375,rtstest_host):2026-07-22-18:23:32.741.721 [memcpy_starsv2.cc:108]830375
Memcpy2DAsync:Init MemcpyAsyncTask failed, stream_id=60, retCode=0x7110019
[ERROR] RUNTIME(830375,rtstest_host):2026-07-22-18:23:32.741.726 [api_error.cc:3051]830375
MemCopy2DAsync:Memcpy2d async failed, dstPitch=1024, srcPitch=1024, width=1024, height=100, kind=1,
isInvolvePageableMemory=0
[ERROR] RUNTIME(830375,rtstest_host):2026-07-22-18:23:32.741.740 [api_c.cc:1324]830375
rtMemcpy2dAsync:ErrCode=207008, desc=[driver error:no stream resource], InnerCode=0x7110019
[ERROR] RUNTIME(830375,rtstest_host):2026-07-22-18:23:32.741.743
[error_message_manage.cc:69]830375 FuncErrorReason:rtMemcpy2dAsync execution failed, reason=driver
error:no stream resource
```

\### 原因分析

ACL Graph中提交大量异步拷贝任务会持续占用硬件资源，任务在队列中累计超过上限，导致后续异步拷贝任务提交失败。

\### 解决方法

-  在ACL Graph中，如果调用aclrtMemcpyBatchAsync批量复制接口时传入的 numBatches值过大，则需要减小numBatches的值。

-  在ACL Graph中，如果调用aclrtMemcpy2dAsync矩阵数据复制接口时传入的 height值过大，则需要减小height的值。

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
E19999: Internal error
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

-  原因3：（长稳时高优排查）排查EP域其他卡上的服务进程有无异常退出：远端进程退出会导致映射至本端的远端进程地址资源释放，本端通信访问远端时会表现

为算子error code为0x800000的“MTE out of range”报错，需要找到远端进程退出原因，可优先确认是否有core文件产生。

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

工具的获取和参数介绍参见《msnpureport工具》。

msnpureport -f

执行完后，在当前路径下生成以时间戳命名的文件夹，假设为 “2025-12-20-19-11-27”。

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

视频解码失败，Device日志提示-512返回码：[dvpp_ioctl_vpc 845] call proc failed:-512, engine_id:1，如下所示。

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
| PNGD | -22 -14 -16 -5 5 | 参数错误或者不支持 拷贝用户态数据时地址异常或者释放引擎失败 申请引擎失败 解码失败且复位成功 解码失败且复位失败 | 常见错误打印：; • 返回值5/-5：日志1 “Time out: wait failed xx”解码超时 （图片格式不正确等码流异常等导致）。; • 返回值5/-5：日志2 “Signal interrupted:xx, engine_id:xx”解码时被异常中断。 |
| JPEGD | -22 -14 -16 -1 -2/-3 -23 -24/-25 | 参数错误或者不支持或者解码成功但是重置寄存器失败 拷贝用户态数据时地址异常或者释放引擎失败 申请引擎失败 解码失败且复位成功 解码超时且复位成功 解码失败并且复位失败 解码超时并且复位失败 | 常见错误打印：; • 返回值-1/-23：日志 “Decode abnormal, abnormal status:xx decode error! engine id:xx”硬件上报异常中断（图片格式不正确等码流异常导致）。; • 返回值-2/-24：日志 “Decode abnormal, abnormal status:xx decode over time!, engine id:xx”解码超时（总线繁忙，系统缺页等导致）。 |
| VPC | -22 -11 -14 -16 -35 -512 -32 | 参数错误或者不支持 引擎处理异常， 需要重试 拷贝用户态数据时地址异常或者释放引擎失败 申请引擎失败 解码超时 等待解码时被异常中断 硬件解码失败驱动捕捉到异常 | 常见错误打印：; • 返回值-35：日志 “dvpp_vpc_engine_p roc pipe wait time out: engine id:xx”解码超时（总线繁忙、异常缺页等导致）。; • 返回值-32：日志 “Hardware process failed, engine id:xx” 解码错误（码流异常等导致）。 |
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

1. 检查代码，根据《DVPP媒体加速库》中的“媒体数据处理V1 API > VPC图像处理功能”或《DVPP媒体加速库》中的“媒体数据处理V2 API > VPC图像处理功能”，检查对应格式的内存大小要求;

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

2. 根据日志描述的错误信息，参考《DVPP媒体加速库》中的“媒体数据处理V1 API > VPC图像处理功能”或《DVPP媒体加速库》中的“媒体数据处理V2 API > VPC 图像处理功能”章节的约束修改。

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

2. 根据日志描述的错误信息，参考《DVPP媒体加速库》中的“媒体数据处理V1 API > VPC图像处理功能”或《DVPP媒体加速库》中的“媒体数据处理V2 API > VPC 图像处理功能”章节的约束修改。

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

如果sample解码正常，那就是开发本身的代码逻辑有问题，可以参考“专用加速器 > 媒体数据处理（DVPP）> 媒体数据处理V1 >VDEC视频解码”或“专用加速器 > 媒体数据处理（DVPP）> 媒体数据处理V2 >VDEC视频解码”章节优化代码逻辑。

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
```

-  日志信息：bit_depth_luma(*) not equal * [HiDvpp][A618] [Vfmw] process_sps [Line]:8994 bit_depth_luma(%d) not equal 8. [HiDvpp][A618] [Vfmw] hevc_process_sps [Line]:1462 chn 0, bit_depth_luma(9) is not supported, hevc only support 8 or 10 bit depth. 或

```
[ERROR] DVPP(13757,dvpp_performance):2020-12-31-21:18:26.998.657 [VDEC][ProcessSPS:9055]
[T26] bit_depth_luma(10) not equal 8.
[ERROR] DVPP(13757,dvpp_performance):2020-12-31-21:18:26.998.763 [VDEC][ProcessSPS:9070]
[T26] bit_depth_chroma(10) not equal 8.
```

可能原因

针对上述日志分析，可能存在输入码流规格不符合软硬件约束。

处理步骤

根据《DVPP媒体加速库》中的内容检查VDEC功能约束，使用第三方工具（如：eseye u等）对输入码流进行检查，查看码流类型、码流宽高等信息是否符合要求。如果码流不满足要求，请替换符合要求的码流。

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

步骤1 在使用媒体数据处理V1版本的VDEC视频解码功能前，可查看《DVPP媒体加速库》手

册中的VDEC功能约束，参考“每路VDEC解码的内存消耗计算公式”，预估需使用的 Device内存，并合理规划Device上的内存。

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
```

3. 如果触发回调函数的接口调用逻辑正确，则在aclrtProcessReport接口处增加日志打印，判断应用运行过程中线程是否成功调用了aclrtProcessReport接口，只有成功调用aclrtProcessReport接口，才会触发回调函数。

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

检查应用代码，发现循环解码视频中的每一帧码流时，复用aclvdecSendFrame接口的输出图片描述类型acldvppPicDesc，但在下一次解码前没有重新设置输出图片 format、width、height、widthStride、heightStride，这时，如果前一帧解码失败， acldvppPicDesc的参数format、width、height、widthStride、heightStride变成默认值0，width、height、widthStride、heightStride为0时，vdec会以实际图片宽高解码输出，但format为0，表示YUV400格式，vdec不支持解码输出该格式，会导致下一帧参数不合法解码失败。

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

需要先将码流数据从Host传输至Device，再发送解码码流。

```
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

参见《DVPP媒体加速库》中的VDEC性能指标数据，自行调整送帧间隔。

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

c. 参数支持范围不了解，各个参数的支持范围请查看《DVPP媒体加速库》中的说明。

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

c. 参数支持范围不了解，各个参数的支持范围请查看《DVPP媒体加速库》中的说明。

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

需要排查CMakeLists中的target_link_libraries()选项是否连接了acl_dvpp这个target。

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

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名、报错原因：

Value %s for parameter %s is invalid. Reason: %s

报错示例1如下：

Value 2 for parameter ge.exec.enableDump is invalid. Reason: The value must be 1 or 0.

报错示例2如下：

```
Value -1 for parameter ge.exec.hostSchedulingMaxThreshold is invalid. Reason: The current value is not
within the valid range. The valid range is [0, INT64_MAX].
```

报错示例3如下：

```
Value FORMAT_ALL for parameter --input_format is invalid. Reason: The current value is not within the
valid range.
```

解决方法

需按照Reason中的提示输入正确的参数值，或参考官方文档查看相关参数的使用说明。

6.2.2 E10002 Invalid_Argument_Tensor_Input_Shape

错误信息

报错格式如下，占位符%s的含义依次为参数值、报错原因、配置示例：

Value %s for parameter --input_shape is invalid. Reason: %s. The value must be formatted as %s.

报错示例1如下：

```
Value n1~n2,c1,h1,w1 for parameter --input_shape is invalid. Reason: The shape must contain two parts:
name and value. The value must be formatted as "input_name1:n1~n2,c1,h1,w1".
```

报错示例2如下：

```
Value input_name1:1.1,3,224,224 for parameter --input_shape is invalid. Reason: The float number is
unsupported. The value must be formatted as "input_name1:1,3,224,224".
```

解决方法

--input_shape参数值的有效格式为： input_name1:n1,c1,h1,w1;input_name2:n2,c2,h2,w2。其中，input_name替换为节点名称。请确保Shape值均为整数。

6.2.3 E10003 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名、报错原因：

Value %s for parameter --%s is invalid. Reason: %s

报错示例1如下：

Value 1.1,2,4,8 for parameter --dynamic_batch_size is invalid. Reason: It can only contain digits and ",".

解决方法

需按照Reason中的提示输入正确的参数值，或参考官方文档查看相关参数的使用说明。

6.2.4 E10004 Invalid_Argument

错误信息

报错格式如下，占位符%s表示参数名：

Value for --%s is empty.

报错示例如下：

Value for --input_shape is empty.

解决方法

参考官方文档查看相关参数的使用说明，设置有效的参数值。

6.2.5 E10005 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名：

Value %s for parameter --%s is invalid. The value must be either true or false.

报错示例如下：

Value enable for parameter --is_input_adjust_hw_layout is invalid. The value must be either true or false.

解决方法

请设置有效的参数值，参数值只能是true或false。

6.2.6 E10006 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名：

Value %s for parameter --%s is invalid. The value must be either 1 or 0.

报错示例如下：

Value 2 for parameter --sparsity is invalid. The value must be either 1 or 0.

解决方法

请设置有效的参数值，参数值只能是1或0。

6.2.7 E10007 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数名、参数值要求：

--%s is required. The value must be %s.

报错示例如下：

--framework is required. The value must be 0(Caffe) or 1(MindSpore) or 3(TensorFlow) or 5(Onnx).

解决方法

请设置有效的参数值。

6.2.8 E10008 Invalid_Argument

错误信息

--weight must not be empty when --framework is set to 0 (Caffe).

解决方法

-  如果源模型框架是Caffe，请尝试使用有效的--weight参数重新运行。

-  如果源模型框架不是Caffe，请尝试使用有效的--framework参数重新运行。

6.2.9 E10009 Invalid_Argument_Tensor_Dynamic_Shape

错误信息

```
--dynamic_batch_size, --dynamic_image_size, --input_shape_range, and --dynamic_dims are mutually
exclusive.
```

解决方法

1. 在动态Shape场景中，请在命令行中仅包含这些参数中的一个。

2. 在静态Shape场景中，请从命令行中移除这些参数。

6.2.10 E10010 Invalid_Argument

错误信息

报错格式如下，占位符%s表示参数值：

Value %s for parameter --log is invalid.

报错示例如下：

Value bug for parameter --log is invalid.

解决方法

请从debug、info、warning、error或null中选择一个值。

6.2.11 E10011 Invalid_Argument_Tensor_Input_Shape

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名、报错原因：

```
Value %s for parameter --input_shape is invalid. Shape values must be positive integers. The error value in
the shape is %s.
```

报错示例如下：

```
Value [-1,2,3,4] for parameter --input_shape is invalid. Shape values must be positive integers. The error
value in the shape is -1.
```

解决方法

-  在静态Shape场景下，将--input_shape中的shape值设置为正整数。

-  在动态shape场景下，请在命令行中添加相关的动态输入选项，例如--dynamic_batch_size、--dynamic_image_size或--dynamic_dims。

6.2.12 E10012 Invalid_Argument_Tensor_Input_Shape

错误信息

```
--dynamic_batch_size is included, but the dimension count of the dynamic-shape input configured in --
input_shape is less than 1.
```

解决方法

-  在静态Shape场景下，从命令行中移除--dynamic_batch_size选项。

-  在动态Shape场景下，将--input_shape中动态Shape输入的对应轴设置为-1。

6.2.13 E10013 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名：

Value %s for --%s is out of range.

报错示例如下：

Value 99999999999999999999 for --input_shape is out of range.

解决方法

运行“atc -h”命令查看相关参数的使用方法，详情请参见官方文档中的ATC工具使用说明。

6.2.14 E10014 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名：

Value %s for parameter --%s is invalid.

报错示例如下：

Value abc for parameter --input_shape is invalid.

解决方法

运行“atc -h”命令查看相关参数的使用方法，详情请参见官方文档中的ATC工具使用说明。

6.2.15 E10016 Invalid_Argument_Operator_Name

错误信息

报错格式如下，占位符%s的含义依次为算子名称、参数名：

```
Op name %s specified in --%s is not found in the model. Confirm whether this node name exists, or
whether the node is not split with the specified delimiter ';'.
```

报错示例如下：

```
Op name invalid_op specified in --input_shape is not found in the model. Confirm whether this node name
exists, or whether the node is not split with the specified delimiter ';'.
```

解决方法

指定Graph中已有节点的名称。

6.2.16 E10017 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为算子名称、参数名：

Input Op %s specified in --%s is invalid. The Op type must be Data.

报错示例如下：

Input Op input1 specified in --input_shape is invalid. The Op type must be Data.

解决方法

需按照错误提示输入正确的值。

6.2.17 E10018 Invalid_Argument_Tensor_Dynamic_Shape

错误信息

报错格式如下，占位符%s的含义依次为Shape、index：

```
Value %s for shape %s is invalid. When --dynamic_batch_size is included, only batch size N can be -1 in --
input_shape.
```

报错示例如下：

```
Value -1 for shape -1,2,3,4 is invalid. When --dynamic_batch_size is included, only batch size N can be -1 in
--input_shape.
```

解决方法

请使用有效的--input_shape参数值重试，确保除batch size之外，其他维度的值不为-1。

6.2.18 E10019 Invalid_Argument_Tensor_Input_Shape

错误信息

When --dynamic_image_size is included, only the height and width axes can be -1 in --input_shape.

解决方法

请使用有效的--input_shape参数值重试，确保除高度和宽度之外，其他维度值不为-1。

6.2.19 E10020 Invalid_Argument

错误信息

报错格式如下，占位符%s表示参数值：

Value %s for parameter --dynamic_image_size is invalid.

报错示例如下：

Value 1,2,3;4,5,6 for parameter --dynamic_image_size is invalid.

解决方法

该值必须格式化为 "imagesize1_height,imagesize1_width;imagesize2_height,imagesize2_width"，请确保每个配置项都有两个维度。

6.2.20 E10021 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数名、取值：

Path for parameter --%s is too long. Keep the length within %s.

报错示例如下：

Path for parameter --output is too long. Keep the length within 4096.

解决方法

路径名称超出最大长度，请指定一个有效的路径名称。

6.2.21 E10022 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为路径、参数名：

Path %s for parameter --%s does not include the file name.

报错示例如下：

Path / for parameter --output does not include the file name.

解决方法

将文件名添加到路径中。

6.2.22 E10023 Invalid_Argument

错误信息

报错格式如下，占位符%s表示参数值：

Value %s for parameter --singleop is invalid.

报错示例如下：

Value &* for parameter --singleop is invalid.

可能原因

路径不存在或文件名不正确。

解决方法

请检查输入文件是否存在。

6.2.23 E10024 Invalid_Argument

错误信息

报错格式如下，占位符%s表示文件名：

Failed to open file %s specified by --singleop.

报错示例如下：

Failed to open file /home/singleop.json specified by --singleop.

解决方法

检查文件的用户属组和权限设置，确保运行atc命令的用户具有足够的权限来打开该文件。

6.2.24 E10025 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为文件名、报错原因：

File %s specified by --singleop is not a valid JSON file. Reason: %s.

报错示例如下：

```
File /home/singleop.json specified by --singleop is not a valid JSON file. Reason: ios_base::clear: unspecified
iostream_category error.
```

解决方法

检查文件是否为有效的JSON格式。

6.2.25 E10026 Invalid_Argument

错误信息

The Op name is empty in the file specified by --singleop.

解决方法

检查文件中算子名称是否为空。

6.2.26 E10027 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为属性名称、输入或输出、tensor index、算子名称：

Attribute %s of %s tensor %s for Op %s is invalid when --singleop is specified.

报错示例如下：

Attribute datatype of input tensor 1 for Op Add is invalid when --singleop is specified.

解决方法

请使用有效的tensor dtype和format。

6.2.27 E10029 Invalid_Argument

错误信息

报错格式如下，占位符%s表示算子名称：

Attribute name of Op %s is empty in the file specified by --singleop.

报错示例如下：

Attribute name of Op Add is empty in the file specified by --singleop.

解决方法

检查文件中算子属性名称是否为空。

6.2.28 E10030 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为属性名称、算子名称：

There is an invalid value for attribute name %s of Op %s in the file specified by --singleop.

报错示例如下：

There is an invalid value for attribute name datatype of Op Add in the file specified by --singleop.

解决方法

检查文件中算子属性值是否有效。

6.2.29 E10031 Invalid_Argument_Tensor_Input_Shape

错误信息

```
--dynamic_batch_size is included, but none of the nodes specified in --input_shape has a batch size
equaling -1.
```

可能原因

由于命令行中包含了--dynamic_batch_size参数，请确保在--input_shape参数中指定的节点中至少有一个节点的batch size等于-1。

解决方法

1. 在静态Shape场景下，从命令行中移除--dynamic_batch_size参数。

2. 在动态shape场景下，需要将--input_shape中动态shape输入的对应轴设置为-1。

6.2.30 E10032 File_Operation_Error_Parse

错误信息

报错格式如下，占位符%s的含义依次为文件名、报错原因：

Failed to parse JSON file %s. Reason: %s.

报错示例如下：

```
Failed to parse JSON file /home/singleop.json. Reason: [json.exception.out_of_range.401] array index 5 is
out of range.
```

解决方法

检查JSON文件是否有效。

6.2.31 E10034 Invalid_Argument

错误信息

报错格式如下，占位符%s表示算子名称：

Nodes (for example, %s) connected to AIPP must not be of type FP16.

报错示例如下：

Nodes (for example, Add) connected to AIPP must not be of type FP16.

解决方法

-  若要启用AIPP（Artificial Intelligence Pre-Processing，人工智能预处理）功能， 需从--input_fp16_nodes参数中删除与AIPP连接的节点。

-  若无需启用AIPP功能 ，可atc命令中移除--insert_op_conf参数。

6.2.32 E10035 Invalid_Argument_Tensor_Dynamic_Shape

错误信息

报错格式如下，占位符%s的含义依次为Shape size、Shape size最小值：

```
--dynamic_batch_size, --dynamic_image_size, or --dynamic_dims has %s profiles, which is less than the
minimum %s.
```

报错示例如下：

```
--dynamic_batch_size, --dynamic_image_size, or --dynamic_dims has 1 profiles, which is less than the
minimum 2.
```

解决方法

确保在--dynamic_batch_size、--dynamic_image_size或--dynamic_dims中配置的档位数量至少为最小值。

6.2.33 E10036 Invalid_Argument_Tensor_Dynamic_Shape

错误信息

报错格式如下，占位符%s的含义依次为Shape size、Shape size最大值：

```
--dynamic_batch_size, --dynamic_image_size, or --dynamic_dims has %s profiles, which is greater than the
maximum %s.
```

报错示例如下：

```
--dynamic_batch_size, --dynamic_image_size, or --dynamic_dims has 1024 profiles, which is greater than
the maximum 100.
```

解决方法

确保在--dynamic_batch_size、--dynamic_image_size或--dynamic_dims中配置的档位数量不超过最大值。

6.2.34 E10037 Invalid_Argument_Tensor_Dynamic_Shape

错误信息

报错格式如下，占位符%s都表示维度数量：

```
The profiles configured in --dynamic_batch_size, --dynamic_image_size, or --dynamic_dims have
inconsistent dimension counts. A profile has %s dimensions while another has %s dimensions.
```

报错示例如下：

```
The profiles configured in --dynamic_batch_size, --dynamic_image_size, or --dynamic_dims have
inconsistent dimension counts. A profile has 4 dimensions while another has 8 dimensions.
```

解决方法

确保在--dynamic_batch_size、--dynamic_image_size或--dynamic_dims中配置的各档位数据具有相同的维度数量。

6.2.35 E10038 Invalid_Argument_Tensor_Dynamic_Shape

错误信息

报错格式如下，占位符%s表示维度值：

Dimension size %s is invalid. The value must be greater than 0.

报错示例如下：

Dimension size -1 is invalid. The value must be greater than 0.

解决方法

在--dynamic_batch_size、--dynamic_image_size或--dynamic_dims参数值中，将每个档位的值设置为正值。

6.2.36 E10039 Invalid_Argument_Tensor_Dynamic_Shape

错误信息

The --dynamic_batch_size, --dynamic_image_size, or --dynamic_dims argument has duplicate profiles.

解决方法

在--dynamic_batch_size、--dynamic_image_size或--dynamic_dims参数值中，检查每个档位的值是否唯一。

6.2.37 E10040 Invalid_Argument_Tensor_Input_Shape

错误信息

```
As the --dynamic_batch_size, --dynamic_image_size, or --dynamic_dims argument is included, the
corresponding nodes specified in --input_shape must have -1 axes and cannot have '~'.
```

解决方法

-  静态shape场景下，从命令行中移除--dynamic_batch_size、--dynamic_image_size或--dynamic_dims参数。

-  动态多batch场景下，在--input_shape参数中将动态shape输入的batch size设置为-1。

-  动态Shape场景下，从命令行中删除--dynamic_batch_size、--dynamic_image_size或--dynamic_dims参数，并将--input_shape设置为-1或设置 range值范围。

6.2.38 E10041 Invalid_Argument_Model

错误信息

报错格式如下，占位符%s表示文件名：

Failed to load the model from %s.

报错示例如下：

Failed to load the model from /home/offline.om.

解决方法

1. 检查模型文件是否有效。

2. 当模型大小超过2GB时，检查权重文件或路径是否有效。

3. 检查--framework参数值是否与模型文件的实际框架匹配。

6.2.39 E10045 Invalid_Argument_Tensor_Dynamic_Shape

错误信息

```
The number of -1 axes in the --input_shape argument exceeds the dimension count per profile in --
dynamic_dims.
```

解决方法

确保--input_shape参数中-1的数量与--dynamic_dims中每个档位的维度数量相匹配。

6.2.40 E10046 Invalid_Argument_Tensor_Dynamic_Shape

错误信息

```
The total number of -1 axes in the --input_shape argument is greater than the dimension count per profile
in --dynamic_dims.
```

解决方法

确保--input_shape参数中-1轴的总数小于--dynamic_dims中每个档位的维度数量。

6.2.41 E10047 Invalid_Argument

错误信息

报错格式如下，占位符%s都表示参数名：

--%s and --%s are mutually exclusive.

报错示例如下：

--enable_compress_weight and --compress_weight_conf are mutually exclusive.

解决方法

删除其中一个参数后再重试。

6.2.42 E10048 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、报错原因、配置示例：

```
Value %s for parameter --input_shape_range or dynamic_inputs_shape_range is invalid. Reason: %s. The
value must be formatted as %s.
```

报错示例如下：

```
Value abc for parameter --input_shape_range or dynamic_inputs_shape_range is invalid. Reason: The
current string cannot be converted to a number. The value must be formatted as 16.
```

解决方法

请使用有效的参数值重试。

6.2.43 E10049 Invalid_Argument_Tensor_Input_Shape

错误信息

报错格式如下，占位符%s都表示维度数：

Dimension count %s configured in --input_shape does not match dimension count %s of the node.

报错示例如下：

Dimension count 3 configured in --input_shape does not match dimension count 4 of the node.

解决方法

根据节点的维度数量，在--input_shape中设置相应的维度数量。

6.2.44 E10050 Invalid_Argument_Tensor_Input_Shape_Range

错误信息

报错格式如下，占位符%s的含义依次为当前维度大小、最小值、最大值：

Current dimension size %s is not in the range of %s-%s specified by --input_shape.

报错示例如下：

Current dimension size 2 is not in the range of 4-8 specified by --input_shape.

解决方法

根据--input_shape参数值设置维度大小。

6.2.45 E10051 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、长度：

Value %s for parameter --job_id exceeds the allowed maximum length %s.

报错示例如下：

Value 200 for parameter --job_id exceeds the allowed maximum length 128.

解决方法

请使用有效的参数值重试。

6.2.46 E10052 Invalid_Argument

错误信息

报错格式如下，占位符%s表示报错原因：

AIPP configuration is invalid. Reason: %s.

报错示例如下：

```
AIPP configuration is invalid. Reason: When --dynamic_image_size is set, crop and padding cannot be set to
'true'.
```

解决方法

需按照Reason中的提示输入正确的参数值，或参考官方文档查看相关参数的使用说明。

6.2.47 E10054 Invalid_Argument

错误信息

报错格式如下，占位符%s表示参数名：

```
The required parameter %s for ATC is empty. Another possible reason is that the values of some parameters
are not enclosed by quotation marks ("").
```

报错示例如下：

```
The required parameter --soc_version for ATC is empty. Another possible reason is that the values of some
parameters are not enclosed by quotation marks ("").
```

解决方法

检查命令行参数格式是否正确。

6.2.48 E10055 Not_Supported

错误信息

报错格式如下，占位符%s表示报错原因：

The operation is not supported. Reason: %s.

报错示例如下：

The operation is not supported. Reason: Options soc_version Ascend910B and mode 0 must be set together.

解决方法

检查配置的参数或使用的功能是否支持。

6.2.49 E10056 Invalid_Argument

错误信息

报错格式如下，占位符%s都表示参数名：

Cannot configure both parameters %s and %s simultaneously.

报错示例如下：

Cannot configure both parameters --precision_mode and --precision_mode_v2 simultaneously.

解决方法

这两个参数不能同时设置。请参考官方文档查看相关参数的使用说明。

6.2.50 E10057 Invalid_Argument

错误信息

报错格式如下，占位符%s都表示参数名：

--%s and --%s can only be used together.

报错示例如下：

--om and --model can only be used together.

解决方法

如果--mode的值为6，则只能与--om一起使用，请检查并重试。

6.2.51 E10058 Invalid_Argument

错误信息

报错格式如下，占位符%s表示参数名：

Parameter %s is not configured or is empty.

报错示例如下：

Parameter --dynamic_dims is not configured or is empty.

解决方法

请参考官方文档查看相关参数的使用说明。

6.2.52 E10059 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为xxx、报错原因：

%s failed. Reason: %s.

报错示例如下：

SaveOriginalGraphToOmModel failed. Reason: The model file name cannot be empty.

解决方法

需按照Reason中的提示输入正确的参数值，或参考官方文档查看相关参数的使用说明。

6.2.53 E10060 Invalid_Argument

错误信息

报错格式如下，占位符%s表示报错原因：

Parameter is invalid. Reason: %s.

报错示例如下：

Parameter is invalid. Reason: Option ge.autoTuneMode has been discarded. Use the AOE tool for tuning.

解决方法

需按照Reason中的提示输入正确的参数值，或参考官方文档查看相关参数的使用说明。

6.2.54 E10061 Invalid_Argument

错误信息

报错格式如下，占位符%s分别表示参数值、参数名、期望值：

Value %s for parameter %s is invalid. Expected value: %s.

报错示例如下：

```
Value NZ for parameter input_format is invalid. Expected value: ND, NCHW, NHWC, CHWN, NC1HWC0, or
NHWC1C0.
```

解决方法

需按照报错提示输入正确的参数值。

6.2.55 E10062 Invalid_Argument_API_Call_Sequence

错误信息

报错格式如下，占位符%s分别表示接口名、报错原因：

Failed to %s. Reason: %s.

报错示例如下：

```
Failed to call RunGraphAsync. Reason: Graph <graph_id> has been compiled by calling CompileGraph.
RunGraphAsync and CompileGraph are mutually exclusive and cannot be used together.
```

解决方法

根据Reason中的提示调整代码。

6.2.56 E10063 Environment_Error

错误信息

报错格式如下，占位符%s分别表示接口名、报错原因：

Failed to call the %s API of the system or third-party software. Reason: %s.

报错示例如下：

```
Failed to call the localtime API of the system or third-party software. Reason: [Errno 75] Value too large for
defined data type.
```

解决方法

根据Reason中的提示调整代码。

6.2.57 E10401 Invalid_Argument_Operator_Input_Count

错误信息

报错格式如下，占位符%s的含义依次为输入数量、最大数量：

The number of operator inputs %s exceeds the allowed maximum %s.

报错示例如下：

The number of operator inputs 5 exceeds the allowed maximum 4.

解决方法

请使用有效的输入数量重试。

6.2.58 E10402 Invalid_Argument_Operator_Input_Buffer

错误信息

报错格式如下，占位符%s的含义依次为index、期望buffer大小、实际buffer大小：

Input indexed %s requires a %s buffer, but %s aligned buffer is allocated.

报错示例如下：

Input indexed 1 requires a 200 buffer, but 100 aligned buffer is allocated.

解决方法

检查数据类型、维度和Shape是否设置正确，具体请参见官方文档中的 aclGetTensorDescSize接口说明。

6.2.59 E10403 Invalid_Argument_Operator_Output_Count

错误信息

报错格式如下，占位符%s的含义依次为输出数量、最大数量：

The number of operator outputs %s exceeds the allowed maximum %s.

报错示例如下：

The number of operator outputs 5 exceeds the allowed maximum 4.

可能原因

算子执行配置的输出个数与算子规格描述的不一致。

解决方法

请检查numoutputs中的元素个数是否设置正确，可能涉及aclopCompile、 aclopExecuteV2和aclopCompileAndExecute接口，接口说明请参见官方文档。

6.2.60 E10404 Invalid_Argument_Operator_Output_Buffer

错误信息

报错格式如下，占位符%s的含义依次为index、期望buffer大小、实际buffer大小：

Output indexed %s requires a %s buffer, but %s aligned buffer is allocated.

报错示例如下：

Output indexed 1 requires a 200 buffer, but 100 aligned buffer is allocated.

解决方法

检查数据类型、维度和Shape是否设置正确，具体请参见官方文档中的 aclGetTensorDescSize接口说明。

6.2.61 E10405 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为内存大小、tensor数量：

The number of input buffers is %s, which does not match the number of input tensors %s.

报错示例如下：

The number of input buffers is 5, which does not match the number of input tensors 4.

解决方法

检查算子inputDesc和inputs中的元素个数是否设置正确，可能涉及aclopExecuteV2和 aclopCompileAndExecute接口，接口说明请参见官方文档。

6.2.62 E10406 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为内存大小、tensor数量：

The number of output buffers is %s, which does not match the number of output tensors %s.

报错示例如下：

The number of output buffers is 5, which does not match the number of output tensors 4.

解决方法

检查算子的outputDesc和outputs中的元素个数是否设置正确，可能涉及 aclopExecuteV2和aclopCompileAndExecute接口，接口说明请参见官方文档。

6.2.63 E10410 File_Operation_Error_File_Not_Exist

错误信息

报错格式如下，占位符%s表示文件名：

File %s does not exist.

报错示例如下：

File /home/keepdtype does not exist.

可能原因

通过--keep_dtype或--compress_weight_conf参数指定的文件不存在。

解决方法

请使用有效的文件重试。

6.2.64 E10501 Not_Supported_Operator

错误信息

报错格式如下，占位符%s的含义依次为算子名称、算子类型：

IR for Op %s with optype %s is not registered.

报错示例如下：

IR for Op custom_op with optype CustomOp is not registered.

可能原因

1. 未配置环境变量ASCEND_OPP_PATH。

2. 算子IR（Intermediate Representation）未注册。

解决方法

1. 请配置该环境变量。

2. 请参考算子开发文档检查算子原型是否已注册。

6.2.65 E11001 Invalid_Argument_Caffe_Model_Data

错误信息

input_dim and input_shape are mutually exclusive in NetParameter for Caffe model conversion.

解决方法

从atc命令行中删除--input_dim或--input_shape参数。

6.2.66 E11003 Invalid_Argument_Caffe_Model_Data

错误信息

报错格式如下，占位符%s的含义依次为输入维度大小、输入数量：

The number of input_dim fields in the model is %s, which is not 4x the input count %s.

报错示例如下：

The number of input_dim fields in the model is 4, which is not 4x the input count 8.

解决方法

修改Caffe模型并重试。

6.2.67 E11004 Invalid_Argument_Caffe_Model_Data

错误信息

报错格式如下，占位符%s的含义依次为输入Shape大小、输入数量：

The number of input shapes is %s, which does not match the number of inputs %s.

报错示例如下：

The number of input shapes is 3, which does not match the number of inputs 4.

解决方法

修改Caffe模型并重试。

6.2.68 E11005 Invalid_Argument_Tensor_Input_Shape

错误信息

报错格式如下，占位符%s表示输入名称：

The shape is not defined by using --input_shape for input %s.

报错示例如下：

The shape is not defined by using --input_shape for input Input1.

解决方法

修改Caffe模型，或者在atc命令行中将输入Shape添加到--input_shape参数中。

6.2.69 E11008 Invalid_Argument_Caffe_Model_Data

错误信息

Op type DetectionOutput is unsupported.

解决方法

修改Caffe模型，将DetectionOutput算子替换为FSRDetectionOutput或 SSDDetectionOutput。

6.2.70 E11009 Not_Supported_Operator

错误信息

报错格式如下，占位符%s的含义依次为算子名称、算子类型：

No Caffe parser is registered for Op %s with Op type %s.

报错示例如下：

No Caffe parser is registered for Op custom_op with Op type CustomOp.

解决方法

检查算子的Caffe插件是否已注册。

6.2.71 E11012 Invalid_Argument_Caffe_Model_Data

错误信息

报错格式如下，占位符%s的含义依次为bottom blob、layer：

Unknown bottom blob %s at layer %s. The bottom blob is indexed %s.

报错示例如下：

Unknown bottom blob data at layer conv1. The bottom blob is indexed 1.

解决方法

修改Caffe模型并重试。

6.2.72 E11014 Invalid_Argument_Caffe_Model_Data

错误信息

报错格式如下，占位符%s表示layer：

Failed to find the top blob for layer %s.

报错示例如下：

Failed to find the top blob for layer conv1.

可能原因

top blob在源Caffe模型中没有对应的节点。

解决方法

修改Caffe模型并重试。

6.2.73 E11015 Invalid_Argument_Caffe_Model_Data

错误信息

报错格式如下，占位符%s表示layer：

Failed to find the bottom blob for layer %s.

报错示例如下：

Failed to find the bottom blob for layer conv1.

可能原因

bottom blob在源Caffe模型中没有对应的节点。

解决方法

修改Caffe模型并重试。

6.2.74 E11016 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为算子名称、output index、output index最大值、input index、input index最大值：

```
Failed to add Op add to NetOutput. Op output index 3 is not less than 2. NetOutput input_index 3 is not
less than 2.
```

解决方法

请使用有效的--out_nodes参数重试。

6.2.75 E11017 Invalid_Argument

错误信息

报错格式如下，占位符%s表示算子名称：

Failed to find node %s specified by --out_nodes.

报错示例如下：

Failed to find node add specified by --out_nodes.

解决方法

请使用有效的--out_nodes参数重试。

6.2.76 E11018 Invalid_Argument_Caffe_Model_Data

错误信息

报错格式如下，占位符%s表示算子名称：

Op name %s contains invalid characters.

报错示例如下：

Op name add_&* contains invalid characters.

解决方法

允许的字符包括：字母、数字、连字符（-）、句号（。）、下划线（_）和斜杠 （/），请修改算子名称后重试。

6.2.77 E11021 Invalid_Argument_Caffe_Model_Data

错误信息

报错格式如下，占位符%s表示模型文件名称：

Model file %s contains "layers" structures, which have been deprecated in Caffe and unsupported by ATC.

报错示例如下：

```
Model file /home/caffe.prototxt contains "layers" structures, which have been deprecated in Caffe and
unsupported by ATC.
```

解决方法

请用layer替换layers。

6.2.78 E11022 Invalid_Argument_Caffe_Model_Data

错误信息

Invalid prototxt file.

可能原因

无效的Caffe模型，在Caffe模型中没有发现layer字段。

解决方法

请修改Caffe模型并添加layer字段。

6.2.79 E11023 Invalid_Argument_Caffe_Model_Data

错误信息

Weight file contains "layers" structures, which have been deprecated in Caffe and unsupported by ATC."

解决方法

请用layer替换layers。

6.2.80 E11024 Invalid_Argument_Caffe_Model_Data

错误信息

Invalid Caffe weight file.

可能原因

无效的Caffe权重文件，在Caffe权重中没有发现layer字段。

解决方法

请修改Caffe权重文件并添加layer字段。

6.2.81 E11027 Invalid_Argument_Caffe_Model_Data

错误信息

报错格式如下，占位符%s的含义依次为算子名称、算子类型：

Op %s with optype %s in the Caffe model has an input node with shape size 0.

报错示例如下：

Op add with optype Add in the Caffe model has an input node with shape size 0.

解决方法

无效的Caffe模型，请修改节点的输入Shape。

6.2.82 E11029 Invalid_Argument_Caffe_Model_Data

错误信息

报错格式如下，占位符%s表示算子名称：

Op %s exists in the model file but is not found in weight file.

报错示例如下：

Op add exists in the model file but is not found in weight file.

解决方法

请尝试使用有效的Caffe模型或权重文件，确保这两个文件相互匹配。

6.2.83 E11032 Invalid_Argument_Caffe_Model_Data

错误信息

报错格式如下，占位符%s的含义依次为消息类型、错误字段、报错原因：

Failed to parse message %s. The error field is %s. Reason: %s.

报错示例如下：

```
Failed to parse message model. The error field is LayerParameter. Reason: Cannot find
domi.caffe.LayerParameter in google::protobuf::Descriptor.
```

解决方法

检查Caffe模型是否支持该字段。

6.2.84 E11033 Invalid_Argument_Caffe_Model_Weight

错误信息

报错格式如下，占位符%s的含义依次为blob名称、blob大小、报错原因：

Failed to convert the weight file. Blob %s of size %s is invalid. Reason: %s.

报错示例如下：

Failed to convert the weight file. Blob data of size 100 is invalid. Reason: It does not match shape size 128.

可能原因

Caffe权重文件中节点的blob大小与根据其Shape计算出的元素数量不匹配。

解决方法

请尝试使用有效的Caffe模型或权重文件，确保这两个文件相互匹配。

6.2.85 E11035 Invalid_Argument_Caffe_Model_Data

错误信息

报错格式如下，占位符%s的含义依次为算子名称、数量：

The top size of data node %s is not 1 but %s.

报错示例如下：

The top size of data node data1 is not 1 but 2.

解决方法

无效的Caffe模型，请将data节点的数量更改为1。

6.2.86 E11036 Invalid_Argument_Caffe_Model_Data

错误信息

报错格式如下，占位符%s表示top blobs：

Data nodes have duplicate top blobs %s.

报错示例如下：

Data nodes have duplicate top blobs data1.

解决方法

无效的Caffe模型。请确保data节点名称唯一。

6.2.87 E11037 Invalid_Argument_Caffe_Model_Data

错误信息

报错格式如下，占位符%s表示算子名称：

Op %s has zero outputs.

报错示例如下：

Op add has zero outputs.

解决方法

Caffe模型中的节点必须至少有一个输出。

6.2.88 E12004 Invalid_Argument_Operator_Input_Index

错误信息

报错格式如下，占位符%s的含义依次为算子名称、input index、input数量：

```
Failed to register the prototype of Op %s. If input index is less than 0, then input index -%s (absolute
value) must be less than the input count %s.
```

报错示例如下：

```
Failed to register the prototype of Op add. If input index is less than 0, then input index -2 (absolute value)
must be less than the input count 1.
```

解决方法

当Const输入被转换为属性时，检查输入索引是否设置正确。

6.2.89 E12009 Invalid_Argument_TensorFlow_Model_Data

错误信息

报错格式如下，占位符%s都表示算子名称：

Input %s for Op %s is not found in graph_def.

报错示例如下：

Input data for Op input is not found in graph_def.

可能原因

graph中未找到节点的输入名称。

解决方法

请使用有效的TensorFlow模型重试。

6.2.90 E12013 Invalid_Argument_TensorFlow_Model_Data

错误信息

报错格式如下，占位符%s表示图名称：

Failed to find a subgraph by the name %s.

报错示例如下：

Failed to find a subgraph by the name tf_subgraph.

解决方法

1. 要使用function subgraphs转换TensorFlow模型，需将子图的.proto描述文件与模型文件放在同一目录下，并将其命名为graph_def_library.pbtxt。

2. 然后在ATC工具安装目录下运行func2graph.py脚本，将子图保存到 graph_def_library.pbtxt中。

6.2.91 E12029 Invalid_Argument_TensorFlow_Model_Data

错误信息

Failed to find the subgraph library.

可能原因

要转换的模型包含function subgraphs，但未找到graph_def_library.pbtxt文件。

解决方法

1. 要使用function subgraphs转换TensorFlow模型，需将子图的.proto描述文件与模型文件放在同一目录下，并将其命名为graph_def_library.pbtxt。

2. 然后在ATC工具安装目录下运行func2graph.py脚本，将子图保存到 graph_def_library.pbtxt中。

6.2.92 E13000 File_Operation_Error_Invalid_Path

错误信息

报错格式如下，占位符%s的含义依次为文件路径、报错原因：

Path %s is empty. Reason: %s.

报错示例如下：

Path /home/file is empty. Reason: [Error 2] No such file or directory.

可能原因

文件不存在。

解决方法

请使用有效的文件目录重试。

6.2.93 E13001 File_Operation_Error_Open

错误信息

报错格式如下，占位符%s的含义依次为文件名称、报错原因：

Failed to open file %s. Reason: %s.

报错示例如下：

Failed to open file /home/json.json. Reason: [Error 13] Permission denied.

解决方法

需按照Reason中的提示定位问题，提供正确的文件。

6.2.94 E13002 Directory_Operation_Error_Name_Too_Long

错误信息

报错格式如下，占位符%s的含义依次为文件目录、字符串长度：

Directory %s is too long. Keep the length within %s characters.

报错示例如下：

Directory /home/demo/.../latest/test is too long. Keep the length within 4096 characters.

解决方法

请使用有效的文件目录重试。

6.2.95 E13003 File_Operation_Error_Read

错误信息

报错格式如下，占位符%s的含义依次为文件名称、报错原因：

Failed to read file %s. Reason: %s.

报错示例如下：

Failed to read file /home/json.json. Reason: [Error 13] Permission denied.

可能原因

读取文件失败。

解决方法

需按照Reason中的提示定位问题，提供正确的文件。

6.2.96 E13004 File_Operation_Error_Write

错误信息

报错格式如下，占位符%s的含义依次为文件名称、报错原因：

Failed to write file %s. Reason: %s.

报错示例如下：

Failed to write file /home/output. Reason: [Error 13] Permission denied.

解决方法

读取文件失败，需按照Reason中的提示定位问题，提供正确的文件。

6.2.97 E13005 File_Operation_Error_Parse

错误信息

报错格式如下，占位符%s表示文件名称：

Failed to parse file %s.

报错示例如下：

Failed to parse file /home/caffe.prototxt.

解决方法

请检查是否安装了匹配的Protobuf版本，并使用有效文件重试。有关详细信息，请参见官网ATC工具文档中的--framework参数说明。

6.2.98 E13006 File_Operation_Error_Parse

错误信息

报错格式如下，占位符%s的含义依次为文件类型、文件名称、期望的文件类型：

Type %s of file %s is incorrect. Expected type: %s.

报错示例如下：

Type 00170000 of file /home/file is incorrect. Expected type: 0100000.

解决方法

请提供有效的文件并重试。

6.2.99 E13009 Invalid_Argument_Operator_Name

错误信息

报错格式如下，占位符%s表示算子名称：

Operator %s already exists in the graph. Ensure that operator names are unique.

报错示例如下：

Operator add already exists in the graph. Ensure that operator names are unique.

解决方法

确保graph中的算子名称唯一。

6.2.100 E13010 Not_Supported_Operator

错误信息

报错格式如下，占位符%s的含义依次为算子名称、算子类型：

No operator plugin is registered for Op: %s, optype: %s.

报错示例如下：

No operator plugin is registered for Op: acustom_op, optype: CustomOp.

解决方法

-  如果算子是自定义算子，则需要注册相关交付件。

-  如果算子是内置算子，则需要安装支持该算子的版本包。

6.2.101 E13014 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名称、算子名称：

Value %s of parameter %s for Op %s is invalid. Reason: %s.

报错示例1如下：

```
Value shape range size for Op add is invalid. Reason: The tensor has dynamic dimensions, but the shape
range is not empty.
```

报错示例2如下：

```
Value format for Op add is invalid. Reason: The format must be NCHW or NHWC in the dynamic AIPP
scenario.
```

解决方法

需按照Reason中的提示输入正确的参数值，或参考官方文档查看相关参数的使用说明。

6.2.102 E13015 File_Operation_Error_Invalid_File_Size

错误信息

报错格式如下，占位符%s的含义依次为文件名、文件大小、最大值：

File %s has a size of %s, which is out of valid range (0, %s].

报错示例如下：

File /home/file.txt has a size of 2147483649, which is out of valid range (0, 2147483647].

解决方法

需按照提示提供有效大小的文件。

6.2.103 E13018 File_Operation_Error_Parse

错误信息

报错格式如下，占位符%s表示文件名称：

Failed to parse file %s through google::protobuf::TextFormat::Parse.

报错示例如下：

Failed to parse file /home/file.prototxt through google::protobuf::TextFormat::Parse.

可能原因

该文件可能不是有效的Protobuf格式。

解决方法

请检查Protobuf文件格式。

6.2.104 E13023 Invalid_Argument_OM_Model_Size

错误信息

报错格式如下，占位符%s的含义依次为模型属性名、内存大小、最大值：

Model %s has a size of %s bytes, which exceeds system limit of %s bytes.

报错示例如下：

Model tiling data has a size of 4294967298 bytes, which exceeds system limit of 4294967295 bytes.

可能原因

生成的OM模型过大，无法转储到磁盘。

解决方法

请减小模型大小。

6.2.105 E13024 Config_Error_Invalid_Environment_Variable

错误信息

报错格式如下，占位符%s的含义依次为环境变量名称、环境变量取值、报错原因：

Value %s for environment variable %s is invalid. Reason: %s.

报错示例如下：

```
Value 1 for environment variable VIRTUAL_TYPE is invalid. Reason: L1_fusion is not supported in the Ascend
virtual instance scenario.
```

解决方法

请参见环境变量参考文档重新设置环境变量。

6.2.106 E13025 Invalid_Argument

错误信息

报错格式如下，占位符%s表示报错原因：

Input tensor is invalid. Reason: %s.

报错示例1如下：

```
Input tensor is invalid. Reason: Data indexes must be consecutive and start from 0 when the data shape
range is enabled.
```

报错示例2如下：

```
Input tensor is invalid. Reason: The number of inputs/outputs provided by the user is inconsistent with that
required by the model.
```

解决方法

需按照Reason中的提示输入正确的参数值，或参考官方文档查看相关参数的使用说明。

6.2.107 E13026 File_Operation_Error_Invalid_Path

错误信息

报错格式如下，占位符%s的含义依次为文件路径、报错原因：

Input path %s is invalid. Reason: %s

报错示例如下：

Input path /home/file is invalid. Reason: It is not a real path. Please check your model path.

解决方法

需按照Reason中的提示提供有效的文件路径。

6.2.108 E13027 Invalid_Argument_Network_Connection

错误信息

报错格式如下，占位符%s表示ip address：

Failed to connect to the peer address %s.

报错示例如下：

Failed to connect to the peer address 192.0.0.1.

可能原因

IP地址、端口或token无效。

解决方法

请检查配置文件中的ipaddr、port或token配置是否正确。

6.2.109 E13028 Compilation_Error_Execute_Custom_Fusion_Pass

错误信息

报错格式如下，占位符%s的含义依次为融合规则名称、返回码、报错原因：

Failed to run custom fusion pass %s. Return code: %s. Reason: %s.

用户自定义的融合规则，规则名称、返回码、报错原因也是自定义的。

解决方法

检查错误日志以获取详细信息，并验证融合逻辑是否正确。

6.2.110 E13029 Compilation_Error_Load_Custom_Fusion_Pass

错误信息

报错格式如下，占位符%s的含义依次为融合规则库、报错原因：

Failed to load custom fusion pass lib %s. Reason: %s.

报错示例如下：

```
Failed to load custom fusion pass lib /custom_op.so. Reason: undefined symbol:
_ZNK7c10_npu9NPUStream6streamEv.
```

解决方法

分析上述提到的失败原因。以下是一些常见的dlopen失败情况的典型解决方案：

1. 确认库路径正确且文件存在。

2. 确保库及其依赖项具有正确的权限。

3. 使用'ldd'命令检查所有依赖项是否可用。

6.2.111 E13030 Initialization_Error_Register_Custom_Fusion_Pass

错误信息

报错格式如下，占位符%s的含义依次为融合规则名称、报错原因：

Failed to get custom fusion pass func %s. Reason: %s.

报错示例如下：

```
Failed to get custom fusion pass func CustomOpPass. Reason: Custom stream allocation pass function is
required in stage AfterBuiltinFusionPass, but got nullptr.
```

解决方法

检查自定义融合规则注册是否有效。

6.2.112 E13031 Invalid_Argument

错误信息

报错格式如下，占位符%s表示报错原因：

Output tensor is invalid. Reason: %s.

报错示例如下：

```
Output tensor is invalid. Reason: The output tensor memory size 100 is smaller than the actual size 128
required by tensor.
```

解决方法

需按照Reason中的提示输入正确的参数值，或参考官方文档查看相关参数的使用说明。

6.2.113 E14001 Invalid_Argument_Operator_Compilation_Parameter

错误信息

报错格式如下，占位符%s的含义依次为参数值、算子名称、算子类型、报错原因：

Argument %s for Op %s with optype %s is invalid. Reason: %s.

报错示例如下：

Argument inputs size 2 for Op add with optype Add is invalid. Reason: Input size is not equal to tensor size.

解决方法

检查算子的类型、输入和输出是否与配置的参数匹配。

6.2.114 E14002 Invalid_Argument_Tensor_Attribute

错误信息

报错格式如下，占位符%s的含义依次为属性名称、报错原因：

In the current process, the attribute of %s must be obtained successfully. Reason: %s.

报错示例如下：

```
In the current process, the attribute of storage_format must be obtained successfully. Reason: Failed to get
storage shape from node Failed to get storage shape from node add.
```

解决方法

请按照错误提示为算子设置属性信息。

6.2.115 E16001 Invalid_Argument_ONNX_Model_Data

错误信息

报错格式如下，占位符%s表示节点名称：

The model has no %s node.

报错示例如下：

The model has no input node.

解决方法

检查ONNX模型是否包含输入节点。

6.2.116 E16002 Invalid_Argument_ONNX_Model_Data

错误信息

报错格式如下，占位符%s表示算子类型：

No ONNX parser is registered for optype %s.

报错示例如下：

No ONNX parser is registered for optype CustomOp.

解决方法

检查安装包的版本并重新安装该包，安装方法请参见官网的安装指导。

6.2.117 E16004 Invalid_Argument_ONNX_Model_Data

错误信息

ONNX model has no graph.

解决方法

无效的ONNX模型，请修改ONNX模型并添加graph信息。

6.2.118 E16005 Invalid_Argument_ONNX_Model_Data

错误信息

报错格式如下，占位符%s表示domain版本数量：

The model has %s --domain_version fields, but only one is allowed.

报错示例如下：

The model has 2 --domain_version fields, but only one is allowed.

解决方法

无效的ONNX模型。请修改ONNX模型，如果算子节点上没有指定domain，则模型上只能指定一个domain。

6.2.119 W11001 Performance_Not_Optimal_Operator

错误信息

报错格式如下，占位符%s表示算子名称：

```
Op %s does not hit the high-priority operator information library, which might result in compromised
performance.
```

报错示例如下：

```
Op add does not hit the high-priority operator information library, which might result in compromised
performance.
```

解决方法

算子未命中高优先级算子信息库，这可能导致性能受损。请在https://gitcode.com/cann 提交问题以请求支持。

6.2.120 W11002 Config_Error_Weight_Configuration

错误信息

报错格式如下，占位符%s的含义依次为文件名、算子名称：

In the compression weight configuration file %s, some nodes do not exist in graph: %s.

报错示例如下：

In the compression weight configuration file xxx, some nodes do not exist in graph: graph_name.

解决方法

检查权重文件是否与模型文件匹配。

6.2.121 W11003 Config_Error_Operator_Missing_Implementation

错误信息

报错格式如下，占位符%s的含义依次为算子名称、交付件名称：

Operator %s lacks required %s implementation.

报错示例如下：

Operator CustomAdd lacks required InferShape implementation.

解决方法

算子实现不完整，确保提供所有算子所需的实现（例如，tiling），详细信息请参见官方的算子开发文档。

6.2.122 E19999 Inner_Error

错误信息

Unknown error occurred. Please check the log.

可能原因

系统异常终止。

解决方法

需收集故障发生时产生的日志，并根据日志定位故障。

---

## 6.3 FE Errors

6.3 FE Errors

6.3.1 E20001 Compilation_Error

错误信息

报错格式如下，占位符%s的含义依次为算子名称、算子类型：

Operator %s compilation failed. Optype is %s.

报错示例如下：

Operator QuantBatchMatmulV3 compilation failed. Optype is QuantBatchMatmulV3.

可能原因

算子参数无效或者算子实现逻辑异常。

解决方法

对于自定义算子，请根据错误日志检查算子实现和参数。对于内置算子，请获取Host 日志并联系技术支持，网址为：https://www.hiascend.com/support。

6.3.2 E20002 Config_Error_Invalid_Environment_Variable

错误信息

报错格式如下，占位符%s的含义依次为环境变量值、环境变量名、报错原因：

Value %s for environment variable %s is invalid. Reason: %s.

报错示例如下：

```
Value /usr/local/Ascend/cann/opp for environment variable ASCEND_OPP_PATH is invalid. Reason:
ASCEND_OPP_PATH does not exist or access permission is denied during FE initialization.
```

解决方法

需按照Reason中的提示设置环境变量，或根据环境变量参考文档重新设置环境变量。

6.3.3 E20003 Config_Error

错误信息

报错格式如下，占位符%s的含义依次为配置项、配置文件、报错原因：

Configuration item %s in configuration file %s is invalid. Reason: %s.

报错示例如下：

```
Configuration item false in configuration file /home/module/fusion_switch.json is invalid. Reason: The
switch value of pass CustomSelfDefinePass must be on or off, instead of false.
```

可能原因

配置文件的内容或格式不符合规范。

解决方法

需按照Reason中的提示设置配置项，或参考官方文档中的说明配置文件。

6.3.4 E20007 Compilation_Error_Execute_Fusion_Pass

错误信息

报错格式如下，占位符%s的含义依次为融合规则名、融合规则类型：

Graph fusion pass %s failed. The pass type is %s.

报错示例如下：

```
Graph fusion pass UserSemanticInferencePass failed. The pass type is built-in-before-transnode-insertion-
graph-pass.
```

可能原因

当前场景超出了融合规则的处理范围。

解决方法

如果融合规则是自定义的，请检查融合规则的实现逻辑。 如果融合规则不是自定义的，请获取Host日志并联系技术支持，网址为：https://www.hiascend.com/support。

6.3.5 E20101 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名、报错原因：

Value %s for parameter %s is invalid. Reason: %s.

报错示例如下：

Value -1 for parameter --aicore_num is invalid. Reason: The AI Core num should be a positive integer.

解决方法

需按照Reason中的提示、参考官方文档中的说明调整参数值。

6.3.6 E20103 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名、参数最大值：

Value %s for parameter %s is invalid. The value must be in the range of (0, %s].

报错示例如下：

Value 256 for parameter --aicore_num is invalid. The value must be in the range of (0, 8].

解决方法

请根据报错提示调整参数值。

6.3.7 E21001 File_Operation_Error_Open

错误信息

报错格式如下，占位符%s的含义为文件名：

Failed to open file %s.

报错示例如下：

Failed to open file /home/module/fusion_switch.json.

可能原因

1. 文件不存在。

2. 文件权限不足。

3. 软件包安装错误。

解决方法

1. 需配置正确的文件路径。

2. 需确保文件有访问权限。

3. 需重新安装软件包。

6.3.8 E21002 File_Operation_Error_Parse

错误信息

报错格式如下，占位符%s的含义依次为文件名、报错原因：

Failed to parse file %s. Reason: %s.

报错示例如下：

```
Failed to parse file /home/pb/support_errmsg_check.pb. Reason: The configuration file is not in JSON
format or its content is invalid.
```

可能原因

配置文件路径不存在。

解决方法

需配置正确的文件路径。

6.3.9 E22001 Compilation_Error

错误信息

报错格式如下，占位符%s的含义依次为算子名称、算子类型：

Compilation result for operator %s not found. Optype is %s.

报错示例如下：

Compilation result for operator QuantBatchMatmulV3 not found. Optype is QuantBatchMatmulV3.

可能原因

编译线程或主进程中发生了段错误。

解决方法

需检查算子编译线程是否发生异常。

---

## 6.4 AI CPU Errors

6.4 AI CPU Errors

6.4.1 E30003 Not_Supported_Specification

错误信息

The number of started user processes on the device exceeds the limit.

可能原因

调度队列中拉起的进程数超过产品使用约束，具体约束参考Link中“关于进程”描述。

解决方法

在上次训练任务退出10秒后进行重试。

6.4.2 E30004 NN_Process_Bin_Error（已废弃）

错误信息

The binary file of the user processes on the device is damaged.

可能原因

Device侧出现ECC内存错误。

解决方法

获取Host侧和Device侧日志后分析是否有ECC相关报错，并通过https://www.hiascend.com/support联系技术支持。

6.4.3 E30005 Device_Connection_Failure（已废弃）

错误信息

Failed to connect the device.

可能原因

1. Decice侧心跳丢失。

2. 底层通路断开连接。

解决方法

1. 获取Host侧和Device侧日志，通过https://www.hiascend.com/support联系技术支持。

2. 尝试重启，恢复设备。

6.4.4 E30006 Package_Error_Verify_OPP

错误信息

Failed to verify the OPP.

可能原因

1. Host侧AI CPU算子包被篡改。

2. Device侧出现ECC内存错误。

解决方法

1. 安装正确算子包。

2. 获取Host侧和Device侧日志后分析是否有ECC相关报错，并通过https://www.hiascend.com/support联系技术支持。

6.4.5 E30007 Cgroup_Add_Failure（已废弃）

错误信息

Failed to add the AI CPU scheduler to the Cgroup.

可能原因

Cgroup配置不正确。

解决方法

获取Host侧和Device侧日志，通过https://www.hiascend.com/support联系技术支持。

6.4.6 E30008 Execution_Error_AICPU_Operator_Timeout

错误信息

报错格式如下，占位符%s表示扩展信息：

AI CPU operator execution timed out. %s

报错示例如下：

```
AI CPU operator execution timed out. The AI CPU operator RunAicpuRpcSrvLaunchV2_receive that times out
is on device 0 stream 181. The task ID is 543, the so name is libccl_kernel.so, and the entry function for
executing this AI CPU operator is RunAicpuRpcSrvLaunchV2.
```

可能原因

1. 对于GetNext算子，其预处理时间可能过长。

2. 对于自定义算子，实现逻辑中有超大循环，或者输入输出Shape过大。

3. 内置算子输入输出Shape过大。

解决方法

1. 针对GetNext算子，检查其预处理流程或通过aclrtSetOpExecuteTimeOut接口调整超时时间。

2. 对于自定义算子，确保其逻辑设计合理或者尝试修改Shape。

3. 针对输入输出Shape过大，可尝试修改shape或通过aclrtSetOpExecuteTimeOut接口调整超时时间。

6.4.7 E30009 Package_Error_Verify_Package

错误信息

报错格式如下，占位符%s分别表示软件包名、报错原因：

Failed to verify the signature of package %s on the device. Reason: %s.

报错示例如下：

```
Failed to verify the signature of package Ascend-aicpu_legacy.tar.gz on the device. Reason: Signature
verification failed. The possible cause is that a multi-bit ECC error occurred on the device or the software
package has been tampered with. Obtain the device log, check whether ECC errors are reported, and
contact technical support at https://www.hiascend.com/support.
```

解决方法

根据Reason中的提示使用正确的软件包。

6.4.8 E39001 Invalid_Argument（已废弃）

错误信息

The argument is invalid.

可能原因

参数取值为空或参数长度无效。

解决方法

查看主机日志获取详细信息，并定位到报错日志处的参数进行核查。

6.4.9 E39002 Inner_Error_Driver_API_Call_Failed

错误信息

Failed to obtain the number of devices and the device list.

可能原因

从设备驱动获取设备信息失败。

解决方法

获取Host侧和Device侧日志，通过https://www.hiascend.com/support联系技术支持。

6.4.10 E39004 Inner_Error_AICPU_Scheduler_Init_Failed

错误信息

The AI CPU scheduler process initialization is abnormal.

可能原因

AI CPU scheduler进程内部处理异常。

解决方法

获取Host侧和Device侧日志，通过https://www.hiascend.com/support联系技术支持。

6.4.11 E39005 Inner_Error_TSDaemon_Process_Abnormal

错误信息

The TSDaemon process initialization is abnormal.

可能原因

TSDaemon进程内部处理异常。

解决方法

获取Host侧和Device侧日志，通过https://www.hiascend.com/support联系技术支持。

6.4.12 E39006 Inner_Error_Failed_Send_OPP_To_Device

错误信息

Failed to send the OPP to the device.

可能原因

1. HDC（Host Device Communication，主机设备通信）链路故障。

2. Device状态异常。

解决方法

获取Host侧和Device侧日志，通过https://www.hiascend.com/support联系技术支持。

6.4.13 E39007 Inner_Error_Device_Subprocess_Startup_Timeout

错误信息

Starting a subprocess on the device timed out.

可能原因

1. 子进程启动失败。

2. HDC（Host Device Communication，主机设备通信）链路故障。

解决方法

获取Host侧和Device侧日志，通过https://www.hiascend.com/support联系技术支持。

6.4.14 E39008 Inner_Error_Verify_NN_Process_Binary

错误信息

The binary file of the user processes on the device is damaged.

可能原因

Device侧出现ECC内存错误。

解决方法

获取Host侧和Device侧日志后分析是否有ECC相关报错，并通过https://www.hiascend.com/support联系技术支持。

6.4.15 E39009 Inner_Error_Device_Status_Abnormal

错误信息

Failed to connect the device.

可能原因

1. Decice侧心跳丢失。

2. 底层通路断开连接。

解决方法

1. 获取Host侧和Device侧日志，通过https://www.hiascend.com/support联系技术支持。

2. 尝试重启，恢复设备。

6.4.16 E39010 Inner_Error_Cgroup_Add_Failed

错误信息

Failed to add the AI CPU scheduler to the Cgroup.

可能原因

Cgroup配置不正确。

解决方法

获取Host侧和Device侧日志，通过https://www.hiascend.com/support联系技术支持。

6.4.17 E39011 Inner_Error_Failed_Load_Package_To_Device

错误信息

报错格式如下，占位符%s表示软件包名：

Failed to load the package %s on the device.

报错示例如下：

Failed to load the package Ascend-aicpu_legacy.tar.gz on the device.

可能原因

1. device侧软件包签名校验失败。

2. device侧软件包解压失败

3. device侧软件包安装失败

解决方法

获取Host侧和Device侧日志并联系技术支持，网址为：https://www.hiascend.com/support。

---

## 6.5 TEFusion Errors

6.5 TEFusion Errors

6.5.1 E40001 Config_Error_Invalid_Environment_Variable

错误信息

报错格式如下，占位符%s的含义依次为环境变量值、环境变量名、报错阶段、报错原因：

Value %s for environment variable %s is invalid when %s. Reason: %s.

报错示例如下：

```
Value /usr/local/Ascend/cann/opp for environment variable PATH is invalid when executing the cmd
python3 -V and python -V. Reason: invalid Python version.
```

解决方法

需按照Reason中的提示设置环境变量，或根据《环境变量参考》重新设置环境变量。

6.5.2 E40002 Environment_Error_Incorrect_Python_Version

错误信息

报错格式如下，占位符%s都表示版本号：

Unsupported Python version: %s. Expected: %s or later.

报错示例如下：

Unsupported Python version: Python 2.7.18. Expected: Python 3.7.5 or later.

可能原因

当前系统的Python版本过旧。

解决方法

需按照报错提示更新Python版本。

6.5.3 E40003 File_Operation_Error_Open

错误信息

报错格式如下，占位符%s表示文件名：

Failed to open the JSON file: %s.

报错示例如下：

```
Failed to open the JSON file: /usr/local/Ascend/cann/ascend-toolkit/opp/built-in/op_impl/ai_core/tbe/kernel/
config/fusion_ops.json.
```

可能原因

文件已被删除或锁定，或者没有权限打开该文件。

解决方法

在单用户环境中再次运行程序，确保没有其他用户访问该文件。

6.5.4 E40020 Environment_Error_Import_Python_Module_Failed

错误信息

报错格式如下，占位符%s的含义依次为Python模块名、报错原因：

Failed to import Python module %s. Reason: %s.

报错示例如下：

```
Failed to import Python module tbe.common. Reason: ModuleNotFoundError: No module named
'tbe.common'.
```

可能原因

一些必需的Python模块未安装。

解决方法

检查所有必需组件是否已正确安装，并且指定的Python路径与Python安装目录一致。 如果路径与目录不一致，请运行安装包中的set_env.sh脚本。

6.5.5 E40021 Compilation_Error

错误信息

报错格式如下，占位符%s的含义依次为算子名称、路径、算子类型：

Failed to compile Op %s. oppath is %s and optype is %s.

报错示例如下：

```
Failed to compile Op QuantBatchMatmulV3. oppath is /usr/local/Ascend/cann/opp and optype is
QuantBatchMatmulV3.
```

解决方法

查看Host日志以获取详细信息，然后检查日志中的Python堆栈。

6.5.6 E40022 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名、取值范围：

Value %s for parameter %s is invalid. The value must be %s.

报错示例：

Value true for parameter opDebugLevel is invalid. The value must be 0 or 1.

解决方法

根据报错提示，配置正确的参数值。

6.5.7 E40023 File_Operation_Error_Invalid_Path

错误信息

报错格式如下，占位符%s的含义依次为路径、参数名、错误结果、报错原因：

Path %s for %s is invalid. Result: %s. Reason: %s.

报错示例如下：

```
Path /aaa/bbb for --debug_dir is invalid. Result: real path get failed. Reason: the path does not exist or its
access permission is denied.
```

解决方法

根据报错提示，配置正确的路径。

6.5.8 E40024 Environment_Error_Call_Python_Function_Failed

错误信息

报错格式如下，占位符%s的含义依次为Python函数名、报错原因：

Failed to call Python Method %s. Reason: %s.

报错示例如下：

```
Failed to call Python Method op_params_to_json. Reason: TypeError: op_params_to_json() takes 1 positional
argument but 2 were given.
```

可能原因

Python函数不存在。

解决方法

1. 检查调用的函数是否正确，或确认Python依赖库是否已安装。

2. 检查CANN环境变量设置。

3. 重新安装CANN包。

6.5.9 W40010 Config_Error_Invalid_Environment_Variable

错误信息

报错格式如下，占位符%s的含义依次为环境变量值、环境变量名、错误结果、报错原因：

Value %s for environment variable %s is invalid. Result: %s. Reason: %s.

报错示例如下：

```
Value  for environment variable ASCEND_ADK_PATH is invalid. Result: unable to get current adk version
info. Reason: path does not exist.
```

解决方法

需按照Reason中的提示设置环境变量，或根据环境变量参考文档重新设置环境变量。

6.5.10 W40011 Directory_Operation_Error_Create_Failed

错误信息

报错格式如下，占位符%s的含义依次为目录、错误结果、报错原因：

Failed to create disk cache directory %s. Result: %s. Reason: %s.

报错示例如下：

Failed to create disk cache directory /root. Result: unable to copy files to npu path. Reason: path is invalid.

可能原因

目录权限不对，或者目录名称无效。

解决方法

需调整目录权限或目录名称后重试。

6.5.11 W40012 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名、取值范围、默认值：

Value %s for parameter %s is invalid. The value must be in the range of %s and defaults to %s.

报错示例如下：

```
Value -2 for parameter ASCEND_MAX_OP_CACHE_SIZE is invalid. The value must be in the range of [1,
2147483647) or -1 and defaults to 500.
```

可能原因

参数取值无效。

解决方法

请根据取值范围修改参数值。

---

## 6.6 Auto Tune Errors

6.6 Auto Tune Errors

6.6.1 EC0000 Communication_Error

错误信息

报错格式如下，占位符%s的含义依次为IP地址、端口号：

Failed to connect the remote device IP: %s, port: %s.

报错示例如下：

Failed to connect the remote device IP: 10.78.106.107, port: 8000.

解决方法

链接远端设备失败，解决方法如下

1. 检查/usr/local/python/site-packages/auto_tune/estimate/python/目录下的 config.json文件中的IP和端口号。

2. 检查远端设备是否正常。

6.6.2 EC0001 Permission_Error

错误信息

报错格式如下，占位符%s表示用户名：

User %s failed to log in to the remote device.

报错示例如下：

User abc failed to log in to the remote device.

解决方法

检查/usr/local/python/site-packages/auto_tune/estimate/python/目录下的 config.json文件中的用户名或密码。

6.6.3 EC0002 Directory_Operation_Error

错误信息

报错格式如下，占位符%s表示mount路径：

Remote mount path %s does not exist.

报错示例如下：

Remote mount path /etc/mount does not exist.

解决方法

远端mount路径不存在，需使用一个有效的NFS路径重新挂载。

6.6.4 EC0003 File_Operation_Error_File_Not_Exist

错误信息

报错格式如下，占位符%s表示mount路径：

File tss/bin/kernel_perf_comm does not exist in remote mount path %s.

报错示例如下：

File tss/bin/kernel_perf_comm does not exist in remote mount path /etc/mount.

解决方法

环境问题，在远程挂载路径下/bin/kernel_perf_comm文件不存在，需重新安装环境。

6.6.5 EC0004 Permission_Error

错误信息

报错格式如下，占位符%s表示mount路径：

The permissions for tss/bin or tss/bin/kernel_perf_comm in the remote mount path %s are insufficient.

报错示例如下：

```
The permissions for tss/bin or tss/bin/kernel_perf_comm in the remote mount path /etc/mount are
insufficient.
```

解决方法

访问远端路径下的文件权限不足，解决方法如下：

1. 检查当前用户是否对tss/bin和tss/bin/kernel_perf_comm拥有 "rwx" 权限。

2. 检查当前用户是否为 root 用户。

6.6.6 EC0005 Invalid_Argument

错误信息

Value for parameter --soc_version is invalid or the config.json is not set correctly.

可能原因

soc_version与Device不匹配，或者config.json配置不正确。

解决方法

需根据报错提示检查参数配置。

6.6.7 EC0006 Directory_Operation_Error

错误信息

报错格式如下，占位符%s表示报错原因：

Directory operation failed. Reason: %s.

报错示例如下：

```
Directory operation failed. Reason: Directory /home/demo/offline/repo2 for environment variable
ANK_PATH does not exist.
```

解决方法

目录操作失败，需按照Reason中的提示排查问题。

6.6.8 EC0007 Config_Error_Invalid_Environment_Variable

错误信息

报错格式如下，占位符%s的含义依次为当前环境变量值、环境变量名称、期望配置的环境变量值：

The environment variable argument is invalid. Value %s for environment variable %s must be less than %s.

报错示例如下：

```
The environment variable argument is invalid. Value 9 for environment variable ASCEND_DEVICE_ID must
be less than 8.
```

解决方法

环境变量配置错误，需按照提示配置正确的环境变量值。

6.6.9 EC0008 Config_Error_Invalid_Environment_Variable

错误信息

报错格式如下，占位符%s表示环境变量名称：

```
Environment variable %s is not set. Use bash command env to check whether the environment variable is
missing, and then use the export command to set it correctly.
```

报错示例如下：

```
Environment variable ASCEND_OPP_PATH is not set. Use bash command env to check whether the
environment variable is missing, and then use the export command to set it correctly.
```

解决方法

环境变量配置错误，需按照提示配置正确的环境变量值。

6.6.10 EC0009 Resource_Error

错误信息

报错格式如下，占位符%s表示报错原因：

Computing resources are insufficient. Reason: %s.

报错示例如下：

```
Computing resources are insufficient. Reason: Python built-in object multiprocessing.Manager instantiation
failed.
```

可能原因

1. 内存资源不足。

2. 文件句柄数量超出限制。

解决方法

1. 需检查内存使用率是否达到上限，合理规划内存。

2. 需及时释放不用的文件句柄。

6.6.11 EC0010 Environment_Error_Import_Python_Module_Failed

错误信息

报错格式如下，占位符%s表示Python组件名称：

Failed to import Python module %s.

报错示例如下：

```
Failed to import Python module ModuleNotFoundError: No Module named
'tbe.common.repository_manager.utils.repository_manager_log'.
```

解决方法

检查所有必需组件是否已正确安装，并且指定的Python路径与Python安装目录一致。 如果路径与目录不一致，请运行安装包中的set_env.sh脚本。

6.6.12 EC0011 Permission_Error_User_Denied

错误信息

报错格式如下，占位符%s表示自定义策略文件路径：

The permissions for current user in the custom strategy path %s are insufficient.

报错示例如下：

The permissions for current user in the custom strategy path /home/demo/custom_bank are insufficient.

解决方法

检查当前用户是否拥有自定义策略文件路径的“rwx”权限，或者确认当前用户是root 用户。

6.6.13 EC0012 Config_Error_Invalid_Environment_Variable

错误信息

报错格式如下，占位符%s的含义依次为当前环境变量值、环境变量名称：

Value %s for environment variable %s is invalid.

报错示例如下：

Value 99 for environment variable ASCEND_DEVICE_ID is invalid.

解决方法

请参考《环境变量参考》重新配置环境变量。

6.6.14 EC0013 File_Operation_Error

错误信息

报错格式如下，占位符%s的含义依次为文件路径、报错原因：

File operation failed under %s. Reason: %s.

报错示例如下：

File operation failed under /root/Ascend/latest. Reason: [Errno 122] Disk quota exceeded.

解决方法

文件操作失败，需按照Reason中的提示排查问题。

---

## 6.7 RLTune Errors

6.7 RLTune Errors

6.7.1 ED0000 Communication_Error

错误信息

Failed to obtain the basic information about the remote device.

解决方法

获取远端设备信息失败，请检查设备是否正常运行。

6.7.2 ED0001 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为当前参数值、Device ID：

Value %s for parameter --soc_version is invalid. Reason: The SoC version does not match device %s.

报错示例如下：

Value abc for parameter --soc_version is invalid. Reason: The SoC version does not match device 0.

解决方法

soc_version值无效，与对应Device不匹配。

6.7.3 ED0002 Config_Error_Invalid_Environment_Variable

错误信息

报错格式如下，占位符%s的含义依次为当前环境变量值、环境变量名称、期望配置的环境变量值：

The environment variable argument is invalid. Value %s for environment variable %s must be less than %s.

报错示例如下：

```
The environment variable argument is invalid. Value 9 for environment variable ASCEND_DEVICE_ID must
be less than 8.
```

解决方法

环境变量配置错误，需按照提示配置正确的环境变量值。

---

## 6.8 RTS Errors

6.8 RTS Errors

6.8.1 EE1001 Invalid_Argument

错误信息

报错格式如下，占位符%s表示报错原因：

The argument is invalid. Reason: %s

报错示例如下：

The argument is invalid.Reason: Invalid device ID 8. Set drv devId to 8. The valid device range is [0, 7).

解决方法

1. 检查接口的输入参数范围。

2. 检查接口的调用关系。

6.8.2 EE1002 Execution_Error_Stream_Synchronize_Timeout

错误信息

报错格式如下，占位符%s表示报错原因：

Stream synchronize timeout. %s

报错示例如下：

Stream synchronize timeout. rtModelExecute execution failed.

可能原因

超时时间间隔设置不合理。

解决方法

1. 需调整超时时间。

2. 检查网络是否正常。

6.8.3 EE1003 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、参数值、参数名、期望值：

%s failed because value %s for parameter %s is invalid. Expected value: %s.

报错示例如下：

rtsStreamSetAttribute failed because value -5 for parameter stmAttrId is invalid. Expected value: [0, 5).

解决方法

1. 检查接口的输入参数范围。

2. 检查接口的调用关系。

6.8.4 EE1004 Invalid_Argument_Null_Pointer

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、参数名：

%s failed because %s cannot be a NULL pointer.

报错示例如下：

rtsStreamSetAttribute failed because attrValue cannot be a NULL pointer.

解决方法

请使用正确的参数值重试。

6.8.5 EE1005 Not_Supported

错误信息

报错格式如下，占位符%s表示功能名称：

The current system or device does not support %s.

报错示例如下：

The current system or device does not support IpcCloseMemory.

解决方法

请使用当前系统或Device支持的功能，详细说明请查阅官方文档。

6.8.6 EE1006 Not_Supported

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、不支持的参数或参数值、报错原因：

%s failed. %s is not supported. Reason: %s.

报错示例如下：

```
StreamWaitEvent failed. Parameter evt.eventFlag_ value 0x10 is not supported. Reason: Device-only events
can be called only on the device.
```

解决方法

功能不支持，需调整代码逻辑。

6.8.7 EE1007 Resource_Error_Bind_Stream

错误信息

报错格式如下，占位符%s的含义依次为Stream ID、报错原因：

Failed to bind stream (stream_id=%s). Reason: %s.

报错示例如下：

Failed to bind stream (stream_id=1). Reason: The stream is already bound.

解决方法

根据Reason中的提示调整代码逻辑，例如将Stream从已绑定的模型中解绑，然后重新绑定到当前模型。

6.8.8 EE1009 Execution_Error_Model

错误信息

报错格式如下，占位符%s的含义依次为Model ID、报错原因：

Failed to execute model (model_id=%s). Reason: %s.

报错示例如下：

```
Failed to execute model (model_id=63). Reason: The current aclgraph model running instance neither
contains any executable task nor contains any executable stream.
```

解决方法

根据Reason中的提示调整代码逻辑。

6.8.9 EE1010 Execution_Error_Invalid_Context

错误信息

报错格式如下，占位符%s的含义依次为接口名、对象名、扩展信息：

%s execution failed because %s does not belong to the current context. Extended information: %s.

报错示例如下：

```
MemCopy2DAsync execution failed because stream does not belong to the current context. Extended
information: stream_id=61, stream_ctx=0x56519b7e0ee0, cur_ctx=0x5651a0428090.
```

解决方法

根据报错提示调整接口参数。

6.8.10 EE1011 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、参数值、参数名、报错原因：

%s failed. Value %s for parameter %s is invalid. Reason: %s.

报错示例如下：

```
StreamSwitchN failed. Value 0 for parameter stm->modelNum is invalid. Reason: The stream is not bound
to a model.
```

解决方法

1. 检查接口的输入参数范围。

2. 检查接口的调用关系。

6.8.11 EE1012 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、参数值、参数名、报错原因：

%s failed. Value %s for %s is invalid. Reason: %s.

报错示例如下：

```
NotifyWait failed. Value 1 for current deviceId is invalid. Reason: The current device cannot deliver Notify
Wait, the corresponding Notify Wait must be delivered on the device that creates the IPC Notify.
```

解决方法

根据Reason中的提示调整参数值。

6.8.12 EE1013 Resource_Error_Insufficient_Host_Memory

错误信息

报错格式如下，占位符%s分别表示内存大小、内存申请接口：

Failed to allocate %s bytes of host memory via %s to Runtime.

报错示例如下：

Failed to allocate 160 bytes of host memory via new to ACL

可能原因

Host内存不足导致内存分配失败。

解决方法

确保有足够的可用内存。您可以停止不必要的进程以释放内存。

6.8.13 EE1014 File_Operation_Error_Parse

错误信息

报错格式如下，占位符%s表示报错原因：

Failed to parse the binary file of the operator. Reason: %s.

报错示例如下：

```
Failed to parse the binary file of the operator. Reason: The ELF section header address in the operator
binary ELF file header cannot be empty.
```

可能原因

1. 算子的二进制文件损坏。

2. 编译参数不正确。

解决方法

重新编译并加载算子的二进制文件。

6.8.14 EE1015 Package_Error_Incorrect_Driver_Version

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、详细原因：

%s failed. Reason: The driver version capacity is insufficient. %s

报错示例如下：

```
rtsIpcMemImportByKey failed. Reason: The driver version capacity is insufficient. The driver interface
halShmemInfoGet does not exist.
```

解决方法

升级driver软件版本。

6.8.15 EE1016 Not_Supported

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、报错原因：

%s failed. Reason: %s.

报错示例如下：

```
MemCopySync failed. Reason: The current thread 198840 is in the capture state and the current operation
cannot be performed. Check whether the mode set by the aclmdlRICaptureBegin API supports the current
operation. This operation is supported only in the RELAXED mode. The mode set using the
aclmdlRICaptureBegin API is 1, the capture mode of the current thread is 1, and the mode set using the
aclmdlRICaptureThreadExchangeMode API is 1.
```

解决方法

根据Reason中的提示调整参数值。

6.8.16 EE1017 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、参数名、报错原因：

%s failed. Parameter %s is invalid. Reason: %s.

报错示例如下：

```
rtsBinaryLoadFromData failed. Parameter option.cpuKernelMode is invalid. Reason: When the AI CPU
operator binary is loaded from data, the loading mode 1 is invalid. The valid value can only be 2:
LoadFromData.
```

解决方法

根据Reason中的提示调整参数值。

6.8.17 EE1018 Invalid_Argument_API_Call_Sequence

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、报错原因：

%s failed. Reason: %s.

报错示例如下：

rtsLabelSet failed. Reason: The label cannot be set repeatedly.

解决方法

按照报错提示定位问题。

6.8.18 EE1019 Execution_Error

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、报错原因：

%s failed. Reason: %s.

报错示例如下：

Allocating task info failed. Reason: The number of pending tasks in the stream exceeds the limit.

解决方法

1. 减少提交到同一stream中的任务数量。

2. 使用多个stream并行提交任务。

6.8.19 EE1020 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为接口名、接口名、错误编号、报错原因、扩展信息：

%s failed. Reason: Standard function %s failed. [Errno %s] %s. %s

报错示例如下：

```
rtGetStreamId failed. Reason: Standard function memcpy_s failed. [Errno 1] Operation not permitted.
src=socName, dest=3257281401236631602, dest_max=1223, count=1222.
```

解决方法

按照报错提示定位问题。

6.8.20 EE1021 Resource_Error

错误信息

报错格式如下，占位符%s的含义依次为资源类型、接口名：

The runtime module failed to create host %s through API %s.

报错示例如下：

The runtime module failed to create host semaphore through API sem_init.

可能原因

由于系统资源不足，无法创建信号量、锁或线程等资源.

解决方法

停止不必要的线程，并确保所需资源可用。

6.8.21 EE1022 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、参数值、参数名、报错原因：

%s failed. Values %s for parameters %s are invalid. Reason: %s.

报错示例如下：

```
MemGetAddressRange failed. Values nullptr and nullptr for parameters pbase and psize are invalid. Reason:
Parameters pbase and psize cannot both be nullptr.
```

解决方法

1. 检查函数的输入参数取值范围。

2. 检查函数的调用关系。

6.8.22 EE1023 Resource_Error

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、报错原因：

%s failed. Reason: %s.

报错示例如下：

```
Expanding the capacity failed. Reason: The number of asynchronous copy tasks in the ACL graph is too
large. 1. If the value of numBatches transferred by aclrtMemcpyBatchAsync in the ACL Graph is too large,
reduce the value of numBatches. 2. If the height transferred by aclrtMemcpy2dAsync in the ACL graph is
too large, reduce the height.
```

解决方法

如需了解具体排查方法，请在https://www.hiascend.com/document/网站上搜索关键词“EE1023”。

6.8.23 EE2002 Config_Error_Invalid_Environment_Variable

错误信息

报错格式如下，占位符%s的含义依次为环境变量值、环境变量名、期望值：

Value %s for environment variable %s is invalid. Expected value: %s.

报错示例如下：

```
Value 1,2,2 for environment variable ASCEND_RT_VISIBLE_DEVICES is invalid. Expected value: cannot be
duplicated.
```

解决方法

参考《环境变量参考》重新设置环境变量。

6.8.24 EE4001 Model_Binding_Errors

错误信息

报错格式如下，占位符%s表示报错原因：

Failed to bind the stream to the model. %s

报错示例如下：

```
Failed to bind the stream to the model. Stream [1] has been bound to model [2] and failed to be bound to
model [3].
```

可能原因

该Stream已绑定到其他模型。

解决方法

请调整代码逻辑，删除对Stream的重复绑定操作。

6.8.25 EE4002 Model_Unbinding_Errors

错误信息

报错格式如下，占位符%s表示报错原因：

Failed to unbind the stream to the model. %s

报错示例如下：

```
Failed to unbind the stream to the model. Failed to unbind stream [1] from model [2]. Reason: model id is
not equal to stream model id[0].
```

可能原因

1. 要解绑的Stream未绑定到模型。

2. 模型正在运行。

解决方法

1. 需检查代码逻辑，确保要解绑的Sream已绑定到模型上。

2. 需确保模型未在运行。

6.8.26 EE4004 Profiling_Enable_Errors

错误信息

报错格式如下，占位符%s表示报错原因：

Failed to enable profiling.  %s

报错示例如下：

Failed to enable profiling. Reason: sample based profiling is ongoing.

解决方法

不要重复启用Profiling功能。

6.8.27 WE0001 Not_Supported

错误信息

报错格式如下，占位符%s分别表示操作任务、报错原因：

Failed to %s because %s is not supported.

报错示例如下：

```
Failed to set the Inf/NaN mode because only the saturation mode can be set，the Inf/NaN mode is not
supported.
```

解决方法

根据报错提示调整代码逻辑。

---

## 6.9 LxFusion Errors

6.9 LxFusion Errors

6.9.1 EF0000 Directory_Operation_Error_Open_Failed

错误信息

报错格式如下，占位符%s表示文件路径：

Failed to open the directory where repository file %s is located with read, write and execute permissions.

报错示例如下：

```
Failed to open the directory where repository file /home/demo/custom is located with read, write and
execute permissions.
```

解决方法

检查目录是否存在及其权限。如果目录不存在，则创建一个具有读、写和执行权限的目录。

6.9.2 EF0001 Invalid_Argument_SOC_Version

错误信息

报错格式如下，占位符%s表示AI处理器型号：

soc_version %s is invalid. AOE SGAT is not supported on current platform.

报错示例如下：

soc_version abc is invalid. AOE SGAT is not supported on current platform.

解决方法

soc_version无效，该型号不支持AOE SGAT。

6.9.3 EF0003 Config_Error_Invalid_Environment_Variable

错误信息

报错格式如下，占位符%s的含义依次为当前环境变量值、环境变量名称、期望配置的环境变量值：

The environment variable argument is invalid. Value %s for environment variable %s must be %s.

报错示例如下：

```
The environment variable argument is invalid. Value for environment variable ASCEND_OPP_PATH must be
assigned.
```

解决方法

环境变量配置错误，需按照提示配置正确的环境变量值。

6.9.4 WF0000 File_Operation_Error

错误信息

报错格式如下，占位符%s表示文件路径：

Failed to open config file [%s].

报错示例如下：

Failed to open config file ./ascend310p3_l2cache.json.

解决方法

根据文件路径检查配置文件是否存在，文件是否为Json格式，以及用户是否具有读取权限。

6.9.5 WF0001 Invalid_Config_Value

错误信息

报错格式如下，占位符%s的含义依次为当前配置值、配置项名称、期望配置的值：

Value %s for key %s is invalid. The value must be in the range of %s.

报错示例如下：

Value 3 for key mode is invalid. The value must be in the range of 0 or 1.

解决方法

配置错误，需按照提示配置正确的值。

6.9.6 WF0002 Model_Performance_Not_Optimal

错误信息

Model performance may not be optimal due to changes in UB fusion.

解决方法

由于UB融合的变化，模型性能可能非最优，建议重新用AOE SGAT做子图调优。

---

## 6.10 AOE Errors

6.10 AOE Errors

6.10.1 EG0000 Invalid_Argument_Command

错误信息

报错格式如下，占位符%s表示报错原因：

The command line argument is invalid. Reason: %s.

报错示例1如下：

```
The command line argument is invalid. Reason: Value 10 for --job_type must be selected from [1:sgat,
2:opat].
```

报错示例2如下：

The command line argument is invalid. Reason: Finner_axis_cut cannot be set under operator tuning.

解决方法

命令行参数无效，可执行aoe -h命令查看aoe命令中各参数的用法，更多详细信息，请参考《AOE调优工具》。

6.10.2 EG0001 Config_Error

错误信息

报错格式如下，占位符%s表示报错原因：

The configuration argument is invalid. Reason: %s.

报错示例1如下：

```
The configuration argument is invalid. Reason: Value 98 for configuration item TUNNING_PARALLEL_NUM
must be selected from [1, 64].
```

报错示例2如下：

```
The configuration argument is invalid. Reason: Please check your tune_ops_file, and make sure the format
of the file content is consistent with the example in "AOE Tool User Guide".
```

解决方法

参数配置错误，需按照Reason中的提示配置正确的信息。

6.10.3 EG0002 Config_Error_Invalid_Environment_Variable

错误信息

报错格式如下，占位符%s表示报错原因：

The environment variable argument is invalid. Reason: %s.

报错示例如下：

```
Value 9999 for environment variable ASCEND_DEVICE_ID must be within [0 ~ (N-1)]. N is the total number
of devices.
```

解决方法

环境变量配置错误，需按照Reason中的提示正确设置环境变量。

6.10.4 EG0004 Invalid_Argument_Command

错误信息

报错格式如下，占位符%s表示报错原因：

The command line argument is invalid. Reason: %s.

报错示例1如下：

The command line argument is invalid. Reason: Invalid password. Please choose another one.

报错示例2如下：

The command line argument is invalid. Reason: In remote mode, the device ID must be 0.

解决方法

命令行参数无效，可执行aoe -h命令查看aoe命令中各参数的用法，更多详细信息，请参考《AOE调优工具》。

6.10.5 EG0010 Directory_Operation_Error

错误信息

报错格式如下，占位符%s表示报错原因：

Directory operation failed. Reason: %s.

报错示例如下：

Directory operation failed. Reason: There is no model file in model path ./repo.

解决方法

文件夹操作失败，需按照Reason中的提示提供权限正确的文件或文件夹。

6.10.6 EG0011 File_Operation_Error

错误信息

报错格式如下，占位符%s表示报错原因：

File operation failed. Reason: %s.

报错示例如下：

```
File operation failed. Reason: File /home/demo/installed/patch/8.5.0/tools/aoe/conf/aoe.ini does not exist or
has no permission.
```

解决方法

文件操作失败，需按照Reason中的提示提供正确的文件。

6.10.7 EG0012 Environment_Error

错误信息

报错格式如下，占位符%s表示报错原因：

Component loading failed. Reason: %s.

报错示例1如下：

```
Component loading failed. Reason: Dynamic library libaoe_runner.so is not found. Please specify the correct
dynamic library by setting environment variable LD_LIBRARY_PATH.
```

报错示例2如下：

```
Component loading failed. Reason: ModuleNotFoundError: No module named
'optune_utils.tuning_utils'.Please specify the correct Python module by setting environment variable
PYTHONPATH or install the corresponding module.
```

解决方法

环境错误，导致组件加载失败，需按照Reason中的提示配置环境。

6.10.8 EG0013 Invalid_Argument_Device_ID

错误信息

报错格式如下，占位符%s表示报错原因：

Device operation failed. Reason: %s.

报错示例如下：

Device operation failed. Reason: Device 99 does not exist.

解决方法

无可用的Device，或者环境配置错误，环境配置的详细信息请参考《AOE调优工具》。

6.10.9 EG2000 Communication_Error

错误信息

报错格式如下，占位符%s表示报错原因：

Network communication failed. Reason: %s.

报错示例如下：

```
Network communication failed. Reason: Failed to connect NCS. Please check the following possible causes:
a. Abnormal service. NCS is not started or has been stopped on device. b. Network anomaly. Please check it
by command line: "telnet device_ip device_port". c. Invalid certificate. When encrypting communication,
ensure that certificates for host and device come from the same CA.
```

解决方法

网络通信失败，需按照Reason中的提示排查问题。

6.10.10 EG2001 Permission_Error_Private_Key_Certificate_Verify_Failed

错误信息

报错格式如下，占位符%s表示报错原因：

Verification of the private key or certificates failed. Reason: %s.

报错示例1如下：

```
Verification of the private key or certificates failed. Reason: Certificate verification failed. Please check
whether the system time is within the certificate validity period and the certificate chain can be verified.
```

报错示例2如下：

```
Verification of the private key or certificates failed. Reason: The public and private keys do not match.
Please import the correct private key and certificates.
```

解决方法

秘钥证书认证失败，需按照Reason中的提示排查问题。

6.10.11 WG0000 Resource_Error_Insufficient_Host_Memory

错误信息

报错格式如下，占位符%s表示报错原因：

Memory check failed. Reason: %s.

报错示例如下：

```
Memory check failed. Reason: The memory is insufficient. To ensure proper tuning, use a memory of 32 GB
or more.
```

解决方法

Host侧资源不足，内存校验失败，需按照Reason中的提示排查问题。

---

## 6.11 ACL Errors

6.11 ACL Errors

6.11.1 EH0001 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名、报错原因：

Value %s for %s is invalid. Reason: %s.

报错示例如下：

Value 0 for size is invalid. Reason: size must be greater than zero.

解决方法

根据报错提示调整参数值。

6.11.2 EH0002 Invalid_Argument_Null_Pointer

错误信息

报错格式如下，占位符%s表示参数名：

Argument %s must not be null.

报错示例如下：

Argument dataset must not be null.

解决方法

请使用正确的指针参数重试。

6.11.3 EH0003 File_Operation_Error_Invalid_Path

错误信息

报错格式如下，占位符%s的含义依次为文件路径、报错原因：

Path %s is invalid. Reason: %s.

报错示例如下：

Path /tmp/invalid.json is invalid. Reason: file open failed.

解决方法

根据报错检查文件是否存在。

6.11.4 EH0004 File_Operation_Error

错误信息

报错格式如下，占位符%s的含义依次为文件路径、报错原因：

File %s is invalid. Reason: %s.

报错示例如下：

```
File /home/acl.json is invalid. Reason: config content differs from the first aclInit config file path: /etc/
acl.json.
```

解决方法

根据报错检查文件内容是否正确。

6.11.5 EH0005 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数名、报错原因：

AIPP argument %s is invalid. Reason: %s.

报错示例如下：

AIPP argument batch_index is invalid. Reason: batch_index 3 is greater than or equal to batch_number 2.

解决方法

根据报错提示调整参数值。

6.11.6 EH0006 Not_Supported

错误信息

报错格式如下，占位符%s的含义依次为特性或接口、报错原因：

%s is not supported. Reason: %s.

报错示例如下：

acltdtAddDataItem is not supported. Reason: item cannot be added because internal item already exists.

解决方法

根据报错提示调整代码逻辑。

6.11.7 EH0007 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、参数值、参数名、期望值：

%s failed because value %s for parameter %s is invalid. Expected value: %s.

报错示例如下：

```
aclrtMemcpyKindTranslate failed because value ACL_MEMCPY_INNER_DEVICE_TO_DEVICE for parameter
kind is invalid. Expected value: ACL_MEMCPY_HOST_TO_DEVICE
```

解决方法

1. 检查接口的输入参数范围。

2. 检查接口的调用关系。

6.11.8 EH0008 Invalid_Argument_Null_Pointer

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、参数名：

%s failed because %s cannot be a NULL pointer.

报错示例如下：

aclrtSynchronizeStream failed because stream cannot be a NULL pointer.

解决方法

请使用正确的参数值重试。

6.11.9 EH0009 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为报错阶段、参数值、参数名、报错原因：

%s failed. Value %s for parameter %s is invalid. Reason: %s.

报错示例如下：

```
acltdtGetDataItem failed. Value 5 for parameter index is invalid. Reason: index 5 is greater than or equal to
dataset size 10.
```

解决方法

1. 检查接口的输入参数范围。

2. 检查接口的调用关系。

6.11.10 EH0010 Resource_Error_Insufficient_Host_Memory

错误信息

报错格式如下，占位符%s分别表示内存大小、内存申请接口：

Failed to allocate %s bytes of host memory via %s to ACL.

报错示例如下：

Failed to allocate 1024 bytes host memory for ACL.

可能原因

Host内存不足导致内存分配失败。

解决方法

确保有足够的可用内存。您可以停止不必要的进程以释放内存。

6.11.11 EH0011 Not_Supported

错误信息

报错格式如下，占位符%s表示接口名：

The current system or device does not support %s.

报错示例如下：

The current system or device does not support aclrtGetDevice.

解决方法

根据报错提示调整代码逻辑。

6.11.12 EH0012 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为报错阶段、参数名、报错原因：

%s failed. Parameter %s is invalid. Reason: %s.

报错示例如下：

```
aclrtAllocatorGetByStream failed. Parameter stream is invalid. Reason: The stream is not registered with any
allocator.
```

解决方法

根据Reason中的提示调整参数值。

6.11.13 EH0013 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为报错阶段（或接口名）、接口名称、错误编号、报错原因、扩展信息：

%s failed. Reason: Standard function %s failed. [Errno %s] %s. %s

报错示例如下：

```
acltdtSendTensor failed. Reason: Standard function memcpy_s failed. [Errno 22] Invalid argument.
src=0x1234, dst=0x5678, dstLen=1024, srcLen=512
```

解决方法

按照报错提示定位问题。

6.11.14 EH0014 Invalid_Argument_Null_Pointer

错误信息

报错格式如下，占位符%s的含义依次为接口功能、参数名：

%s failed because %s cannot be NULL pointers at the same time.

报错示例如下：

```
aclrtFunctionGetParamInfo failed because paramOffset and paramSize cannot be NULL pointers at the
same time.
```

解决方法

请使用正确的指针参数重试。

---

## 6.12 HCCL Errors

6.12 HCCL Errors

6.12.1 EI0001 Config_Error_Invalid_Environment_Variable

错误信息

报错格式如下，占位符%s的含义依次为环境变量值、环境变量名、报错原因：

Value %s for environment variable %s is invalid. Expected value: %s.

报错示例如下：

```
Value 2147483648 for environment variable HCCL_EXEC_TIMEOUT is invalid. Expected value: a number
greater than or equal to 0s and less than or equal to 2147483647s.
```

解决方法

环境变量配置无效，请根据错误提示重新配置环境变量。

6.12.2 EI0002 Communication_Error_Timeout

错误信息

报错格式如下，占位符%s的含义依次为对端Rank ID、任务信息、通信算子信息、通信域信息：

```
An timeout occurs when the Notify register waits for execution. Waiting peer rank: %s; task information:
%s; communication operator information: %s; communicator: %s.
```

报错示例如下：

```
An timeout occurs when the Notify register waits for execution. Waiting peer rank: 4; task information:
streamID:[90], taskID[686], taskType[Notify Wait],
tag[AllReduce_80.48.9.154%enp48s3u1u1_60000_0_1779783710697217ringAllReduceMeshSmallCountExecu
tor_device], AlgType(level 0-1-2):[ring-ring-NHR].; communication operator information: notify id:
[0x00000000000018fc], stage:[0], remote rank:[4]; communicator: none.
```

可能原因

1. 集群中的某些NPU在执行过程中发生异常，导致集合通信操作失败。

2. 集群中的某些NPU执行速度过慢，无法在超时时间内完成通信操作（默认超时时间为1800秒，可通过环境变量HCCL_EXEC_TIMEOUT进行设置）。

3. 每个NPU的训练样本数量不一致。

4. 通信链路出现丢包或其他连通性问题。

解决方法

1. 如果这些rank中的某一部分报错，需检查其他rank是否已提前报错。

2. 如果所有rank都报错，需检查报错时间是否一致（最大差异不能超过1800秒），如果不一致，需定位原因或将HCCL_EXEC_TIMEOUT环境变量设置为更大的值。

3. 确保每个NPU的训练样本数量一致。

4. 使用grep -rn 'error cqe'命令检查plog中是否存在该错误的completion queue element (CQE)，如果存在，则需要检查网络连接状态。具体排查方法可参考https://www.hiascend.com/document，搜索关键字“EI0002”。

6.12.3 EI0003 Invalid_Argument_Collective_Communication_Operator

错误信息

报错格式如下，占位符%s的含义依次为算子名、参数值、参数名、期望值：

```
Failed to verify parameters of operator %s (operator name). Value %s for parameter %s is invalid. The
expected value is %s.
```

报错示例如下：

```
Failed to verify parameters of operator CheckRankID (operator name). Value 1sfa for parameter rank_id is
invalid. The expected value is a non-negative decimal number.
```

解决方法

请使用有效的参数重试。

6.12.4 EI0004 File_Operation_Error_Parse

错误信息

报错格式如下，占位符%s的含义依次为文件名、报错原因：

Failed to parse the ranktable file %s. Reason: %s

报错示例如下：

```
Failed to parse the ranktable file /home/HCCL_TEST/sess_run/rankta/intra_rank_table_2rank_v1.json.
Reason: The rankTable file path does not exist, the permission is insufficient, or the JSON format is incorrect.
```

解决方法

需按照Reason中的提示提供正确的ranktable文件。

6.12.5 EI0005 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为算子名、通信域组、参数名、本端ID、对端 ID：

```
The arguments for collective communication are inconsistent between ranks, operator %s, group %s,
parameter %s, local rank %s, remote rank %s.
```

报错示例如下：

```
The arguments for collective communication are inconsistent between ranks, operator HcomAllReduce,
group hccl_world_group, parameter count, local rank 2176, remote rank 4224.
```

解决方法

请根据报错提示调整参数值。

6.12.6 EI0006 Communication_Error_Get_Socket

错误信息

报错格式如下，占位符%s表示报错原因：

Getting socket times out. Reason: %s

报错示例如下：

```
Getting socket times out. Reason:
This node (server 192.168.200.100, device ID 1) detects that srcRank (server 192.168.200.100, device ID 1)
fails to connect to dstRank (server 192.168.200.100, device ID 0). Continue to analyze the fault based on
the logs of srcRank and dstRank.1. If the link setup timeout is reported on both ends, check the network
connectivity between the two ends.2. If dstRank reports other exceptions, locate the cause based on the
exception information of dstRank.3. If dstRank does not report any error, the possible cause is that the
service process is suspended or exits in advance.
```

解决方法

需按照Reason中的提示定位问题。

6.12.7 EI0007 Resource_Error

错误信息

报错格式如下，占位符%s的含义依次为内存所在位置、内存大小：

Failed to allocate resource %s with info %s. Reason: Resources are exhausted.

报错示例如下：

Failed to allocate resource HostMemory with info size:8928 bytes. Reason: Resources are exhausted.

解决方法

资源不足，请根据报错提示调整代码。

6.12.8 EI0008 Package_Error_Incorrect_HCCL_Version

错误信息

报错格式如下，占位符%s的含义依次为本端版本、对端版本：

The HCCL versions are inconsistent. The local version is %s, while the remote version is %s.

报错示例如下：

The HCCL versions are inconsistent. The local version is 9.0.0_888, while the remote version is 9.0.0_9.0.0.

解决方法

需根据错误提示安装相同版本的HCCL。

6.12.9 EI0009 Communication_Error_Initialize_Transport

错误信息

报错格式如下，占位符%s的含义依次为Device ID、报错原因：

Device %s transport init error. Reason: %s.

报错示例如下：

Device 0 transport init error. Reason: The network port is down.

解决方法

通过hccn_tool的如下命令排查端口是否linkdown（i的范围代表每个节点的npu数量， 以8个为例）：

1. 使用以下命令检查光模块是否在位： for i in {0..7}; do hccn_tool -i $i -optical -g; done | grep present

2. 使用以下命令检查是否已配置IP地址： for i in {0..7}; do hccn_tool -i $i -ip -g; done

3. 使用以下命令检查交换机是否已连接： for i in {0..7}; do hccn_tool -i $i -lldp -g; done

6.12.10 EI0010 Communication_Error_P2P

错误信息

报错格式如下，占位符%s表示报错原因：

P2P communication failed. Reason: %s

报错示例如下：

```
P2P communication failed. Reason: Device ID 0 in module 0 and device ID 9 in module 1 are not on the
same plane.
```

解决方法

确保NPU卡正常，并设置环境变量 'export HCCL_INTRA_ROCE_ENABLE=1'。

6.12.11 EI0011 Resource_Error_Insufficient_Device_Memory

错误信息

报错格式如下，占位符%s表示内存大小：

Failed to allocate %s bytes of NPU memory.

报错示例如下：

Failed to allocate 262144~3145728 bytes of NPU memory.

可能原因

NPU内存不足。

解决方法

需停止不必要的进程，并确保有所需的内存可用。

6.12.12 EI0012 Execution_Error_SDMA

错误信息

报错格式如下，占位符%s的含义依次为对端Rank信息、基础信息、任务信息、通信域信息：

```
SDMA memory copy task exception occurred. Remote rank: %s. Base information: %s. Task information: %s.
Communicator information: %s.
```

报错示例如下：

```
SDMA memory copy task exception occurred. Remote rank: [4800]. Base information: [streamID:[44],
taskID[2], taskType[Memcpy], tag[AllReduce_group_name_0], AlgType(level 0-1-2):[ring-ring-NHR].]. Task
information: [src:[0x320000], dst:[0x12c088120000], size:[0x320000], notify id:[0xffffffffffffffff], link type:
[OnChip], remote rank:[local]]. Communicator information: [group:[group_name_0], user define
information[Unspecified], rankSize[16], rankId[13]].
```

可能原因

1. SDMA任务执行过程中网络连接出现异常。

2. 对端进程先异常退出。

3. 输入或者输出的内存地址未分配、实际分配大小小于传入数据量或算子未执行完就释放了内存。

解决方法

1. 请检查执行过程中的网络链路是否有发生异常。

2. 请检查集群中是否有进程在报错之前先退出，如果有，则需排查该进程先退出的原因。

3. 检查输入/输出内存大小是否正确，以及内存或通信域是否提前释放。

6.12.13 EI0013 Execution_Error_ROCE_CQE

错误信息

报错格式如下，占位符%s的含义依次为本端Server ID、Device ID、Device IP以及对端Server ID、Device ID、Device IP：

```
An error CQE occurred during operator execution. Local information: server %s, device ID %s, device IP %s.
Peer information: server %s, device ID %s, device IP %s.
```

报错示例如下：

```
An error CQE occurred during operator execution. Local information: server 10.78.106.107, device ID 0,
device IP 192.168.200.100. Peer information: server 10.78.106.111, device ID 0, device IP 192.168.200.101.
```

可能原因

1. 两个Device之间存在网络问题，如网口异常闪断。

2. 对端进程提前异常退出，导致本端收不到对端的回复。

解决方法

1. 请检查两端之间的网络设备是否有异常。

2. 请检查对端进程是否先退出，如果有，则需排查该进程先退出的原因。

6.12.14 EI0014 Config_Error_Ranktable

错误信息

报错格式如下，占位符%s的含义依次为取值、配置项、报错原因：

Value %s for ranktable variable %s is invalid. Expected value: %s.

报错示例如下：

Value [192.168.200.1000] for ranktable variable [IP] is invalid. Expected value: is a valid IP address.

可能原因

无法验证ranktable文件的内容，可能是由于文件内容与实际设备信息不一致所致。

解决方法

请尝试使用ranktable文件中有效的集群配置。确保该配置与运行环境相匹配。

6.12.15 EI0015 Communication_Error_Ranktable_Detect

错误信息

报错格式如下，占位符%s表示报错原因：

Failed to collect cluster information of the communicator based on rootInfo detection. Reason: %s.

报错示例如下：

```
Failed to collect cluster information of the communicator based on rootInfo detection. Reason: No rank in
the communicator can connect to the root node within the timeout period. List of unconnected ranks: "[1,]".
```

解决方法

1. 检查通信域内是否所有rank都下发了通信域创建接口。

2. 检查所有节点与server节点的host侧网络的连通性。

3. 检查所有节点的HCCL_SOCKET_IFNAME环境变量配置是否正确。

4. 通过配置HCCL_CONNECT_TIMEOUT环境变量增加超时等待时间。

6.12.16 EI0016 Config_Error

错误信息

报错格式如下，占位符%s的含义依次为配置项值、配置项、期望值：

Value %s for config %s is invalid. Expected value: %s.

报错示例如下：

```
Value Disable for config  "tls"  is invalid. Expected value:  "All ranks are consistent. Current status: rankList
for enabled tls:[80.48.25.34/0]; rankList for disabled tls:[80.48.25.34/1,2,3,4,5,6,7]; rankList for query failure
tls:N/A." .
```

解决方法

根据报错提示检查并调整配置项的值，详细描述请参考官方网站上的文档。

6.12.17 EI0017 Config_Error_Ranktable

错误信息

报错格式如下，占位符%s表示配置项：

Config %s is missing in the ranktable file.

报错示例如下：

Config group_count is missing in the ranktable file.

解决方法

根据报错提示检查配置项，详细描述请参考官方网站上的文档。

6.12.18 EI0018 Execution_Error_UB_CQE

错误信息

报错格式如下，占位符%s的含义依次为本端Server ID、本端Device ID、本端Device IP、对端Server ID、对端Device ID、对端Device IP：

```
An error CQE occurred during operator execution. Local information: server %s, device ID %s, device IP %s.
Peer information: server %s, device ID %s, device IP %s.
```

报错示例如下：

```
An error CQE occurred during operator execution. Local information: server az0-rack0, device ID 1, device IP
0000:0000:0000:0000:0000:0000:df00:000a. Peer information: server az0-rack0, device ID 0, device IP
0000:0000:0000:0000:0000:0000:df00:001c.
```

可能原因

1. 两个设备之间的网络异常。例如，网口出现间歇性断开。

2. 对端进程提前异常退出，导致本端无法接收到对端的响应。

3. 两个设备中的任意一个设备的HBM或UB芯片处理模块发生了硬件异常。

解决方法

1. 检查两端之间的网络设备是否异常，通常原因为端口闪断导致的丢包，如果ping测试完全不通，则需要排查端口是否linkdown或者网络配置出了问题。

2. 检查对端进程是否先退出。如果是，检查进程退出的原因。

3. 通过RAS故障检查两台设备中任一设备的HBM或UB芯片处理模块是否发生硬件异常, 硬件错误请联系华为工程师处理。

6.12.19 EI0019 Communication_Error_Bind_IP_Port

错误信息

报错格式如下，占位符%s表示报错原因：

Failed to enable listening for the host network adapter socket. Reason: %s

报错示例如下：

```
Failed to enable listening for the host network adapter socket. Reason: The IP address 10.23.146.197 add
port 50001 have already been bound.
```

解决方法

1.请确认是否已经有其他进程占用此端口，若已被占用可以通过环境变量 HCCL_IF_BASE_PORT进行调整，并通过sysctl -w net.ipv4.ip_local_reserved_ports=****-****调整预留端口范围。

2.请确认是否可能存在本次业务中一个device被多次拉起业务进程的情况。

6.12.20 EI0020 Communication_Error_Bind_IP_Port

错误信息

报错格式如下，占位符%s表示报错原因：

Failed to enable listening for the NPU network adapter socket. Reason: %s

报错示例如下：

```
Failed to enable listening for the NPU network adapter socket. Reason: The IP address 192.1.3.198 add port
16666 have already been bound.
```

解决方法

请确认是否为单卡多进程场景，如果是的话请通过环境变量 HCCL_NPU_SOCKET_PORT_RANGE配置对应的端口号。

---

## 6.13 Profiling Errors

6.13 Profiling Errors

6.13.1 EK0001 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名、报错原因：

Value %s for parameter %s is invalid. Reason: %s.

报错示例如下：

Value 64 for parameter device id is invalid. Reason: The device id should be in range [0, 1)

解决方法

需按照Reason中的提示输入正确的参数值，或参考官方文档查看相关参数的使用说明。

6.13.2 EK0002 Invalid_Argument_API_Call_Sequence

错误信息

报错格式如下，占位符%s都表示接口名：

Please call the APIs in the following order: call %s first, then %s.

报错示例如下：

Please call the APIs in the following order: call aclprofInit first, then aclprofStart.

解决方法

需根据报错提示，按照正确的顺序调用接口。

6.13.3 EK0003 Config_Error

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名、报错原因：

Value %s for %s is invalid. Reason: %s.

报错示例如下：

```
Value /home/prof_path for output is invalid. Reason: The operation on directory /home/prof_path is
abnormal. [Error 13] Permission denied.
```

解决方法

需按照Reason中的提示输入正确的参数值，或参考官方文档查看相关参数的使用说明。

6.13.4 EK0004 Not_Supported_API

错误信息

报错格式如下，占位符%s表示接口名：

The current system or device does not support %s.

报错示例如下：

The current system or device does not support aclprofSetConfig.

解决方法

接口不支持。

6.13.5 EK0005 Not_Supported

错误信息

报错格式如下，占位符%s表示参数名：

Parameter %s is not supported.

报错示例如下：

Parameter aicpu2 is not supported.

解决方法

参数不支持。

6.13.6 EK0006 Invalid_Argument_Null_Pointer

错误信息

报错格式如下，占位符%s的含义依次为接口、参数名：

%s failed because parameter %s cannot be a null pointer.

报错示例如下：

aclprofDestroyConfig failed because parameter profilerConfig cannot be a null pointer.

解决方法

参数值为空指针，需根据错误提示修改相应参数的值。

6.13.7 EK0007 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为错误模式、正确模式：

Failed to start Profiling in %s mode because it is already in %s mode.

报错示例如下：

Failed to start Profiling in subscribe mode because it is already in aclapi mode.

可能原因

不可同时开启两种及以上性能数据采集方式。举例说明：使用msprof命令行方式启动 Profiling时，app中不能通过acl接口启动Profiiling数据采集。

解决方法

按要求修改Profiling启动方式。

6.13.8 EK0201 Resource_Error_Insufficient_Host_Memory

错误信息

报错格式如下，占位符%s表示内存大小：

Failed to allocate %s host memory for Profiling.

报错示例如下：

Failed to allocate 100M host memory for Profiling.

可能原因

Host内存不足导致内存申请失败。

解决方法

需停止不必要的进程，并确保有足够的内存可用。

6.13.9 EK0202 Resource_Error_Insufficient_Host_Memory

错误信息

报错格式如下，占位符%s表示申请内存的模块：

Failed to allocate host memory by %s.

报错示例如下：

Failed to allocate host memory by std::make_shared.

可能原因

Host内存不足导致内存申请失败。

解决方法

需停止不必要的进程，并确保有足够的内存可用。

6.13.10 EK0203 Resource_Error

错误信息

报错格式如下，占位符%s表示报错原因：

Failed to create host thread for Profiling. Reason: %s.

报错示例如下：

Failed to create host thread for Profiling. Reason: 11 returned when the pthread_create API is called.

可能原因

系统线程资源不足，无法创建新线程。

解决方法

需停止不必要的进程，并确保有足够的内存可用。

6.13.11 EK0204 Resource_Error

错误信息

报错格式如下，占位符%s表示报错原因：

Insufficient disk space. Reason: %s.

报错示例如下：

Insufficient disk space. Reason: The remaining disk space of the system is 19MB, which is less than 20MB.

解决方法

Profiling落盘需求至少20MB的存储空间，请删除多余文件或更换落盘路径。

6.13.12 EK9999 System_Terminated

错误信息

An unknown error occurred. Please check the log.

解决方法

内部错误，请根据日志进一步定位问题，或联系华为工程师。

---

## 6.14 Driver Errors

6.14 Driver Errors

6.14.1 EL0001 Device_Absent/Abnormal

错误信息

报错格式如下：

Device not found or invalid.

可能原因

设备不存在或异常。

解决方法

检查日志中的报错信息。

6.14.2 EL0002 Invalid_Device_ID

错误信息

报错格式如下：

The device ID is invalid.

解决方法

根据报错提示调整device ID。

6.14.3 EL0003 Invalid_Argument

错误信息

报错格式如下：

The argument is invalid.

解决方法

请使用有效参数重试。

6.14.4 EL0004 Memory_Allocation_Failure

错误信息

报错格式如下，占位符%s都表示模块名：

Failed to allocate memory requested by %s module.

报错示例如下：

Failed to allocate memory requested by RUNTIME module.

可能原因

内存不足。

解决方法

关闭未使用的应用程序。

6.14.5 EL0005 Resource_Busy

错误信息

报错格式如下：

The resources are busy.

可能原因

1. 资源已被占用。

2. 设备正在重启中。

3. 软件尚未就绪。

解决方法

1. 关闭未使用的应用程序。

2. 稍等片刻，再试一次。

6.14.6 EL0006 Insufficient_Resources

错误信息

报错格式如下：

The resources are insufficient.

解决方法

关闭未使用的应用程序。

6.14.7 EL0007 No_Permission

错误信息

报错格式如下：

You have no permission.

可能原因

1. 资源已被占用。

2. 权限不足。

解决方法

1. 关闭未使用的应用程序。

2. 检查您是否具有所需的权限。

6.14.8 EL0008 Insufficient_Event_Resources

错误信息

报错格式如下：

The event resources are insufficient.

解决方法

关闭未使用的应用程序。

6.14.9 EL0009 Insufficient_Stream_Resources

错误信息

报错格式如下：

The stream resources are insufficient.

解决方法

关闭未使用的应用程序。

6.14.10 EL0010 Insufficient_Notify_Resources

错误信息

报错格式如下：

The Notify resources are insufficient.

解决方法

关闭未使用的应用程序。

6.14.11 EL0011 Insufficient_Model_Resources

Symptom

报错格式如下：

The model resources are insufficient.

解决方法

关闭未使用的应用程序。

6.14.12 EL0012 Full_Service_Queue

错误信息

报错格式如下：

The service queue is full.

可能原因

由于服务繁忙，可用资源不足。

解决方法

减少服务负载。

6.14.13 EL0013 Insufficient_CDQM_Resources

错误信息

报错格式如下：

The CDQM resources are insufficient.

可能原因

由于服务繁忙，可用资源不足。

解决方法

减少服务负载。

6.14.14 EL0014 Operation_Unsupported

错误信息

报错格式如下：

The operation is unsupported.

解决方法

该操作不支持，请更换其他的操作。

6.14.15 EL0015 Invalid_Device_Access

错误信息

报错格式如下：

The device access is invalid.

可能原因

1. 该设备已绑定至其他容器。

2. 您对该设备无权限。

解决方法

1. 检查您的配置。

2. 检查是否存在残留的容器进程。

6.14.16 EL0016 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为接口名、参数值、参数名、报错原因：

%s failed. Value %s for parameter %s is invalid. Reason: %s.

报错示例如下：

```
MemMap failed. Value 10 for parameter cmd is invalid. Reason: The input address does not meet the 4 KB
alignment requirement.
```

解决方法

检查接口的输入参数范围。

6.14.17 EL0017 Invalid_Argument_Null_Pointer

错误信息

报错格式如下，占位符%s的含义依次为接口名、参数名：

%s failed because %s cannot be a null pointer.

报错示例如下：

halEschedQueryInfo failed because inPut cannot be a null pointer.

解决方法

请使用正确的指针参数再次尝试。

6.14.18 EL0018 Resource_Error_Insufficient_Host_Memory

错误信息

报错格式如下，占位符%s的含义依次为内存大小、模块名称：

Failed to allocate %s host memory requested by the %s module.

报错示例如下：

Failed to allocate 1024 bytes host memory requested by DRV(hdc) module.

可能原因

由于Host内存不足导致内存分配失败。

解决方法

确保所需内存可用，采取措施（如停止不必要的进程）以释放内存。

6.14.19 EL0019 Resource_Error_Insufficient_Device_Memory

错误信息

报错格式如下，占位符%s的含义依次为内存大小、模块名称：

Failed to allocate %s device memory requested by the %s module.

报错示例如下：

Failed to allocate 1024 bytes device memory requested by DRV(hdc) module.

可能原因

由于Device内存不足导致内存分配失败。

解决方法

确保所需内存可用，采取措施（如停止不必要的进程）以释放内存。

6.14.20 EL0020 Resource_Busy

错误信息

报错格式如下，占位符%s表示Device ID：

Device %s is occupied by multiple containers.

报错示例如下：

Device 0 is occupied by multiple containers.

解决方法

1. 检查设备是否被多容器共享。

2. 如果需要多容器共享，通过npu-smi set -t device-share -i id -c chip_id -d value 开启单机多容器功能。

6.14.21 EL0021 Not_Supported

错误信息

报错格式如下，占位符%s的含义依次为接口名、报错原因：

The %s operation is not supported. Reason: %s.

报错示例如下：

```
The halGetPairPhyDevicesInfo operation is not supported. Reason: This API cannot be called in the split-
scenario.
```

解决方法

根据报错提示调整代码。

6.14.22 EL0022 Resource_Error_Insufficient_SQCQ

错误信息

报错格式如下，占位符%s表示最大值：

The number of SQ and CQ resources exceeds the upper limit. The maximum number of resources is %s.

报错示例如下：

The number of SQ and CQ resources exceeds the upper limit. The maximum number of resources is 256.

解决方法

检查SQ和CQ申请和释放情况，不要超过资源上限。

---

## 6.15 Queue Schedule Errors

6.15 Queue Schedule Errors

6.15.1 EM9001 Inner_Error_Group_Attach_Failed

错误信息

Failed to attach the queue_schedule process to the shared memory group.

可能原因

队列调度进程没有被加入共享内存组。

解决方法

获取Host侧和Device侧日志后，并通过https://www.hiascend.com/support联系技术支持。

6.15.2 EM9002 Inner_Error_Queue_Scheduler_Init_Failed

错误信息

Failed to initialize the queue_schedule process.

可能原因

队列调度进程内部处理异常。

解决方法

获取Host侧和Device侧日志后，通过https://www.hiascend.com/support联系技术支持。

---

## 6.16 DVPP Errors

6.16 DVPP Errors

6.16.1 EN0001 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名、报错原因：

%s failed, value %s for parameter %s is invalid. Reason: %s.

报错示例1如下：

```
VdecWrapperHdc::hi_mpi_vdec_send_stream failed, Value -2 for parameter milli_sec is invalid. Reason:
milli_sec must only be -1, 0 or positive number.
```

报错示例2如下：

```
SysManager::hi_mpi_dvpp_malloc failed, Value -1 for parameter size is invalid. Reason: size must be greater
than 0.
```

解决方法

参数值错误，需按照Reason中的提示输入正确的参数值。

6.16.2 EN0002 Invalid_Argument

错误信息

报错格式如下，占位符%s表示接口名：

```
Some argument are invalid. For details, See the description of API %s in the API Reference, the slog of
device will display detailed errors.
```

报错示例如下：

```
Some argument are invalid. For details, See the description of API hi_mpi_sys_init in the API Reference, the
slog of device will display detailed errors.
```

解决方法

参数错误，请根据API参考检查接口的参数，或通过日志获取更多的错误信息。

6.16.3 EN0003 Invalid_Argument_Null_Pointer

错误信息

报错格式如下，占位符%s表示参数名：

%s failed because %s cannot be a NULL pointer.

报错示例如下：

hi_mpi_vpc_crop_resize failed because source_pic cannot be a NULL pointer

解决方法

参数值为空，请使用正确的参数值重试。

6.16.4 EN0004 Not_Supported

错误信息

报错格式如下，占位符%s表示报错原因：

The operation is not supported. Reason: %s.

报错示例1如下：

The operation is not supported. Reason: The interface hi_mpi_vdec_send_stream is not supported.

报错示例2如下：

The operation is not supported. Reason: type:5 is not supported.

解决方法

接口或参数值不支持。

6.16.5 EN0005 Invalid_Argument_Channel_ID

错误信息

报错格式如下，占位符%s的含义依次为通道ID、报错原因：

An error occurred on channel resource %s. Reason: %s.

报错示例1如下：

An error occurred on channel resource 0. Reason: dev[0] all channels are being used.

报错示例2如下：

An error occurred on channel resource 0. Reason: input stream addr invalid or too large len.

解决方法

检查输入通道ID或已创建通道的数量。

6.16.6 EN0006 Invalid_Argument_Memory_Address

错误信息

The passed memory address is incorrect.

解决方法

使用hi_mpi_dvpp_malloc接口分配内存。

6.16.7 EN0007 Execution_Error_DVPP_Operator_Timeout

错误信息

报错格式如下，占位符%s的含义依次为操作任务名、报错原因：

%s times out. Reason: %s.

报错示例如下：

GetResult times out. Reason: the configured timeout might be too short.

可能原因

1. 输入超时时间设置不当。

2. 缓冲区已满。

3. 发生内部错误。

解决方法

需设置为合理的超时时间，尝试复跑业务。

6.16.8 EN0008 Not_Supported_File_Type

错误信息

报错格式如下，占位符%s表示报错原因：

The input JPEG picture is not supported. Reason: %s.

报错示例如下：

```
The input JPEG picture is not supported. Reason: Arithmetic codes are not supported. Only Huffman codes
are supported.
```

解决方法

需按照Reason中的提示提供正确的文件。

6.16.9 EN0009 Not_Supported_File_Type

错误信息

报错格式如下，占位符%s表示报错原因：

The input PNG picture is not supported. Reason: %s.

报错示例如下：

```
The input PNG picture is not supported. Reason: The input file is not a PNG file. Signature header check
failed.
```

解决方法

需按照Reason中的提示提供正确的文件。

6.16.10 EN0010 Resource_Error_Insufficient_Host_Memory

错误信息

报错格式如下，占位符%s表示内存大小：

Failed to allocate %s host memory for DVPP.

报错示例如下：

Failed to allocate 128 bytes host memory for DVPP.

可能原因

Host内存不足。

解决方法

停止不必要的进程，确保有足够的可用内存。

6.16.11 EN0011 Resource_Error_Insufficient_Host_Memory

错误信息

报错格式如下：

Failed to allocate host memory by std::make_shared.

可能原因

Host内存不足。

解决方法

停止不必要的进程，确保有足够的可用内存。

6.16.12 EN0012 Resource_Error_Insufficient_Device_Memory

错误信息

报错格式如下，占位符%s表示内存大小：

Failed to allocate %s device memory for DVPP.

报错示例如下：

Failed to allocate 128 bytes device memory for DVPP.

可能原因

Device内存不足。

解决方法

停止不必要的进程，确保有足够的可用内存。

6.16.13 EN0013 Resource_Error_Busy

错误信息

报错格式如下，占位符%s表示报错原因：

The channel resources are busy. Reason: %s.

报错示例如下：

The channel resources are busy. Reason: Channel 0 of device 0 has been created.

解决方法

需按照Reason中的提示调整参数值或代码逻辑。

6.16.14 EN0014 Resource_Error_Insufficient_Channel

错误信息

报错格式如下，占位符%s表示最大通道数量：

The channel resources are insufficient. The maximum number of channels is %s.

报错示例如下：

The channel resources are insufficient. The maximum number of channels is 256.

解决方法

及时释放无需使用的通道资源。

6.16.15 EN0015 Resource_Error

错误信息

报错格式如下，占位符%s分别表示功能模块、接口：

The %s has not been initialized. Call %s to initialize the resource first.

报错示例如下：

The vpc resource has not been initialized. Call hi_mpi_sys_init to initialize the resource first.

解决方法

请按照报错提示调整代码逻辑。

6.16.16 EN0016 File_Operation_Error_Open

错误信息

报错格式如下，占位符%s分别表示文件名、报错原因：

Failed to open file %s. Reason: %s.

报错示例如下：

Failed to open file libmpi_dvpp_adapter.so. Reason: libmpi_dvpp_adapter.so: No such file or directory.

可能原因

1. 文件不存在。

2. 文件权限不足。

3. 包安装错误。

解决方法

1. 需配置正确的文件路径。

2. 需确保文件有可访问的权限。

3. 需重新安装软件包。

6.16.17 EN0017 Invalid_Argument_API_Call_Sequence

错误信息

报错格式如下，占位符%s都表示接口名：

Call the following APIs in order: %s and %s.

报错示例如下：

Call the following APIs in order: hi_mpi_vdec_start_recv_stream and hi_mpi_vdec_send_stream.

解决方法

接口调用顺序错误，需按照报错提示调整代码逻辑。

---

## 6.17 AMCT Errors

6.17 AMCT Errors

6.17.1 EO0001 Config_Error

错误信息

报错格式如下，占位符%s的含义依次为配置项值、配置项、配置文件、期望值：

Value %s for configuration item %s in configuration file %s is invalid. Expected value: %s

报错示例如下：

```
Value in:z,16 for configuration item input_shape in configuration file compression_optimize_conf is invalid.
Expected value: The entered shape must be a number.
```

解决方法

根据报错提示检查并调整配置项的值，详细描述请参考官方网站上的文档。

6.17.2 EO0002 Invalid_Argument

错误信息

报错格式如下，占位符%s表示报错原因：

Invalid quantization configuration. Reason: %s

报错示例如下：

Invalid quantization configuration. Reason: The input parameters do not include parameter INPUT_FORMAT.

解决方法

根据报错提示检查并调整配置项的值，详细描述请参考官方网站上的文档。

6.17.3 EO0003 Invalid_Model

错误信息

报错格式如下，占位符%s表示报错原因：

Invalid model. Reason: %s

报错示例如下：

Invalid model. Reason: No layer needs to be quantized in the graph in your configuration.

解决方法

根据报错提示检查并调整，详细描述请参考官方网站上的文档。

6.17.4 EO0004 Config_Error

错误信息

报错格式如下，占位符%s的含义依次为配置项、配置文件、报错原因：

The content of configuration item %s in configuration file %s is invalid. Reason: %s

报错示例如下：

```
The content of configuration item devid in configuration file compression_optimize_conf is invalid. Reason:
Configuration item devid is not supported.
```

解决方法

根据报错提示检查并调整配置项的值，详细描述请参考官方网站上的文档。

6.17.5 EO0005 Config_Error

错误信息

报错格式如下，占位符%s的含义依次为配置文件、报错原因：

The content of configuration file %s abnormal. Reason: %s

报错示例如下：

```
The content of configuration file CONFIG_FILE abnormal. Reason: The configuration file does not start with
{ or end with }.
```

解决方法

根据报错提示检查并调整，详细描述请参考官方网站上的文档。

6.17.6 EO0006 Config_Error

错误信息

报错格式如下，占位符%s的含义依次为配置项值、配置项、配置文件、报错原因：

Value %s for configuration item %s in configuration file %s is invalid. Reason: %s

报错示例如下：

```
Value [invalid_layers1, invalid_layers2] for configuration item skip_fusion_layers in configuration file
CONFIG_FILE is invalid. Reason: The layer in [invalid_layers1, invalid_layers2] does not exist in the graph.
```

解决方法

根据报错提示检查并调整配置项的值，详细描述请参考官方网站上的文档。

6.17.7 EO9999 Inner_Error

错误信息

An unknown error occurred. Check logs.

解决方法

请根据日志进一步定位问题。

---

## 6.18 DUMP Errors

6.18 DUMP Errors

6.18.1 EP0001 Config_Error

错误信息

报错格式如下，占位符%s的含义依次为配置项、配置文件、报错原因：

The content of configuration item %s in configuration file %s is invalid. Reason: %s.

报错示例如下：

```
The content of configuration item dump_path in configuration file acl.json is invalid. Reason: The
configuration item is not found.
```

解决方法

需按照Reason中的提示检查并修改配置。

6.18.2 EP0002 Config_Error

错误信息

报错格式如下，占位符%s的含义依次为取值、配置项、文件名、期望值：

Value %s for configuration item %s in configuration file %s is invalid. Expected value: %s.

报错示例如下：

```
Value abc for configuration item dump_op_switch in configuration file acl.json is invalid. Expected value: on/
off.
```

解决方法

需按照报错提示检查并修改配置项的取值。

6.18.3 EP0003 Config_Error

错误信息

报错格式如下，占位符%s的含义依次为取值、配置项、文件名、报错原因：

Value %s for configuration item %s in configuration file %s is invalid. Reason: %s.

报错示例如下：

```
Value /npu/abc for configuration item dump_path in configuration file acl.json is invalid. Reason: The value
is a path without read and write permissions.
```

解决方法

需按照Reason中的提示检查并修改配置。

6.18.4 EP0004 File_Operation_Error_Parse

错误信息

报错格式如下，占位符%s的含义依次为文件名、报错原因：

Failed to parse file %s. Reason: %s.

报错示例如下：

```
Failed to parse file /home/test_dump/acl.json. Reason: [json.exception.type_error.302] type must be array,
but is string.
```

解决方法

需按照Reason中的提示检查并修改。

6.18.5 EP0005 Config_Error

错误信息

报错格式如下，占位符%s的含义依次为文件名、报错原因：

Conflict of configuration items in configuration file %s. Reason: %s.

报错示例如下：

```
Conflict of configuration items in configuration file /home/acl.json. Reason: Configuration items
dump_scene and dump_stats cannot be both configured.
```

解决方法

需按照Reason中的提示检查并修改。

6.18.6 EP0006 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为接口名、参数名、报错原因：

%s failed. Value %s for parameter %s is invalid. Reason: %s.

报错示例如下：

```
aclopStartDumpArgs failed. Value /output for parameter path is invalid. Reason: The parameter is a path
and the path fails to be created. Error: No such file or directory.
```

解决方法

需按照Reason中的提示检查并修改。

6.18.7 EP0007 Invalid_Argument_Null_Pointer

错误信息

报错格式如下，占位符%s分别表示接口名、参数名：

%s failed because %s cannot be a NULL pointer.

报错示例如下：

acldumpRegCallback failed because messageCallback cannot be a NULL pointer.

解决方法

需按照Reason中的提示检查并修改。

6.18.8 EP0008 Invalid_Argument_API_Call_Sequence

错误信息

报错格式如下，占位符%s的含义依次为接口名、报错原因：

%s failed. Reason: %s.

报错示例如下：

aclmdlInitDump failed. Reason: aclInit must be executed before aclmdlInitDump is called.

解决方法

需按照Reason中的提示检查并修改。

---

## 6.19 Operator Errors

6.19 Operator Errors

6.19.1 EZ0001 Invalid_Input_Shape

错误信息

报错格式如下，占位符%s的含义依次为序号、算子名或接口名、shape错误值、shape 正确值：

The %sth input of %s has incorrect shape [%s]. It should be [%s].

报错示例如下：

The 0th input of MatMulV2 has incorrect shape [2,128,256]. It should be [M, K].

解决方法

检查输入tensor的shape是否正确。

6.19.2 EZ0002 Invalid_Attr

错误信息

报错格式如下，占位符%s的含义依次为属性名、算子名或接口名、属性错误值、属性正确值：

Attribute %s of %s has incorrect value %s. It should be %s.

报错示例如下：

Attribute dim of KthValue has incorrect value 5. It should be [-3, 2].

解决方法

检查算子的属性是否正确。

6.19.3 EZ0003 Invalid_Attr_Size

错误信息

报错格式如下，占位符%s的含义依次为属性名、算子名或接口名、大小错误值、大小正确值：

Attribute %s of %s has incorrect size %s. It should be %s.

报错示例如下：

Attribute strides of ExtendConvTranspose has incorrect size 2. It should be 3.

解决方法

检查算子的属性是否正确。

6.19.4 EZ0004 Invalid_Input

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名：

Parameter %s of %s is required, but it is empty.

报错示例如下：

Parameter input of Cumsum is required, but it is empty.

解决方法

检查算子必选参数是否设置正确。

6.19.5 EZ0005 Invalid_Input_ShapeSize

错误信息

报错格式如下，占位符%s的含义依次为序号、算子名或接口名、shape大小错误值、 shape大小正确值：

The %sth input of %s has incorrect shape size %s. It should be %s.

报错示例如下：

The 1th input of Conv2D has incorrect shape size 3. It should be 4.

解决方法

检查输入tensor的shape是否正确。

6.19.6 EZ0006 Invalid_Input_Format

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、format错误值、 format正确值：

Input parameter %s of %s has incorrect format %s. It should be %s.

报错示例如下：

Input parameter x of BatchNorm has incorrect format NHWC. It should be NCHW.

解决方法

请按照报错提示修改参数值。

6.19.7 EZ0007 Invalid_Input_Dtype

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、数据类型错误值、 数据类型正确值：

Input parameter %s of %s has incorrect dtype %s. It should be %s.

报错示例如下：

Input parameter sink of aclnnFlashAttentionScore has incorrect dtype INT32. It should be FLOAT.

解决方法

请按照报错提示修改参数值。

6.19.8 EZ0008 Invalid_Argument_Tensor_Shape

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、shape错误值、 shape正确值：

Parameter %s of %s has incorrect shape [%s]. It should be [%s].

报错示例如下：

Parameter y of Ger has incorrect shape [128]. It should be [32,64].

解决方法

检查输入或输出tensor的shape是否正确。

6.19.9 EZ0009 Invalid_Argument_Tensor_Shape

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、shape错误值、报错原因：

Parameter %s of %s has incorrect shape [%s]. Reason: %s.

报错示例如下：

```
Parameter indices 0th tensor of DynamicStitch has incorrect shape [2,-1,128]. Reason: The input indices's
tensor has negative dimension.
```

解决方法

根据报错原因检查输入或输出tensor的shape是否正确。

6.19.10 EZ0010 Invalid_Argument_Tensor_Shape

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、shape错误值、报错原因：

Parameters %s of %s have incorrect shapes %s. Reason: %s.

报错示例如下：

```
Parameters indices 0th tensor and x 0th tensor of DynamicStitch have incorrect shapes [2,3] and [4,5,6].
Reason: The shape of indices's tensor should match the shape formed by the first 2 axes of x's
corresponding tensor.
```

解决方法

根据报错原因检查输入或输出tensor的shape是否满足要求。

6.19.11 EZ0011 Invalid_Argument_Tensor_Shape_Dim

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、shape dim错误值、shape dim正确值：

Parameter %s of %s has incorrect shape dim %s. It should be %s.

报错示例1如下：

Parameter array of Bincount has incorrect shape dim 2D. It should be 1D.

报错示例2如下：

Parameter x of SoftmaxV2 has incorrect shape dim 5D. It should be less than or equal to 4.

解决方法

检查输入或输出tensor的shape dim是否正确。

6.19.12 EZ0012 Invalid_Argument_Tensor_Shape_Dim

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、shape dim错误值、报错原因：

Parameter %s of %s has incorrect shape dim %s. Reason: %s.

报错示例如下：

```
Parameter query of ApplyRotaryPosEmb has incorrect shape dim 3D. Reason: The shape dims of input query
must be 4 when the attr layout is 1 (BSND).
```

解决方法

根据报错原因检查输入或输出tensor的shape dim是否正确。

6.19.13 EZ0013 Invalid_Argument_Tensor_Shape_Dim

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、shape dim错误值、报错原因：

Parameters %s of %s have incorrect shape dims %s. Reason: %s.

报错示例如下：

```
Parameters dy, cos and sin of RotaryPositionEmbeddingGrad have incorrect shape dims 3, 4 and 4. Reason:
The numbers of dimensions of input dy, cos and sin should all be 3D or 4D.
```

解决方法

根据报错原因检查输入或输出tensor的shape维度值是否满足要求。

6.19.14 EZ0014 Invalid_Argument_Tensor_Shape_Size

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、shape大小错误值、shape大小正确值：

Parameter %s of %s has incorrect shape size %s. It should be %s.

报错示例如下：

Parameter group_index of SwigluMxQuantWithDualAxis has incorrect shape size 0. It should be > 0.

解决方法

检查输入或输出tensor的shape大小是否正确。

6.19.15 EZ0015 Invalid_Argument_Tensor_Shape_Size

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、shape大小错误值、报错原因：

Parameter %s of %s has incorrect shape size %s. Reason: %s.

报错示例如下：

```
Parameter y of ResizeLinear has incorrect shape size [144,144,1]. Reason: The linear-dimension of output y
must be equal to value (256) of input parameter size.
```

解决方法

根据报错原因检查输入或输出tensor的shape大小是否满足条件。

6.19.16 EZ0016 Invalid_Argument_Tensor_Shape_Size

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、shape大小错误值、报错原因：

Parameters %s of %s have incorrect shape sizes %s. Reason: %s.

报错示例1如下：

```
Parameters x and y of SwigluMxQuantWithDualAxis have incorrect shape sizes 1024 and 0. Reason: The
shape size of x must be equal to the shape size of y.
```

报错示例2如下：

```
Parameters query, key, cos and sin of operator ApplyRotaryPosEmb have incorrect shape sizes 0, 0, 0 and 0.
Reason: All inputs must be non-empty tensors.
```

解决方法

根据报错原因检查输入或输出tensor的shape大小是否满足条件。

6.19.17 EZ0017 Invalid_Argument_Tensor_Format

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、format错误值、 format正确值：

Parameter %s of %s has incorrect format %s. It should be %s.

报错示例如下：

Parameter x of ResizeBilinearV2 has incorrect format ND. It should be NCHW or NHWC.

解决方法

检查输入或输出tensor的format是否正确。

6.19.18 EZ0018 Invalid_Argument_Tensor_Format

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、format错误值、报错原因：

Parameters %s of %s have incorrect formats %s. Reason: %s.

报错示例如下：

```
Parameters x and y of OperatorName have incorrect formats ND and NCHW. Reason: The formats of all
inputs must match.
```

解决方法

根据报错原因检查输入或输出tensor的format是否满足条件。

6.19.19 EZ0019 Invalid_Argument_Tensor_Dtype

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、数据类型错误值、 数据类型正确性：

Parameter %s of %s has incorrect dtype %s. It should be %s.

报错示例如下：

Parameter softmax of SoftmaxGrad has incorrect dtype INT32. It should be FLOAT, FLOAT16 or BF16.

解决方法

检查输入或输出tensor的数据类型是否正确。

6.19.20 EZ0020 Invalid_Argument_Tensor_Dtype

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、数据类型错误值、 报错原因：

Parameter %s of %s has incorrect dtype %s. Reason: %s.

报错示例如下：

```
Parameter k_cache of KvRmsNormRopeCache has incorrect dtype FLOAT16. Reason: The dtype of input
k_cache should be INT8, HIFLOAT8, FLOAT8_E4M3FN or FLOAT8_E5M2, or the same as the dtype of input
kv.
```

解决方法

根据报错原因检查输入或输出tensor的数据类型是否满足条件。

6.19.21 EZ0021 Invalid_Argument_Tensor_Dtype

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、数据类型错误值、 报错原因：

Parameters %s of %s have incorrect dtypes %s. Reason: %s.

报错示例如下：

```
Parameters cos and dy of RotaryPositionEmbeddingGrad have incorrect dtypes FLOAT16 and FLOAT32.
Reason: The dtypes of input cos and input dy should be the same.
```

解决方法

根据报错原因检查输入或输出tensor的数据类型是否满足条件。

6.19.22 EZ0022 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、tensor数量错误值、tensor数量正确值：

Parameter %s of %s has invalid tensor num %ld. It should be %s.

报错示例如下：

Parameter instance of Foreach has invalid tensor num 1000. It should be within the range [1, 950].

解决方法

检查输入或输出tensor的数量是否满足条件。

6.19.23 EZ0023 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、tensor数量错误值、报错原因：

Parameters %s of %s have invalid tensor nums %s. Reason: %s.

报错示例如下：

```
Parameters lse and go of AttentionUpdate have invalid tensor nums 4 and 4. Reason: The number of
tensors in input lse and go should be twice the attr sp, where sp is 2.
```

解决方法

根据报错原因检查输入或输出tensor的数量是否满足条件。

6.19.24 EZ0024 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、错误值、正确值：

Parameter %s of %s has incorrect value %s. It should be %s.

报错示例1如下：

Parameter update_type of AttentionUpdate has incorrect value 2. It should be 0 or 1.

报错示例2如下：

Parameter sp of operator AttentionUpdate has incorrect value 17. It should be in range of [1, 16].

解决方法

检查参数值是否正确。

6.19.25 EZ0025 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、列表大小错误值、 列表大小正确值：

Parameter %s of %s has invalid list size %s. It should be %s.

报错示例如下：

Parameter axes of SoftmaxV2 has incorrect element nums 2. It should be 1.

解决方法

检查参数列表大小是否正确。

6.19.26 EZ0026 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、错误值、报错原因：

Parameter %s of %s has incorrect value %s. Reason: %s.

报错示例如下：

```
Parameter output_size of UpsampleNearest3D has incorrect value (2147483648, 512, 512). Reason: Each
value of output_size must be less than or equal to INT32_MAX.
```

解决方法

根据报错原因检查参数值是否正确。

6.19.27 EZ0027 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、错误值、报错原因：

Parameters %s of %s have incorrect values %s. Reason: %s.

报错示例如下：

```
Parameters align_corners and half_pixel_centers of ResizeNearestNeighborV2Grad have incorrect values
true and true. Reason: The values of attributes align_corners and half_pixel_centers cannot be true at the
same time.
```

解决方法

根据报错原因检查参数值是否满足条件。

6.19.28 EZ0028 Invalid_Argument_Tensor_Stride

错误信息

报错格式如下，占位符%s的含义依次为输入参数名、算子名或接口名、stride错误值、stride正确值：

Parameter %s of %s has incorrect stride %s, it should be %s.

报错示例如下：

Parameter x of Conv2dv2 has incorrect stride [1, 2, 3, 4], it should be [1, 1, 1, 1].

解决方法

检查输入/输出tensor的stride是否正确。

6.19.29 EZ0029 File_Operation_Error_Invalid_Path

错误信息

报错格式如下，占位符%s的含义依次为文件路径、报错原因：

Input path %s is invalid. Reason: %s.

报错示例如下：

Input path ../aipp_ut_test_11.cfg is invalid. Reason: The file path contains invalid character '..'.

解决方法

请使用有效的路径重试。

6.19.30 EZ0030 File_Operation_Error_Open

错误信息

报错格式如下，占位符%s的含义依次为文件路径、报错原因：

Failed to open file %s. Reason: %s.

报错示例如下：

```
Failed to open file /home/ops-cv/build/tests/ut/op_host/aipp_ut_test_NA.cfg. Reason: [Errno 2] No such file
or directory.
```

解决方法

1. 正确配置文件路径。

2. 正确配置文件权限。

3. 重新安装软件包。

6.19.31 EZ0031 File_Operation_Error_Parse

错误信息

报错格式如下，占位符%s的含义依次为文件路径、报错原因：

Failed to parse file %s. Reason: %s.

报错示例如下：

```
Failed to parse file /home/ops-cv/build/tests/ut/op_host/aipp_ut_test_26.cfg. Reason: The AIPP operator
configuration file does not contain configuration item aipp_mode.
```

解决方法

参考用户指南中的规格修改配置文件。

6.19.32 EZ0032 Config_Error

错误信息

报错格式如下，占位符%s的含义依次为配置值、配置项、配置文件、正确值：

Value %s of configuration item %s in configuration file %s is invalid, it should be %s.

报错示例如下：

```
Value NA of configuration item aipp_mode in configuration file /home/ops-cv/build/tests/ut/op_host/
aipp_ut_test_27.cfg is invalid, it should be static or dynamic.
```

解决方法

参考用户指南中的规格修改配置文件。

6.19.33 EZ0033 Config_Error

错误信息

报错格式如下，占位符%s的含义依次为配置值、配置项、配置文件、报错原因：

Value %s of configuration item %s in configuration file %s is invalid. Reason: %s.

报错示例如下：

```
Value true of configuration item ax_swap_switch in configuration file /home/ops-cv/build/tests/ut/op_host/
aipp_ut_test_05.cfg is invalid. Reason: If the format of the input images is not XRGB888_U8, the value of
this configuration item must be 'false'.
```

解决方法

参考用户指南中的规格修改配置文件。

6.19.34 EZ0034 Config_Error

错误信息

报错格式如下，占位符%s的含义依次为配置值、配置项、配置文件、报错原因：

Values %s of configuration items %s in configuration file %s are invalid. Reason: %s.

报错示例如下：

```
Values 256, 221 of configuration items src_image_size_h, src_image_size_w in configuration file /home/ops-
cv/build/tests/ut/op_host/aipp_ut_test_28.cfg are invalid. Reason: When input_format is YUV420SP_U8,
src_image_size_h and src_image_size_w must be even numbers.
```

解决方法

参考用户指南中的规格修改配置文件。

6.19.35 EZ0035 Invalid_Argument_Tensor_Format

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、错误format、报错原因：

Parameter %s of %s has incorrect format %s. Reason: %s.

报错示例如下：

```
Parameter filter of aclnnConvolutionGetWorkspaceSize has incorrect format FRACTAL_Z_C04. Reason: The
value of this parameter can be FRACTAL_Z_C04 only when the SoC version is Ascend950.
```

解决方法

检查输入/输出tensor的format是否符合要求。

6.19.36 EZ0036 Invalid_Argument_Graph

错误信息

报错格式如下，占位符%s的含义依次为节点名、报错原因：

The input graph contains an invalid node %s. Reason: %s.

报错示例如下：

```
The input graph contains an invalid node bias_1. Reason: In the fusion pass
Conv2DPostCubeToExtendConv2DFusionPass, the output node connected to this node can only be of the
following types: AscendDequant, AscendRequant.
```

解决方法

1. 有关dump图的详细信息，请参阅官方文档。

2. 请确认并修改输入图结构。

6.19.37 EZ0037 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、报错原因：

Parameter %s of %s is invalid. Reason: %s.

报错示例如下：

```
Parameter blockTable of IncreFlashAttention is invalid. Reason: blockTable must be empty when D of query
and key is not equal to D of value.
```

解决方法

检查输入/输出tensor是否符合要求。

6.19.38 EZ0038 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数名、算子名或接口名、错误元素数量、报错原因：

Parameter %s of %s has incorrect element nums %s. Reason: %s.

报错示例如下：

```
Parameter actualSequenceLengthKV of FusedInferAttentionScore has incorrect element nums 0. Reason:
When layout is TND, actualSequenceLengthKV must be input and contain one or more elements.
```

解决方法

检查列表大小是否正确。

---

## 6.20 Nnopbase Errors

6.20 Nnopbase Errors

6.20.1 EZ1001 AclNN_Parameter_Error

错误信息

报错格式如下，占位符%s表示报错信息：

%s

报错示例如下：

Parameter validation failed. Please check the log.

解决方法

检查aclnn接口输入参数是否正确。

6.20.2 EZ1002 Config_Error_Invalid_Environment_Variable

错误信息

报错格式如下，占位符%s的含义依次为报错阶段、环境变量名：

%s failed. Environment variable %s is not configured.

报错示例如下：

Load static bin json failed. Environment variable ASCEND_OPP_PATH is not configured.

解决方法

参考《环境变量参考》重新设置环境变量。

6.20.3 EZ1003 File_Operation_Error_Open

错误信息

报错格式如下，占位符%s的含义依次为文件名、报错原因：

Failed to open file %s. Reason: %s.

报错示例如下：

```
Failed to open file /home/developer/Ascend/cann-9.0.0/opp/built-in/op_impl/ai_core/tbe/kernel/ascendxxxx/
ops_legacy/add/Add_41dadce325b0f810d03359af2a38990b_high_performance.json. Reason: Permission
denied.
```

解决方法

需按照Reason中的提示定位问题，提供正确的文件。

6.20.4 EZ1004 File_Operation_Error_Parse

错误信息

报错格式如下，占位符%s的含义依次为文件名、报错原因：

Failed to parse file %s. Reason: %s.

报错示例如下：

```
Failed to parse file /home/developer/Ascend/cann-9.0.0/opp/built-in/op_impl/ai_core/tbe//kernel/
ascendxxxx/ops_legacy/add/Add_41dadce325b0f810d03359af2a38990b_high_performance.json. Reason:
[json.exception.parse_error.101] parse error at line 4, column 14: syntax error while parsing object -
unexpected string literal; expected '}'.
```

解决方法

需按照Reason中的提示定位问题，提供正确的文件。

6.20.5 EZ1005 File_Operation_Error_Parse

错误信息

报错格式如下，占位符%s的含义依次为文件名、报错原因：

Failed to parse file %s. Reason: %s.

报错示例如下：

```
Failed to parse file /home/developer/Ascend/cann-9.0.0/opp/built-in/op_impl/ai_core/tbe/config/ascendxxx/
aic-ascendxxxx-ops-info-oam.json. Reason: The operator JSON file is not in the standard key-value structure.
```

可能原因

1. 内置算子JSON文件被损坏。

2. 自定义算子JSON文件被损坏。

解决方法

1. 重新安装内置算子包。

2. 重新安装自定义算子包。

6.20.6 EZ1006 Not_Supported_Data_Type

错误信息

报错格式如下，占位符%s的含义依次为算子名、数据类型、取值范围：

Operator %s does not support data type %s. The supported data type range is %s.

报错示例如下：

```
Operator aclnnAdd_0_AddAiCore does not support data type DT_DUAL(25). The supported data type range
is [DT_FLOAT(0), DT_FLOAT16(1), DT_INT8(2), DT_INT32(3), DT_UINT8(4), DT_INT16(6), DT_UINT16(7),
DT_UINT32(8), DT_INT64(9), DT_UINT64(10), DT_DOUBLE(11), DT_BOOL(12), DT_COMPLEX64(16),
DT_COMPLEX128(17), DT_BF16(27), DT_HIFLOAT8(34), DT_FLOAT8_E5M2(35), DT_FLOAT8_E4M3FN(36),
DT_FLOAT8_E8M0(37), DT_FLOAT6_E3M2(38), DT_FLOAT6_E2M3(39), DT_FLOAT4_E2M1(40),
DT_FLOAT4_E1M2(41)].
```

解决方法

需按照报错提示修改数据类型。

6.20.7 EZ1007 Invalid_Argument_Tensor_Input_Shape

错误信息

报错格式如下，占位符%s的含义依次为输入参数Shape值、算子名、dim值、报错原因：

Shape %s of the tensor of operator %s has incorrect dimension %s. Reason: %s.

报错示例如下：

```
Shape [4, 2] of the tensor of operator aclnnAdd_0 has incorrect dimension 2. Reason: The tensor whose
shape is [4, 2] and the tensor whose shape is [4, 3] do not meet the broadcast condition.
```

解决方法

需按照Reason中的提示定位问题，提供正确的输入。

6.20.8 EZ1008 Execution_Error

错误信息

报错格式如下，占位符%s的含义依次为算子名、报错原因：

Failed to execute operator %s. Reason: %s.

报错示例如下：

Failed to execute operator aclnnAdd_0_AddAiCore. Reason: The infershape function does not exist.

解决方法

1. 如果tiling函数不存在，请检查tiling函数是否已成功注册。

2. 如果tiling函数执行失败，请检查tiling函数的实现逻辑。

6.20.9 EZ1009 Execution_Error

错误信息

报错格式如下，占位符%s的含义依次为算子名、报错原因：

Failed to execute operator %s. Reason: %s.

报错示例如下：

```
Failed to execute operator AddCustom. Reason: The dtype or format of the actual input or output
parameter of the operator is inconsistent with that defined in the operator prototype OpDef.
```

解决方法

根据Reason中的提示定位问题。

6.20.10 EZ1010 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名、报错原因：

Value %s for parameter %s is invalid. Reason: %s.

报错示例如下：

```
Value 0 for parameter workspaceLen is invalid. Reason: The passed workspace size 0 does not meet the
workspace size 1024 actually required by the operator.
```

解决方法

根据Reason中的提示调整参数值。

6.20.11 EZ1011 Invalid_Argument_Null_Pointer

错误信息

报错格式如下，占位符%s的含义依次为接口名、参数名：

%s failed because %s cannot be a NULL pointer.

报错示例如下：

NnopbaseRunWithWorkspace failed because executor cannot be a NULL pointer.

解决方法

根据报错提示调整参数值。

6.20.12 EZ1012 Invalid_Argument

错误信息

报错格式如下，占位符%s的含义依次为参数值、参数名、参数最大值：

Value %s for parameter %s is out of range, it should be smaller than %s.

报错示例如下：

Value 98 for parameter index is out of range, it should be smaller than 1.

解决方法

根据报错提示调整参数值。

6.20.13 EZ1013 Config_Error

错误信息

报错格式如下，占位符%s表示参数名：

In the dynamic shape scenario, the JSON configuration file of operator %s cannot be found.

报错示例如下：

```
In the dynamic shape scenario, the JSON configuration file of operator aclnnAdd_1_AddAiCore cannot be
found.
```

可能原因

1. 未正确安装对应soc version的算子包。

2. 如果是自定义算子，可能是由于自定义算子环境变量 ASCEND_CUSTOM_OPP_PATH没有配置或者配置错误。

3. 如果是内置算子，可能是由于内置算子环境变量ASCEND_OPP_PATH没有配置或者配置错误。

解决方法

1. 请正确安装对应soc version的算子包。

2. 请设置ASCEND_CUSTOM_OPP_PATH为自定算子包实际安装路径。

3. 请设置ASCEND_OPP_PATH为内置算子包实际安装路径。

6.20.14 EZ1014 Execution_Error

错误信息

报错格式如下，占位符%s分别表示参数名、报错原因：

Failed to execute operator %s. Reason: %s.

报错示例如下：

```
Failed to execute operator aclnnFlashAttentionVarLenScore_0_FlashAttentionScore. Reason: Failed to
execute inferShape.
```

解决方法

1. 如果inferShape函数不存在，请检查inferShape函数是否已成功注册。

2. 如果inferShape函数执行失败，请检查inferShape函数的实现逻辑。

---

## 6.21 E*9*** Internal error

6.21 E*9*** Internal error

E*9***表示系统内部错误码，请根据报错信息进行问题排查。如果问题仍然存在，请联系技术支持。您可以获取日志后单击Link联系技术支持。
