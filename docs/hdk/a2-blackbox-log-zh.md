# HDK 25.2.x Atlas A2 Blackbox Log Reference (ZH)

> Version: `HDK 25.2.x` | Sections: 4 | Source: HDK 25.2.x Atlas A2 Blackbox Log Reference (ZH) (HDK 25.2.x, official PDF)

## Table of Contents

1. 1 日志介绍
2. 2 快照介绍
3. 3 FAQ
4. A 附录

---

## 1 日志介绍

1 日志介绍

本节介绍黑匣子日志文件如何使用，可以参考以下步骤操作。

步骤1 进入黑匣子日志存放目录。

黑匣子日志是通过msnpureport工具导出的，导出方法请参见A.1 msnpureport工具使用。存放目录是运行msnpureport工具的所在路径（如“/var/log/npu/report”）。

Ascend EP场景下，命令示例如下：

cd /var/log/npu/report/2020-10-20-03-12-05/hisi_logs

说明

-  "/var/log/npu/report/"：运行msnpureport工具的所在路径，请根据实际情况修改。

-  2020-10-20-03-12-05：运行msnpureport工具生成的时间戳目录，请根据实际情况修改。

-  hisi_logs下面存在device-id文件夹及device_info.txt文件。

– device-id：表示Device设备的ID号，保存对应设备的异常信息。

– device_info.txt：记录了设备信息。

步骤2 查看history.log文件。

找到出现异常的设备device-id子目录，查看该目录下history.log日志。history.log日志格式及说明如下。

```
[2020-02-27-19:18:46.142527] system exception code [0x68020002]: ModuleName [DRIVER],
ExceptionReason [DEVICE_HBL_EXCEPTION],  TimeStamp [20200227191842-300803183].
```

表1-1 history.log 文件内容字段及含义

| 字段 | 含义 |
| --- | --- |
| [2020-02-27-19:18:46.142527] | 异常文件落盘的时间。 |
| system exception code [0x68020002] | 模块上报的异常码 [0x68020002]。 |
| ModuleName [DRIVER] | 异常上报的模块名称 [驱动]。 |
| ExceptionReason [DEVICE_HBL_EXCEPTION] | 模块上报的异常原因 [设备心跳丢失]。 |
| TimeStamp [20200227191842-300803183] | 异常上报的时间戳 [20200227191842-300803183]。 |

说明

-  history.log到达30000条时会启动日志老化，删除最早的20000条信息，及对应的文件夹。

-  Ascend EP场景下，对于ModuleName [AP]，ExceptionReason [OS_OOM]异常， history.log中TimeStamp记录的是运行导出工具时获取到的时间戳，实际异常上报的时间戳需要在步骤3中的bbox/bbox_info.txt内查看。

步骤3 查看具体模块异常日志。

根据异常上报时间戳信息（如TimeStamp[20200227191842-300803183]）打开日志目录，目录名称即为时间戳（20200227191842-300803183），模块的具体异常信息保存在该目录下。文件说明如下所示。

表1-2 日志文件路径及内容说明（昇腾AI 处理器）

