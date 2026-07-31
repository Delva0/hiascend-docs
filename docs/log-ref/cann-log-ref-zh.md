# CANN 9.1.0 Log Reference (ZH)

> Version: `CANN 9.1.0` | Sections: 9 | Source: CANN 9.1.0 Log Reference (ZH) (CANN 9.1.0, official PDF)

## Table of Contents

1. 1 日志简介
2. 2 查看日志（Ascend EP）
3. 3 查看日志（Ascend RC）
4. 4 查看日志（Control CPU开放形态）
5. 5 设置日志级别
6. 6 重启日志进程
7. 7 查看日志配置文件
8. 8 查看trace日志
9. 9 FAQ

---

## 1 日志简介

1 日志简介

请根据产品型号选择对应章节进行查看。

- 
2 查看日志（Ascend EP）：涉及的产品型号如下：

– Atlas 200I/500 A2 推理产品

– Atlas 推理系列产品

– Atlas 训练系列产品

– Atlas A2 训练系列产品/Atlas A2 推理系列产品

– Atlas A3 训练系列产品/Atlas A3 推理系列产品

– Ascend 950PR/Ascend 950DT

- 
3 查看日志（Ascend RC）：当前仅涉及Atlas 200I/500 A2 推理产品。

- 
4 查看日志（Control CPU开放形态）：当前仅涉及Atlas 推理系列产品。

日志分类

日志主要用于记录系统的运行过程及异常信息，帮助用户快速定位系统运行过程中出现的问题以及开发过程中的程序调试问题。日志分为如下几类：

-  系统类日志：系统运行时在Device侧产生的日志。主要包括：

– Control CPU上的系统类日志，包括内核态日志和系统进程运行产生的用户态日志，主要反映AI处理器的整体运行情况。

– 非Control CPU（例如低功耗）上的系统类日志，主要反映低功耗、Task Scheduler、ISP等组件的运行情况。

-  应用类日志：AI应用程序运行产生的日志。主要包括：

– Host侧AscendCL、GE、Runtime、HCCL等组件打印的日志。

– Device侧AI CPU进程打印的日志。

本文中出现的日志文件名中的id和pid分别代表Device ID和业务进程ID，请以实际为准。

程序运行过程中，还会将软件栈的维测信息记录在内存中，当程序运行出错或进程结束时落盘到文件，以免在程序运行过程中频繁产生和记录日志文件，影响性能，这部分信息保存在trace日志中，trace日志的产生机制比较独立，详细请参见8 查看trace日志。

日志记录格式

日志样例如下：

```
[ERROR] TEFUSION(12940,atc):2021-10-17-05:54:07.599.074 [tensor_engine/te_fusion/
pywrapper.cc:33]InitPyLogger Failed to import te.platform.log_util
```

日志格式如下：

[Level] ModuleName(PID,PName):DateTimeMS [FileName:LineNumber]LogContent

表1-1 日志字段说明

| 字段 | 说明 |
| --- | --- |
| Level | 日志级别，包括以下几种： ERROR、WARNING、INFO、DEBUG。 |
| ModuleName | 产生日志的模块的名称。 |
| PID | 模块进程ID。 |
| PName | 模块进程名称。 |
| DateTimeMS | 日志打印时间，格式为： yyyy-mm-dd-hh:mm:ss.ff .zzz（年-月-日-时:分:秒:毫秒: 微秒）。 |
| FileName:LineNumber | 调用日志打印接口的文件及对应的行号。 |
| LogContent | 各模块具体的日志内容。 |

---

## 2 查看日志（Ascend EP）

2 查看日志（Ascend EP）

本节介绍Ascend EP形态下，日志文件存储路径以及各日志文件记录的主要信息。

查看应用类日志

应用类日志用于记录运行应用程序产生的日志，例如AscendCL应用程序运行完成后， 默认可在“$HOME/ascend/log”下查看应用类日志。

应用类日志相关说明如下：

