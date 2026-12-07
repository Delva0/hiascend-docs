# HDK 26.1.0 Atlas A2 Blackbox Log Reference (ZH)

> Version: `HDK 26.1.0` | Sections: 11 | Source: https://www.hiascend.com/document/HDK/llms.txt

## Table of Contents

1. 日志介绍
2. 快照头部内容
3. 控制信息
4. 数据
5. 快照导出
6. 异常类型说明
7. kernel log解析失败
8. 头部内容
9. 打点区内容
10. 快照日志异常判定
11. 快照打点异常判定

---

## 日志介绍

本节介绍黑匣子日志文件如何使用，可以参考以下步骤操作。

1. 进入黑匣子日志存放目录。
  黑匣子日志是通过msnpureport工具导出的，导出方法请参见对应的《Atlas 系列硬件产品 msnpureport 工具使用指南(https://gitcode.com/cann/driver/tree/master/docs/zh/msnpureport)》。存放目录是运行msnpureport工具的所在路径（如“/var/log/npu/report”）。

  Ascend EP场景下，命令示例如下：

  cd /var/log/npu/report/2025-06-30-16-23-59/hisi_logs

  "/var/log/npu/report/"：运行msnpureport工具的所在路径，请根据实际情况修改。 2025-06-30-16-23-59：运行msnpureport工具生成的时间戳目录，请根据实际情况修改。 hisi_logs下面存在device-id文件夹及device_info.txt文件。 device-id：表示Device设备的ID号，保存对应设备的异常信息。 device_info.txt：记录了设备信息。

2. 查看history.log文件。
  找到出现异常的设备device-id子目录，查看该目录下history.log日志。history.log日志格式及说明如下。

```
[2025-06-30-16:23:59.263763] system exception code [0x68020002]: ModuleName [DRIVER], ExceptionReason [DEVICE_HBL_EXCEPTION],  TimeStamp  [20250630162359-263763000].
```

**表1 history.log文件内容字段及含义**

| 字段 | 含义 |
| --- | --- |
| [2025\-06\-30\-16:23:59.263763] | 异常文件落盘的时间。 |
| system exception code [0x68020002] | 模块上报的异常码 [0x68020002]。异常码详情可参见对应版本的《黑匣子错误码信息列表(https://support.huawei.com/enterprise/zh/ascend\-computing/ascend\-hdk\-pid\-252764743?category=troubleshooting&subcategory=troubleshooting)》。 |
| ModuleName [DRIVER] | 异常上报的模块名称 [驱动]。 |
| ExceptionReason [DEVICE\_HBL\_EXCEPTION] | 模块上报的异常原因 [设备心跳丢失]。 |
| TimeStamp [20250630162359\-263763000] | 异常上报的时间戳 [20250630162359\-263763000]。 |

  history.log到达30000条时会启动日志老化，删除最早的20000条信息，已及对应的文件夹。 Ascend EP场景下，对于ModuleName [AP]，ExceptionReason [OS_OOM]异常，history.log中TimeStamp记录的是运行导出工具时获取到的时间戳，实际异常上报的时间戳需要在步骤3中的bbox/bbox_info.txt内查看。

3. 查看具体模块异常日志。
  根据异常上报时间戳信息（如TimeStamp[20250630162359-263763000]）打开日志目录，目录名称即为时间戳（20250630162359-263763000），模块的具体异常信息保存在该目录下。文件说明如下所示。

**表2 日志文件路径及内容说明（昇腾AI处理器）**

| 文件相对路径 | 文件内容 |
| --- | --- |
| DONE | 黑匣子日志记录状态。 |
| bbox | 黑匣子静态预留空间维测数据目录。 |
| bbox/bbox\_info.txt | 记录黑匣子基本信息。 |
| bbox/[module].txt | 记录模块[module]的异常信息，如ts.txt。 |
| bbox/kbox.txt | 记录部分Kernel日志和内核信息，如堆栈信息。 |
| bbox/os | OS维测信息。 |
| bbox/os/os\_info.txt | 记录OS基本信息。 |
| bbox/os/regs | 记录OS关注的寄存器信息。 |
| bbox/os/regs/reset\_regs.txt | 记录复位寄存器信息。 |
| log | 各类日志目录。 |
| log/imu\_boot.log | 记录IMU启动日志。 |
| log/imu\_run.log | 记录IMU运行日志。 |
| log/uefi\_boot.log | 记录UEFI启动日志。 |
| log/kernel.log | 记录OS内核日志信息。 |
| log/ts.log | 记录TS日志信息。 |
| log/slog/debug/device\_fw.log | Device侧非Control CPU上的系统类日志。 |
| log/slog/debug/device\_os.log | Device侧Control CPU上系统进程产生的调试日志。 |
| log/slog/run/device\_os.log | Device侧Control CPU上系统进程产生的运行日志。 |
| log/slog/run/event.log | Device侧Control CPU上系统进程产生的EVENT日志。 |
| log/slog/security/device\_os.log | Device侧Control CPU上系统进程产生的安全日志。 |
| mntn | 模块独立维测数据目录。 |
| mntn/ddr\_mntn.txt | 记录DDR维测数据。 |
| mntn/pmu.reg | 记录PMU寄存器信息。 |
| mntn/chip\_dfx\_min.txt | 记录最小集的chip dfx寄存器。 |
| mntn/chip\_dfx\_full.txt | 记录全量集的chip dfx寄存器。 |
| mntn/hbm.txt | 记录片上内存启动日志。 |
| mntn/snapshot.txt | 记录DDR初始化成功之前的启动快照区日志。 |
| mntn/bios\_hiss\-r52.txt | 记录BIOS启动完成前的打点数据。 |
| mntn/hboot.txt | 记录片上内存初始化之前的hboot日志。 |
| snapshot | 快照信息目录。 |
| snapshot/hdr.log | 记录快照信息。 |
| snapshot/hdr\_status.txt | 记录快照打点信息。 |

- Device侧

  - 当黑匣子日志落盘过程中出现log-daemon进程异常时，日志内容是不可控的，存在丢失风险。
  - 当黑匣子日志存放路径（/var/log/npu/hisi_logs目录）所在磁盘空间不足时，无法生成黑匣子日志。
  - 当日志路径下的总文件大小超过MNTN_LOGSPACE_SIZE的配置值时，系统将循环删除时间最早的文件。
- Host侧

  - Ascend EP场景下，运行msnpureport工具的所在路径（如“/var/log/npu/report”）的磁盘空间不足时，无法生成黑匣子日志。
  - DONE文件记录3种状态：

    - STARTING：异常上报流程处理中，异常日志正在导出。
    - FILEDONE：异常上报流程处理完成，异常日志导出正常，异常信息保存完整。
    - PROCFAIL：异常上报流程处理完成，异常日志导出失败，异常信息保存不完整。

---

## 快照头部内容

快照头部信息内容：

```
====================head info=======================
magic                           : 0xeaea2020
version                         : 0x100
reset count                     : 0x97
```

**表1 快照头部信息字段及含义**

| 字段 | 含义 |
| --- | --- |
| magic | 用来识别快照功能的魔数字，固定值为0xeaea2020。 |
| version | 版本号，例如当前版本号为1.0。 |
| reset count | 当前环境热复位计数。 |

---

## 控制信息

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

**表1 字段及含义**

| 分区 | 字段 | 含义 |
| --- | --- | --- |
| boot region | region offset | 当前区域相对于快照区起始地址的偏移。 |
| boot region | region size | 当前数据区大小。 |
| region config | total area | 可以存储数据的区域总数。 |
| region config | history area | 用于存储历史数据的区域数。 |
| region config | error area | 用于存储异常数据的区域数。 |
| region config | used module count | 每个区域中包含的模块数。 |
| region config | module config | 每个模块对应的偏移和大小。偏移值相对于所在区域的起始地址。 |
| region control | area index | 用于记录本次热复位数据的区域编号。 |
| region control | error area count | 本次启动时检测到的未被导出的异常数量。 |
| region control | area N control info | 包含每个区域的控制信息。当前只使用7个： 0~4用于历史队列。 5、6用于异常队列。 |
| region control | flag | 本区域队列类型： 0：未使用。 1：BIOS标识的历史队列。 2：BIOS标识的异常队列。 3：DDR历史队列。 4：DDR异常队列。 |
| region control | tag | 本区域信息状态： 0：未使用。 1：使用，初始化。 2：使用，无异常。 3：使用，有异常。 |
| region control | exception type | 异常类型： 启动区显示STARTUP\_EXCEPTION（0x2c）。 运行区显示last reset reason。 |
| region control | module id | 模块ID： 启动区显示module id。 运行区无该字段。 |
| region control | exception id | 异常码： 启动区显示exception id。 运行区无该字段。 具体异常码信息请参见对应版本的《黑匣子错误码信息列表(https://support.huawei.com/enterprise/zh/ascend\-computing/ascend\-hdk\-pid\-252764743?category=troubleshooting&subcategory=troubleshooting)》。 |
| region control | reset number | 记录本次信息时的热复位计数。 |

- 7个area N control info信息块被划分为两个队列。0~4用于历史队列，5、6用于异常队列。

  - 历史队列遵循循环覆盖原则，覆盖使用当前的队列。
  - 异常队列遵循读清原则，只有将内容读取后，才会将队列清空重新使用。
- 快照只有在区域的error area count非零时才会由黑匣子导出。导出后，本区域对应的error area count会被清零。再次热复位后，如果无新的异常记录，则不会导出快照。
- 启动区异常，需要关注三个数据：module id、exception type、exception id。运行区只需关注exception type。
- 异常码为0xA8**EFFF的STARTUP_EXCEPTION或RUN_EXCEPTION记录，为模块默认快照异常码，代表该模块不支持快照，但BIOS启动时检测到了该模块出现过异常。更多异常类型介绍请参考  异常类型说明
。

---

## 数据

所有模块信息有相同的头信息结构，头信息之后是模块各自记录的内容。

**表1 数据字段及含义**

| 字段 | 含义 |
| --- | --- |
| magic | 识别用魔数字。模块自己定义。 |
| version | 版本号。模块自己定义。 |
| module id | 模块ID。 |
| is used | 本区域是否被使用（记录数据）。 0：未使用。后续数据不会被输出。 1：使用。 |
| err code | 异常码。 |
| reason | 具体异常原因。 |
| hot reset index | 记录本模块信息时的热复位计数。 |

控制信息区中[area N control info]中记录的reset number与area N的数据区中模块记录的hot reset index值必定相等。不相等表示模块写数据的区域有误。

---

## 快照导出

##### Ascend EP场景

快照日志存在以下导出方式：

- 被动导出

  - msnpureport工具检测到Device设备启动异常后，导出快照。
    标志为：导出路径/hisi_logs/device-x/history.log中记录有设备丢失异常（DEVICE_LTO_EXCEPTION）。

  - msnpureport工具检测到Device设备心跳丢失异常后，导出快照。
    标志为：导出路径/hisi_logs/device-x/history.log中记录有设备心跳异常（DEVICE_HBL_EXCEPTION）。

- 主动导出
  设备热复位时，若快照数据中有异常信息，Device侧黑匣子会上报快照数据至用户态进程，用户态进程会解析数据成明文并落盘成文件。在Host侧执行msnpureport工具，导出快照。

  标志为：导出路径/hisi_logs/device-x/history.log中记录有启动异常（STARTUP_EXCEPTION）或运行异常（RUN_EXCEPTION）。

- 设备启动异常和心跳异常，为被动导出，不会存在实时的控制数据，需要热复位后生成。
- 快照导出的判定条件为：

  - 启动打点区：type [history] + rw status [wait read] + exception [true]。
  - 启动日志区：控制信息中error area count不为0，且控制信息队列中有flag值为0x4。
- 快照上报为启动异常还是运行异常的判定条件为：热复位计数最小的异常。
- Ascend EP场景下，日志记录在<msnpureport导出路径>/hisi_logs/device-x/<时间戳目录>/snapshot/hdr.log。
- 快照日志内容记录在：导出路径/hisi_logs/device-x/<时间戳目录>/snapshot/hdr.log。
- 快照打点内容记录在：导出路径/hisi_logs/device-x/<时间戳目录>/snapshot/hdr_status.txt。

---

## 异常类型说明

如下是系统已经支持的所有异常类型说明。当系统出现异常时，根据昇腾AI处理器的型号会返回对应场景的异常类型。

**表1 异常类型说明**

| 异常类型 | 异常类型值 | 异常描述 |
| --- | --- | --- |
| DEVICE\_COLDBOOT | 0x0 | 冷启动、无异常启动。 |
| BIOS\_EXCEPTION | 0x1 | BIOS启动异常、前一次启动BIOS异常。 |
| DEVICE\_HOTBOOT | 0x2 | 按键热复位。 |
| ABNORMAL\_EXCEPTION | 0x10 | 未感知到的硬件异常，如DDR总线异常。 |
| TSENSOR\_EXCEPTION | 0x1f | SOC温保复位。 |
| PMU\_EXCEPTION | 0x20 | PMU过流、欠压、过温引起的硬件复位。 |
| DDR\_CRITICAL\_EXCEPTION | 0x22 | DDR Critical异常复位，如DDR颗粒超温复位。 |
| CHIP\_EXCEPTION | 0x23 | 芯片异常复位。 |
| OS\_PANIC | 0x24 | Panic，如访问非法地址。 |
| OS\_OOM | 0x2a | OOM异常。 |
| OS\_COMM | 0x2b | 通信异常。 |
| STARTUP\_EXCEPTION | 0x2c | 模块启动异常。 |
| HEARTBEAT\_EXCEPTION | 0x2d | 模块心跳异常。 |
| RUN\_EXCEPTION | 0x2e | 模块运行异常。 |
| HDR\_EXCEPTION | 0x2f | 模块快照异常。 |
| LPM\_EXCEPTION | 0x32 | LPM异常。 |
| TS\_EXCEPTION | 0x33 | TS异常。 |
| MICROWATT\_EXCEPTION | 0x34 | MICROWATT异常。 |
| DVPP\_EXCEPTION | 0x35 | DVPP异常。 |
| DRIVER\_EXCEPTION | 0x36 | DRIVER异常。 |
| TEE\_EXCEPTION | 0x38 | TEEOS异常。 |
| LPFW\_EXCEPTION | 0x39 | LPFW异常。 |
| ATF\_EXCEPTION | 0x3c | ATF异常。 |
| TOOLCHAIN\_EXCEPTION | 0x3f | TOOLCHAIN异常。 |
| DEVICE\_LTO\_EXCEPTION | 0x8a | 设备启动超时。 |
| DEVICE\_HBL\_EXCEPTION | 0x8b | 设备心跳丢失。 |
| DEVICE\_HDC\_EXCEPTION | 0x8e | HDC连接异常。 |

---

## kernel log解析失败

##### 故障现象

解析kernel log时存在错误打印；时间戳目录下未生成log/kernel.log文件。

图1 解析kernel log时的错误打印信息

##### 原因分析

当系统中存在模块频繁写入dmesg日志时，会出现存储kernel log的内存与cache中数据不一致的情况，因此通过黑匣子导出的内存存在未及时刷新的错误数据，导致解析失败。出现此问题的典型场景之一即为OOM异常导出场景（存在频繁刷日志的情况，并且会在此时导出kernel log数据）。

##### 解决方案

通过msnpureport尝试多次导出；通过kbox.txt文件中的内容查看OOM信息。

---

## 头部内容

头部信息内容：

```
====================head info=======================
magic                           : 0x48445253
version                         : 0x100
```

**表1 头部信息字段及含义**

| 字段 | 含义 |
| --- | --- |
| magic | 用来识别快照功能的魔数字，固定值为0x48445253。 |
| version | 版本号。例如当前版本号为1.0。 |

配置信息内容：

```
--------------------config info---------------------
region offset                   : 0x71000
region size                     : 0x7800
area total num                  : 0xa
area used num                   : 0x5
block total num                 : 0x80
block used num                  : 0x44
```

**表2 配置信息字段及含义**

| 字段 | 含义 |
| --- | --- |
| region offset | 当前区域相对于快照区起始地址的偏移。 |
| region size | 当前数据区大小。 |
| area total num | 可以存储数据的区域总数。当前最大是10。 |
| area used num | 用于存储历史数据的区域数。 |
| block total num | 数据区域内总分块数。当前最大是128。 |
| block used num | 数据区域内使用到的分块数，从0开始连续使用。 |

控制信息内容：

```
--------------------control info--------------------
area index                      : 0x1
[area 0 control info]
reset num                     : 0xc
type                          : current
rw status                     : writing
[area 1 control info]
reset num                     : 0x8
type                          : history
rw status                     : wait read
exception                     : false
...
```

**表3 控制信息字段及含义**

| 字段 | 含义 |
| --- | --- |
| area index | 用于记录下次热复位数据的区域编号，用于BIOS搬移。 |
| reset num | 本次启动热复位编号。 |
| type | 本区域类型，分为current、history、unused。 current：当前打点区。 history：历史打点区，记录前几次的打点数据。 unused：未使用。 |
| rw status | 读写状态。 init：未使用。 writing：正在写入，用于当前打点区。 wait read：等待bbox导出，本次导出后，状态会变更为read done。 read done：已导出数据。 |
| exception | 是否有异常。 true：本区域有异常。 false：本区域无异常。 |

- area 0固定为当前打点数据区，area 1~4为历史打点数据区。
- 本功能只关注历史打点数据区的异常。当前区可能还在继续打点，无法识别。
- 快照异常判定请参考  快照异常判定
。

---

## 打点区内容

记录各个组件的打点内容

```
====================area 0==========================
magic                           : 0x42494f53
block id                        : 0x1
exception id                    : 0xa8280002
expect status                   : 0x46
current status                  : 0x46
arg1                            : 0x0
arg2                            : 0xc
```

**表1 打点字段及含义**

| 字段 | 含义 |
| --- | --- |
| magic | 识别用魔数字。模块自己定义。 |
| block id | 模块对应的块号。 |
| exception id | 模块异常码。进入异常场景前预写入，用于异常场景的识别。具体异常码信息请参见对应的《黑匣子错误码信息列表(https://support.huawei.com/enterprise/zh/ascend\-computing/ascend\-hdk\-pid\-252764743?category=troubleshooting&subcategory=troubleshooting)》。 |
| expect status | 期望的最终打点值。 |
| current status | 当前打点值。 |
| arg1 | 辅助参数1。模块可自由定义使用。 |
| arg2 | 辅助参数2。模块可自由定义使用。 |

- 当current status不等于expect status时，即判定为存在异常，详细信息可通过查找异常码表来识别异常场景。
- 因为本功能用于多核多系统异常识别，所以一个area中可能存在多个block异常，需要对每个异常进行分析，每个异常点都有对应的异常码，详细信息可通过查找异常码表来识别异常场景。

---

## 快照日志异常判定

1. 分别查看启动区（boot region）> 控制信息（region control）和运行区（run region）> 控制信息（region control）中的“error area count”字段的值。

  - 0：表示没有异常。
  - 1：表示area 5有异常。
  - 2：表示area 5和area 6有异常。
2. 查看有异常的区域（area 5或者area 6）下面各模块的信息（如BIOS INFO）。

  - “is used”的值为非0x1，表示该模块未启用快照日志功能。
  - “is used”的值为0x1，“err code”为0x0，表示该模块无异常。
  - “is used”的值为0x1，“err code”为非0x0，表示该模块有异常。
3. 根据“err code”的值查询对应版本的《黑匣子错误码信息列表(https://support.huawei.com/enterprise/zh/ascend-computing/ascend-hdk-pid-252764743?category=troubleshooting&subcategory=troubleshooting)》，可以找到具体的异常描述。

---

## 快照打点异常判定

1. 遍历查看【head info】->【control info】下每个area的控制信息。

  - 当前写入区：“type”为current。
  - 已导出异常区：“type”为history，“rw status”为read done，“exception”为true。
  - 本次导出异常区：“type”为history，“rw status”为wait read，“exception”为true。
2. 只关注“本次导出异常区”，找到对应区域，遍历下面的block信息。

  - current status == expect status时，打点正常。
  - current status != expect status时，即判定为模块存在异常。
3. 根据异常模块的“exception id”的值查询对应版本的《黑匣子错误码信息列表(https://support.huawei.com/enterprise/zh/ascend-computing/ascend-hdk-pid-252764743?category=troubleshooting&subcategory=troubleshooting)》，可以找到具体的异常描述。