| 文件相对路径 | 文件内容 |
| --- | --- |
| DONE | 黑匣子日志记录状态。 |
| bbox | 黑匣子静态预留空间维测数据目录。 |
| bbox/bbox_info.txt | 记录黑匣子基本信息。 |
| bbox/[module].txt | 记录模块[module]的异常信息，如ts.txt。 |
| bbox/kbox.txt | 记录部分Kernel日志和内核信息，如堆栈信息。 |
| bbox/os | OS维测信息。 |
| bbox/os/os_info.txt | 记录OS基本信息。 |
| bbox/os/regs | 记录OS关注的寄存器信息。 |
| bbox/os/regs/reset_regs.txt | 记录复位寄存器信息。 |
| log | 各类日志目录。 |
| log/imu_boot.log | 记录IMU启动日志。 |
| log/imu_run.log | 记录IMU运行日志。 |
| log/uefi_boot.log | 记录UEFI启动日志。 |
| log/kernel.log | 记录OS内核日志信息。 |
| log/ts.log | 记录TS日志信息。 |
| log/slog/debug/device_fw.log | Device侧非Control CPU上的系统类日志。 |
| log/slog/debug/device_os.log | Device侧Control CPU上系统进程产生的调试日志。 |
| log/slog/run/device_os.log | Device侧Control CPU上系统进程产生的运行日志。 |
| log/slog/run/event.log | Device侧Control CPU上系统进程产生的EVENT日志。 |
| log/slog/security/device_os.log | Device侧Control CPU上系统进程产生的安全日志。 |
| mntn | 模块独立维测数据目录。 |
| mntn/ddr_mntn.txt | 记录DDR维测数据。 |
| mntn/pmu.reg | 记录PMU寄存器信息。 |
| mntn/chip_dfx_min.txt | 记录最小集的chip dfx寄存器。 |
| mntn/chip_dfx_full.txt | 记录全量集的chip dfx寄存器。 |
| mntn/hbm.txt | 记录片上内存启动日志。 |
| mntn/snapshot.txt | 记录DDR初始化成功之前的启动快照区日志。 |
| mntn/bios_hiss-r52.txt | 记录BIOS启动完成前的打点数据。 |
| mntn/hboot.txt | 记录片上内存初始化之前的hboot日志。 |
| snapshot | 快照信息目录。 |
| snapshot/hdr.log | 记录快照信息。 |
| snapshot/hdr_status.txt | 记录快照打点信息。 |

----结束

须知

- Device侧

-  当黑匣子日志落盘过程中出现log-daemon进程异常时，日志内容不可控，存在丢失风险。

-  当黑匣子日志存放路径（/var/log/npu/hisi_logs目录）所在磁盘空间不足时， 无法生成黑匣子日志。

-  当日志路径下的总文件大小超过MNTN_LOGSPACE_SIZE的配置值时，系统将循环删除时间最早的文件。

- Host侧

-  Ascend EP场景下，运行msnpureport工具的所在路径（如“/var/log/npu/report”）的磁盘空间不足时，无法生成黑匣子日志。

-  DONE文件记录3种状态：

-  STARTING：异常上报流程处理中，异常日志正在导出。

-  FILEDONE：异常上报流程处理完成，异常日志导出正常，异常信息保存完整。

-  PROCFAIL：异常上报流程处理完成，异常日志导出失败，异常信息保存不完整。

---

## 2 快照介绍

2 快照介绍

本章节描述snapshot目录中的快照功能相关文件，快照日志（hdr.log）。

2.1 快照日志内容

2.2 快照导出

2.3 快照异常判定

2.1 快照日志内容

快照日志的内容可以分为头部信息区（head info）、启动区（boot region）、运行区 （run region）三大块。

格式顺序为：

```
head info
boot region
    |--region config
    |--region control
    |--area 0
    |--area 1
    |……
   └-area 7
run region
    |--region config
    |--region control
    |--area 0
    |--area 1
    |……
   └-area 7
```

2.1.1 快照头部内容

快照头部信息内容：

```
====================head info=======================
magic                           : 0xeaea2020
version                         : 0x100
reset count                     : 0x97
```

表2-1 快照头部信息字段及含义

| 字段 | 含义 |
| --- | --- |
| magic | 用来识别快照功能的魔鬼数字，固定值为：0xeaea2020。 |
| version | 版本号。例如当前为1.0。 |
| reset count | 当前环境热复位计数。 |

2.1.2 快照启动区和运行区内容

启动区和运行区结构相同，分为控制信息与数据两部分。

2.1.2.1 控制信息

启动区控制信息内容：

```
====================boot region=====================
region offset                   : 0x400
region size                     : 0x4b000
--------------------region config-------------------
total area                      : 0xa
history area                    : 0x5
error area                      : 0x2
area config:
  used module count             : 0x4
module config:
  module 0 offset               : 0x0
  module 0 size                 : 0x3000
module 1 offset               : 0x3000
  module 1 size                 : 0x1000
module 2 offset               : 0x4000
  module 2 size                 : 0x1000
module 3 offset               : 0x5000
  module 3 size                 : 0x1000
--------------------region control------------------
area index                      : 0x1
error area count                : 0x2
```