-  应用类日志支持在容器内或物理机内查看。为保证日志工具在容器内正常运行， 需要将日志工具动态库文件libascendalog.so及其依赖的libc_sec.so所在路径映射到容器内。所在路径分别为“${INSTALL_DIR}/compiler/lib64/libascendalog.so”和“${INSTALL_DIR}/driver/lib64/common/libc_sec.so”。

${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。以root用户安装为例，安装后文件默认存储路径为：/usr/local/Ascend/cann。

-  Device侧应用类日志会自动回传到Host侧，若回传失败，则会在Device侧直接落盘；若回传成功，则不会在Device侧落盘。

-  应用类日志支持老化，如果日志文件数量或大小超限，将会自动删除最早的日志目录或文件。

```
├── debug
│   ├── device-0
│   │   ├── device-2272_20220617234019449.log
│   │   └── device-6564_20220617232348429.log
│   └── plog
│       └── plog-16027_20220618001623878.log
├── run
│   ├── device-0
│   │   ├── device-2272_20220617234019449.log
│   │   └── device-6564_20220617232348429.log
│   └── plog
│       └── plog-16027_20220618001623878.log
└── security
    ├── device-0
    │   ├── device-2272_20220617234019449.log
    │   └── device-6564_20220617232348429.log
    └── plog
        └── plog-16027_20220618001623878.log
```

表2-1 应用类日志介绍

| 存储路径 | 说明 |
| --- | --- |
| $HOME/ascend/log/debug/device-id/device-pid_*.log | 在Device侧运行应用程序产生的调试日志。主要包括 Device侧AI CPU、HCCP等模块的日志。 |
| $HOME/ascend/log/debug/plog/plog-pid_*.log | 在Host侧运行应用程序产生的调试日志。 主要包括compiler中各组件（如GE、FE、AI CPU、 TBE、HCCL等）、runtime中各组件（如 AscendCL、GE、Runtime等）和Driver用户态日志。 |
| $HOME/ascend/log/run/device-id/device-pid_*.log | 在Device侧运行应用程序产生的运行日志。 |
| $HOME/ascend/log/run/plog/plog-pid_*.log | 在Host侧运行应用程序产生的运行日志。 |
| $HOME/ascend/log/security/device-id/device-pid_*.log | 在Device侧运行应用程序产生的安全日志。 |
| $HOME/ascend/log/security/plog/plog-pid_*.log | 在Host侧运行应用程序产生的安全日志。 |

注1：上述日志中id和pid分别代表Device ID和业务进程ID，请以实际为准；日志文件中的“*”表示该日志文件创建时的时间戳。

注2：以上目录是容器或物理机内所有应用程序共同使用的，会不断增加新的应用进程，日志会不断增多，因此需要用户定期清理该目录（可以使用系统自带的logrotate 实现日志切分），否则可能导致磁盘空间不足，影响业务正常运行。

注3：如果存储在只有emmc/flash等有写次数限制的介质下，建议将日志落盘路径设置到内存文件系统路径下，启动业务进程时通过环境变量 ASCEND_PROCESS_LOG_PATH设置日志落盘路径，可以另起一个常驻进程定时定量将内存文件系统下的日志转储在emmc/flash，具体请参考《环境变量参考》。

注4：在容器内，目录中的device-id为逻辑ID。

其他相关配置：

-  修改应用类日志落盘路径：可以使用环境变量ASCEND_PROCESS_LOG_PATH指定日志落盘路径；若开发者期望编译运行过程中产生的文件落盘到归一路径，可通过ASCEND_WORK_PATH设置单机独享文件的存储路径。具体请参考《环境变量参考》。

-  设置Device侧应用类日志回传延时：Ascend EP标准形态下，Device侧的slogd进程会将Device侧应用类日志自动回传到Host侧，使用户在Host侧可以直接查看 Device侧的应用类日志。在业务进程退出前，系统有2000ms的默认延时将Device 侧应用类日志回传到Host侧，超时后业务进程退出。未回传到Host侧的日志直接在Device侧落盘。可以通过环境变量ASCEND_LOG_DEVICE_FLUSH_TIMEOUT设置更高的Device侧应用类日志回传到Host侧的延时时间。具体请参考《环境变量参考》。

-  设置应用类日志目录（plog和device-id）下存储每个进程日志文件的数量：plog 和device-id日志目录下能够存储的单个进程回传的日志文件数量，默认为10个， 该数量可以通过环境变量ASCEND_HOST_LOG_FILE_NUM进行设置。具体请参考 《环境变量参考》。

-  指定日志拥塞处理方式：在日志拥塞或IO访问性能差的情况下，为保证业务性能不劣化，系统可能会丢失日志。为便于问题定位，用户可通过 ASCEND_LOG_SYNC_SAVE配置在日志拥塞或IO访问性能差的情况下，不丢失日志。具体请参考《环境变量参考》。

-  设置日志展示方式：日志的默认输出方式为将日志保存在log文件中，如果需要打印日志，可以配置环境变量ASCEND_SLOG_PRINT_TO_STDOUT，具体请参考 《环境变量参考》。开启日志打印功能后，也可以在启动应用进程时，通过输出重定向方式将日志保存到指定文件中。例如：./main > log.txt

查看系统类日志

系统类日志用于记录系统运行信息，Ascend EP标准形态下，用户没有Device的登录权限，因此需要通过msnpureport工具将Device侧的系统类日志传输到Host侧进行查看，具体请参考《msnpureport工具》。

系统类日志相关说明如下：

-  容器内不支持查看Device侧系统类日志，也不支持通过msnpureport工具导出 Device侧系统类日志。

-  系统类日志支持老化，如果日志文件数量或大小超限，将会自动删除最早的日志目录或文件。

---

## 3 查看日志（Ascend RC）

3 查看日志（Ascend RC）

本节介绍Ascend RC形态下，日志文件存储路径以及各日志文件记录的主要信息。

日志支持老化，如果日志超过配置的存储限制，将会自动删除最早的日志目录或文件。日志目录或文件数量、单个日志文件的大小具体请参见日志配置文件。

表3-1 日志文件介绍

| 存储路径 | 说明 |
| --- | --- |
| /var/log/npu/slog/debug/device-os/device-os_*.log | Control CPU上系统进程产生的调试日志，包括用户态日志和内核态日志。 |
| /var/log/npu/slog/debug/device-app-pid/device-app-pid_*.log | Control CPU上应用进程产生的调试日志。 |
| /var/log/npu/slog/run/event/event_*.log | Control CPU上系统进程产生的EVENT日志。 |
| /var/log/npu/slog/run/device-os/device-os_*.log | Control CPU上系统进程产生的运行日志。 |
| /var/log/npu/slog/run/device-app-pid/device-app-pid_*.log | Control CPU上应用进程产生的运行日志。 |
| /var/log/npu/slog/security/device-os/device-os_*.log | Control CPU上系统进程产生的安全日志。 |
| /var/log/npu/slog/security/device-app-pid/device-app-pid_*.log | Control CPU上应用进程产生的安全日志。 |
| /var/log/npu/slog/debug/device-id/device-id_*.log | 非Control CPU上的系统类日志，主要采集以下模块的日志：; • TS; • TSDUMP; • LP |
| /var/log/npu/slog/slogd/slogdlog | 维测日志。记录日志工具自身的运行信息，用于日志工具自身问题定位。 日志具备老化策略，当slogdlog文件达到规定大小（1MB）后，名称变更为 slogdlog.old进行备份（如果已有备份文件，则删除最早的备份文件）。 |

注：上述日志中id和pid分别代表Device ID和进程ID，请以实际为准；日志文件中的 “*”表示该日志文件创建时的时间戳。

---

## 4 查看日志（Control CPU开放形态）

4 查看日志（Control CPU 开放形态）

本节介绍Control CPU开放形态下，日志文件存储路径以及各日志文件记录的主要信息。

日志相关说明如下：

-  应用类日志支持老化，默认每个类型日志（debug、run、security）分别支持存储24个device-app-pid目录，系统每隔15秒对该目录进行一次扫描，如果日志超过配置的存储限制，将会自动删除最早的device-app-pid目录。

存储device-app-pid目录的数量配置以及每个device-app-pid目录存储的日志文件的数量和单个日志文件的大小具体请参见日志配置文件。

-  最多支持24个应用进程并发处理，如果超过该数值，可能会导致日志丢失。

表4-1 日志文件介绍

| 存储路径 | 说明 |
| --- | --- |
| /var/log/npu/slog/debug/device-app-pid/device-app-pid_*.log | Control CPU上应用进程产生的调试日志。 |
| /var/log/npu/slog/run/device-app-pid/device-app-pid_*.log | Control CPU上应用进程产生的运行日志。 |
| /var/log/npu/slog/security/device-app-pid/device-app-pid_*.log | Control CPU上应用进程产生的安全日志。 |
| /var/log/npu/slog/slogd/slogdlog | 维测日志。记录日志工具自身的运行信息，用于日志工具自身问题定位。 日志具备老化策略，当slogdlog文件达到规定大小（1MB）后，名称变更为 slogdlog.old进行备份（如果已有备份文件，则删除最早的备份文件）。 |
| 以下文件需要登录Host侧服务器，使用msnpureport工具导出并查看，具体使用方法请参考《msnpureport工具》。 |  |
| /var/log/npu/slog/debug/device-os/device-os_*.log | Control CPU上系统进程产生的调试日志，包括用户态日志和内核态日志。 |
| /var/log/npu/slog/run/event/event_*.log | Control CPU上系统进程产生的EVENT日志。 |
| /var/log/npu/slog/run/device-os/device-os_*.log | Control CPU上系统进程产生的运行日志。 |
| /var/log/npu/slog/security/device-os/device-os_*.log | Control CPU上系统进程产生的安全日志。 |
| /var/log/npu/slog/debug/device-id/device-id_*.log | 非Control CPU上的系统类日志，主要采集TS、TSDUMP、LP等模块的日志。 |

上述日志中id和pid分别代表Device ID和进程ID，请以实际为准；日志文件中的“*” 表示该日志文件创建时的时间戳。

---

## 5 设置日志级别

5 设置日志级别

简介

日志记录了运行环境的运行情况和功能流程的处理情况，是维护人员查看系统状态、 进行问题定位的重要工具和手段。日志模块根据系统设置的日志级别，记录不同详细程度的内容，满足不同系统维护需求。

日志级别等级由低到高顺序：DEBUG < INFO < WARNING < ERROR，级别越低，输出日志越详细。

表5-1 日志级别简介

| 日志级别 | 定义 |
| --- | --- |
| 0：DEBUG | 调试级别。该级别的日志记录了调试信息，便于开发人员或维护人员定位问题。 |
| 1：INFO | 正常级别。记录系统正常运行的信息。 |
| 2：WARNING | 警告级别。记录系统和预期的状态不一致，但不影响整个系统运行的信息。 |
| 3：ERROR | 一般错误级别。该级别的日志记录了如下错误：; • 非预期的数据或者事件。; • 影响面较大且模块内部能够处理的错误。; • 限制在模块内的错误。; • 对其他模块有轻微影响的错误，例如统计任务创建失败。; • 引起调用失败的错误。; • 在业务逻辑错误的情况下记录错误状态的信息及造成错误的可能原因。 |
| 4：NULL | NULL级别。不输出日志。 |

调试日志默认为ERROR级别，且支持调整日志级别；安全日志默认为DEBUG级别，运行日志默认为INFO级别，且均不支持调整日志级别。

下面介绍设置日志级别的具体方法，相关环境变量的具体说明请参考《环境变量参考》。

设置应用类日志级别

-  通过ASCEND_GLOBAL_LOG_LEVEL设置全局日志级别： export ASCEND_GLOBAL_LOG_LEVEL=1

-  通过ASCEND_MODULE_LOG_LEVEL设置模块日志级别： export ASCEND_MODULE_LOG_LEVEL=TDT=0:DRV=0

-  通过ASCEND_GLOBAL_EVENT_ENABLE设置是否开启Event日志： export ASCEND_GLOBAL_EVENT_ENABLE=0

设置系统类日志级别

Ascend EP形态，通过msnpureport工具设置，具体方法请参见《msnpureport工具》。

Ascend RC形态，对于Atlas 200I/500 A2 推理产品，通过/etc/slog.conf配置文件设置全局日志级别、模块日志级别和是否开启Event日志，具体请参见7 查看日志配置文件，设置后需重启slogd进程使配置生效，具体请参见6 重启日志进程。

---

## 6 重启日志进程

6 重启日志进程

修改Device侧日志配置文件后，需要重启日志进程使配置生效。用户需要有登录 Device侧的权限，才能重启Device侧的日志进程。

进程重启后，系统类日志会判断上一个日志文件的容量是否达到上限，若未达到上限，则新生成的系统日志继续写入上一个日志文件内；应用类日志生成的日志信息会写入一个全新的日志文件里（即使之前的日志文件大小未达到限定的值）。

Control CPU 开放形态

步骤1 执行如下命令停止日志进程。

kill -15 进程ID

其中，进程（slogd、sklogd或log-daemon）ID可以通过ps -elf | grep log命令查询。

请使用kill -15停止slogd进程，这样slogd进程接收到结束信号时，会清理共享内存。 如果kill -15反复执行失败，请使用kill -9强制停止日志进程。

步骤2 重新启动日志进程。

日志进程会自动重启，无需手动启动进程。

一段时间后，建议使用ps -elf | grep log命令确认是否重启成功，如果重启失败，您可以获取日志后单击Link联系技术支持。

----结束

Ascend RC 形态

步骤1 执行如下命令停止日志进程。

kill -15 进程ID

其中，进程（slogd、sklogd或log-daemon）ID可以通过ps -elf | grep log命令查询。

请使用kill -15停止slogd进程，这样slogd进程接收到结束信号时，会清理共享内存。 如果kill -15反复执行失败，请使用kill -9强制停止日志进程。

步骤2 重启日志进程。

对于Atlas 200I/500 A2 推理产品，日志进程会自动重启，无需手动启动进程。

一段时间后，建议使用ps -elf | grep log命令确认是否重启成功，如果重启失败，您可以获取日志后单击Link联系技术支持。

----结束

重启异常处理

如果重新启动日志进程失败，可能为/var目录所在磁盘使用率过高导致，请参考处理：

进入根目录，运行命令df -h，如果/var目录所在磁盘使用率达到100%导致slogd启动失败，则进入“/var/log/npu/slog”目录，手动删除一些较大的、时间较早的日志文件。删除完成后重新启动日志进程。

---

## 7 查看日志配置文件

7 查看日志配置文件

本节介绍Device侧的日志配置文件。该文件中记录了Device侧系统类日志的日志级别、日志输出路径、日志数量、单个日志文件大小等配置信息。

对于Ascend EP标准形态，Host侧没有日志配置文件，且无Device侧的登录和修改日志配置文件的权限。一般情况下无需修改日志配置文件。

整体配置说明

-  日志配置文件路径，存储在Device侧如下目录：

– Atlas 200I/500 A2 推理产品：/etc/slog.conf

-  多用户场景下，仅支持日志进程的运行用户修改配置文件。

-  用户在修改日志配置项时，请严格按照相关配置项说明表格中的要求，根据建议值或取值范围进行配置，若不按照配置项配置要求，可能会导致系统异常。

-  手动修改Device侧配置文件后，需要重启slogd进程，使配置生效。重启日志进程方法请参见6 重启日志进程。

slog.conf 文件配置项说明

表7-1 slog.conf 文件配置项说明

| 配置项 | 说明 |
| --- | --- |
| global_level | 设置全局日志级别，仅支持调试日志。取值范围：; • 0：表示DEBUG级别。; • 1：表示INFO级别。; • 2：表示WARNING级别。; • 3：表示ERROR级别。; • 4：表示NULL级别，不输出日志。; • 其他值：非法值。 |
| enableEvent | 设置是否开启Event日志。取值范围：; • 1：开启Event日志。; • 0：不开启Event日志。 |
| SLOG、 IDEDD、 DVPP…… | 设置Control CPU上各模块的日志级别。取值范围：; • 0：表示DEBUG级别。; • 1：表示INFO级别。; • 2：表示WARNING级别。; • 3：表示ERROR级别。; • 4：表示NULL级别，不输出日志。; • 5：无效值，模块日志级别取global_level设置的级别。 – 模块日志级别为5，而全局日志级别为正常值（0、1、2、 3），则模块跟随全局日志级别。 – 模块日志级别为5，而全局日志级别为4，则模块日志不打印。 – 模块日志级别为5，而全局日志级别为非法值，则模块日志级别为ERROR。 |
| TS、 TSDUMP…… | 设置非Control CPU上各模块的日志级别。取值范围：; • 0：表示DEBUG级别。; • 1：表示INFO级别。; • 2：表示WARNING级别。; • 3：表示ERROR级别。; • 4：表示NULL级别，不输出日志。; • 5：无效值，模块日志级别取global_level设置的级别。 – 模块日志级别为5，而全局日志级别为正常值（0、1、2、 3），则模块跟随全局日志级别。 – 模块日志级别为5，而全局日志级别为4，则模块日志不打印。 – 模块日志级别为5，而全局日志级别为非法值，则模块日志级别为ERROR。 |
| DeviceOsMaxFileNum | debug/device-os目录下保存device-os_*.log日志文件的数量，当日志文件数目大于该数目时发生滚动，新日志覆盖最早的日志。 |
| DeviceOsMaxFileSize | debug/device-os目录下单个device-os_*.log日志文件的大小，当日志文件大小超过该值时，则生成新的日志文件。 您可以根据实际情况调整大小，如果设置值小于1MB，系统默认为 1MB。 |
| DeviceOsNdebugMaxFileNum | run或security的device-os目录下保存device-os_*.log日志文件的数量，当日志文件数目大于该数目时发生滚动，新日志覆盖最早的日志。 |
| DeviceOsNdebugMaxFileSize | run或security的device-os目录下单个device-os_*.log日志文件的大小，如果日志文件大小超过该最大值，则生成新的日志文件。 您可以根据实际情况调整大小，如果设置值小于1MB，系统默认为 1MB。 |
| DeviceMaxFileNum | device-id目录下保存device-id_*.log日志文件的数量，当日志文件数目大于该数目时发生滚动，新日志覆盖最早的日志。 |
| DeviceMaxFileSize | device-id目录下单个device-id_*.log日志文件的大小，当日志文件大小超过该值时，则生成新的日志文件。 您可以根据实际情况调整大小，如果设置值小于1MB，系统默认为 1MB。 |
| DeviceAppDirNums | 保存device-app-pid目录的数量。 |
| DeviceAppMaxFileNum | 每个device-app-pid目录下保存device-app-pid_*.log日志文件的数量，当device-app-pid_*.log日志文件数目大于该数目时发生滚动， 新日志覆盖最早的日志。 |
| DeviceAppMaxFileSize | 每个device-app-pid目录下单个device-app-pid_*.log日志文件的大小，当device-app-pid_*.log日志文件大小超过该值时，则生成新的日志文件。 |
| SysLogBufSize | 系统日志（device-os_*.log）缓冲区大小。 |
| AppLogBufSize | 应用类日志（device-app-pid_*.log）缓冲区大小。 |
| logAgentFileDir | 日志文件路径。如果修改该路径，需确保运行日志进程的用户对该路径有读写权限。 该路径最长支持255字节。如果输入超过255字节长度，系统自动取截断后的路径，并在截断后的路径下保存日志。 |
| permission_for_all | 是否支持与slogd进程运行用户不同属组的其他用户启动APP后写日志。; • 0：不支持。; • 1：支持。 |

---

## 8 查看trace日志

8 查看trace 日志

简介

trace机制是指在程序运行过程中将软件栈的维测信息记录在内存中，当程序运行出错或进程结束时落盘到文件，以免在程序运行过程中频繁产生和记录日志文件，影响性能。当前仅Ascend EP标准形态支持该功能。

日志说明

trace日志落盘根目录默认为“$HOME/ascend/atrace/”，也可以通过环境变量 ASCEND_WORK_PATH指定trace日志落盘路径，例如设置export ASCEND_WORK_PATH=/home/test，具体请参考《环境变量参考》。

trace日志具体落盘路径为：“$HOME/ascend/atrace/trace_{进程组pid}_{首次加载 trace动态库的进程pid}_{首次加载trace动态库的时间戳}/{event_name}_event_{当前进程pid}_{目录生成时的时间戳}/”，其中event_name为事件类型，取值为： schedule（业务流程异常，如算子执行报错等）、stackcore（进程崩溃或收到异常信号）、exit（进程正常退出析构）。

表8-1 trace 日志文件说明

| 存储路径 | 说明 |
| --- | --- |
| schedule_tracer_ts_{device_id}.tx t | 当发生AI Core Error、notify wait超时时， Task Schedule回传到host侧的维测信息，包括寄存器、硬件buffer、bitmap等。 |
| stackcore_tracer_{signal}_{tid}_{program_name}_{time}.txt | 当Host业务进程崩溃时记录的轻量级core文件，包括栈帧地址和基地址，该文件需要使用 asys工具解析，具体请参见《故障处理》。 |
| schedule_tracer_{object_name}.t xt | Runtime、HCCL等模块在运行过程中上报的轨迹信息，记录进程运行过程。 |
| schedule_tracer_{object_name}.b in | AICPU等模块在运行过程中上报的轨迹信息， 记录进程运行过程。以二进制格式存储，需要使用asys工具解析，具体请参见《故障处理》。 |

-  通过环境变量ASCEND_LOG_DEVICE_FLUSH_TIMEOUT配置Device侧日志回传到 Host侧的延时时间，具体请参考《环境变量参考》。

-  通过环境变量ASCEND_TRACE_RECORD_NUM可控制“$HOME/ascend/atrace/trace_{进程组pid}_{首次加载trace动态库的进程pid}_{首次加载trace动态库的时间戳}/”目录下“schedule_event_{当前进程pid}_{目录生成时的时间戳}”子目录的老化规格，具体请参考《环境变量参考》。

以上目录是容器或物理机内所有应用程序共同使用的，会不断增加新的应用进程，日志会不断增多，因此需要用户定期清理该目录（可以使用系统自带的logrotate实现日志切分），否则可能导致磁盘空间不足，影响业务正常运行。

---

## 9 FAQ

9 FAQ

日志没有正常落盘

修改环境时区后，日志打印的时间戳不正确

未设置日志打印环境变量，但是在屏幕上仍有日志显示

9.1 日志没有正常落盘

Ascend EP 标准形态

通过msnpureport工具导出Device侧系统日志失败

如果通过msnpureport工具导出Device侧系统日志失败，请参照如下步骤处理：

步骤1 在Host侧执行msnpureport工具命令后，查看打印的提示信息定位问题。

若未能解决问题，请执行步骤2。

步骤2 在Host侧执行如下命令查看Host侧日志存放路径（运行msnpureport工具所在路径）

所在的磁盘空间是否已满。

df -h

步骤3 若未能解决问题，您可以获取日志后单击Link联系技术支持。

----结束

应用类日志没有正常落盘

如果应用类日志没有正常落盘（包括“$HOME/ascend/log/”目录下plog日志和 device-id日志），请参照如下步骤处理：

步骤1 执行如下命令查看Host侧“/var/log/messages”文件中是否有相关的错误日志。

aarch64架构： cat /var/log/messages

x86_64架构：

cat /var/log/syslog

若未能解决问题，请执行步骤2。

步骤2 在Host侧执行如下命令查看日志落盘路径（“$HOME/ascend/log/”）所在的磁盘空

间是否已满。

df -h

若未能解决问题，请执行步骤3。

步骤3 在Host侧通过msnpureport工具导出Device侧系统日志，查看是否有相关的错误日

志。

通过msnpureport工具导出Device侧系统日志的方法请参见《msnpureport工具》。

步骤4 若未能解决问题，您可以获取日志后单击Link联系技术支持。

----结束

Control CPU 开放形态

应用类日志没有正常落盘

如果应用类日志没有正常落盘，请参照如下步骤处理：

步骤1 执行如下命令查看应用进程依赖的动态库是否正确。

ldd xxx

xxx为二进制应用进程。

步骤2 执行如下命令查看日志落盘路径（“/var/log/npu/slog”）所在的磁盘空间是否已

满。

df -h

步骤3 执行如下命令查看slogd进程是否存在。

ps -elf | grep slogd

若返回slogd进程相关信息，说明slogd进程存在。

步骤4 若以上均无问题，但应用类日志仍没有正常落盘，可以尝试6 重启日志进程。

----结束

系统类日志没有正常落盘

如果系统类日志没有正常落盘，请参照如下步骤处理：

步骤1 执行如下命令查看相关日志进程（slogd、sklogd）是否存在。

ps -elf | grep log

若显示进程相关信息，说明相关日志进程已存在。

步骤2 执行如下命令查看日志落盘路径（“/var/log/npu/slog”）所在的磁盘空间是否已

满。

df -h

步骤3 若以上均无问题，但系统类日志仍没有正常落盘，可以尝试6 重启日志进程。

----结束

Ascend RC 形态

应用类日志没有正常落盘

如果应用类日志没有正常落盘，请参照如下步骤处理：

步骤1 执行如下命令查看应用进程依赖的动态库是否正确。

ldd xxx

xxx为二进制应用进程。

步骤2 执行如下命令查看日志落盘路径（“/var/log/npu/slog”）所在的磁盘空间是否已

满。

df -h

步骤3 执行如下命令查看slogd进程是否存在。

ps -elf | grep slogd

若返回slogd进程相关信息，说明slogd进程存在。

对于Atlas 200I/500 A2 推理产品，若slogd进程不存在，您可以获取日志后单击Link 联系技术支持。

步骤4 若以上均无问题，但应用类日志仍没有正常落盘，可以尝试参考6 重启日志进程内容

处理日志进程启动异常。

----结束

系统类日志没有正常落盘

如果系统类日志没有正常落盘，请参照如下步骤处理：

步骤1 执行如下命令查看相关日志进程（slogd、sklogd）是否存在。

ps -elf | grep log

若显示进程相关信息，说明相关日志进程已存在。

对于Atlas 200I/500 A2 推理产品，若进程不存在，您可以获取日志后单击Link联系技术支持。

步骤2 执行如下命令查看日志落盘路径（“/var/log/npu/slog”）所在的磁盘空间是否已

满。

df -h

步骤3 若以上均无问题，但系统类日志仍没有正常落盘，可以尝试参考6 重启日志进程内容

处理日志进程启动异常。

----结束

9.2 修改环境时区后，日志打印的时间戳不正确

异常现象

日志打印信息中时间戳与系统环境的时间不一致。

可能原因

产生该问题的可能原因是用户启动了AI任务后修改了系统环境的时区。

处理方式

方法一：重新启动AI任务。

方法二：修改系统环境时区。

```
# 查看当前时区设置
timedatectl
# 以Asia/Shanghai为例，设置新时区
sudo timedatectl set-timezone Asia/Shanghai
```

9.3 未设置日志打印环境变量，但是在屏幕上仍有日志显示

异常现象

用户未设置日志打印环境变量（export ASCEND_SLOG_PRINT_TO_STDOUT=1）， 但是在屏幕上仍有日志显示。

可能原因

日志模块收到日志消息后，首先根据环境变量判断是否打印到屏幕上，若不需要打印到屏幕上，则创建Socket与slogd进程建立连接，将日志发送给slogd进程，由slogd进程落盘。但是如果创建Socket失败，则会将日志打印到屏幕上。

处理方式

创建Socket失败的原因一般是用户在执行用例时，打开文件的数量超过了系统默认的最大数量。可以通过ulimit -a和lsof | wc -l命令分别查看系统默认打开文件的最大数量（即open files字段的取值）以及当前已经打开的文件数量，查看当前已经打开的文件数量是否超过了限制值。如果超过限制值，可以通过ulimit -n <num>命令设置打开文件的最大数量，保证当前已经打开的文件数量不超过限制值。