运行区控制信息内容：

```
====================run region======================
region offset                   : 0x4b400
region size                     : 0x25800
--------------------region config-------------------
total area                      : 0xa
history area                    : 0x5
error area                      : 0x2
area config:
  used module count             : 0x4
module config:
  module 0 offset               : 0x0
  module 0 size                 : 0x800
module 1 offset               : 0x800
  module 1 size                 : 0x800
module 2 offset               : 0x1000
  module 2 size                 : 0x1000
module 3 offset               : 0x2000
  module 3 size                 : 0x1000
--------------------region control------------------
area index                      : 0x4
error area count                : 0x0
```

表2-2 字段及含义

| 分区 | 字段 | 含义 |
| --- | --- | --- |
| boot region | region offset | 当前区域相对于快照区起始地址的偏移。 |
|  | region size | 当前数据区大小。 |
| region config | total area | 可以储存数据的区域总数。 |
|  | history area | 用于储存历史数据的区域数。 |
|  | error area | 用于储存异常数据的区域数。 |
|  | used module count | 每个区域中包含的模块数。 |
|  | module config | 每个模块对应的偏移和大小。偏移值相对于所在区域的起始地址。 |
| region control | area index | 用于记录本次热复位数据的区域编号。 |
|  | error area count | 本次启动时检测到的未被导出的异常数量。 |
|  | area N control info | 包含每个区域的控制信息。当前只使用7 个：; • 0~4用于历史队列。; • 5、6用于异常队列。 |
|  | flag | 本区域队列类型：; • 0：未使用。; • 1：BIOS标识的历史队列。; • 2：BIOS标识的异常队列。; • 3：DDR历史队列。; • 4：DDR异常队列。 |
|  | tag exception type module id exception id reset number | 本区域信息状态：; • 0：未使用。; • 1：使用，初始化。; • 2：使用，无异常。; • 3：使用，有异常。 异常类型： 启动区显示STARTUP_EXCEPTION （0x2c）。 运行区显示last reset reason。 模块ID： 启动区显示module id。 运行区无该字段。 异常码： 启动区显示exception id。 运行区无该字段。 具体异常码信息请参见产品的《黑匣子错误码信息列表》。 记录本次信息时的热复位计数。 |

说明

-  7个area N control info信息块被分为两个队列。0~4用于历史队列，5、6用于异常队列。历史队列遵循循环覆盖原则，覆盖使用当前的队列。异常队列遵循读清原则，只有将内容读取后，才会将队列清空重新使用。

-  快照只有在区域的error area count非零时才会被黑匣子导出。导出后，本区域对应的error area count会被清零。再次热复位后，如果无新的异常记录，则不会导出快照。

-  启动区异常，需要关注三个数据： module id、exception type、exception id。运行区只需关注exception type。

-  异常码为0xA8**EFFF的STARTUP_EXCEPTION或RUN_EXCEPTION记录，为模块默认快照异常码，代表该模块不支持快照，但BIOS启动时检测到了该模块出现过异常。更多异常类型介绍请参考A.3 异常类型说明。

2.1.2.2 数据

所有模块信息有相同的头信息结构，头信息之后是模块各自记录的内容。

表2-3 数据字段及含义

| 字段 | 含义 |
| --- | --- |
| magic | 识别用魔鬼数字。模块自己定义。 |
| version | 版本号。模块自己定义。 |
| module id | 模块ID。 |
| is used | 本区域是否有被使用（记录数据）。; • 0：未使用。后续数据不会被输出。; • 1：使用。 |
| err code | 异常码。 |
| reason | 具体异常原因。 |
| hot reset index | 记录本模块信息时的热复位计数。 |

说明

控制信息区中[area N control info]中记录的reset number与area N的数据区中模块记录的hot reset index值必定相等。不相等代表模块写数据的区域有误。

2.2 快照导出

Ascend EP 场景

快照日志存在以下导出方式：

-  被动导出

– msnpureport工具检测到Device设备启动异常后，导出快照。

标志为：导出路径+/hisi_logs/device-x/history.log中记录有设备丢失异常 （DEVICE_LTO_EXCEPTION）。

– msnpureport工具检测到Device设备心跳丢失异常后，导出快照。

标志为：导出路径+/hisi_logs/device-x/history.log中记录有设备心跳异常 （DEVICE_HBL_EXCEPTION）。

-  主动导出

设备热复位时，若快照数据中有异常信息：

– Device侧黑匣子会上报快照数据至用户态进程，用户态进程会解析数据成明文并落盘成文件。

– Host侧执行msnpureport工具，导出快照。

标志为：导出路径+/hisi_logs/device-x/history.log中记录有启动异常 （STARTUP_EXCEPTION）或运行异常（RUN_EXCEPTION）。

2.3 快照异常判定

以下异常判定的快照文件都是通过主动导出生成的。

2.3.1 快照日志异常判定

1. 分别查看启动区（boot region）> 控制信息（region control）和运行区（run region）> 控制信息（region control）中的“error area count”字段的值。

– 0：表示没有异常。

– 1：表示area 5有异常。

– 2：表示area 5和area 6有异常。

2. 查看有异常的区域（area 5或者area 6）下面各模块的信息（如BIOS INFO）。

– “is used”的值为非0x1，表示该模块未启用快照日志功能。

– “is used”的值为0x1，“err code”为0x0，表示该模块无异常。

– “is used”的值为0x1，“err code”为非0x0，表示该模块有异常。

3. 根据“err code”的值查询产品的《黑匣子错误码信息列表》，可以找到具体的异常描述。

---

## 3 FAQ

3 FAQ

3.1 kernel log解析失败

3.1 kernel log 解析失败

现象故障

解析kernel log时存在错误打印，时间戳目录下未生成log/kernel.log文件。

图3-1 解析kernel log 时的错误打印信息

原因分析

当系统中存在模块频繁刷dmesg日志时，会出现存储kernel log的内存与cache中数据不一致的情况，此时通过黑匣子导出的内存存在未及时刷新的错误数据，导致解析失败。出现此问题的典型场景之一即为OOM异常导出场景（存在频繁刷日志的情况，并且会在此时导出kernel log数据）。

解决方案

通过msnpureport尝试多次导出，通过kbox.txt文件中的内容查看OOM信息。

---

## A 附录

A 附录

A.1 msnpureport 工具使用

工具介绍

msnpureport工具部署在Host侧，该工具有以下用途：

-  导出Device侧相关日志和文件。

包括slog日志、syslog日志（Device侧驱动内核日志）、黑匣子、stackcore文件和事件调度模块的维测信息。导出的日志和文件将存储到运行msnpureport工具的路径下以时间戳命名的子目录中，且slog日志、syslog日志、黑匣子、 stackcore文件和事件调度模块的维测信息分别存储到slog、message、 hisi_logs、stackcore和system_info文件夹下。

-  导出Host侧驱动日志。

-  查询Device侧系统类日志级别。

-  设置Device侧系统类日志级别。

说明

-  msnpureport工具仅适用于Ascend EP场景。

-  不支持多个用户同时运行msnpureport工具。

-  msnpureport工具不支持增量导出日志，如果用户想避免老旧日志的影响，提高问题定位的效率，可以定期通过msnpureport工具获取Device侧日志，并自行制作脚本实现日志去重处理。

导出Device 侧的相关日志和文件

步骤1 登录Host侧服务器。

步骤2 获取msnpureport工具。

msnpureport工具在驱动Driver的安装目录下，路径为“Driver安装目录/driver/tools/msnpureport”。

步骤3 在某个有读、写、执行权限的目录（如“/var/log/npu/report”，下文以此路径为

例）下执行如下命令，运行msnpureport工具。

Driver安装目录/driver/tools/msnpureport [options]

须知

在加锁的目录下（使用lsattr命令查看目录属性，有“i”选项的为加锁目录），用户没有权限运行msnpureport工具。如果用户想在该目录下运行msnpureport工具，可以通过chattr -i <加锁的目录>命令，将目录的“i”选项撤销。工具运行完后建议通过 chattr +i <加锁的目录>命令，将目录的“i”选项加上。为了安全起见，不建议在加锁目录中运行工具。

其中[options]支持的参数及解释请参见表A-1。

表A-1 参数说明

| 参数 | 说明 | 举例 |
| --- | --- | --- |
| 不指定任何参数 | 导出所有日志和文件，包括：; • slog日志。; • syslog日志。; • stackcore文件，记录Device 进程coredump信息。; • 黑匣子日志。; • 事件调度模块的维测信息。; • Host侧驱动日志。 | Driver安装目录/driver/tools/msnpureport |
| -a或--all | 导出所有日志、文件以及黑匣子设备事件信息，包括：; • slog日志。; • syslog日志。; • stackcore文件，记录Device 进程coredump信息。; • 黑匣子日志、黑匣子设备事件信息。; • 事件调度模块的维测信息。; • Host侧驱动日志。 | Driver安装目录/driver/tools/msnpureport -a |
| -f或--force | 导出所有日志、文件以及黑匣子相关信息，包括：; • slog日志。; • syslog日志。; • stackcore文件，记录Device 进程coredump信息。; • 黑匣子日志、黑匣子设备事件信息、黑匣子存储空间中的历史维测信息。; • 事件调度模块的维测信息。; • Host侧驱动日志。 | Driver安装目录/driver/tools/msnpureport -f |
| -t或--type | 指定导出的日志类型，取值为：; • 0：导出所有类型日志，包括slog日志、syslog日志、 stackcore文件、黑匣子日志、事件调度模块的维测信息、Host侧驱动日志。; • 1：slog日志、syslog日志和事件调度模块的维测信息、 驱动proc信息。; • 2：黑匣子日志、黑匣子设备事件信息、黑匣子存储空间中的历史维测信息。; • 3：stackcore文件，用于记录Device进程coredump信息。; • 4：vmcore文件。; • 5：驱动proc信息。 | Driver安装目录/driver/tools/msnpureport -t 1 |
| 注： 导出的日志和文件保存路径分别为：; • slog日志、Host侧驱动日志：slog目录; • syslog日志：message目录; • stackcore文件：stackcore目录; • 黑匣子日志、黑匣子设备事件信息、黑匣子存储空间中的历史维测信息、vmcore 文件：hisi_logs目录; • 事件调度模块的维测信息、驱动proc信息：system_info目录 |  |  |

----结束

导出日志说明

msnpureport工具运行成功后，Device侧的相关日志和文件被导出到Host侧，并存储到当前目录（如“/var/log/npu/report”）下以时间戳命名的文件夹中，具体如下：

-  slog日志：“/var/log/npu/report/*/slog”，“*”为时间戳，其具体日志目录如下：

| 存储目录 | 说明 |
| --- | --- |
| dev-os-id/debug/device-os/device-os_*.log | Device侧系统进程产生的调试日志，包括用户态日志和内核态日志。 |
| dev-os-id/run/device-os/device-os_*.log | Device侧系统进程产生的运行日志。 |
| dev-os-id/run/event/event_*.log | Device侧系统进程产生的EVENT日志。 |
| dev-os-id/security/device-os/device-os_*.log | Device侧系统进程产生的安全日志。 |
| dev-os-id/debug/device-app-pid/device-app-pid_*.log | Device侧应用类日志。仅当Device侧应用类日志回传到Host侧失败时，才会在Device侧存储该日志。 |
| dev-os-id/run/device-app-pid/device-app-pid_*.log | Device侧应用类日志。仅当Device侧应用类日志回传到Host侧失败时，才会在Device侧存储该日志。 |
| dev-os-id/security/device-app-pid/device-app-pid_*.log | Device侧应用类日志。仅当Device侧应用类日志回传到Host侧失败时，才会在Device侧存储该日志。 |
| dev-os-id/debug/device-id/device-id_*.log | Device侧非Control CPU上的系统类日志。 |
| dev-os-id/slogd/slogdlog | 维测日志。记录日志工具自身的运行信息，用于日志工具自身问题定位。 |
| 注：上述日志中id和pid分别代表Device ID和进程ID，请以实际为准；日志文件中的“*”表示该日志文件创建时的时间戳。 |  |

-  syslog日志：“/var/log/npu/report/*/message”

syslog日志表示调用syslog接口记录Device侧其他组件产生的日志，“*”为时间戳。

-  黑匣子：“/var/log/npu/report/*/hisi_logs”

导出的黑匣子日志、黑匣子的设备事件信息和黑匣子存储空间中的历史维测信息、vmcore文件均保存在该目录下，“*”为时间戳。

-  stackcore文件：“/var/log/npu/report/*/stackcore”

-  事件调度模块的维测信息：“/var/log/npu/report/*/system_info”，“*”为时间戳。

查询和设置Device 侧slog 系统类日志级别

步骤1 登录Host侧服务器。

步骤2 获取msnpureport工具。

msnpureport工具在驱动Driver的安装目录下，路径为“Driver安装目录/driver/tools/msnpureport”。

步骤3 在某个有读、写、执行权限的目录（如“/var/log/npu/report”）下，执行如下命令

查询和设置日志级别。

Driver安装目录/driver/tools/msnpureport [options]

Driver安装目录/driver/tools/msnpureport [options] -d <device-id>

其中[options]为查询和设置日志级别的各个参数，[options]各个参数及其他参数的解释请参见表A-2。

说明

非昇腾虚拟化实例（AVI）容器场景下，执行命令行时，需增加--docker参数标识为容器内执行命令。例如：

Driver安装目录/driver/tools/msnpureport --docker -r

表A-2 参数说明

| 参数 | 说明 | 举例 |
| --- | --- | --- |
| -g <level>或 --global <level> | 设置全局级的日志级别。; • debug：表示DEBUG级别。; • info：表示INFO级别。; • warning：表示WARNING级别。; • error：表示ERROR级别。; • null：表示NULL级别，不输出日志。 | Driver安装目录/driver/tools/msnpureport -g info |
| -m <module:level>或 --module <module:level> | 设置模块级的日志级别。; • module：模块名称。例如SLOG 等。可使用-r参数查询模块。; • level：模块级别。取值为： – debug：表示DEBUG级别。 – info：表示INFO级别。 – warning：表示WARNING级别。 – error：表示ERROR级别。 – null：表示NULL级别，不输出日志。 | Driver安装目录/driver/tools/msnpureport -m SLOG:error |
| -e <level>或 --event <level> | 设置是否开启Event日志。; • enable：开启Event日志。; • disable：不开启Event日志。 | Driver安装目录/driver/tools/msnpureport -e disable |
| -d <device-id>或 --device <device-id> | 指定逻辑ID，默认为0。通过指定逻辑ID设置对应的Device的日志级别。 逻辑ID的获取方式请参见逻辑ID。 | Driver安装目录/driver/tools/msnpureport -g warning -d 1 |

| 参数 | 说明 | 举例 |
| --- | --- | --- |
| -r或--request | 查询Device侧slog系统类日志的级别，包括全局级、模块级和是否开启 Event日志。如果不指定Device ID， 默认查询Device 0的日志级别。 | Driver安装目录/driver/tools/msnpureport -r 查询后显示的级别示例如下： The system log level of device_id:0 is as follows: [global] INFO [event] ENABLE [module] SLOG:INFO IDEDD:INFO DVPP:INFO CCE:INFO HDC:INFO DRV:INFO MDCDEFAULT:INFO DEVMM:INFO KERNEL:INFO LIBMEDIA:INFO ASCENDDK:INFO ROS:INFO HCCP:INFO ROCE:INFO PROFILING:INFO APP:INFO TDT:INFO MD:INFO MB:INFO ME:INFO BBOX:INFO TS:INFO TSDUMP:INFO LP:INFO |
| -h或--help | 用于打印帮助信息。 | Driver安装目录/driver/tools/msnpureport -h |

----结束

逻辑ID

-  执行如下命令，查询所有芯片的映射关系信息，获取所有设备ID（NPU ID，即物理ID）和逻辑ID（Chip Logic ID ）对应关系。

npu-smi info -m

回显如下，“Chip Logic ID ”即为逻辑ID。

```
NPU ID                         Chip ID                        Chip Logic ID                  Chip Name
2                              0                              0                              Ascend xxx
2                              1                              -                              Mcu
4                              0                              1                              Ascend xxx
4                              1                              -                              Mcu
6                              0                              2                              Ascend xxx
6                              1                              -                              Mcu
7                              0                              3                              Ascend xxx
7                              1                              -                              Mcu
```

-  执行如下命令，查询指定NPU物理ID的逻辑ID对应关系。（可通过执行ls /dev/davinci*命令获取NPU物理ID。例如：显示/dev/davinci0，表示NPU物理ID为 0。）

命令原型：npu-smi info -t phyid-remap -p phy_id

使用样例：npu-smi info -t phyid-remap -p 8

回显如下，“Chip Logic ID ”即为逻辑ID。

```
Chip Physical ID              :8
Chip Logic ID                 :6
NPU ID                        :8
Chip ID                       :0
```

-  直接判断。

使用npu-smi info命令查看到的“NPU”字段的值即为物理ID，将查询到的物理 ID从小到大排列，用0123...n编号即可得到对应的逻辑ID。例如查询到的物理ID为 “0，1，4，5”，那么对应逻辑ID则为“0，1，2，3”。

A.2 连续导出Device 侧的日志和文件

当执行模型训练时，如果Device侧出现异常，会导致无法连接Device侧，因此将不能通过msnpureport工具导出Device侧的日志和文件（msnpureport工具导出的Device侧日志和文件具体请参见A.1 msnpureport工具使用章节）。此时可以在执行训练之前，在Host侧运行msnpureport_auto_export.sh脚本连续导出Device侧的日志和文件，确保能够获取到Device异常前的所有日志文件，便于定位问题。

说明

-  该功能仅适用于Ascend EP场景。

-  msnpureport_auto_export.sh脚本不支持容器场景，部署容器时，禁止将 msnpureport_auto_export.sh脚本映射到容器内。

-  不支持多个用户同时运行msnpureport_auto_export.sh脚本。

-  在异常场景下，可能会出现连续导出Device侧日志和文件失败的情况。

-  如果用户想要终止导出Device侧日志和文件或者模型训练完成，需要使用“Ctrl+c”或kill -15 pid命令结束进程。其中pid代表连续导出日志和文件的脚本进程ID，可以通过ps -elf | grep msnpureport_auto_export.sh命令进行查询。

操作步骤

步骤1 登录Host侧服务器。

步骤2 获取msnpureport_auto_export.sh脚本。

msnpureport_auto_export.sh脚本在驱动Driver的安装目录下，路径为“Driver安装目录/driver/tools/msnpureport_auto_export.sh”。

步骤3 在某个有执行权限的目录（如“/home/work”）下执行如下命令，运行脚本。

Driver安装目录/driver/tools/msnpureport_auto_export.sh <timeInterval> <logAbsolutePathCapacity> <logAbsolutePath>

命令示例：/usr/local/Ascend/driver/tools/msnpureport_auto_export.sh 2 10 /home/log/

须知

在加锁的目录下（使用lsattr命令查看目录属性，有“i”选项的为加锁目录），用户没有权限运行msnpureport_auto_export.sh脚本。如果用户想在该目录下运行该脚本，可以通过chattr -i <加锁的目录>命令，将目录的“i”选项撤销。脚本运行完后建议通过chattr +i <加锁的目录>命令，将目录的“i”选项加上。为了安全起见，不建议在加锁目录中运行脚本。

其中各参数解释如表A-3所示：

表A-3 参数说明

| 参数 | 说明 |
| --- | --- |
| <timeInterval > | 导出Device侧日志和文件的间隔时间。取值为大于0的整数，单位是s，如：2s。 |
| <logAbsolutePathCapaci ty> | 导出Device侧日志和文件的存储目录容量。取值为大于等于2的整数，单位是G，如：10G。 |
| <logAbsolutePath> | 导出Device侧日志和文件的存储路径（任意的绝对路径）。如：“/home/log/”。 |

脚本运行成功后，Device侧日志和文件将存储在运行脚本时指定的存储路径下（如“/home/log/”），如果不存在该目录，会自动进行创建；如果存在则直接存储。该目录下会自动创建如下子目录：

表A-4 主要目录及文件说明

| 目录 | 说明 |
| --- | --- |
| msnpureport_log_new | 导出Device侧日志和文件的存储目录。该目录下包含如下子目录：; • hisi_logs; • message; • slog; • stackcore; • system_info 其中hisi_logs目录下的history.log文件和message目录下的 message.log文件是在Device侧的同名文件中进行老化的， 所以每次导出之后需要将导出内容追加到同一目录下的 history_new.log和message_new.log文件中并进行去重，来获取所有日志文件。 其他目录的日志文件在Device侧是以时间戳命名的，是通过删除较早时间戳的日志文件进行老化的，所以每次导出之后只需将导出内容拷贝覆盖就可以获取所有日志文件。 |
| msnpureport_log_old | 老化的日志和文件的存储目录。 如果msnpureport_log_new目录存储的日志容量超过运行脚本时指定的存储目录容量的一半（如10/2=5G），将自动清空msnpureport_log_old目录下的日志和文件，再将 msnpureport_log_new目录下存储的日志和文件全部移动到 msnpureport_log_old目录下。 |

----结束

A.3 异常类型说明

说明

如下是系统已经支持的所有异常类型说明。当系统出现异常时，根据昇腾AI处理器的型号会返回对应场景的异常类型。

表A-5 异常类型说明

| 异常类型 | 异常类型值 | 异常描述 |
| --- | --- | --- |
| DEVICE_COLDBOOT | 0x0 | 冷启动，无异常启动。 |
| BIOS_EXCEPTION | 0x1 | BIOS启动异常，前一次启动BIOS异常。 |
| DEVICE_HOTBOOT | 0x2 | 按键热复位。 |
| ABNORMAL_EXCEPTION | 0x10 | 未感知到的硬件异常，如DDR总线异常。 |
| TSENSOR_EXCEPTION | 0x1f | SOC温保复位。 |
| PMU_EXCEPTION | 0x20 | PMU过流、欠压、过温引起的硬件复位。 |
| DDR_CRITICAL_EXCEPTION | 0x22 | DDR Critical异常复位，如DDR颗粒超温复位。 |
| CHIP_EXCEPTION | 0x23 | 芯片异常复位。 |
| OS_PANIC | 0x24 | Panic，如访问非法地址。 |
| OS_OOM | 0x2a | OOM异常。 |
| OS_COMM | 0x2b | 通信异常。 |
| STARTUP_EXCEPTION | 0x2c | 模块启动异常。 |
| HEARTBEAT_EXCEPTION | 0x2d | 模块心跳异常。 |
| RUN_EXCEPTION | 0x2e | 模块运行异常。 |
| HDR_EXCEPTION | 0x2f | 模块快照异常 |
| LPM_EXCEPTION | 0x32 | LPM异常。 |
| TS_EXCEPTION | 0x33 | TS异常。 |
| MICROWATT_EXCEPTION | 0x34 | MICROWAIT异常。 |
| DVPP_EXCEPTION | 0x35 | DVPP异常。 |
| DRIVER_EXCEPTION | 0x36 | DRIVER异常。 |
| TEE_EXCEPTION | 0x38 | TEEOS异常。 |
| LPFW_EXCEPTION | 0x39 | LPFW异常。 |
| ATF_EXCEPTION | 0x3c | ATF异常。 |
| TOOLCHAIN_EXCEPTION | 0x3f | TOOLCHAIN异常。 |
| DEVICE_LTO_EXCEPTION | 0x8a | 设备启动超时。 |
| DEVICE_HBL_EXCEPTION | 0x8b | 设备心跳丢失。 |
| DEVICE_HDC_EXCEPTION | 0x8e | HDC连接异常。 |
