# HDK 25.2.x Atlas A3 npu-smi Command Reference (ZH)

> Version: `HDK 25.2.x` | Sections: 142 | Source: HDK 25.2.x Atlas A3 npu-smi Command Reference (ZH) (HDK 25.2.x, official PDF)

## Table of Contents

1. 1 简介
2. 2 用户必读
3. 3 查询帮助
4. 4 查询npu-smi工具版本
5. 5.1 信息查询帮助
6. 5.2 查询基本信息
7. 5.3 查询NPU的详细信息
8. 5.4 查询指定芯片信息
9. 5.5 查询所有芯片监测数据
10. 5.6 查询指定芯片监测数据
11. 5.7 查询所有NPU设备
12. 5.8 查询所有芯片映射关系信息
13. 5.9 查询所有芯片常用信息
14. 5.10 查询所有芯片闪存信息
15. 5.11 查询指定芯片闪存信息
16. 5.12 查询所有芯片内存信息
17. 5.13 查询指定芯片内存信息
18. 5.14 查询所有芯片统计信息
19. 5.15 查询指定芯片统计信息
20. 5.16 查询所有芯片温度
21. 5.17 查询指定芯片温度
22. 5.18 查询所有芯片功率
23. 5.19 查询指定芯片功率
24. 5.20 查询所有芯片电压
25. 5.21 查询指定芯片电压
26. 5.22 查询所有芯片健康状态
27. 5.23 查询指定芯片健康状态
28. 5.24 查询MCU监测信息
29. 5.25 查询所有芯片的SSH使能状态
30. 5.26 查询指定芯片的SSH使能状态
31. 5.27 查询所有芯片ECC错误计数
32. 5.28 查询指定芯片ECC错误计数
33. 5.29 查询ECC使能状态
34. 5.30 查询p2p使能状态
35. 5.31 查询指定芯片boot区
36. 5.32 查询指定芯片传感器信息
37. 5.33 查询指定芯片系统时间
38. 5.34 查询NPU与MCU之间的I2C通道是否正常
39. 5.35 查询产品类型
40. 5.36 查询指定芯片的产品类型
41. 5.37 查询指定芯片的Matrix进程监测数据
42. 5.38 查询用户证书
43. 5.39 查询用户自定义信息
44. 5.40 查询AI芯片的IP信息
45. 5.41 查询所有芯片的PCIe误码计数
46. 5.42 查询指定芯片的PCIe误码计数
47. 5.43 查询所有芯片的容器共享模式
48. 5.44 查询指定芯片的容器共享模式
49. 5.45 查询指定芯片的算力等级
50. 5.46 查询指定芯片的AI CPU和control CPU的数量
51. 5.47 查询所有芯片的AI CPU、control CPU和data CPU数量
52. 5.48 查询指定芯片的AI CPU、control CPU和data CPU数量
53. 5.49 查询KMSAgent进程的服务状态
54. 5.50 查询NPU设备首次上电的时间
55. 5.51 查询所有芯片的进程占用内存
56. 5.52 查询指定芯片的进程占用内存
57. 5.53 查询指定芯片异步拷贝的业务数据长度
58. 5.54 根据芯片的物理id查询对应的Logic ID、NPU ID和Chip ID信息
59. 5.55 查询PKCS使能状态
60. 5.56 查询所有芯片BAR空间拷贝使能状态
61. 5.57 查询指定芯片BAR空间拷贝使能状态
62. 5.58 查询风扇模式
63. 5.59 查询风扇调速比
64. 5.60 查询指定芯片MAC地址
65. 5.61 查询所有芯片MAC地址
66. 5.62 查询NPU工作模式
67. 5.63 查询启动介质
68. 5.64 查询多NPU的拓扑结构
69. 5.65 查询指定芯片超节点信息
70. 5.66 查询指定芯片die间SIO状态
71. 5.67 查询NPU指定芯片的HCCS链路信息
72. 5.68 查询NPU指定芯片端口的HCCS链路信息
73. 5.69 查询NPU指定芯片的HCCS链路拓扑信息
74. 5.70 查询NPU指定芯片端口的HCCS链路拓扑信息
75. 5.71 查询指定芯片的HCCS链路带宽
76. 5.72 查询CPU频率信息
77. 5.73 查询所有芯片的HCCS可用信用证数量
78. 5.74 查询指定芯片的HCCS可用信用证数量
79. 5.75 查询日志落盘持久化配置信息
80. 6.1 配置功能帮助
81. 6.2 收集日志
82. 6.3 复位标卡
83. 6.4 复位NPU
84. 6.5 设置MCU监测状态
85. 6.6 设置boot区
86. 6.7 设置机械硬盘上下电
87. 6.8 配置所有芯片的SSH使能状态
88. 6.9 配置指定芯片的SSH使能状态
89. 6.10 配置ECC使能状态
90. 6.11 配置用户证书
91. 6.12 配置用户自定义信息
92. 6.13 设置AI芯片的IP信息
93. 6.14 清除所有芯片的PCIe误码计数
94. 6.15 清除指定芯片的PCIe误码计数
95. 6.16 清除所有芯片ECC错误计数
96. 6.17 清除指定芯片ECC错误计数
97. 6.18 设置指定设备的所有芯片的容器共享模式
98. 6.19 设置指定设备的指定芯片的容器共享模式
99. 6.20 设置指定芯片的算力等级
100. 6.21 设置指定芯片的AI CPU数量
101. 6.22 设置所有芯片的AI CPU、control CPU和data CPU数量
102. 6.23 设置指定芯片的AI CPU、control CPU和data CPU数量
103. 6.24 密钥吊销
104. 6.25 设置KMSAgent进程的服务状态
105. 6.26 设置指定芯片异步拷贝的业务数据长度
106. 6.27 设置PKCS的使能状态
107. 6.28 设置所有芯片BAR空间拷贝使能状态
108. 6.29 设置指定芯片BAR空间拷贝使能状态
109. 6.30 设置风扇模式
110. 6.31 设置风扇调速比
111. 6.32 设置指定芯片MAC地址
112. 6.33 设置指定芯片的休眠时间
113. 6.34 设置启动介质
114. 6.35 设置CPU频率
115. 6.36 设置日志落盘持久化功能开关模式
116. 6.37 设置持续收集所有设备的日志
117. 6.38 设置结束日志落盘进程并清除配置
118. 7.1 升级功能帮助
119. 7.2 查询固件升级状态
120. 7.3 查询固件版本信息
121. 7.4 升级固件
122. 7.5 生效固件
123. 8.1 清除功能帮助
124. 8.2 清除所有芯片ECC错误计数
125. 8.3 清除指定芯片ECC错误计数
126. 9.1 查询算力切分模式
127. 9.2 查询算力切分模板信息
128. 9.3 查询指定设备的算力切分模板信息
129. 9.4 查询指定芯片的vNPU
130. 9.5 查询vNPU的配置恢复使能状态
131. 9.6 设置算力切分模式
132. 9.7 创建指定芯片的vNPU
133. 9.8 销毁指定芯片的vNPU
134. 9.9 设置vNPU的配置恢复使能状态
135. 9.10 复位vNPU
136. 10.1 获取CSR
137. 10.2 预置/更新TLS证书
138. 10.3 查看证书信息
139. 10.4 设置证书过期阈值
140. 10.5 读取证书过期阈值
141. 10.6 恢复证书默认过期阈值
142. 10.7 查询是否烧录rootkey根证书

---

## 1 简介

1 简介

npu-smi是NPU的系统管理工具，可以用于收集设备信息，查看设备健康状态，对设备进行配置以及执行固件升级、清除设备信息等功能。

驱动安装过程中会默认安装npu-smi工具。待安装完成后，npu-smi放置在“/usr/local/sbin/”和“/usr/local/bin/”路径下。

须知

- 本文“部署场景”中的“Y”表示支持，“N”表示不支持，“NA”表示不涉及。

- 本文中使用示例仅供参考，具体打印信息请以实际环境为准。

- 不支持多线程并发使用npu-smi命令。

---

## 2 用户必读

2 用户必读

-  本文的命令回显信息主要以Atlas 9000 A3 SuperPoD 集群算力系统为示例，仅供用户参考，请以实际查询的回显信息为准。

-  命令执行场景释义：

表2-1 命令执行场景释义

| 场景 | 说明 | 适用硬件 |
| --- | --- | --- |
| Linux物理机 | 物理机场景 | Atlas 900 A3 SuperPoD超节点、Atlas 9000 A3 SuperPoD 集群算力系统、Atlas 800T A3 超节点、Atlas 800I A3超节点、 A200T A3 Box8 超节点服务器 |
| Linux物理机容器 | 物理机映射容器场景 | Atlas 900 A3 SuperPoD超节点、Atlas 9000 A3 SuperPoD 集群算力系统、Atlas 800T A3 超节点、Atlas 800I A3超节点、 A200T A3 Box8 超节点服务器 |
| Linux虚拟机 | 直通虚拟机场景 | Atlas 900 A3 SuperPoD超节点、A200T A3 Box8 超节点服务器 |
| Linux虚拟机容器 | 直通虚拟机容器场景：物理机直通虚拟机后映射容器 | Atlas 900 A3 SuperPoD超节点、A200T A3 Box8 超节点服务器 |

说明

本文涉及的容器场景除特殊说明外，均指普通容器。

---

## 3 查询帮助

3 查询帮助

功能说明

npu-smi -h | --help用于显示工具的帮助信息。

命令格式

npu-smi -h

npu-smi --help

参数说明

无

使用指南

表3-1 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | Y root用户 | Y root用户 |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

显示npu-smi工具的帮助信息。

npu-smi -h Usage: npu-smi <Command|-h|-v> [Options...]

```
npu-smi Command:
        -h            This command's help information
        --help        This command's help information
        -v            Show npu-smi version information
        info          Show hardware details
        set           Modify device configuration properties
        clear         Clear device information
        upgrade       Upgrade MCU firmware
```

输出说明

表3-2 打印信息说明

| 字段 | 说明 |
| --- | --- |
| -h | 命令的帮助信息。 |
| --help | 命令的帮助信息。 |
| -v | npu-smi版本信息。 |
| info | 显示硬件详细信息。 |
| set | 修改设备配置属性。 |
| clear | 清除设备信息。 |
| upgrade | 升级MCU固件。 |

---

## 4 查询npu-smi工具版本

4 查询npu-smi 工具版本

功能说明

npu-smi -v用于查询npu-smi工具的版本信息。

命令格式

npu-smi -v

参数说明

无

使用指南

表4-1 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | NA root用户 | NA root用户 |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询npu-smi的版本信息。

npu-smi -v

npu-smi version: 25.2.0

输出说明

表4-2 打印信息说明

| 字段 | 说明 |
| --- | --- |
| npu-smi version | npu-smi的版本信息。 |

---

## 5.1 信息查询帮助

5.1 信息查询帮助

功能说明

npu-smi info -h | --help用于显示信息查询命令的帮助信息。

命令格式

npu-smi info -h

npu-smi info --help

参数说明

无

使用指南

表5-1 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

显示信息查询命令的帮助信息。

npu-smi info -h Usage: npu-smi info <watch|proc|-h|-m|-l|-t type> [Options...]

```
Commands:
       watch          Show all device's status in scrolling format
       proc           Show device's matrix process status in scrolling format
       -h, --help     Show this help text and exit
       -m             Show all device's mapping information
       -l             Show all device's topology information
       -t type        Show information for type
                      type: board, flash, memory, usages, sensors, temp, power, volt, mac-addr,
                            common, health, product, ecc, ip, sys-time, i2c_check, work-mode,
                            ecc-enable, p2p-enable, ssh-enable, license, customized-info,
                            device-share, nve-level, aicpu-config, pcie-err, mcu-monitor,
                            err-count, boot-area, vnpu-mode, info-vnpu, vnpu-svm, cpu-num-cfg,
                            first-power-on-date, proc-mem, phyid-remap, vnpu-cfg-recover, key-manage,
                            template-info, pkcs-enable, p2p-mem-cfg, pwm-mode, pwm-duty-ratio,
                            boot-select, topo, hccs, sio-info, spod-info, tls-csr-get, tls-cert,
                            tls-cert-period, rootkey, hccs-bw, cpu-freq-up, sys-log-info, hccs-credit.
Options:
-i %d          Card ID
       -c %d          Chip ID
       -p %d          Chip Physical ID
```

输出说明

表5-2 打印信息说明

| 字段 | 说明 |
| --- | --- |
| watch | 显示设备的监测信息。 |
| proc | 显示芯片的Matrix进程监测数据。 |
| -h | 命令的帮助信息。 |
| --help | 命令的帮助信息。 |
| -m | 显示所有芯片的映射关系信息。 |
| -l | 显示所有NPU设备。 |
| -t type | 命令类型。 |
| -i %d | 设备id。 |
| -c %d | 芯片id。 |
| -p %d | 芯片物理id。 |

---

## 5.2 查询基本信息

5.2 查询基本信息

功能说明

npu-smi info用于查询所有设备的基本信息。

命令格式

npu-smi info

参数说明

无

使用指南

-  在空闲状态，由于TaiShan核启动加载，会有35M~45M的片上内存占用，属于正常现象。

-  当设备上未运行进程时，回显信息中会显示“No running processes found in NPU card_id”。

-  每个芯片上最多显示8个device侧SVM相关的进程信息。

-  在宿主机和特权容器场景下执行该命令时可查询到宿主机、普通容器、特权容器中运行的所有进程，在普通容器场景下执行该命令时仅能查询到普通容器中运行的所有进程。

- 
表5-3 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPo D超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3 超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询所有设备的基本信息。

npu-smi info

```
+------------------------------------------------------------------------------------------------+
| npu-smi 25.2.0                           Version: 25.2.0                                       |
+---------------------------+---------------+----------------------------------------------------+
| NPU   Name                | Health        | Power(W)    Temp(C)           Hugepages-Usage(page)|
| Chip  Phy-ID              | Bus-Id        | AICore(%)   Memory-Usage(MB)  HBM-Usage(MB)        |
+===========================+===============
+====================================================+
| 0     xxx                 | OK            | 183.2       48                0    / 0             |
| 0     0                   | 0000:9D:00.0  | 0           0    / 0          3161 / 65536         |
+------------------------------------------------------------------------------------------------+
| 0     xxx                 | OK            | -           48                0    / 0             |
| 1     1                   | 0000:9F:00.0  | 0           0    / 0          3132 / 65536         |
+===========================+===============
+====================================================+
| 1     xxx                 | OK            | 184.9       48                0    / 0             |
| 0     2                   | 0000:99:00.0  | 0           0    / 0          3161 / 65536         |
+------------------------------------------------------------------------------------------------+
| 1     xxx                 | OK            | -           49                0    / 0             |
| 1     3                   | 0000:9B:00.0  | 0           0    / 0          3132 / 65536         |
+===========================+===============
+====================================================+
| 3     xxx                 | OK            | 186.7       49                0    / 0             |
| 0     6                   | 0000:91:00.0  | 0           0    / 0          3148 / 65536         |
+------------------------------------------------------------------------------------------------+
| 3     xxx                 | OK            | -           48                0    / 0             |
| 1     7                   | 0000:93:00.0  | 0           0    / 0          3146 / 65536         |
+===========================+===============
+====================================================+
+---------------------------+---------------+----------------------------------------------------+
| NPU     Chip              | Process id    | Process name             | Process memory(MB)      |
+===========================+===============
+====================================================+
| No running processes found in NPU 0                                                            |
+===========================+===============
+====================================================+
| No running processes found in NPU 1                                                            |
+===========================+===============
+====================================================+
| No running processes found in NPU 3                                                            |
+===========================+===============
+====================================================+
```

输出说明

表5-4 打印信息说明

| 字段 | 说明 |
| --- | --- |
| npu-smi | npu-smi工具版本。 |
| Version | 驱动版本。 |
| NPU | 设备id。 |
| Name | 芯片名称。 |
| Health | 芯片的健康状态。 有如下五种状态：OK、Warning、 Alarm、Critical或UNKNOWN; • OK：正常; • Warning：一般告警; • Alarm：重要告警; • Critical：紧急告警; • UNKNOWN：该设备不存在或未启动 |
| Power(W) | 芯片功率。 说明当Chip id为0时，Power(W)显示的功率为 NPU的总功率；当Chip id为1时，功耗显示为; - 。 |
| Temp(C) | 芯片温度（单位：°C）。 说明由于芯片本体、TIM材料形变、结构公差、上层应用等差异，芯片间会呈现温度差异，无过温告警则不影响功能和性能。 |
| Hugepages-Usage(page) | 大页内存占比（单位：page），每一个 page的大小是2048KB。 |
| Chip | 芯片id。 |
| Phy-ID | NPU芯片的物理id。 |
| Bus-Id | BUS id。 |
| AICore(%) | AICore占用率。 |
| Memory-Usage(MB) | DDR内存占比。 |
| HBM-Usage(MB) | 片上内存占比，无业务下系统会占用一部分内存。 |
| Process id | 进程id。 |
| Process name | 进程名称。 |
| Process memory(MB) | 进程占用的内存（单位：MB）。 |

说明

在非容器场景下执行npu-smi info命令后，回显信息的最后一行如果显示如下提醒，说明驱动包未完整安装，请重新安装驱动包。

[WARNING]The driver package may not be completely installed, which may cause function abnormal. Please reinstall it.

---

## 5.3 查询NPU的详细信息

5.3 查询NPU 的详细信息

功能说明

npu-smi info -t board -i id用于查询NPU的详细信息。

命令格式

npu-smi info -t board -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

查询Compatibility前NPU固件和NPU驱动的安装、升级必须生效。

表5-5 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0的具体信息。

npu-smi info -t board -i 0

```
NPU ID                         : 0
    Product Name                   : NA
    Model                          : NA
    Manufacturer                   : Huawei
    Serial Number                  : NA
    Software Version               : 25.2.0
Firmware Version               : 7.2.11.0.218
    Compatibility                  : OK
    Board ID                       : 0x70
    Main Board ID                  : 0x18
    PCB ID                         : B
    BOM ID                         : 2
    PCIe Bus Info                  : 0000:9D:00.0
    Slot ID                        : 0
    Class ID                       : NA
    PCI Vendor ID                  : 0x19E5
    PCI Device ID                  : 0xD803
    Subsystem Vendor ID            : 0x19E5
    Subsystem Device ID            : 0x3000
    Chip Count                     : 2
```

输出说明

表5-6 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id。 |
| Product Name | 产品名称。 |
| Model | 产品型号。 |
| Manufacturer | 生产厂家。 |
| Serial Number | 产品序列号。 |
| Software Version | NPU驱动版本。 |
| Firmware Version | NPU固件版本。 说明非root用户查询NPU固件版本，查询结果为 NA。 |
| Compatibility | NPU驱动和NPU固件兼容性。; • OK：驱动和固件兼容。; • NOK：驱动和固件不兼容。; • UNKNOWN：驱动和固件配套关系未知。; • NOT SUPPORT：不支持查询驱动和固件兼容关系。 说明非root用户查询驱动和固件兼容关系，查询结果为NOT SUPPORT。 |
| Main Board ID | 主板id。 |
| Board ID | 单板id。 |
| PCB ID | PCB版本编号。 |
| BOM ID | BOM版本编号。 |
| PCIe Bus Info | PCIe总线信息。 |
| Slot ID | 槽位号信息。 |
| Class ID | 类型id。 |
| PCI Vendor ID | PCI制造商id。 |
| PCI Device ID | PCI设备id。 |
| Subsystem Vendor ID | 子系统制造商id。 |
| Subsystem Device ID | 子系统设备id。 |
| Chip Count | 芯片个数。 |

---

## 5.4 查询指定芯片信息

5.4 查询指定芯片信息

功能说明

npu-smi info -t board -i id -c chip_id用于查询设备某一芯片的详细信息。

命令格式

npu-smi info -t board -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

该命令不支持在非root用户下查询NPU的Firmware Version。

表5-7 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中编号为0的芯片的详细信息。

npu-smi info -t board -i 0 -c 0

```
NPU ID                         : 0
        NPU Name                       ：9392
        Chip ID                        : 0
        Chip Name                      : xxx
        Chip Version                   : V1
        Board ID                       : 0xb0
        PCB ID                         : NA
        BOM ID                         : 1
        VDie ID                        : C081A664 8040F48E 3D9D6432 D2528485 144301E3
        NDie ID                        : 00000000 00000000 00000000 00000000 00000000
        Chip Position ID               : 0
        PCIe Bus Info                  : 0000:85:00.0
        Firmware Version               : 7.3.3.0.309
```

输出说明

表5-8 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id。 |
| NPU Name | 该模组上的NPU型号。 |
| Chip ID | 芯片id。 |
| Chip Name | 芯片名称。 |
| Chip Version | 芯片版本。 |
| Board ID | 单板id。 |
| PCB ID | PCB版本编号，取值固定显示为NA。 |
| BOM ID | BOM版本编号。 |
| VDie ID | 芯片VDie编号。 |
| NDie ID | 芯片NDie编号。 |
| Chip Position ID | 芯片位置。 |
| PCIe Bus Info | PCIe总线信息。 |
| Firmware Version | 固件版本。 |

---

## 5.5 查询所有芯片监测数据

5.5 查询所有芯片监测数据

功能说明

npu-smi info watch用于查询所有设备上所有芯片（MCU芯片除外）的监测数据。

npu-smi info watch -i id用于查询指定设备上所有芯片（MCU芯片除外）的监测数据。

命令格式

npu-smi info watch

npu-smi info watch -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

-  该命令在开启profiling时不支持查询AI Core(%)，返回值为0，实际无意义。

-  该命令不支持查询MCU芯片的监测数据。

表5-9 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

```
●
查询所有设备上所有芯片的监测数据。
npu-smi info watch
NpuID(Idx)  ChipId(Idx) Pwr(W)      Temp(C)     AI Core(%)  AI Cpu(%)   Ctrl Cpu(%) Memory(%)
Memory BW(%)
0           0           185.4       48          0           0           0           0           0
0           1           -           48          0           0           1           0           0
1           0           184.4       48          0           0           0           0           0
1           1           -           48          0           0           0           0           0
3           0           189.4       49          0           0           0           0           0
3           1           -           49          0           0           0           0           0
0           0           185.4       48          0           0           0           0           0
0           1           -           48          0           0           0           0           0
1           0           183.5       48          0           0           1           0           0
1           1           -           48          0           0           0           0           0
3           0           189.6       49          0           0           0           0           0
3           1           -           49          0           0           2           0           0
0           0           184.1       48          0           0           0           0           0
0           1           -           48          0           0           0           0           0
1           0           183.8       48          0           0           1           0           0
1           1           -           48          0           0           2           0           0
3           0           188.2       49          0           0           0           0           0
3           1           -           49          0           0           2           0           0
●
查询指定设备上所有芯片的监测数据。
npu-smi info watch -i 0
NpuID(Idx)  ChipId(Idx) Pwr(W)      Temp(C)     AI Core(%)  AI Cpu(%)   Ctrl Cpu(%) Memory(%)
Memory BW(%)
0           0           185.0       48          0           0           3           0           0
0           1           -           48          0           0           1           0           0
0           0           183.4       48          0           0           0           0           0
0           1           -           48          0           0           0           0           0
0           0           185.1       48          0           0           2           0           0
0           1           -           48          0           0           1           0           0
0           0           184.4       48          0           0           0           0           0
0           1           -           48          0           0           0           0           0
```

输出说明

表5-10 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NpuID(Idx) | 设备id。 |
| ChipId(Idx) | 芯片id。 |
| Pwr(W) | 功率（单位：W）。 说明当Chip id为0时，Pwr(W)显示的功率为NPU 的总功率；当Chip id为1时，功耗显示为 - 。 |
| Temp(C) | 温度（单位：°C）。 |
| AI Core(%) | AI Core占用率。 |
| AI Cpu(%) | AI Cpu占用率。 |
| Ctrl Cpu(%) | Ctrl Cpu占用率。 |
| Memory(%) | 片上内存占用率。 |
| Memory BW(%) | 片上内存带宽占用率。 |

---

## 5.6 查询指定芯片监测数据

5.6 查询指定芯片监测数据

功能说明

npu-smi info watch -i id -c chip_id -d delay_seconds -s watch_type用于查询指定芯片的监测数据。

命令格式

npu-smi info watch -i id -c chip_id -d delay_seconds -s watch_type

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片 id。 该命令不支持指定MCU的Chip ID。 |
| delay_seconds | 每轮查询延迟时长，单位为秒。取值范围为1~100，默认为1 秒。 |
| watch_type | 监测类型。可以多个参数同时使用。; • p代表功率; • t代表温度; • a代表AI Core占用率; • i代表AI Cpu占用率; • c代表Ctrl Cpu占用率; • m代表内存占用率; • b代表内存带宽占用率 |

使用指南

该命令在开启profiling时不支持查询AI Core(%)，返回值为0，实际无意义。

表5-11 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | NA root用户 | NA root用户 |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0编号为0的芯片的监测数据。

npu-smi info watch -i 0 -c 0 -d 5 -s ptaicmb

```
NpuID(Idx)  ChipId(Idx) Pwr(W)      Temp(C)     AI Core(%)  AI Cpu(%)   Ctrl Cpu(%) Memory(%)
Memory BW(%)
0           0           185.7       48          0           0           0           0           0
0           0           183.8       48          0           0           0           0           0
0           0           184.9       48          0           0           0           0           0
0           0           184.1       48          0           0           0           0           0
0           0           183.9       48          0           0           0           0           0
0           0           184.1       48          0           0           0           0           0
```

输出说明

表5-12 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NpuID(Idx) | 设备id。 |
| ChipId(Idx) | 芯片id。 |
| Pwr(W) | 功率（单位：W）。 说明当Chip id为0时，Pwr(W)显示的功率为NPU 的总功率；当Chip id为1时，功耗显示为 - 。 |
| Temp(C) | 温度（单位：°C）。 |
| AI Core(%) | AI Core占用率。 |
| AI Cpu(%) | AI Cpu占用率。 |
| Ctrl Cpu(%) | Ctrl Cpu占用率。 |
| Memory(%) | 片上内存占用率。 |
| Memory BW(%) | 片上内存带宽占用率。 |

---

## 5.7 查询所有NPU设备

5.7 查询所有NPU 设备

功能说明

npu-smi info -l用于查询所有NPU设备。

命令格式

npu-smi info -l

参数说明

无

使用指南

表5-13 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询所有NPU设备的相关信息。

npu-smi info -l

```
Total Count                    : 1
NPU ID                         : 0
        Chip Count                     : 2
```

输出说明

表5-14 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Total Count | 总个数。 |
| NPU ID | 设备id。 |
| Chip Count | 芯片个数（或die个数）。 |

---

## 5.8 查询所有芯片映射关系信息

5.8 查询所有芯片映射关系信息

功能说明

npu-smi info -m用于查询所有芯片的映射关系信息。

命令格式

npu-smi info -m

参数说明

无

使用指南

表5-15 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | N root用户 | N root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询目前所有芯片的映射关系信息。 npu-smi info -m

```
NPU ID           Chip ID             Chip Logic ID             Chip Phy-ID               Chip Name
0                0                   0                         0                         xxx
0                1                   1                         1                         xxx
0                2                   -                         -                         Mcu
1                0                   2                         2                         xxx
1                1                   3                         3                         xxx
1                2                   -                         -                         Mcu
2                0                   4                         4                         xxx
2                1                   5                         5                         xxx
2                2                   -                         -                         Mcu
3                0                   6                         6                         xxx
3                1                   7                         7                         xxx
3                2                   -                         -                         Mcu
```

输出说明

表5-16 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id。 说明 NPU ID回显为-1时，表示此NPU不可用，显示的芯片映射关系信息无效。 |
| Chip ID | 芯片id。 |
| Chip Logic ID | 芯片逻辑id。 |
| Chip Phy-ID | NPU芯片的物理id。 |
| Chip Name | 芯片名称。 |

---

## 5.9 查询所有芯片常用信息

5.9 查询所有芯片常用信息

功能说明

npu-smi info -t common -i id用于查询所有芯片常用信息。

命令格式

npu-smi info -t common -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-17 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | NA root用户 | NA root用户 |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中所有芯片的常用信息。

```
npu-smi info -t common -i 0
        NPU ID                         : 0
        Chip Count                     : 2
Chip ID                        : 0
        Memory Usage Rate(%)           : 0
        HBM Usage Rate(%)              : 4
        Aicore Usage Rate(%)           : 0
        Aicore Freq(MHZ)               : 1850
        Aicore curFreq(MHZ)            : 800
        Aicore Count                   : 25
        Temperature(C)                 : 22
        NPU Real-time Power(W)         : 168.5
Chip ID                        : 1
        Memory Usage Rate(%)           : 0
        HBM Usage Rate(%)              : 4
        Aicore Usage Rate(%)           : 0
        Aicore Freq(MHZ)               : 1850
        Aicore curFreq(MHZ)            : 800
        Aicore Count                   : 25
        Temperature(C)                 : 21
        NPU Real-time Power(W)         : 168.5
Chip Name                      : mcu
        Temperature(C)                 : 28
```

输出说明

表5-18 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id。 |
| Chip Count | 芯片个数。 |
| Chip ID | 芯片id。 |
| Memory Usage Rate(%) | DDR内存占用率。 |
| HBM Usage Rate(%) | 片上内存占用率。 |
| Aicore Usage Rate(%) | Aicore占用率。 |
| Aicore Freq(MHZ) | Aicore频率（单位：MHz）。 |
| Aicore curFreq(MHZ) | Aicore当前频率（单位：MHz）。 |
| Aicore Count | Aicore个数。 |
| Temperature(C) | 温度（单位：°C）。 |
| NPU Real-time Power(W) | NPU实时功率（单位：W）。 |
| Chip Name | 芯片名称。 |

---

## 5.10 查询所有芯片闪存信息

5.10 查询所有芯片闪存信息

功能说明

npu-smi info -t flash -i id用于查询所有芯片的闪存信息。

命令格式

npu-smi info -t flash -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-19 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中所有芯片的闪存信息。

npu-smi info -t flash -i 0

```
NPU ID                         : 0
        Chip Count                     : 2
Flash Count                    : 1
Flash ID                       : 1730504
        Manufacturer ID                : 0xC8
        Capacity(MB)                   : 64
        Chip ID                        : 0
Flash Count                    : 1
Flash ID                       : 1730504
        Manufacturer ID                : 0xC8
        Capacity(MB)                   : 64
        Chip ID                        : 1
```

输出说明

表5-20 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id。 |
| Chip Count | 芯片个数。 |
| Flash Count | Flash个数。 |
| Flash ID | Flash id。 |
| Manufacturer ID | 制造商id。 |
| Capacity(MB) | 容量（单位：MB）。 |
| Chip ID | 芯片id。 |

---

## 5.11 查询指定芯片闪存信息

5.11 查询指定芯片闪存信息

功能说明

npu-smi info -t flash -i id -c chip_id用于查询某个芯片的闪存信息。

命令格式

npu-smi info -t flash -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

表5-21 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中编号为0的芯片的闪存信息。

npu-smi info -t flash -i 0 -c 0

```
Flash Count                    : 1
Flash ID                       : 1730504
        Manufacturer ID                : 0xC8
        Capacity(MB)                   : 64
```

输出说明

表5-22 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Flash Count | Flash个数。 |
| Flash ID | Flash id。 |
| Manufacturer ID | 制造商id。 |
| Capacity(MB) | 容量（单位：MB）。 |

---

## 5.12 查询所有芯片内存信息

5.12 查询所有芯片内存信息

功能说明

npu-smi info -t memory -i id用于查询所有芯片的内存信息。

命令格式

npu-smi info -t memory -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-23 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | NA root用户 | NA root用户 |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0的所有芯片的内存信息。

npu-smi info -t memory -i 0

```
NPU ID                         : 0
        Chip Count                     : 2
DDR Capacity(MB)               : 0
        DDR Clock Speed(MHz)           : 0
        HBM Capacity(MB)               : 65536
        HBM Clock Speed(MHz)           : 1600
        HBM Temperature(C)             : 44
        HBM Manufacturer ID            : 0x0
        Chip ID                        : 0
DDR Capacity(MB)               : 0
        DDR Clock Speed(MHz)           : 0
        HBM Capacity(MB)               : 65536
        HBM Clock Speed(MHz)           : 1600
        HBM Temperature(C)             : 44
        HBM Manufacturer ID            : 0x0
        Chip ID                        : 1
```

输出说明

表5-24 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id。 |
| Chip Count | 芯片个数。 |
| DDR Capacity(MB) | DDR容量（单位：MB）。 |
| DDR Clock Speed(MHz) | DDR时钟频率（单位：MHz）。 |
| HBM Capacity(MB) | 片上内存容量（单位：MB）。 说明片上内存为64G，无业务时系统占用4G。 |
| HBM Clock Speed(MHz) | 当前片上内存时钟频率（单位：MHz）。 |
| HBM Temperature(C) | 片上内存温度（单位：°C）。 |
| HBM Manufacturer ID | 片上内存制造商id。 |
| Chip ID | 芯片id。 |

---

## 5.13 查询指定芯片内存信息

5.13 查询指定芯片内存信息

功能说明

npu-smi info -t memory -i id -c chip_id用于查询某个芯片的内存信息。

命令格式

npu-smi info -t memory -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

表5-25 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | N root用户 | N root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中编号为0的芯片的内存信息。

npu-smi info -t memory -i 0 -c 0

```
DDR Capacity(MB)               : 0
        DDR Clock Speed(MHz)           : 0
        HBM Capacity(MB)               : 65536
        HBM Clock Speed(MHz)           : 1600
        HBM Temperature(C)             : 45
        HBM Manufacturer ID            : 0x0
```

输出说明

表5-26 打印信息说明

| 字段 | 说明 |
| --- | --- |
| DDR Capacity(MB) | DDR容量（单位：MB）。 |
| DDR Clock Speed(MHz) | DDR时钟频率（单位：MHz）。 |
| HBM Capacity(MB) | 片上内存容量（单位：MB）。 说明片上内存为64G，无业务时系统占用4G。 |
| HBM Clock Speed(MHz) | 当前片上内存时钟频率（单位：MHz）。 |
| HBM Temperature(C) | 片上内存温度（单位：°C）。 |
| HBM Manufacturer ID | 片上内存制造商id。 |

---

## 5.14 查询所有芯片统计信息

5.14 查询所有芯片统计信息

功能说明

npu-smi info -t usages -i id用于查询所有芯片的统计信息。

命令格式

npu-smi info -t usages -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

该命令在开启profiling时不支持查询Aicore Usage Rate(%)和Aivector Usage Rate(%)，返回值为0，实际无意义。

表5-27 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | NA root用户 | NA root用户 |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0所有芯片的统计信息。

npu-smi info -t usages -i 0

```
NPU ID                         : 0
        Chip Count                     : 2
DDR Capacity(MB)               : 0
        DDR Usage Rate(%)              : 0
        DDR Hugepages Total(page)      : 0
        DDR Hugepages Usage Rate(%)    : 0
        HBM Capacity(MB)               : 65536
        HBM Usage Rate(%)              : 4
        Aicore Usage Rate(%)           : 0
        Aivector Usage Rate(%)         : 0
        Aicpu Usage Rate(%)            : 0
        Ctrlcpu Usage Rate(%)          : 0
        DDR Bandwidth Usage Rate(%)    : 0
        HBM Bandwidth Usage Rate(%)    : 0
        Chip ID                        : 0
DDR Capacity(MB)               : 0
        DDR Usage Rate(%)              : 0
        DDR Hugepages Total(page)      : 0
        DDR Hugepages Usage Rate(%)    : 0
        HBM Capacity(MB)               : 65536
        HBM Usage Rate(%)              : 4
        Aicore Usage Rate(%)           : 0
        Aivector Usage Rate(%)         : 0
        Aicpu Usage Rate(%)            : 0
        Ctrlcpu Usage Rate(%)          : 0
        DDR Bandwidth Usage Rate(%)    : 0
        HBM Bandwidth Usage Rate(%)    : 0
        Chip ID                        : 1
```

输出说明

表5-28 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id。 |
| Chip Count | 芯片个数。 |
| DDR Capacity(MB) | DDR容量（单位：MB）。 |
| DDR Usage Rate(%) | DDR占用率。 |
| DDR Hugepages Total(page) | DDR大页容量（单位：page），每一个 page的大小是2048KB。 |
| DDR Hugepages Usage Rate(%) | DDR大页占用率。 |
| HBM Capacity(MB) | 片上内存容量。 |
| HBM Usage Rate(%) | 片上内存使用率，无业务下系统会占用一部分内存。 |
| Aicore Usage Rate(%) | Aicore占用率。 |
| Aivector Usage Rate(%) | Aivector占用率。 |
| Aicpu Usage Rate(%) | Aicpu占用率。 |
| Ctrlcpu Usage Rate(%) | Ctrlcpu占用率。 |
| DDR Bandwidth Usage Rate(%) | DDR带宽占用率。 |
| HBM Bandwidth Usage Rate(%) | 片上内存带宽占用率。 |
| Chip ID | 芯片id。 |

---

## 5.15 查询指定芯片统计信息

5.15 查询指定芯片统计信息

功能说明

npu-smi info -t usages -i id -c chip_id用于查询某个芯片的统计信息。

命令格式

npu-smi info -t usages -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

该命令在开启profiling时不支持查询Aicore Usage Rate(%)和Aivector Usage Rate(%)，返回值为0，实际无意义。

表5-29 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中编号为0的芯片的统计信息。

npu-smi info -t usages -i 0 -c 0

```
DDR Capacity(MB)               : 0
        DDR Usage Rate(%)              : 0
        DDR Hugepages Total(page)      : 0
        DDR Hugepages Usage Rate(%)    : 0
        HBM Capacity(MB)               : 65536
        HBM Usage Rate(%)              : 4
        Aicore Usage Rate(%)           : 0
        Aivector Usage Rate(%)         : 0
        Aicpu Usage Rate(%)            : 0
        Ctrlcpu Usage Rate(%)          : 1
        DDR Bandwidth Usage Rate(%)    : 0
        HBM Bandwidth Usage Rate(%)    : 0
```

输出说明

表5-30 打印信息说明

| 字段 | 说明 |
| --- | --- |
| DDR Capacity(MB) | DDR容量（单位：MB）。 |
| DDR Usage Rate(%) | DDR占用率。 |
| DDR Hugepages Total(page) | DDR大页容量（单位：page），每一个 page的大小是2048KB。 |
| DDR Hugepages Usage Rate(%) | DDR大页占用率。 |
| HBM Capacity(MB) | 片上内存容量（单位：MB）。 |
| HBM Usage Rate(%) | 片上内存占用率，无业务下系统会占用一部分内存。 |
| Aicore Usage Rate(%) | Aicore占用率。 |
| Aivector Usage Rate(%) | Aivector占用率。 |
| Aicpu Usage Rate(%) | Aicpu占用率。 |
| Ctrlcpu Usage Rate(%) | Ctrlcpu占用率。 |
| DDR Bandwidth Usage Rate(%) | DDR带宽占用率。 |
| HBM Bandwidth Usage Rate(%) | 片上内存带宽占用率。 |

---

## 5.16 查询所有芯片温度

5.16 查询所有芯片温度

功能说明

npu-smi info -t temp -i id用于查询所有芯片的温度。

命令格式

npu-smi info -t temp -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-31 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0的所有芯片的温度。

npu-smi info -t temp -i 0

```
NPU ID                         : 0
    Chip Count                     : 2
NPU Temperature (C)            : 38
    Chip ID                        : 0
NPU Temperature (C)            : 38
    Chip ID                        : 1
LM75A_TE (C)                   : 33
    LM75B_TE (C)                   : 32
    Chip Name                      : MCU
```

输出说明

表5-32 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id。 |
| Chip Count | 芯片个数。 |
| NPU Temperature (C) | NPU温度（单位：°C）。 |
| Chip ID | 芯片id。 |
| LM75A_TE (C) | 进风口温度（单位：°C）。 |
| LM75B_TE (C) | 出风口温度（单位：°C）。 |
| Chip Name | 芯片名称。 |

---

## 5.17 查询指定芯片温度

5.17 查询指定芯片温度

功能说明

npu-smi info -t temp -i id -c chip_id用于查询某个芯片的温度。

命令格式

npu-smi info -t temp -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-33 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

-  查询设备0中编号为0（NPU）的芯片的温度。 npu-smi info -t temp -i 0 -c 0 NPU Temperature (C)            : 81

-  查询设备0中编号为2（MCU）的芯片的温度。 npu-smi info -t temp -i 0 -c 2 LM75A_TE (C)                   : 52 LM75B_TE (C)                   : 55

输出说明

表5-34 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU Temperature (C) 说明 chip_id指定为NPU的Chip ID时输出该字段。 | NPU温度（单位：°C）。 |
| LM75A_TE (C) 说明 chip_id指定为MCU的Chip ID时输出该字段。 | 进风口温度（单位：°C）。 |
| LM75B_TE (C) 说明 chip_id指定为MCU的Chip ID时输出该字段。 | 出风口温度（单位：°C）。 |

---

## 5.18 查询所有芯片功率

5.18 查询所有芯片功率

功能说明

npu-smi info -t power -i id用于查询所有芯片的功率。

命令格式

npu-smi info -t power -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-35 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | N root用户 | N root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0的所有芯片的功率。

npu-smi info -t power -i 0

```
NPU ID                         : 0
        Chip Count                     : 2
NPU Real-time Power(W)         : 190.5
        Chip ID                        : 0
NPU Real-time Power(W)         : 190.5
        Chip ID                        : 1
```

输出说明

表5-36 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id |
| Chip Count | 芯片个数 |
| NPU Real-time Power(W) | NPU实时功率（单位：W） |
| Chip ID | 芯片id |

---

## 5.19 查询指定芯片功率

5.19 查询指定芯片功率

功能说明

npu-smi info -t power -i id -c chip_id用于查询某个芯片的功率。

命令格式

npu-smi info -t power -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

表5-37 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | NA root用户 | NA root用户 |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中编号为0的芯片功率。

npu-smi info -t power -i 0 -c 0

NPU Real-time Power(W)         : 152.4

输出说明

表5-38 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU Real-time Power(W) | NPU实时功率（单位：W）。 |

---

## 5.20 查询所有芯片电压

5.20 查询所有芯片电压

功能说明

npu-smi info -t volt -i id用于查询所有芯片的电压。

命令格式

npu-smi info -t volt -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

不支持查询MCU的电压。

表5-39 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0的所有芯片电压信息。

npu-smi info -t volt -i 0

```
NPU ID                         : 0
        Chip Count                     : 2
Voltage(V)                     : 0.72
        Chip ID                        : 0
Voltage(V)                     : 0.72
        Chip ID                        : 1
```

输出说明

表5-40 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id。 |
| Chip Count | 芯片个数。 |
| Chip ID | 芯片id。 |
| Voltage(V) | 电压值（单位：V）。 |

---

## 5.21 查询指定芯片电压

5.21 查询指定芯片电压

功能说明

npu-smi info -t volt -i id -c chip_id用于查询某个芯片的电压。

命令格式

npu-smi info -t volt -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

不支持查询MCU的电压。

表5-41 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | Y root用户 | Y root用户 |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中编号为0的芯片的电压。

npu-smi info -t volt -i 0 -c 0

Voltage(V)                     : 0.72

输出说明

表5-42 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Voltage(V) | 电压值（单位：V）。 |

---

## 5.22 查询所有芯片健康状态

5.22 查询所有芯片健康状态

功能说明

npu-smi info -t health -i id用于查询所有芯片的健康状态。

命令格式

npu-smi info -t health -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-43 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0所有芯片的健康状态。

npu-smi info -t health -i 0

```
NPU ID                         : 0
        Chip Count                     : 2
Health                         : OK
        Chip ID                        : 0
Health                         : OK
        Chip ID                        : 1
Health                         : Alarm
        Chip Name                      : MCU
```

输出说明

表5-44 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id。 |
| Chip Count | 芯片个数。 |
| Chip ID | 芯片id。 |
| Health | 芯片的健康状态。 有如下五种状态：OK、Warning、 Alarm、Critical或UNKNOWN; • OK：正常; • Warning：一般告警; • Alarm：重要告警; • Critical：紧急告警; • UNKNOWN：该设备不存在或未启动 |
| Chip Name | 芯片名称。 |

---

## 5.23 查询指定芯片健康状态

5.23 查询指定芯片健康状态

功能说明

npu-smi info -t health -i id -c chip_id用于查询某个芯片的健康状态。

命令格式

npu-smi info -t health -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-45 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中编号为0的芯片的健康状态。

```
npu-smi info -t health -i 0 -c 0
        Health Status                  : OK
        Error Code                     : NA
        Error Information              : NA
```

输出说明

表5-46 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Health Status | 芯片的健康状态。 有如下五种状态：OK、Warning、Alarm、Critical或 UNKNOWN。; • OK：正常; • Warning：一般告警; • Alarm：重要告警; • Critical：紧急告警; • UNKNOWN：该设备不存在或未启动 |
| Error Code | 错误码。 若打印信息中提示有错误码，请参考对应产品的《黑匣子错误码信息列表》或《健康管理故障定义》进行查看。 |
| Error Information | 错误信息。 |

---

## 5.24 查询MCU监测信息

5.24 查询MCU 监测信息

功能说明

npu-smi info -t mcu-monitor -i id -c chip_id用于查询MCU监测信息。

命令格式

npu-smi info -t mcu-monitor -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-47 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询MCU监测信息。 npu-smi info -t mcu-monitor -i 0 -c 1 This device does not support querying mcu-monitor.

输出说明

无

---

## 5.25 查询所有芯片的SSH使能状态

5.25 查询所有芯片的SSH 使能状态

功能说明

npu-smi info -t ssh-enable -i id用于查询所有芯片的SSH使能状态。

命令格式

npu-smi info -t ssh-enable -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-48 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0所有芯片的SSH使能状态。

npu-smi info -t ssh-enable -i 0 This device does not support querying ssh-enable.

输出说明

无

---

## 5.26 查询指定芯片的SSH使能状态

5.26 查询指定芯片的SSH 使能状态

功能说明

npu-smi info -t ssh-enable -i id -c chip_id用于查询某个芯片的SSH使能状态。

命令格式

npu-smi info -t ssh-enable -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-49 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | NA root用户 | NA root用户 |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0中编号为0的芯片的SSH使能状态。

npu-smi info -t ssh-enable -i 0 -c 0 This device does not support querying ssh-enable.

输出说明

无

---

## 5.27 查询所有芯片ECC错误计数

5.27 查询所有芯片ECC 错误计数

功能说明

npu-smi info -t ecc -i id用于查询所有芯片的ECC错误计数。

命令格式

npu-smi info -t ecc -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

该命令支持在物理机特权容器场景下使用。

表5-50 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0所有芯片的ECC错误统计。

```
npu-smi info -t ecc -i 0
        NPU ID                                   : 0
        Chip Count                               : 2
        HBM Single Bit Error Count               : 0
        HBM Double Bit Error Count               : 0
        HBM Single Bit Aggregate Total Err Cnt   : 0
        HBM Double Bit Aggregate Total Err Cnt   : 0
        HBM Single Bit Isolated Pages Count      : 0
        HBM Double Bit Isolated Pages Count      : 0
        HBM Single Bit Next-Isolated Pages Count : 0
        HBM Double Bit Next-Isolated Pages Count : 0
        Chip ID                                  : 0
        HBM Single Bit Error Count               : 0
        HBM Double Bit Error Count               : 0
        HBM Single Bit Aggregate Total Err Cnt   : 0
        HBM Double Bit Aggregate Total Err Cnt   : 0
        HBM Single Bit Isolated Pages Count      : 0
        HBM Double Bit Isolated Pages Count      : 0
        HBM Single Bit Next-Isolated Pages Count : 0
        HBM Double Bit Next-Isolated Pages Count : 0
        Chip ID                                  : 1
```

输出说明

表5-51 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id。 |
| Chip Count | 芯片个数。 |
| Chip ID | 芯片id。 |
| HBM Single Bit Error Count | 片上内存单比特当前错误计数。 |
| HBM Double Bit Error Count | 片上内存多比特当前错误计数。 |
| HBM Single Bit Aggregate Total Err Cnt | 片上内存生命周期内所有单比特错误数量。 |
| HBM Double Bit Aggregate Total Err Cnt | 片上内存生命周期内所有多比特错误数量。 |
| HBM Single Bit Isolated Pages Count | 片上内存单比特错误隔离内存页数量（预留字段，暂不使用，固定输出0）。 |
| HBM Double Bit Isolated Pages Count | 片上内存多比特错误隔离内存页数量。 |
| HBM Single Bit Next-Isolated Pages Count | 片上内存单比特错误待隔离内存页数量 （预留字段，暂不使用，固定输出0）。 说明待隔离内存页数量通过复位NPU、重启系统、 iBMC网管上下电或AC上下电操作刷新为隔离内存页数量。 |
| HBM Double Bit Next-Isolated Pages Count | 片上内存多比特错误待隔离内存页数量， 取值范围0~64。 说明待隔离内存页数量通过复位NPU、重启系统、 iBMC网管上下电或AC上下电操作刷新为隔离内存页数量。 |

说明

片上内存单比特当前错误计数、片上内存多比特当前错误计数、片上内存生命周期内所有单比特错误数量和片上内存生命周期内所有多比特错误数量的最大支持统计值均为4294967295。

---

## 5.28 查询指定芯片ECC错误计数

5.28 查询指定芯片ECC 错误计数

功能说明

npu-smi info -t ecc -i id -c chip_id用于查询某个芯片的ECC错误计数。

命令格式

npu-smi info -t ecc -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

该命令支持在物理机特权容器场景下使用。

表5-52 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中编号为0的芯片的ECC错误计数。

```
npu-smi info -t ecc -i 0 -c 0
        HBM Single Bit Error Count               : 0
        HBM Double Bit Error Count               : 0
        HBM Single Bit Aggregate Total Err Cnt   : 0
        HBM Double Bit Aggregate Total Err Cnt   : 0
        HBM Single Bit Isolated Pages Count      : 0
        HBM Double Bit Isolated Pages Count      : 0
        HBM Single Bit Next-Isolated Pages Count : 0
        HBM Double Bit Next-Isolated Pages Count : 0
```

输出说明

表5-53 打印信息说明

| 字段 | 说明 |
| --- | --- |
| HBM Single Bit Error Count | 片上内存单比特当前错误计数。 |
| HBM Double Bit Error Count | 片上内存多比特当前错误计数。 |
| HBM Single Bit Aggregate Total Err Cnt | 片上内存生命周期内所有单比特错误数量。 |
| HBM Double Bit Aggregate Total Err Cnt | 片上内存生命周期内所有多比特错误数量。 |
| HBM Single Bit Isolated Pages Count | 片上内存单比特错误隔离内存页数量（预留字段，暂不使用，固定输出0）。 |
| HBM Double Bit Isolated Pages Count | 片上内存多比特错误隔离内存页数量。 |
| HBM Single Bit Next-Isolated Pages Count | 片上内存单比特错误待隔离内存页数量 （预留字段，暂不使用，固定输出0）。 说明待隔离内存页数量通过复位NPU、重启系统、 iBMC网管上下电或AC上下电操作刷新为隔离内存页数量。 |
| HBM Double Bit Next-Isolated Pages Count | 片上内存多比特错误待隔离内存页数量， 取值范围0~64。 说明待隔离内存页数量通过复位NPU、重启系统、 iBMC网管上下电或AC上下电操作刷新为隔离内存页数量。 |

说明

片上内存单比特当前错误计数、片上内存多比特当前错误计数、片上内存生命周期内所有单比特错误数量和片上内存生命周期内所有多比特错误数量的最大支持统计值均为4294967295。

---

## 5.29 查询ECC使能状态

5.29 查询ECC 使能状态

功能说明

npu-smi info -t ecc-enable -i id用于查询NPU设备的ECC使能状态。

命令格式

npu-smi info -t ecc-enable -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-54 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0的ECC使能状态。

npu-smi info -t ecc-enable -i 0

HBM ECC-Enable Status          : True

输出说明

表5-55 打印信息说明

| 字段 | 说明 |
| --- | --- |
| HBM ECC-Enable Status | 片上内存的ECC使能状态。 有如下两种状态：False、True 默认状态为True。 |

---

## 5.30 查询p2p使能状态

5.30 查询p2p 使能状态

功能说明

npu-smi info -t p2p-enable -i id用于查询NPU设备的p2p使能状态。

命令格式

npu-smi info -t p2p-enable -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-56 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0的p2p使能状态。

npu-smi info -t p2p-enable -i 0 This device does not support querying p2p-enable.

输出说明

无

---

## 5.31 查询指定芯片boot区

5.31 查询指定芯片boot 区

功能说明

npu-smi info -t boot-area -i id -c chip_id用于查询某个芯片boot区。

命令格式

npu-smi info -t boot-area -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-57 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0中编号为0的boot区。

npu-smi info -t boot-area -i 0 -c 0 This device does not support querying boot-area.

输出说明

无

---

## 5.32 查询指定芯片传感器信息

5.32 查询指定芯片传感器信息

功能说明

npu-smi info -t sensors -i id -c chip_id用于查询指定芯片传感器信息。

命令格式

npu-smi info -t sensors -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

表5-58 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | NA root用户 | NA root用户 |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0编号为0的芯片传感器信息。

npu-smi info -t sensors -i 0 -c 0

```
Soc Max Temperature (C)        : 53
    SFP Temperature (C)            : 0
    NDIE Temperature (C)           : 53
    HBM Temperature (C)            : 53
```

输出说明

表5-59 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Soc Max Temperature (C) | SOC的最高温度（单位：°C）。 |
| SFP Temperature (C) | 光模块的温度（单位：°C）。 说明; • 若光模块为铜缆，无效温度显示为NA。; • 若未配置光模块，则不显示此字段。 |
| NDIE Temperature (C) | NDie的温度（单位：°C）。 |
| HBM Temperature (C) | 片上内存的温度（单位：°C）。 |

---

## 5.33 查询指定芯片系统时间

5.33 查询指定芯片系统时间

功能说明

npu-smi info -t sys-time -i id -c chip_id用于查询某个芯片的系统时间。

命令格式

npu-smi info -t sys-time -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

表5-60 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0编号为0的芯片系统时间。

npu-smi info -t sys-time -i 0 -c 0

System Time(local)             : Sat Mar  8 20:15:38 2025

输出说明

表5-61 打印信息说明

| 字段 | 说明 |
| --- | --- |
| System Time(local) | NPU设备中指定芯片的系统时间，以 Host侧的本地时区表示。 |

---

## 5.34 查询NPU与MCU之间的I2C通道是否正常

5.34 查询NPU 与MCU 之间的I2C 通道是否正常

功能说明

npu-smi info -t i2c_check -i id用于查询NPU与MCU之间的I2C通道是否正常。

命令格式

npu-smi info -t i2c_check -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-62 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0与MCU之间的I2C通道状态。

npu-smi info -t i2c_check -i 0 This device does not support querying i2c_check.

输出说明

无

---

## 5.35 查询产品类型

5.35 查询产品类型

功能说明

npu-smi info -t product -i id用于查询产品类型。

命令格式

npu-smi info -t product -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-63 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0的产品类型。具体产品型号以实际查询的产品为准。

npu-smi info -t product -i 0 This device does not support querying product.

输出说明

无

---

## 5.36 查询指定芯片的产品类型

5.36 查询指定芯片的产品类型

功能说明

npu-smi info -t product -i id -c chip_id用于查询指定芯片的产品类型。

命令格式

npu-smi info -t product -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-64 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0中编号为0的芯片的产品类型。具体产品型号以实际查询的产品为准。

npu-smi info -t product -i 0 -c 0 This device does not support querying product.

输出说明

无

---

## 5.37 查询指定芯片的Matrix进程监测数据

5.37 查询指定芯片的Matrix 进程监测数据

功能说明

npu-smi info proc -i id -c chip_id -d delay_seconds用于查询指定芯片的Matrix进程监测数据。

命令格式

npu-smi info proc -i id -c chip_id -d delay_seconds

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| delay_seconds | 每轮查询延迟时长，单位为秒。取值范围为1~100，默认为1秒。 |

使用指南

表5-65 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0，编号为0的芯片每隔2s内的Matrix进程监测数据。

npu-smi info proc -i 0 -c 0 -d 2 This device does not support querying proc info.

输出说明

无

---

## 5.38 查询用户证书

5.38 查询用户证书

功能说明

npu-smi info -t license -i id用于查询用户的证书。

命令格式

npu-smi info -t license -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-66 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

获取设备0的证书。

npu-smi info -t license -i 0 This device does not support querying license.

输出说明

无

---

## 5.39 查询用户自定义信息

5.39 查询用户自定义信息

功能说明

npu-smi info -t customized-info -i id用于查询用户自定义信息。

命令格式

npu-smi info -t customized-info -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-67 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

获取设备0的用户自定义信息。

npu-smi info -t customized-info -i 0 This device does not support querying customized-info.

输出说明

无

---

## 5.40 查询AI芯片的IP信息

5.40 查询AI 芯片的IP 信息

功能说明

npu-smi info -t ip -i id -c chip_id用于查询AI芯片的IP信息。

命令格式

npu-smi info -t ip -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-68 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | NA root用户 | NA root用户 |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0中编号为0的AI芯片的IP信息。

npu-smi info -t ip -i 0 -c 0 This device does not support querying ip.

输出说明

无

---

## 5.41 查询所有芯片的PCIe误码计数

5.41 查询所有芯片的PCIe 误码计数

功能说明

npu-smi info -t err-count -i id用于查询所有芯片PCIe误码计数。

npu-smi info -t pcie-err -i id用于查询所有芯片PCIe误码计数。

命令格式

npu-smi info -t err-count -i id

npu-smi info -t pcie-err -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

npu-smi info -t err-count -i id

表5-69 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

npu-smi info -t pcie-err -i id

对于A200T A3 Box8 超节点服务器，该命令支持在物理机特权容器场景下使用。

表5-70 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

该命令不支持的回显如下：

查询设备0所有芯片的PCIe误码统计。

npu-smi info -t err-count -i 0 This device does not support querying err-count.npu-smi info -t pcie-err -i 0 This device does not support querying pcie-err.

在A200T A3 Box8 超节点服务器设备上支持的回显如下：

查询设备2所有芯片的PCIe误码统计。

```
npu-smi info -t pcie-err -i 2
        NPU ID                         : 2
        Chip Count                     : 2
        TX Error Count                 : 0
        RX Error Count                 : 0
        Lcrc Error Count               : 6
        Ecrc Error Count               : 0
        Retry Count                    : 4
        Chip ID                        : 0
        TX Error Count                 : 0
        RX Error Count                 : 0
        Lcrc Error Count               : 4
        Ecrc Error Count               : 0
        Retry Count                    : 0
        Chip ID                        : 1
```

输出说明

表5-71 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id。 |
| Chip count | 设备中NPU芯片个数。 |
| TX Error Count | PCIe发送错误计数。 |
| RX Error Count | PCIe接收错误计数。 |
| Lcrc Error Count | PCIe DDLP LCRC校验错误计数。 |
| Ecrc Error Count | PCIe TLP ECRC校验错误计数。 |
| Retry Count | PCIe链路重传计数。 |
| Chip ID | 芯片id。 |

---

## 5.42 查询指定芯片的PCIe误码计数

5.42 查询指定芯片的PCIe 误码计数

功能说明

npu-smi info -t err-count -i id -c chip_id用于查询指定芯片的PCIe误码计数。

npu-smi info -t pcie-err -i id -c chip_id用于查询指定芯片的PCIe误码计数。

命令格式

npu-smi info -t err-count -i id -c chip_id

npu-smi info -t pcie-err -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

npu-smi info -t err-count -i id -c chip_id

表5-72 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

npu-smi info -t pcie-err -i id -c chip_id

对于A200T A3 Box8 超节点服务器，该命令支持在物理机特权容器场景下使用。

表5-73 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

该命令不支持的回显如下：

查询设备0中编号为0的芯片的PCIe误码计数。

npu-smi info -t err-count -i 0 -c 0 This device does not support querying err-count.npu-smi info -t pcie-err -i 0 -c 0 This device does not support querying pcie-err.

在A200T A3 Box8 超节点服务器设备上支持的回显如下：

查询设备2中编号为0的芯片的PCIe误码计数。

```
npu-smi info -t pcie-err -i 2 -c 0
        TX Error Count                 : 0
        RX Error Count                 : 0
        Lcrc Error Count               : 6
        Ecrc Error Count               : 0
        Retry Count                    : 4
```

输出说明

表5-74 打印信息说明

| 字段 | 说明 |
| --- | --- |
| TX Error Count | PCIe发送错误计数。 |
| RX Error Count | PCIe接收错误计数。 |
| Lcrc Error Count | PCIe DDLP LCRC校验错误计数。 |
| Ecrc Error Count | PCIe TLP ECRC校验错误计数。 |
| Retry Count | PCIe链路重传计数。 |

---

## 5.43 查询所有芯片的容器共享模式

5.43 查询所有芯片的容器共享模式

功能说明

npu-smi info -t device-share -i id用于查询指定设备的所有芯片的容器共享模式。

命令格式

npu-smi info -t device-share -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-75 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0所有芯片的容器共享模式。

npu-smi info -t device-share -i 0 This device does not support querying device-share.

输出说明

无

---

## 5.44 查询指定芯片的容器共享模式

5.44 查询指定芯片的容器共享模式

功能说明

npu-smi info -t device-share -i id -c chip_id用于查询指定设备的指定芯片的容器共享模式。

命令格式

npu-smi info -t device-share -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-76 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0中编号为0的芯片的容器共享模式。

npu-smi info -t device-share -i 0 -c 0 This device does not support querying device-share.

输出说明

无

---

## 5.45 查询指定芯片的算力等级

5.45 查询指定芯片的算力等级

功能说明

npu-smi info -t nve-level -i id -c chip_id用于查询指定芯片的算力等级。

命令格式

npu-smi info -t nve-level -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-77 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0中编号为0的芯片算力等级。

npu-smi info -t nve-level -i 0 -c 0 This device does not support querying nve-level.

输出说明

无

---

## 5.46 查询指定芯片的AI CPU和control CPU的数量

5.46 查询指定芯片的AI CPU 和control CPU 的数量

功能说明

npu-smi info -t aicpu-config -i id -c chip_id用于查询指定芯片的AI CPU和control CPU的数量。

命令格式

npu-smi info -t aicpu-config -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-78 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | NA root用户 | NA root用户 |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0中编号为0的芯片AI CPU和control CPU的数量。

npu-smi info -t aicpu-config -i 0 -c 0 This device does not support querying aicpu-config.

输出说明

无

---

## 5.47 查询所有芯片的AI CPU、control CPU和data CPU数量

5.47 查询所有芯片的AI CPU、control CPU 和data CPU 数量

功能说明

npu-smi info -t cpu-num-cfg -i id用于查询所有芯片的AI CPU、control CPU和data CPU数量。

命令格式

npu-smi info -t cpu-num-cfg -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-79 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0所有芯片的AI CPU、control CPU和data CPU数量。

npu-smi info -t cpu-num-cfg -i 0 This device does not support querying cpu-num-cfg.

输出说明

无

---

## 5.48 查询指定芯片的AI CPU、control CPU和data CPU数量

5.48 查询指定芯片的AI CPU、control CPU 和data CPU 数量

功能说明

npu-smi info -t cpu-num-cfg -i id -c chip_id用于查询指定芯片的AI CPU、control CPU和data CPU数量。

命令格式

npu-smi info -t cpu-num-cfg -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-80 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0中编号为0的芯片的AI CPU、control CPU和data CPU数量。

npu-smi info -t cpu-num-cfg -i 0 -c 0

This device does not support querying cpu-num-cfg.

输出说明

无

---

## 5.49 查询KMSAgent进程的服务状态

5.49 查询KMSAgent 进程的服务状态

功能说明

npu-smi info -t key-manage用于查询KMSAgent进程（密钥管理进程）的服务状态。

命令格式

npu-smi info -t key-manage

参数说明

无

使用指南

表5-81 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询KMSAgent进程的服务状态。 npu-smi info -t key-manage This device does not support querying key-manage.

输出说明

无

---

## 5.50 查询NPU设备首次上电的时间

5.50 查询NPU 设备首次上电的时间

功能说明

npu-smi info -t first-power-on-date -i id用于查询NPU设备首次上电的时间。

命令格式

npu-smi info -t first-power-on-date -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

若NPU设备首次上电时间未记录时，请24小时之后再执行此命令。

表5-82 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询NPU设备首次上电的时间。 npu-smi info -t first-power-on-date -i 0 This device does not support querying first-power-on-date.

输出说明

无

---

## 5.51 查询所有芯片的进程占用内存

5.51 查询所有芯片的进程占用内存

功能说明

npu-smi info -t proc-mem -i id用于查询所有芯片的进程占用内存。

命令格式

npu-smi info -t proc-mem -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表5-83 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0所有芯片的进程占用内存。

npu-smi info -t proc-mem -i 0

```
NPU ID                         : 0
        Chip Count                     : 2
        Process id:395864  Process name:power_test        Process memory(MB):5118
        Chip ID                        : 0
        Process id:395864  Process name:power_test        Process memory(MB):5118
        Chip ID                        : 1
```

输出说明

表5-84 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id。 |
| Chip Count | 芯片个数。 |
| Process id | 进程id。 |
| Process name | 进程名称。 |
| Process memory(MB) | 进程占用的内存（单位：MB）。 |
| Chip ID | 芯片id。 |

---

## 5.52 查询指定芯片的进程占用内存

5.52 查询指定芯片的进程占用内存

功能说明

npu-smi info -t proc-mem -i id -c chip_id用于查询指定芯片的进程占用内存。

命令格式

npu-smi info -t proc-mem -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

在宿主机和特权容器场景下执行该命令时可查询到宿主机、普通容器、特权容器中运行的所有进程，在普通容器场景下执行该命令时仅能查询到普通容器中运行的所有进程。

表5-85 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中编号为0的芯片的进程占用内存。

npu-smi info -t proc-mem -i 0 -c 0

```
Process id:38329   Process name:hlt_host_devmm_   Process memory(MB):96
        Process id:38321   Process name:hlt_host_devmm_   Process memory(MB):96
```

输出说明

表5-86 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Process id | 进程id。 |
| Process name | 进程名称。 |
| Process memory(MB) | 进程占用的内存（单位：MB）。 |

---

## 5.53 查询指定芯片异步拷贝的业务数据长度

5.53 查询指定芯片异步拷贝的业务数据长度

功能说明

npu-smi info -t vnpu-svm -i id -c chip_id用于查询指定芯片异步拷贝的业务数据长度。

命令格式

npu-smi info -t vnpu-svm -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-87 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | NA root用户 | NA root用户 |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0中编号为0的芯片异步拷贝的业务数据长度。

npu-smi info -t vnpu-svm -i 0 -c 0 This device does not support querying vnpu-svm.

输出说明

无

---

## 5.54 根据芯片的物理id查询对应的Logic ID、NPU ID和Chip ID信息

5.54 根据芯片的物理id 查询对应的Logic ID、NPU ID 和 Chip ID 信息

功能说明

npu-smi info -t phyid-remap -p phy_id根据芯片的物理id查询对应的Logic ID、 NPU ID和Chip ID信息。

命令格式

npu-smi info -t phyid-remap -p phy_id

参数说明

表5-88 参数说明

| 类型 | 描述 |
| --- | --- |
| phy_id | 物理id。可通过执行ls /dev/davinci*命令获取芯片的物理 id。 例如：显示/dev/davinci0，表示芯片的物理id为0。 |

使用指南

表5-89 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

根据芯片的物理id为0，查询对应的Logic ID、NPU ID和Chip ID信息。

```
npu-smi info -t phyid-remap -p 0
    Chip Physical ID              :0
    Chip Logic ID                 :0
    NPU ID                        :0
    Chip ID                       :0
```

输出说明

表5-90 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Chip Physical ID | 芯片物理id |
| Chip Logic ID | 芯片逻辑id |
| NPU ID | 设备id |
| Chip ID | 芯片id |

---

## 5.55 查询PKCS使能状态

5.55 查询PKCS 使能状态

功能说明

npu-smi info -t pkcs-enable用于查询设备的PKCS使能状态。

命令格式

npu-smi info -t pkcs-enable

参数说明

无

使用指南

表5-91 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备的PKCS使能状态。

npu-smi info -t pkcs-enable This device does not support querying pkcs-enable.

输出说明

无

---

## 5.56 查询所有芯片BAR空间拷贝使能状态

5.56 查询所有芯片BAR 空间拷贝使能状态

功能说明

npu-smi info -t p2p-mem-cfg -i id用于查询所有芯片BAR空间拷贝使能状态。

命令格式

npu-smi info -t p2p-mem-cfg -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备id。 |

使用指南

表5-92 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询所有芯片BAR空间拷贝使能状态。

npu-smi info -t p2p-mem-cfg -i 0 This device does not support querying p2p-mem-cfg.

输出说明

无

---

## 5.57 查询指定芯片BAR空间拷贝使能状态

5.57 查询指定芯片BAR 空间拷贝使能状态

功能说明

npu-smi info -t p2p-mem-cfg -i id -c chip_id用于查询指定芯片BAR空间拷贝使能状态。

命令格式

npu-smi info -t p2p-mem-cfg -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-93 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询指定芯片BAR空间拷贝使能状态。

npu-smi info -t p2p-mem-cfg -i 0 -c 0 This device does not support querying p2p-mem-cfg.

输出说明

无

---

## 5.58 查询风扇模式

5.58 查询风扇模式

功能说明

npu-smi info -t pwm-mode用于查询风扇模式。

命令格式

npu-smi info -t pwm-mode

参数说明

无

使用指南

表5-94 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备的风扇模式。

npu-smi info -t pwm-mode This device does not support querying pwm-mode.

输出说明

无

---

## 5.59 查询风扇调速比

5.59 查询风扇调速比

功能说明

npu-smi info -t pwm-duty-ratio用于查询风扇调速比。

命令格式

npu-smi info -t pwm-duty-ratio

参数说明

无

使用指南

表5-95 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备风扇调速比。

npu-smi info -t pwm-duty-ratio This device does not support querying pwm-duty-ratio.

输出说明

无

---

## 5.60 查询指定芯片MAC地址

5.60 查询指定芯片MAC 地址

功能说明

npu-smi info -t mac-addr -i id -c chip_id用于查询指定芯片MAC地址。

命令格式

npu-smi info -t mac-addr -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-96 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | NA root用户 | NA root用户 |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0中编号为0的芯片的MAC地址。

npu-smi info -t mac-addr -i 0 -c 0 This device does not support querying mac-addr.

输出说明

无

---

## 5.61 查询所有芯片MAC地址

5.61 查询所有芯片MAC 地址

功能说明

npu-smi info -t mac-addr -i id用于查询所有芯片MAC地址。

命令格式

npu-smi info -t mac-addr -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备id。 |

使用指南

表5-97 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0所有芯片的MAC地址。

npu-smi info -t mac-addr -i 0 This device does not support querying mac-addr.

输出说明

无

---

## 5.62 查询NPU工作模式

5.62 查询NPU 工作模式

功能说明

npu-smi info -t work-mode -i id用于查询NPU工作模式。

命令格式

npu-smi info -t work-mode -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备id。 |

使用指南

表5-98 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0的NPU工作模式。

npu-smi info -t work-mode -i 0 This device does not support querying work-mode.

输出说明

无

---

## 5.63 查询启动介质

5.63 查询启动介质

功能说明

npu-smi info -t boot-select -i id -c chip_id用于查询启动介质。

命令格式

npu-smi info -t boot-select -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令仅支持指定MCU。 |

使用指南

表5-99 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | NA root用户 | NA root用户 |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0的启动介质。

npu-smi info -t boot-select -i 0 -c 1 This device does not support querying boot-select.

输出说明

无

---

## 5.64 查询多NPU的拓扑结构

5.64 查询多NPU 的拓扑结构

功能说明

npu-smi info -t topo用于查询设备CPU和NPU的亲和性关系、多NPU之间的拓扑结构。

命令格式

npu-smi info -t topo

参数说明

无

使用指南

对于A200T A3 Box8 超节点服务器，该命令支持在物理机特权容器场景下使用。

表5-100 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | N | N |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | N |

使用示例

查询设备CPU和NPU的亲和性关系、多NPU之间的拓扑结构。

Atlas 9000 A3 SuperPoD 集群算力系统和Atlas 900 A3 SuperPoD超节点、Atlas 800T A3 超节点、Atlas 800I A3超节点的同一个NPU与所有CPU的亲和性相同，不体现亲和性关系。回显如下：

npu-smi info -t topo

```
Phy-ID0    Phy-ID1    Phy-ID2    Phy-ID3    Phy-ID4    Phy-ID5    Phy-ID6    Phy-ID7
Phy-ID0    X          SIO        HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
Phy-ID1    SIO        X          HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
Phy-ID2    HCCS_SW    HCCS_SW    X          SIO        HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
Phy-ID3    HCCS_SW    HCCS_SW    SIO        X          HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
Phy-ID4    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    X          SIO        HCCS_SW    HCCS_SW
Phy-ID5    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    SIO        X          HCCS_SW    HCCS_SW
Phy-ID6    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    X          SIO
Phy-ID7    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    SIO        X
Legend:
  X    = Self
  SYS  = Path traversing PCIe and NUMA nodes. Nodes are connected through SMP, such as QPI, UPI.
  PHB  = Path traversing PCIe and the PCIe host bridge of a CPU.
  PIX  = Path traversing a single PCIe switch
  PXB  = Path traversing multipul PCIe switches
  HCCS = Connection traversing HCCS.
  SIO  = Path traversing the SIO bus
HCCS_SW = Connection traversing HCCS through a switch
  NA   = Unknown relationship.
```

A200T A3 Box8 超节点服务器与Host CPU之间通过PCIe相连，体现亲和性关系。回显如下：

```
npu-smi info -t topo
           Phy-ID0    Phy-ID1    Phy-ID2    Phy-ID3    Phy-ID4    Phy-ID5    Phy-ID6    Phy-ID7    Phy-ID8    Phy-
ID9    Phy-ID10   Phy-ID11   Phy-ID12   Phy-ID13   Phy-ID14   Phy-ID15   CPU Affinity
Phy-ID0    X          SIO        HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
128-255,384-511
Phy-ID1    SIO        X          HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
128-255,384-511
Phy-ID2    HCCS_SW    HCCS_SW    X          SIO        HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
128-255,384-511
Phy-ID3    HCCS_SW    HCCS_SW    SIO        X          HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
128-255,384-511
Phy-ID4    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    X          SIO        HCCS_SW    HCCS_SW
HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
128-255,384-511
Phy-ID5    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    SIO        X          HCCS_SW    HCCS_SW
HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
128-255,384-511
Phy-ID6    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    X          SIO
HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
128-255,384-511
Phy-ID7    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    SIO        X
HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
128-255,384-511
Phy-ID8    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
HCCS_SW    X          SIO        HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
0-127,256-383
Phy-ID9    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
HCCS_SW    SIO        X          HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
0-127,256-383
Phy-ID10   HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
HCCS_SW    HCCS_SW    HCCS_SW    X          SIO        HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
0-127,256-383
Phy-ID11   HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
HCCS_SW    HCCS_SW    HCCS_SW    SIO        X          HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
0-127,256-383
Phy-ID12   HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    X          SIO        HCCS_SW    HCCS_SW
0-127,256-383
Phy-ID13   HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    SIO        X          HCCS_SW    HCCS_SW
0-127,256-383
Phy-ID14   HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    X          SIO
0-127,256-383
Phy-ID15   HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW
HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    HCCS_SW    SIO        X
0-127,256-383
Legend:
  X    = Self
  SYS  = Path traversing PCIe and NUMA nodes. Nodes are connected through SMP, such as QPI, UPI.
  PHB  = Path traversing PCIe and the PCIe host bridge of a CPU.
  PIX  = Path traversing a single PCIe switch
  PXB  = Path traversing multipul PCIe switches
  HCCS = Connection traversing HCCS.
  SIO  = Path traversing the SIO bus
  HCCS_SW = Connection traversing HCCS through a switch
  NA   = Unknown relationship.
```

输出说明

表5-101 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Phy-ID | NPU芯片的物理id。 |
| CPU Affinity | 与NPU具有亲和性关系的CPU。 仅支持A200T A3 Box8 超节点服务器。 |
| X | 同一个NPU的拓扑互联关系。 |
| SYS | 在不同的NUMA节点下的NPU之间的拓扑互联关系。 |
| PHB | 在同一个NUMA节点下的NPU之间的拓扑互联关系。 |
| PIX | 在同一个NUMA节点下通过单个PCIe switch连接两个NPU之间的拓扑互联关系。 |
| PXB | 在同一个NUMA节点下通过多个PCIe switches 连接两个NPU之间的拓扑互联关系。 |
| HCCS | 通过HCCS连接的两个NPU之间的拓扑互联关系。 |
| SIO | 在同一个模组下的NPU之间的拓扑互联关系。 |
| HCCS_SW | 通过HCCS经交换机连接的两个NPU之间的拓扑互联关系。 |
| NA | 拓扑互联关系为未知关系。 |

---

## 5.65 查询指定芯片超节点信息

5.65 查询指定芯片超节点信息

功能说明

npu-smi info -t spod-info -i id -c chip_id用于查询指定芯片超节点信息。

命令格式

npu-smi info -t spod-info -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表5-102 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中编号为0的芯片的超节点信息。

```
npu-smi info -t spod-info -i 0 -c 0
        SDID                           : 29622274
        Super Pod Size                 : 384
        Super Pod ID                   : 4294967295
        Server Index                   : 7
```

输出说明

表5-103 打印信息说明

| 字段 | 说明 |
| --- | --- |
| SDID | 超节点系统里每个NPU的唯一标识。 |
| Super Pod Size | 超节点集群规模。 |
| Super Pod Id | 超节点id，指整个超节点集群。 |
| Server Index | 计算服务器在超节点集群内index。 |

---

## 5.66 查询指定芯片die间SIO状态

5.66 查询指定芯片die 间SIO 状态

功能说明

npu-smi info -t sio-info -i id -c chip_id查询指定芯片die间SIO状态。

命令格式

npu-smi info -t sio-info -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的 Chip ID即为芯片id。 |

使用指南

表5-104 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中编号为0的芯片的die间SIO状态。

npu-smi info -t sio-info -i 0 -c 0

```
TX Error Count : 0
RX Error Count : 0
```

输出说明

表5-105 打印信息说明

| 字段 | 说明 |
| --- | --- |
| TX Error Count | SIO发送错误的个数。 |
| RX Error Count | SIO接收错误的个数。 |

---

## 5.67 查询NPU指定芯片的HCCS链路信息

5.67 查询NPU 指定芯片的HCCS 链路信息

功能说明

npu-smi info -t hccs -i id -c chip_id用于查询链路标准速率、链路状态、每个链路的收发包统计、误码数量。

命令格式

npu-smi info -t hccs -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的 Chip ID即为芯片id。 |

使用指南

该命令支持在物理机特权容器场景下使用。

表5-106 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | NA root用户 | NA root用户 |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中编号为0的芯片的HCCS链路信息。

npu-smi info -t hccs -i 0 -c 0

```
hccs health status             : OK
        hccs lane mode                 : [4            4            4            4            4            4            ]
        hccs link lane list            : [1111         1111         1111         1111         1111         1111         ]
        hccs link speed                : [224          224          224          224          224          224          ]
        hccs tx packets                : [193561328    734957       43492530     3239483      3254548
3237991      ]
        hccs tx bytes                  : [3871226560   14699140     869850600    64789660     65090960
64759820     ]
        hccs rx packets                : [232512148    1373562      9893890      1668860      1671521
1666574      ]
        hccs rx bytes                  : [4650242960   27471240     197877800    33377200     33430420
33331480     ]
        hccs retry count               : [1            2            1            1            1            1            ]
        hccs error count               : [0            0            0            0            0            0            ]
        hccs first error lane          : NA
```

输出说明

表5-107 打印信息说明

| 字段 | 说明 |
| --- | --- |
| hccs health status | HCCS健康状态。 有如下两种状态：OK，NOK。 |
| hccs lane mode | HCCS当前建链lane模式。 |
| hccs link lane list | HCCS当前建链lane id。 |
| hccs link speed | 表示链路的标准速率，范围：0~224，单位Gb/s。 |
| hccs tx packets | 表示累积发包数量，范围： 0~4,294,967,295。 20*tx packets=tx bytes |
| hccs tx bytes | 表示累积发出字节数量，范围： 0~85,899,345,900。 |
| hccs rx packets | 表示累积收包数量，范围： 0~4,294,967,295。 20*rx packets=rx bytes |
| hccs rx bytes | 表示累积收到字节数量，范围： 0~85,899,345,900。 |
| hccs retry count | 表示数据包的重传次数，范围： 0~4,294,967,295。 0：表示无重传其他：表示重传的次数 |
| hccs error count | 表示误码数量，范围： 0~4,294,967,295。 |
| hccs first error lane | HCCS当前最小异常的lane id。 说明当HCCS健康状态为OK时，此字段显示为 NA。 |

---

## 5.68 查询NPU指定芯片端口的HCCS链路信息

5.68 查询NPU 指定芯片端口的HCCS 链路信息

功能说明

npu-smi info -t hccs -i id -c chip_id -lane lane_id用于查询指定链路速率、链路状态、链路的收发包统计、误码率。

命令格式

npu-smi info -t hccs -i id -c chip_id -lane lane_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的 Chip ID即为芯片id。 |
| lane_id | NPU HCCS链路编号范围：2~7（Atlas 9000 A3 SuperPoD 集群算力系统），1~7（Atlas 900 A3 SuperPoD超节点、Atlas 800T A3 超节点、Atlas 800I A3超节点、A200T A3 Box8 超节点服务器）。 |

使用指南

该命令支持在物理机特权容器场景下使用。

表5-108 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中编号为0的芯片的第2条链路的HCCS链路信息。

npu-smi info -t hccs -i 0 -c 0 -lane 2

```
hccs health status             : OK
    hccs lane mode                 : [4           ]
    hccs link lane list            : [1111        ]
    hccs link speed                : [224         ]
    hccs tx packets                : [201901      ]
    hccs tx bytes                  : [4038020     ]
    hccs rx packets                : [955021      ]
    hccs rx bytes                  : [19100420    ]
    hccs retry count               : [2           ]
    hccs error count               : [0           ]
    hccs first error lane          : NA
```

输出说明

表5-109 打印信息说明

| 字段 | 说明 |
| --- | --- |
| hccs health status | HCCS健康状态。 有如下两种状态：OK，NOK。 |
| hccs lane mode | HCCS当前建链lane模式。 |
| hccs link lane list | HCCS当前建链lane id。 |
| hccs link speed | 表示链路的标准速率，范围：0~224，单位Gb/s。 |
| hccs tx packets | 表示累积发包数量，范围： 0~4,294,967,295。 20*tx packets=tx bytes |
| hccs tx bytes | 表示累积发出字节数量，范围： 0~85,899,345,900。 |
| hccs rx packets | 表示累积收包数量，范围： 0~4,294,967,295。 20*rx packets=rx bytes |
| hccs rx bytes | 表示累积收到字节数量，范围： 0~85,899,345,900。 |
| hccs retry count | 表示数据包的重传次数，范围： 0~4,294,967,295。 0：表示无重传其他：表示重传的次数 |
| hccs error count | 表示误码数量，范围： 0~4,294,967,295。 |
| hccs first error lane | HCCS当前最小异常的lane id。 说明当HCCS健康状态为OK时，此字段显示为 NA。 |

---

## 5.69 查询NPU指定芯片的HCCS链路拓扑信息

5.69 查询NPU 指定芯片的HCCS 链路拓扑信息

功能说明

npu-smi info -t hccs -i id -c chip_id -R用于查询NPU的HCCS链路拓扑信息。

命令格式

npu-smi info -t hccs -i id -c chip_id -R

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的 Chip ID即为芯片id。 |

使用指南

表5-110 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0中编号为0的芯片的HCCS链路拓扑信息。

```
npu-smi info -t hccs -i 0 -c 0 -R
NPU_PORT    HCCS_REMOTE_CHIP     HCCS_REMOTE_PORT
M2           2                   M10
M3           2                   M10
M4           3                   M22
M5           3                   M22
M6           1                   M21
M7           1                   M21
```

输出说明

表5-111 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU_PORT | 表示NPU端口号 |
| HCCS_REMOTE_CHIP | 表示交换芯片编号 |
| HCCS_REMOTE_PORT | 表示交换芯片端口编号 |

---

## 5.70 查询NPU指定芯片端口的HCCS链路拓扑信息

5.70 查询NPU 指定芯片端口的HCCS 链路拓扑信息

功能说明

npu-smi info -t hccs -i id -c chip_id -lane lane_id -R用于显示NPU的指定端口的 HCCS链路拓扑信息。

命令格式

npu-smi info -t hccs -i id -c chip_id -lane lane_id -R

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的 Chip ID即为芯片id。 |
| lane_id | 指定NPU的指定端口编号范围：2~7（Atlas 9000 A3 SuperPoD 集群算力系统），1~7 （Atlas 900 A3 SuperPoD超节点、Atlas 800T A3 超节点、Atlas 800I A3超节点、 A200T A3 Box8 超节点服务器）。 |

使用指南

表5-112 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0中编号为0的芯片的第3条HCCS链路拓扑信息。

```
npu-smi info -t hccs -i 0 -c 0 -lane 3 -R
NPU_PORT    HCCS_REMOTE_CHIP     HCCS_REMOTE_PORT
M3          2                    M10
```

输出说明

表5-113 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU_PORT | 表示NPU端口号。 |
| HCCS_REMOTE_CHIP | 表示交换芯片编号。 |
| HCCS_REMOTE_PORT | 表示交换芯片端口编号。 |

---

## 5.71 查询指定芯片的HCCS链路带宽

5.71 查询指定芯片的HCCS 链路带宽

功能说明

npu-smi info -t hccs-bw -i id -c chip_id -time profiling_time用于查询指定芯片的 HCCS链路带宽。

命令格式

npu-smi info -t hccs-bw -i id -c chip_id -time profiling_time

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的 Chip ID即为芯片id。 |
| profiling_time | 采样间隔时间，取值范围1~1000，单位ms。 |

使用指南

该命令支持在物理机特权容器场景下使用。

执行此命令前，请确保HCCS链路正常。

表5-114 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | Y root用户 | Y root用户 |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询1000ms内的HCCS链路瞬时带宽。

```
npu-smi info -t hccs-bw -i 0 -c 0 -time 1000
hccs link                      tx_bandwidth(GB/S)             rx_bandwidth(GB/S)
2                                   19.710127                      19.284256
3                                   19.709849                      19.284076
4                                   19.283967                      19.710104
5                                   19.283864                      19.710049
6                                   19.726237                      19.726435
7                                   19.726240                      19.726434
total                               117.440284                     117.441354
```

输出说明

表5-115 打印信息说明

| 字段 | 说明 |
| --- | --- |
| hccs link | 链路编号（Atlas 900 A3 SuperPoD超节点、Atlas 800T A3 超节点、Atlas 800I A3超节点、A200T A3 Box8 超节点服务器：1~7， Atlas 9000 A3 SuperPoD 集群算力系统：2~7） |
| tx_bandwidth(GB/S) | 链路发送带宽，单位GB/S。 |
| rx_bandwidth(GB/S) | 链路接收带宽，单位GB/S。 |
| total | 总带宽。 |

---

## 5.72 查询CPU频率信息

5.72 查询CPU 频率信息

功能说明

npu-smi info -t cpu-freq-up -i id用于查询CPU频率信息。

命令格式

npu-smi info -t cpu-freq-up -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备id。 |

使用指南

表5-116 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备1所有芯片的CPU频率配置信息。

npu-smi info -t cpu-freq-up -i 1 This device does not support querying cpu-freq-up.

输出说明

无

---

## 5.73 查询所有芯片的HCCS可用信用证数量

5.73 查询所有芯片的HCCS 可用信用证数量

功能说明

npu-smi info -t hccs-credit -i id用于查询所有芯片（MCU芯片除外）的HCCS可用信用证数量。

命令格式

npu-smi info -t hccs-credit -i id

参数说明

表5-117 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

该命令支持在物理机特权容器场景下使用。

表5-118 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | N root用户 | N root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中所有芯片（MCU芯片除外）的HCCS可用信用证数量。

```
npu-smi info -t hccs-credit -i 0
NPU ID                         : 0
Chip Count                     : 2

HCCS Avail Credit Count M2     : 298
HCCS Avail Credit Count M3     : 298
HCCS Avail Credit Count M4     : 298
HCCS Avail Credit Count M5     : 293
HCCS Avail Credit Count M6     : 298
HCCS Avail Credit Count M7     : 298
Chip ID                        : 0

HCCS Avail Credit Count M2     : 293
HCCS Avail Credit Count M3     : 293
HCCS Avail Credit Count M4     : 293
HCCS Avail Credit Count M5     : 298
HCCS Avail Credit Count M6     : 298
HCCS Avail Credit Count M7     : 298
Chip ID                        : 1
```

输出说明

表5-119 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备id。 |
| Chip Count | 芯片个数。 |
| HCCS Avail Credit Count Mx | 第x个macro口的可用信用证数量。 说明 Atlas 9000 A3 SuperPoD 集群算力系统的第 2~7个macro口用于HCCS，支持查询可用信用证数量；Atlas 900 A3 SuperPoD超节点、 Atlas 800I A3超节点、Atlas 800T A3 超节点、A200T A3 Box8 超节点服务器的第1~7个 macro口用于HCCS，支持查询可用信用证数量。 |
| Chip ID | 芯片id。 |

---

## 5.74 查询指定芯片的HCCS可用信用证数量

5.74 查询指定芯片的HCCS 可用信用证数量

功能说明

npu-smi info -t hccs-credit -i id -c chip_id用于查询指定芯片的HCCS可用信用证数量。

命令格式

npu-smi info -t hccs-credit -i id -c chip_id

参数说明

表5-120 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

该命令支持在物理机特权容器场景下使用。

表5-121 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中编号为0的芯片的HCCS可用信用证数量。

```
npu-smi info -t hccs-credit -i 0 -c 0
HCCS Avail Credit Count M2     : 298
HCCS Avail Credit Count M3     : 293
HCCS Avail Credit Count M4     : 298
HCCS Avail Credit Count M5     : 298
HCCS Avail Credit Count M6     : 298
HCCS Avail Credit Count M7     : 298
```

输出说明

表5-122 打印信息说明

| 字段 | 说明 |
| --- | --- |
| HCCS Avail Credit Count Mx | 第x个macro口的可用信用证数量。 说明 Atlas 9000 A3 SuperPoD 集群算力系统的第 2~7个macro口用于HCCS，支持查询可用信用证数量；Atlas 900 A3 SuperPoD超节点、 Atlas 800I A3超节点、Atlas 800T A3 超节点、A200T A3 Box8 超节点服务器的第1~7个 macro口用于HCCS，支持查询可用信用证数量。 |

---

## 5.75 查询日志落盘持久化配置信息

5.75 查询日志落盘持久化配置信息

功能说明

npu-smi info -t sys-log-info用于查询设备日志落盘持久化配置信息，包括日志落盘配置持久化开关模式、日志容量档位、日志存放路径和持续收集设备日志的进程。

命令格式

npu-smi info -t sys-log-info

参数说明

无

使用指南

如果日志落盘持久化配置信息查询失败，返回“ERROR: The configuration file has been maliciously modified, please clear configuration and stop syslog collecting process first. Failed to query "sys-log-info" info.”，则用户需要先执行npu-smi set -t clear-syslog-cfg命令将配置文件恢复为默认配置且结束日志落盘相关进程，再查询日志落盘持久化配置信息。

表5-123 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | Y | N |

使用示例

查询设备日志落盘持久化配置信息。

```
npu-smi info -t sys-log-info
        Current syslog dump config recover mode : enable
        Current syslog dump config gear         : 3
        Current syslog dump config path         : /home/tmp
        NPU 0 syslog collecting process is existed
        NPU 1 syslog collecting process is existed
        NPU 2 syslog collecting process is existed
        NPU 3 syslog collecting process is existed
```

输出说明

表5-124 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Current syslog dump confgi recover mode | 日志落盘配置持久化开关模式，有disable和 enable两种状态。 |
| Current syslog dump confgi gear | 日志容量档位。 |
| Current syslog dump confgi path | 日志存放路径。 |
| NPU X syslog collecting process is existed | 持续收集设备日志的进程。 |

---

## 6.1 配置功能帮助

6.1 配置功能帮助

功能说明

npu-smi set -h | --help用于显示配置命令的帮助信息。

命令格式

npu-smi set -h

npu-smi set --help

参数说明

无

使用指南

表6-1 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | N | N |

使用示例

显示配置命令的帮助信息。

npu-smi set -h

```
Usage: npu-smi set <-h|-t type> [Options...]
Commands:
       -h, --help     Show this help text and exit
       -t type        The set type for device
                      type: ecc-enable, collect-log, reset, device-share, nve-level, clear-ecc-info,
                            license, ssh-enable, customized-info, clear-pcie-err, revocate, mac-addr,
                            mcu-monitor, boot-area, aicpu-config, disk-power, ip, errcount-clear,
                            vnpu-mode, create-vnpu, destroy-vnpu, vnpu-svm, cpu-num-cfg, vnpu-cfg-recover,
                            key-manage, pkcs-enable, p2p-mem-cfg, pwm-mode, pwm-duty-ratio, power-state,
                            boot-select, reset-vnpu, tls-cert, tls-cert-period, cpu-freq-up,
                            sys-log-dump, clear-syslog-cfg, sys-log-enable.
Options:
       -i %d          Card ID
       -c %d          Chip ID
       -d %d          Config value
       -s             String format configuration
       -f             License (1-255) or path of SoC certificate files
       -m             By in-band reset, only can input 1
```

输出说明

表6-2 打印信息说明

| 字段 | 说明 |
| --- | --- |
| -h | 命令的帮助信息。 |
| --help | 命令的帮助信息。 |
| -t type | 命令类型。 |
| -i %d | 设备id。 |
| -c %d | 芯片id。 |
| -d %d | 配置值。 |
| -s | 字符串格式配置。 |
| -f | 证书（1-255）或SoC证书文件路径。 |
| -m | 通过带内复位，只能输入1。 |

---

## 6.2 收集日志

6.2 收集日志

功能说明

npu-smi set -t collect-log -i id用于收集MCU的日志。收集的日志存放在/run/mcu_log目录下。

命令格式

npu-smi set -t collect-log -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

系统不会自动删除日志文件，为避免日志文件占用磁盘空间，建议用户在下载后手动删除。

表6-3 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | N | N |

使用示例

收集设备0的MCU的日志。

```
npu-smi set -t collect-log -i 0
type(0): file_len(204052)--offset(204052) [100].
Collect log success,(0).
type(1): file_len(2361)--offset(2361) [100].
Collect log success,(1).
type(2): file_len(1073)--offset(1073) [100].
Collect log success,(2).
```

输出说明

无

---

## 6.3 复位标卡

6.3 复位标卡

软件准备

带外标卡复位功能依赖ipmitool软件，需要提前下载并加载驱动。

1. 下载ipmitool软件，例如：

– CentOS：yum install ipmitool

– Ubuntu：apt-get install ipmitool

2. 加载驱动：

modprobe ipmi_si

modprobe ipmi_devintf

modprobe ipmi_msghandler

3. 执行lsmod | grep ipmi命令查看驱动是否加载成功。如果没有加载成功，执行2 重新加载驱动。

说明

如果重启OS后，需要重新执行2~3。

功能说明

npu-smi set -t reset -i id用于带外复位设备。

命令格式

npu-smi set -t reset -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

-  业务运行过程中，请不要执行此命令。

-  第三方服务器不支持带外复位标卡。

-  带外复位标卡需要依赖iBMC，为保障复位功能，请升级服务器iBMC到最新的版本。

-  复位标卡时网口状态由UP变为DOWN，iBMC网管上报网口闪断相关告警，复位标卡完成后网口状态恢复为UP，告警消除，属于正常现象。

-  设备复位成功后，请至少等待20s，通过npu-smi info可以查到该设备的健康状态后，再执行信息查询、复位或业务运行操作，请耐心等待。

表6-4 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

通过带外复位设备1。

npu-smi set -t reset -i 1

```
Must input parameter of chip id.
Usage: npu-smi set <-h|-t type> [Options...]
Commands:
       -h, --help     Show this help text and exit
       -t type        The set type for device
                      type: ecc-enable, collect-log, reset, device-share, nve-level, clear-ecc-info,
                            license, ssh-enable, customized-info, clear-pcie-err, revocate, mac-addr,
                            mcu-monitor, boot-area, aicpu-config, disk-power, ip, errcount-clear,
                            vnpu-mode, create-vnpu, destroy-vnpu, vnpu-svm, cpu-num-cfg, vnpu-cfg-recover,
                            key-manage, pkcs-enable, p2p-mem-cfg, pwm-mode, pwm-duty-ratio, power-state,
                            boot-select, reset-vnpu.
Options:
       -i %d          Card ID
       -c %d          Chip ID
       -d %d          Config value
       -s             String format configuration
       -f             License (1-255) or path of SoC certificate files
       -m             By in-band reset, only can input 1
```

输出说明

表6-5 打印信息说明

| 字段 | 说明 |
| --- | --- |
| -h | 命令的帮助信息。 |
| --help | 命令的帮助信息。 |
| -t type | 命令类型。 |
| -i d% | 设备id。 |
| -c d% | 芯片id。 |
| -d d% | 配置值。 |
| -s | 字符串格式配置。 |
| -f | 证书 (1-255) 或SoC证书文件路径。 |
| -m | 通过带内复位，只能输入1。 |

---

## 6.4 复位NPU

6.4 复位NPU

功能说明

npu-smi set -t reset -i id -c chip_id [-m 1]用于复位指定NPU。

命令格式

npu-smi set -t reset -i id -c chip_id [-m 1]

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |
| -m 1 | 可选。使用或不使用该参数，本命令均为带内复位。 |

使用指南

须知

执行热复位操作前，请停掉NPU处理器上的所有业务。

-  第三方服务器不支持带外热复位命令。

-  该命令支持在Linux物理机特权容器场景下使用。

-  当执行此复位命令时，会复位此节点内的全部NPU。

-  复位NPU时网口状态由UP变为DOWN，iBMC网管上报网口闪断相关告警，复位 NPU完成后网口状态恢复为UP，告警消除，属于正常现象。

-  针对非单NPU复位，NPU复位成功后，请至少等待150s，再执行当前或其他NPU 信息查询操作，请耐心等待。

-  复位NPU失败需要执行hccn_tool -a -cfg recovery命令恢复所有RoCE网卡的配置。

表6-6 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | N | N |

使用示例

复位设备2编号为0的NPU。

npu-smi set -t reset -i 2 -c 0

```
Resetting the standard PCIe card or NPU chip may cause a system hang or abnormal reset during service
running.
Are you sure you want to continue resetting?(Y/N)
Y
It will reboot all devices, do you want to continue reboot? [y/n]
y
    Message                        : resetting (about 200 seconds) ...
    Status                         : OK
    Message                        : Reset server successfully.
```

说明

Message显示的复位时间的提示信息跟die的数量有关，die越多复位时间越长。

输出说明

表6-7 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 复位状态。 有如下两种状态：OK，Fail。 |
| Message | 复位提示信息。 |

---

## 6.5 设置MCU监测状态

6.5 设置MCU 监测状态

功能说明

npu-smi set -t mcu-monitor -i id -c chip_id -d value用于设置MCU监测状态。

命令格式

npu-smi set -t mcu-monitor -i id -c chip_id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| value | MCU监测模式：分为禁用、使能。; • 0：False; • 1：True |

使用指南

表6-8 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

启动设备0的MCU监测状态。

npu-smi set -t mcu-monitor -i 0 -c 1 -d 1 This device does not support setting mcu-monitor.

输出说明

无

---

## 6.6 设置boot区

6.6 设置boot 区

功能说明

npu-smi set -t boot-area -i id -c chip_id用于设置boot区。

命令格式

npu-smi set -t boot-area -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

表6-9 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0的boot区。

npu-smi set -t boot-area -i 0 -c 0 This device does not support setting boot-area.

输出说明

无

---

## 6.7 设置机械硬盘上下电

6.7 设置机械硬盘上下电

功能说明

npu-smi set -t disk-power -i id -c chip_id -d value通过MCU上下电机械硬盘。

命令格式

npu-smi set -t disk-power -i id -c chip_id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| value | 机械硬盘上下电状态。取值为0或1：; • 0：下电; • 1：上电 |

使用指南

表6-10 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

通过MCU上下电机械硬盘。

npu-smi set -t disk-power -i 0 -c 0 -d 1 This device does not support setting disk-power.

输出说明

无

---

## 6.8 配置所有芯片的SSH使能状态

6.8 配置所有芯片的SSH 使能状态

功能说明

npu-smi set -t ssh-enable -i id -d value用于配置所有芯片的SSH使能状态。

命令格式

npu-smi set -t ssh-enable -i id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备id。 |
| value | SSH使能状态：分为禁用、使能。; • 0：禁用; • 1：使能 |

使用指南

表6-11 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

开启设备0中所有芯片的SSH使能。

npu-smi set -t ssh-enable -i 0 -d 1 This device does not support setting ssh-enable.

输出说明

无

---

## 6.9 配置指定芯片的SSH使能状态

6.9 配置指定芯片的SSH 使能状态

功能说明

npu-smi set -t ssh-enable -i id -c chip_id -d value用于配置指定芯片的SSH使能状态。

命令格式

npu-smi set -t ssh-enable -i id -c chip_id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| value | SSH使能模式：分为禁用、使能。; • 0：禁用; • 1：使能 |

使用指南

表6-12 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

禁用设备0中编号为0的芯片的SSH使能状态。

npu-smi set -t ssh-enable -i 0 -c 0 -d 0 This device does not support setting ssh-enable.

输出说明

无

---

## 6.10 配置ECC使能状态

6.10 配置ECC 使能状态

功能说明

npu-smi set -t ecc-enable -i id -d value用于配置所有芯片的ECC使能状态。

命令格式

npu-smi set -t ecc-enable -i id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| value | ECC模式：分为禁用、使能。; • 0：禁用; • 1：使能 |

使用指南

表6-13 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

开启设备0的ECC使能。

npu-smi set -t ecc-enable -i 0 -d 1 This device does not support setting ecc-enable.

输出说明

无

---

## 6.11 配置用户证书

6.11 配置用户证书

功能说明

npu-smi set -t license -i id -f "license"用于配置用户的证书。证书只能配置一次， 否则会配置失败。

命令格式

npu-smi set -t license -i id -f "license"

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| license | 证书内容。 格式为字符串，大小为1~255个字节。 说明由于Linux命令行的Shell对部分特殊字符具有保留含义，如$$表示Shell进程id，$?表示上个命令的退出状态，故如需要设置特殊字符，用户需要对特殊字符进行转义操作。 |

使用指南

表6-14 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

配置设备0的证书为abcde。

npu-smi set -t license -i 0 -f "abcde" This device does not support setting license.

输出说明

无

---

## 6.12 配置用户自定义信息

6.12 配置用户自定义信息

功能说明

npu-smi set -t customized-info -i id -f customized info用于配置用户自定义信息。 自定义信息只能配置一次，否则会配置失败。

命令格式

npu-smi set -t customized-info -i id -f customized info

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| customized info | 用户自定义信息。 格式为字符串，大小为1~255个字节。 说明由于Linux命令行的Shell对部分特殊字符具有保留含义，如$$表示Shell进程id，$?表示上个命令的退出状态，故如需要设置特殊字符，用户需要对特殊字符进行转义操作。 |

使用指南

表6-15 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

配置设备0的用户自定义信息。

npu-smi set -t customized-info -i 0 -f abcde This device does not support setting customized-info.

输出说明

无

---

## 6.13 设置AI芯片的IP信息

6.13 设置AI 芯片的IP 信息

功能说明

npu-smi set -t ip -i id -c chip_id -s ipstring用于设置AI芯片的IP信息。

命令格式

npu-smi set -t ip -i id -c chip_id -s ipstring

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| ipstring | IP地址及子网掩码。 格式如下：“XX.XX.XX.XX/XX.XX.XX.XX” 其中，“/”前半部分为IP地址，后半部分为子网掩码。 |

使用指南

重启系统和复位芯片后配置的IP信息都会丢失，恢复为默认IP地址。需要重新设置AI芯片的IP信息。

表6-16 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0中编号为0的AI芯片的IP信息为192.168.5.199，子网掩码为255.255.255.0。

npu-smi set -t ip -i 0 -c 0 -s 192.168.5.199/255.255.255.0 This device does not support setting ip.

输出说明

无

---

## 6.14 清除所有芯片的PCIe误码计数

6.14 清除所有芯片的PCIe 误码计数

功能说明

npu-smi set -t errcount-clear -i id用于清除所有芯片PCIe误码计数。

npu-smi set -t clear-pcie-err -i id用于清除所有芯片PCIe误码计数。

命令格式

npu-smi set -t errcount-clear -i id

npu-smi set -t clear-pcie-err -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

npu-smi set -t errcount-clear -i id

表6-17 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

npu-smi set -t clear-pcie-err -i id

表6-18 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

清除设备0所有芯片的PCIe误码计数。

npu-smi set -t errcount-clear -i 0 This device does not support setting errcount-clear.npu-smi set -t clear-pcie-err -i 0 This device does not support setting clear-pcie-err.

输出说明

无

---

## 6.15 清除指定芯片的PCIe误码计数

6.15 清除指定芯片的PCIe 误码计数

功能说明

npu-smi set -t errcount-clear -i id -c chip_id用于清除指定芯片PCIe误码计数。

npu-smi set -t clear-pcie-err -i id -c chip_id用于清除指定芯片PCIe误码计数。

命令格式

npu-smi set -t errcount-clear -i id -c chip_id

npu-smi set -t clear-pcie-err -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |

使用指南

npu-smi set -t errcount-clear -i id -c chip_id

表6-19 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

npu-smi set -t clear-pcie-err -i id -c chip_id

表6-20 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

清除设备0中编号为0的芯片的PCIe误码计数。

npu-smi set -t errcount-clear -i 0 -c 0 This device does not support setting errcount-clear.npu-smi set -t clear-pcie-err -i 0 -c 0 This device does not support setting clear-pcie-err.

输出说明

无

---

## 6.16 清除所有芯片ECC错误计数

6.16 清除所有芯片ECC 错误计数

功能说明

npu-smi set -t clear-ecc-info -i id用于清除所有芯片ECC错误计数。

命令格式

npu-smi set -t clear-ecc-info -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

须知

该命令会导致需要隔离的片上内存多bit ECC故障地址被清除，故障地址冷隔离失效， 具有较高风险，请谨慎使用。

该命令只能清除历史累计统计及隔离页统计的所有芯片ECC错误计数，ECC错误计数重启设备后会自动清除。

表6-21 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | N | N |

使用示例

清除设备0所有芯片ECC错误计数。

```
npu-smi set -t clear-ecc-info -i 0
       Status                         : OK
       Message                        : Set card clear-ecc-info successfully
```

输出说明

表6-22 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 6.17 清除指定芯片ECC错误计数

6.17 清除指定芯片ECC 错误计数

功能说明

npu-smi set -t clear-ecc-info -i id -c chip_id用于清除指定芯片ECC错误计数。

命令格式

npu-smi set -t clear-ecc-info -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

须知

该命令会导致需要隔离的片上内存多bit ECC故障地址被清除，故障地址冷隔离失效， 具有较高风险，请谨慎使用。

该命令只能清除历史累计统计及隔离页统计的指定芯片ECC错误计数，ECC错误计数重启设备后会自动清除。

表6-23 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | N | N |

使用示例

清除设备0中编号为0的芯片的ECC错误计数。

```
npu-smi set -t clear-ecc-info -i 0 -c 0
      Status                         : OK
      Message                        : Set chip clear-ecc-info successfully
```

输出说明

表6-24 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 6.18 设置指定设备的所有芯片的容器共享模式

6.18 设置指定设备的所有芯片的容器共享模式

功能说明

npu-smi set -t device-share -i id -d value用于设置指定设备的所有芯片的容器共享模式。

命令格式

npu-smi set -t device-share -i id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| value | 容器使能状态：分为禁用、使能。; • 0：禁用; • 1：使能默认禁用。 |

使用指南

表6-25 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | NA root用户 | NA root用户 |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0所有芯片的容器共享模式为使能。

npu-smi set -t device-share -i 0 -d 1 This device does not support setting device-share.

输出说明

无

---

## 6.19 设置指定设备的指定芯片的容器共享模式

6.19 设置指定设备的指定芯片的容器共享模式

功能说明

npu-smi set -t device-share -i id -c chip_id -d value用于设置指定设备的指定芯片的容器共享模式。

命令格式

npu-smi set -t device-share -i id -c chip_id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| value | 容器使能状态：分为禁用、使能。; • 0：禁用; • 1：使能默认禁用。 |

使用指南

表6-26 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0中编号为0的芯片的容器共享模式为使能。

npu-smi set -t device-share -i 0 -c 0 -d 1 This device does not support setting device-share.

输出说明

无

---

## 6.20 设置指定芯片的算力等级

6.20 设置指定芯片的算力等级

功能说明

npu-smi set -t nve-level -i id -c chip_id -d value用于设置指定芯片的算力等级。

命令格式

npu-smi set -t nve-level -i id -c chip_id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| value | 算力等级：分为Low、Middle、High、Full。; • 0：Low; • 1：Middle; • 2：High; • 3：Full |

使用指南

表6-27 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | NA root用户 | NA root用户 |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0中编号为0的芯片算力等级。

npu-smi set -t nve-level -i 0 -c 0 -d 3 This device does not support setting nve-level.

输出说明

无

---

## 6.21 设置指定芯片的AI CPU数量

6.21 设置指定芯片的AI CPU 数量

功能说明

npu-smi set -t aicpu-config -i id -c chip_id -d value用于设置指定芯片的AI CPU数量。

命令格式

npu-smi set -t aicpu-config -i id -c chip_id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| value | 芯片的AI CPU数量。可设置为2、4、6。 |

使用指南

表6-28 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0中编号为0的芯片中AI CPU的数量为4。

npu-smi set -t aicpu-config -i 0 -c 0 -d 4 This device does not support setting aicpu-config.

输出说明

无

---

## 6.22 设置所有芯片的AI CPU、control CPU和data CPU数量

6.22 设置所有芯片的AI CPU、control CPU 和data CPU 数量

功能说明

npu-smi set -t cpu-num-cfg -i id -v ai_cpu_num:ctrl_cpu_num:data_cpu_num用于设置所有芯片的AI CPU、control CPU和data CPU数量。

命令格式

npu-smi set -t cpu-num-cfg -i id -v ai_cpu_num:ctrl_cpu_num:data_cpu_num

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| ai_cpu_num:ctrl_cpu_n um:data_cpu_num | 芯片的AI CPU数量：control CPU数量：data CPU数量 |

使用指南

表6-29 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0所有芯片中AI CPU、control CPU和data CPU数量为7:1:0。

npu-smi set -t cpu-num-cfg -i 0 -v 7:1:0

This device does not support setting cpu-num-cfg.

输出说明

无

---

## 6.23 设置指定芯片的AI CPU、control CPU和data CPU数量

6.23 设置指定芯片的AI CPU、control CPU 和data CPU 数量

功能说明

npu-smi set -t cpu-num-cfg -i id -c chip_id -v ai_cpu_num:ctrl_cpu_num:data_cpu_num用于设置指定芯片的AI CPU、control CPU 和data CPU数量。

命令格式

npu-smi set -t cpu-num-cfg -i id -c chip_id -v ai_cpu_num:ctrl_cpu_num:data_cpu_num

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| ai_cpu_num:ctrl_cpu_n um:data_cpu_num | 芯片的AI CPU数量：control CPU数量：data CPU数量 |

使用指南

设置CPU数量后，需要复位芯片生效。

表6-30 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0编号0的芯片中AI CPU、control CPU和data CPU数量为7:1:0。

npu-smi set -t cpu-num-cfg -i 0 -c 0 -v 7:1:0 This device does not support setting cpu-num-cfg.

输出说明

无

---

## 6.24 密钥吊销

6.24 密钥吊销

功能说明

npu-smi set -t revocate -i id -c chip_id -f file_path用于实现密钥吊销功能。

命令格式

npu-smi set -t revocate -i id -c chip_id -f file_path

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| file_path | 密钥吊销文件路径。 文件路径仅支持英文字母、数字、下划线（_）、点 （.）、斜线（/）、连字符（-）。 说明密钥吊销文件的获取请联系华为技术支持。 |

使用指南

-  此命令在确定需要进行对应的吊销操作时才可以使用，并且需要正确的吊销文件才可以吊销成功。否则，执行此命令会返回失败。

-  密钥吊销操作是不可逆的过程，吊销成功操作后，无法进行恢复，需谨慎使用。

-  执行吊销操作成功后，设备将不可用。

表6-31 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | NA root用户 | NA root用户 |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

对设备0进行密钥吊销。

npu-smi set -t revocate -i 0 -c 0 -f ***_CERT.data This device does not support setting revocate.

说明

***_CERT.data请用实际的密钥吊销文件名替换。

输出说明

表6-32 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 6.25 设置KMSAgent进程的服务状态

6.25 设置KMSAgent 进程的服务状态

功能说明

npu-smi set -t key-manage -s value用于设置KMSAgent进程（密钥管理进程）的服务状态。

命令格式

npu-smi set -t key-manage -s value

参数说明

| 类型 | 描述 |
| --- | --- |
| value | 服务状态：分为启动服务并使能服务自启动、关闭服务并禁止服务自启动。; • start：启动服务并使能服务自启动; • stop：关闭服务并禁止服务自启动默认状态为：stop |

使用指南

表6-33 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

启动服务并使能服务自启动。 npu-smi set -t key-manage -s start This device does not support setting key-manage.

输出说明

无

---

## 6.26 设置指定芯片异步拷贝的业务数据长度

6.26 设置指定芯片异步拷贝的业务数据长度

功能说明

npu-smi set -t vnpu-svm -i id -c chip_id -v length用于设置指定芯片异步拷贝的业务数据长度。

命令格式

npu-smi set -t vnpu-svm -i id -c chip_id -v length

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| length | 异步拷贝的业务数据长度。单位：Byte 取值范围为：[0,18446744073709551615]，默认值： 137438953472 |

使用指南

表6-34 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0中编号为0的芯片异步拷贝的业务数据长度。

npu-smi set -t vnpu-svm -i 0 -c 0 -v 100 This device does not support setting vnpu-svm.

输出说明

无

---

## 6.27 设置PKCS的使能状态

6.27 设置PKCS 的使能状态

功能说明

npu-smi set -t pkcs-enable -d value用于设置设备的PKCS（Public Key Cryptography Standards）的使能状态。

命令格式

npu-smi set -t pkcs-enable -d value

参数说明

表6-35 参数说明

| 类型 | 描述 |
| --- | --- |
| value | PKCS的使能状态。分为禁用、使能。; • 0：使能; • 1：禁用默认为禁用状态。 |

使用指南

表6-36 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

开启设备的PKCS使能。

npu-smi set -t pkcs-enable -d 0 This device does not support setting pkcs-enable.

输出说明

无

---

## 6.28 设置所有芯片BAR空间拷贝使能状态

6.28 设置所有芯片BAR 空间拷贝使能状态

功能说明

npu-smi set -t p2p-mem-cfg -i id -d value用于设置所有芯片BAR空间拷贝使能状态。

命令格式

npu-smi set -t p2p-mem-cfg -i id -d value

参数说明

表6-37 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| value | BAR空间拷贝的使能状态。分为禁用、使能。; • 0：禁用; • 1：使能默认为使能状态。 |

使用指南

表6-38 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0的BAR空间拷贝状态为使能。

npu-smi set -t p2p-mem-cfg -i 0 -d 1 This device does not support setting p2p-mem-cfg.

输出说明

无

---

## 6.29 设置指定芯片BAR空间拷贝使能状态

6.29 设置指定芯片BAR 空间拷贝使能状态

功能说明

npu-smi set -t p2p-mem-cfg -i id -c chip_id -d value用于设置指定芯片BAR空间拷贝使能状态。

命令格式

npu-smi set -t p2p-mem-cfg -i id -c chip_id -d value

参数说明

表6-39 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| value | BAR空间拷贝的使能状态。分为禁用、使能。; • 0：禁用; • 1：使能默认为使能状态。 |

使用指南

表6-40 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0中编号为0的芯片的BAR空间拷贝状态为使能。

npu-smi set -t p2p-mem-cfg -i 0 -c 0 -d 1 This device does not support setting p2p-mem-cfg.

输出说明

无

---

## 6.30 设置风扇模式

6.30 设置风扇模式

功能说明

npu-smi set -t pwm-mode -d value用于设置风扇模式。

命令格式

npu-smi set -t pwm-mode -d value

参数说明

表6-41 参数说明

| 类型 | 描述 |
| --- | --- |
| value | 风扇使能模式。分为手动模式、自动模式。; • 0：手动模式; • 1：自动模式默认为手动模式。 |

使用指南

表6-42 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备的风扇模式为手动模式。

npu-smi set -t pwm-mode -d 0 This device does not support setting pwm-mode.

输出说明

无

---

## 6.31 设置风扇调速比

6.31 设置风扇调速比

功能说明

npu-smi set -t pwm-duty-ratio -d value用于设置风扇调速比。

命令格式

npu-smi set -t pwm-duty-ratio -d value

参数说明

表6-43 参数说明

| 类型 | 描述 |
| --- | --- |
| value | 风扇调速比。 取值范围：0~100，单位为%。 默认40。 |

使用指南

表6-44 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备的风扇调速比为40。

npu-smi set -t pwm-duty-ratio -d 40 This device does not support setting pwm-duty-ratio.

输出说明

无

---

## 6.32 设置指定芯片MAC地址

6.32 设置指定芯片MAC 地址

功能说明

npu-smi set -t mac-addr -i id -c chip_id -d mac_id -s mac_string用于设置指定芯片 MAC地址。

命令格式

npu-smi set -t mac-addr -i id -c chip_id -d mac_id -s mac_string

参数说明

表6-45 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| mac_id | MAC地址编号，取值范围[0,3]。; • 0：eth0; • 1：eth1; • 2：eth2; • 3：eth3 |
| mac_string | 为网口配置的MAC地址。 格式如下：“XX:XX:XX:XX:XX:XX” |

使用指南

表6-46 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0中编号为0的芯片的MAC地址为00:05:xx:xx:55:07。

npu-smi set -t mac-addr -i 0 -c 0 -d 0 -s 00:05:xx:xx:55:07 This device does not support setting mac-addr.

输出说明

无

---

## 6.33 设置指定芯片的休眠时间

6.33 设置指定芯片的休眠时间

功能说明

npu-smi set -t power-state -i id -c chip_id -d value用于设置指定芯片的休眠状态。

命令格式

npu-smi set -t power-state -i id -c chip_id -d value

参数说明

表6-47 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| value | 休眠时间，取值为[200,604800000]（单位：ms）。 |

使用指南

命令执行后设备立即进入休眠状态，休眠时间结束后自动唤醒。

表6-48 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0中编号为0的芯片的休眠时间为200毫秒。

npu-smi set -t power-state -i 0 -c 0 -d 200 This device does not support setting power-state.

输出说明

无

---

## 6.34 设置启动介质

6.34 设置启动介质

功能说明

npu-smi set -t boot-select -i id -c chip_id -d value用于设置启动介质。

命令格式

npu-smi set -t boot-select -i id -c chip_id -d value

参数说明

表6-49 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 |
| value | 启动介质，分为M.2 SSD与eMMC，默认eMMC。; • 3：M.2 SSD; • 4：eMMC |

使用指南

表6-50 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0中编号为0的芯片的启动介质为M.2 SSD。

npu-smi set -t boot-select -i 0 -c 0 -d 3 This device does not support setting boot-select.

输出说明

无

---

## 6.35 设置CPU频率

6.35 设置CPU 频率

功能说明

npu-smi set -t cpu-freq-up -i id -d value用于设置CPU频率。

命令格式

npu-smi set -t cpu-freq-up -i id -d value

参数说明

表6-51 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| value | CPU频率配置状态。取值为0或1：; • 0：CPU 1.9GHz, AICore 800MHz; • 1：CPU 1.0GHz, AICore 800MHz |

使用指南

表6-52 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置CPU的频率为1.0GHz。

npu-smi set -t cpu-freq-up -i 0 -d 1

This device does not support setting cpu-freq-up.

输出说明

无

---

## 6.36 设置日志落盘持久化功能开关模式

6.36 设置日志落盘持久化功能开关模式

功能说明

npu-smi set -t sys-log-enable -d mode用于设置日志落盘持久化功能开关模式。

命令格式

npu-smi set -t sys-log-enable -d mode

参数说明

表6-53 参数说明

| 类型 | 描述 |
| --- | --- |
| mode | 设置日志落盘持久化功能开关模式。取值为0或1，默认是 0。; • 0：日志落盘持久化功能关闭模式; • 1：日志落盘持久化功能开启模式 |

使用指南

-  该命令为持久化命令，重启系统后日志落盘持久化功能开关模式不变。

-  如果日志落盘配置持久化开关模式设置失败，返回“ERROR: The configuration file has been maliciously modified, please clear configuration and stop syslog collecting process first.”，则用户需要先执行npu-smi set -t clear-syslog-cfg 命令将配置文件恢复为默认配置且结束日志落盘相关进程，再设置日志落盘持久化功能开关模式。

表6-54 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | Y | N |

使用示例

设置日志落盘为持久化功能开启模式。

npu-smi set -t sys-log-enable -d 1 Set syslog mode success, mode = 1

输出说明

表6-55 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Set syslog mode success, mode = 1 | 命令执行成功的结果。 有如下两种状态：mode = 1，mode = 0。 |
| Set syslog mode failed. | 命令执行失败后的提示信息。 |

---

## 6.37 设置持续收集所有设备的日志

6.37 设置持续收集所有设备的日志

功能说明

npu-smi set -t sys-log-dump -s level -f path用于持续收集所有设备的日志。

命令格式

npu-smi set -t sys-log-dump -s level -f path

参数说明

表6-56 参数说明

| 类型 | 描述 |
| --- | --- |
| level | 日志落盘档位。档位需为整数，取值范围为1~10。 |
| path | 日志存放路径。 须为已存在的绝对路径且确保当前用户有读、写、执行权限。 |

使用指南

-  若开启日志落盘持久化功能和设置持续收集所有设备的日志，则重启系统后会自动持续收集所有设备的日志。开启日志落盘持久化功能操作，详细参见6.36 设置日志落盘持久化功能开关模式。

-  日志存放路径中，每个设备下都有一个时间戳文件用来保存持续收集的日志，该日志文件为当前时间戳文件。当前时间戳文件的日志容量或日志数量达到最大限制后，新日志将覆盖最早的日志。档位为1对应单个NPU设备当前时间戳文件存储日志最大容量约为100MB，每增加1档对应单个NPU设备的当前时间戳文件存储日志最大容量增加约100MB。

-  重启设备和重新执行当前命令，当前时间戳文件会变成历史时间戳文件，当历史时间戳文件的日志容量或日志数量达到最大限制后，会删除最早的历史时间戳文件直到历史时间戳文件的日志容量和日志数量同时满足限制。档位为1时对应单个 NPU设备历史时间戳文件存储日志最大容量为200MB，每增加1档对应单个NPU 设备的历史时间戳文件存储日志最大容量增加200MB。同时，系统最多保存99份历史时间戳文件。

-  档位为1对应单个NPU设备需要300MB的日志存储空间，每增加1档对应单个NPU 设备所需的存储空间增加300MB，用户可根据实际设备数量和日志落盘档位计算所需的日志存储空间，并确保日志存放路径下有当前所需的存储空间。

-  如果设置持续收集所有设备的日志，升级（或覆盖安装）驱动时会先关闭日志收集任务，升级（或覆盖安装）完成后，会自动重新开启日志收集任务。

表6-57 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | Y | N |

使用示例

设置将所有设备的日志持续收集至/home/tmp路径下，日志容量档位为3。

```
npu-smi set -t sys-log-dump -s 3 -f /home/tmp
This command will introduce a permanent process in host to collect system logs continuously, Make sure
that this path space capacity can save the system logs collected by the current gear setting.
Warning: if the gear you set this time is different from last time, some historical logs will be lost! Make sure
that historical logs are backed up!
Are you sure you want to continue this command?(Y/N)
y
2025-06-25 10:12:56.446 Start exporting logs and files to path: /home/tmp/NPU-0/2025-06-25-10-12-56
2025-06-25 10:12:56.448 Start exporting logs and files to path: /home/tmp/NPU-1/2025-06-25-10-12-56
2025-06-25 10:12:56.450 Start exporting logs and files to path: /home/tmp/NPU-2/2025-06-25-10-12-56
2025-06-25 10:12:56.452 Start exporting logs and files to path: /home/tmp/NPU-3/2025-06-25-10-12-56
```

输出说明

无

---

## 6.38 设置结束日志落盘进程并清除配置

6.38 设置结束日志落盘进程并清除配置

功能说明

npu-smi set -t clear-syslog-cfg用于结束所有持续收集设备日志的进程，并清除设置持续收集所有设备日志的相关配置。

命令格式

npu-smi set -t clear-syslog-cfg

参数说明

无

使用指南

表6-58 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | Y | N |

使用示例

设置结束所有持续收集设备日志的进程，并清除设置持续收集所有设备日志的相关配置。

npu-smi set -t clear-syslog-cfg Clear syslog config success.

输出说明

无

---

## 7.1 升级功能帮助

7.1 升级功能帮助

功能说明

npu-smi upgrade -h | --help用于显示升级命令的帮助信息。

命令格式

npu-smi upgrade -h

npu-smi upgrade --help

参数说明

无

使用指南

表7-1 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

显示升级命令的帮助信息。

npu-smi upgrade -h Usage: npu-smi upgrade <-h|-t type|-q type|-b type|-a type> [Options...]

```
Commands:
       -h, --help     Show this help text and exit
       -t type        Upgrade device firmware
       -q type        Query the upgrade status
       -b type        Query the firmware version
       -a type        Active the firmware version
                      type: mcu bootloader vrd
Options:
       -i ID          Upgrade for this card ID
       -f file        The firmware file path
```

输出说明

表7-2 打印信息说明

| 字段 | 说明 |
| --- | --- |
| -h | 命令的帮助信息。 |
| --help | 命令的帮助信息。 |
| -t type | 升级设备固件。 |
| -q type | 查询升级状态。 |
| -b type | 查询固件版本。 |
| -a type | 激活固件版本。 类型：mcu、bootloader、vrd。 |
| -i ID | 设备id。 |
| -f file | 固件文件路径。 |

---

## 7.2 查询固件升级状态

7.2 查询固件升级状态

功能说明

npu-smi upgrade -q item -i id用于查询固件的升级状态。

命令格式

npu-smi upgrade -q item -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| item | 固件类型。 有如下三种类型：mcu、bootloader、vrd。 该命令不支持bootloader、vrd。 |

使用指南

表7-3 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | N | N |

使用示例

查询设备0中MCU的固件升级状态。

说明

7.5 生效固件命令执行后，立即执行查询固件升级状态的命令会提示“This device does not support upgrading mcu.”，建议等待一分钟后执行。

```
npu-smi upgrade -q mcu -i 0
      Conclusion                     : PASS
      Message                        : Device upgrade successfully.
```

查询设备0中VRD的固件升级状态。

npu-smi upgrade -q vrd -i 0 This device does not support querying upgrade progress. 查询设备0中bootloader的固件升级状态。 npu-smi upgrade -q bootloader -i 0 This device does not support querying upgrade progress.

输出说明

表7-4 MCU 固件升级状态打印信息说明

| 字段 | 说明 |
| --- | --- |
| Conclusion | 升级结果。 有如下两种状态：PASS，Running。 |
| Message | 命令执行后的提示信息。 |

---

## 7.3 查询固件版本信息

7.3 查询固件版本信息

功能说明

npu-smi upgrade -b item -i id用于查询固件的版本信息。

命令格式

npu-smi upgrade -b item -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| item | 固件类型。 有如下三种类型：mcu、bootloader、vrd。 该命令不支持bootloader。 |

使用指南

表7-5 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | Y 运行用户组 （非root用户） | Y root用户 | N root用户 | N root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA |
| Atlas 800I A3超节点 | Y | Y | Y | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | Y | Y | Y | Y |

使用示例

查询设备0中MCU的固件版本信息。

npu-smi upgrade -b mcu -i 0 Version                        : 24.15.19

查询设备0中VRD的固件版本信息。

npu-smi upgrade -b vrd -i 0 VRD Count                      : 5

```
VRD Name                       : DIE0_AIC
        Current Version                : 5
        Target Version                 : 5
        Remaining Upgrade Count        : 255
VRD Name                       : DIE1_AIC
        Current Version                : 5
        Target Version                 : 5
        Remaining Upgrade Count        : 255
VRD Name                       : DIE0_BUS
        Current Version                : 5
        Target Version                 : 5
        Remaining Upgrade Count        : 255
VRD Name                       : DIE1_BUS
        Current Version                : 5
        Target Version                 : 5
        Remaining Upgrade Count        : 255
VRD Name                       : CORE0
        Current Version                : 5
        Target Version                 : 5
        Remaining Upgrade Count        : 255
查询设备0中bootloader的固件版本信息。
```

npu-smi upgrade -b bootloader -i 0 This device does not support querying version.

输出说明

表7-6 MCU 固件版本信息打印信息说明

| 字段 | 说明 |
| --- | --- |
| Version | 版本号。 |

表7-7 VRD 固件版本信息打印信息说明

| 字段 | 说明 |
| --- | --- |
| VRD Count | VRD固件个数。 |
| VRD Name | VRD固件名称。 |
| Current Version | 当前运行的VRD固件版本。 |
| Target Version | 待升级的VRD固件版本。 |
| Remaining Upgrade Count | 当前剩余的VRD固件升级次数。 |

---

## 7.4 升级固件

7.4 升级固件

功能说明

npu-smi upgrade -t item -i id -f file_path用于启动固件升级。

命令格式

npu-smi upgrade -t item -i id -f file_path

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| item | 固件类型。 有如下三种类型：mcu、bootloader、vrd。 该命令不支持bootloader、vrd。 |
| file_path | 升级文件路径。 文件路径仅支持英文字母、数字、下划线（_）、点 （.）、斜线（/）、连字符（-）。 |

使用指南

该命令不支持并发升级MCU固件。

表7-8 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | N | N |

使用示例

升级设备0中的MCU固件。 npu-smi upgrade -t mcu -i 0 -f Atlas-A3-hdk-mcu_x.x.x.hpm [WARNING]: Do not power off or restart the system during the upgrade. Validity                       : success

```
file_len(281463)--offset(281463) [100].
        transfile                      : successfully
        Status                         : start to upgrade
Start upgrade [100].
        Status                         : OK
        Message                        : Start device upgrade successfully
        Message                        : need active mcu
```

说明

Atlas-A3-hdk-mcu_x.x.x.hpm请用实际的固件包名替换。

升级设备0中的VRD固件。

npu-smi upgrade -t vrd -i 0

This device does not support upgrading vrd. 升级设备0中的bootloader固件。 npu-smi upgrade -t bootloader -i 0 -f ./bootloader.bin This device does not support upgrading bootloader.

输出说明

表7-9 升级MCU 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Validity | 固件合法性校验结果。 |
| transfile | 固件传输状态。 有如下两种状态：Fail，successfully。 |
| Status | 固件升级状态。 有如下两种状态：Fail，OK。 |
| Message | 命令执行后的提示信息。 |

---

## 7.5 生效固件

7.5 生效固件

功能说明

npu-smi upgrade -a item -i id在固件升级完成之后，用该命令生效固件的新版本。

命令格式

npu-smi upgrade -a item -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| item | 固件类型。 有如下三种类型：mcu、bootloader、vrd。 该命令不支持bootloader、vrd。 |

使用指南

表7-10 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | N | N |

使用示例

生效设备0中MCU的新版本固件。

```
npu-smi upgrade -a mcu -i 0
      Status                         : OK
      Message                        : The upgrade has taken effect after performed reboot successfully.
```

生效设备0中VRD的新版本固件。 npu-smi upgrade -a vrd -i 0 This device does not support activating vrd. 生效设备0中bootloader的新版本固件。 npu-smi upgrade -a bootloader -i 0 This device does not support activating bootloader.

输出说明

表7-11 生效MCU 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：Fail，OK。 |
| Message | 命令执行后的提示信息。 |

---

## 8.1 清除功能帮助

8.1 清除功能帮助

功能说明

npu-smi clear -h | --help用于显示清除命令的帮助信息。

命令格式

npu-smi clear -h

npu-smi clear --help

参数说明

无

使用指南

表8-1 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | N | N |

使用示例

显示清除命令的帮助信息。

npu-smi clear -h Usage: npu-smi clear <-h|-t type> [Options...]

```
Commands:
       -h, --help     Show this help text and exit
       -t type        The clear type for device
                      type: ecc-info, tls-cert-period.
Options:
       -i %d          Card ID
       -c %d          Chip ID
```

输出说明

表8-2 打印信息说明

| 字段 | 说明 |
| --- | --- |
| -h | 命令的帮助信息。 |
| --help | 命令的帮助信息。 |
| -t type | 设备的清除类型。 |
| -i %d | 设备id。 |
| -c %d | 芯片id。 |

---

## 8.2 清除所有芯片ECC错误计数

8.2 清除所有芯片ECC 错误计数

功能说明

npu-smi clear -t ecc-info -i id用于清除所有芯片ECC错误计数。

命令格式

npu-smi clear -t ecc-info -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

须知

该命令会导致需要隔离的片上内存多bit ECC故障地址被清除，故障地址冷隔离失效， 具有较高风险，请谨慎使用。

该命令只能清除历史累计统计及隔离页统计的所有芯片ECC错误计数，ECC错误计数重启设备后会自动清除。

表8-3 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | N | N |

使用示例

清除设备0所有芯片ECC错误计数。

```
npu-smi clear -t ecc-info -i 0
      Status                         : OK
      Message                        : Clear ecc-info successfully.
```

输出说明

表8-4 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK、Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 8.3 清除指定芯片ECC错误计数

8.3 清除指定芯片ECC 错误计数

功能说明

npu-smi clear -t ecc-info -i id -c chip_id用于清除指定芯片ECC错误计数。

命令格式

npu-smi clear -t ecc-info -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

须知

该命令会导致需要隔离的片上内存多bit ECC故障地址被清除，故障地址冷隔离失效， 具有较高风险，请谨慎使用。

该命令只能清除历史累计统计及隔离页统计的指定芯片ECC错误计数，ECC错误计数重启设备后会自动清除。

表8-5 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA |
| Atlas 800I A3超节点 | Y | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | Y | N | N | N | N |

使用示例

清除设备0指定芯片ECC错误计数。

```
npu-smi clear -t ecc-info -i 0 -c 0
        Status                         : OK
        Message                        : Clear ecc-info successfully.
```

输出说明

表8-6 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK、Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 9.1 查询算力切分模式

9.1 查询算力切分模式

功能说明

npu-smi info -t vnpu-mode用于查询算力切分模式。

命令格式

npu-smi info -t vnpu-mode

参数说明

无

使用指南

表9-1 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询算力切分模式。

npu-smi info -t vnpu-mode This device does not support querying vnpu-mode.

输出说明

无

---

## 9.2 查询算力切分模板信息

9.2 查询算力切分模板信息

功能说明

npu-smi info -t template-info用于查询算力切分模板信息。

命令格式

npu-smi info -t template-info

参数说明

无

使用指南

表9-2 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询算力切分模板信息。

npu-smi info -t template-info

This device does not support querying template-info.

输出说明

无

---

## 9.3 查询指定设备的算力切分模板信息

9.3 查询指定设备的算力切分模板信息

功能说明

npu-smi info -t template-info -i id用于查询指定设备的算力切分模板信息。

命令格式

npu-smi info -t template-info -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |

使用指南

表9-3 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0的算力切分模板信息。

npu-smi info -t template-info -i 0

This device does not support querying template-info.

输出说明

无

---

## 9.4 查询指定芯片的vNPU

9.4 查询指定芯片的vNPU

功能说明

npu-smi info -t info-vnpu -i id -c chip_id用于查询指定芯片的vNPU信息。

命令格式

npu-smi info -t info-vnpu -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

表9-4 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询设备0中编号为0的芯片的vNPU信息。

npu-smi info -t info-vnpu -i 0 -c 0

This device does not support querying info-vnpu.

输出说明

无

---

## 9.5 查询vNPU的配置恢复使能状态

9.5 查询vNPU 的配置恢复使能状态

功能说明

npu-smi info -t vnpu-cfg-recover用于查询vNPU的配置恢复使能状态。

命令格式

npu-smi info -t vnpu-cfg-recover

参数说明

无

使用指南

表9-5 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查询vNPU的配置恢复使能状态。

npu-smi info -t vnpu-cfg-recover This device does not support querying vnpu-cfg-recover.

输出说明

无

---

## 9.6 设置算力切分模式

9.6 设置算力切分模式

功能说明

npu-smi set -t vnpu-mode -d mode用于设置算力切分模式。

命令格式

npu-smi set -t vnpu-mode -d mode

参数说明

表9-6 参数说明

| 类型 | 描述 |
| --- | --- |
| mode | 算力切分模式。取值为0或1：; • 0：算力切分容器模式; • 1：算力切分虚拟机模式 |

使用指南

表9-7 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置vNPU的模式为算力切分容器模式。

npu-smi set -t vnpu-mode -d 0 This device does not support setting vnpu-mode.

输出说明

无

---

## 9.7 创建指定芯片的vNPU

9.7 创建指定芯片的vNPU

功能说明

npu-smi set -t create-vnpu -i id -c chip_id -f vnpu_config [-v vnpu_id] 用于创建指定模板的vNPU，也可指定vNPU的id。

命令格式

npu-smi set -t create-vnpu -i id -c chip_id -f vnpu_config [-v vnpu_id]

参数说明

表9-8 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |
| vnpu_config | 算力切分模板名称。 各模板对应的资源配置请参见9.2 查询算力切分模板信息。 |
| vnpu_id | 指定需要创建的vNPU的id。 首次创建不需要指定该参数，由系统默认分配；重启后若业务需要使用重启前的vnpu_id，可以使用-v参数指定重启前的vnpu_id进行恢复。 vnpu_id的取值范围为[phy_id*16 + 100, phy_id * 16+115] phy_id：物理id。可通过执行ls /dev/davinci*命令获取芯片的物理id。 例如：显示/dev/davinci0，表示芯片的物理id为0。 vnpu_id传入4294967295时表示不指定虚拟设备号。 说明同一设备内不可重复创建相同vnpu_id的vNPU。 |

使用指南

表9-9 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

在设备0中编号为0的芯片上根据模板vir05_1c_8g创建vNPU。

npu-smi set -t create-vnpu -i 0 -c 0 -f vir05_1c_8g This device does not support setting create-vnpu. 在设备0中编号为0的芯片上指定vnpu_id为103创建vNPU设备，此vNPU的模板为 vir05_1c_8g。 npu-smi set -t create-vnpu -i 0 -c 0 -f vir05_1c_8g -v 103

This device does not support setting create-vnpu.

输出说明

无

---

## 9.8 销毁指定芯片的vNPU

9.8 销毁指定芯片的vNPU

功能说明

npu-smi set -t destroy-vnpu -i id -c chip_id -v vnpu_id用于销毁指定vNPU。

命令格式

npu-smi set -t destroy-vnpu -i id -c chip_id -v vnpu_id

参数说明

表9-10 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |
| vnpu_id | 销毁的vNPU的id |

使用指南

表9-11 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

销毁设备0编号0的芯片中编号为100的vNPU设备。

npu-smi set -t destroy-vnpu -i 0 -c 0 -v 100 This device does not support setting destroy-vnpu.

输出说明

无

---

## 9.9 设置vNPU的配置恢复使能状态

9.9 设置vNPU 的配置恢复使能状态

功能说明

npu-smi set -t vnpu-cfg-recover -d mode用于设置vNPU的配置恢复使能状态。

命令格式

npu-smi set -t vnpu-cfg-recover -d mode

参数说明

表9-12 参数说明

| 类型 | 描述 |
| --- | --- |
| mode | vNPU的配置恢复使能状态。分为禁用、使能。默认为使能状态。; • 0：禁用; • 1：使能 |

使用指南

表9-13 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置vNPU的配置恢复状态为禁用。

npu-smi set -t vnpu-cfg-recover -d 0

This device does not support setting vnpu-cfg-recover.

输出说明

无

---

## 9.10 复位vNPU

9.10 复位vNPU

功能说明

npu-smi set -t reset-vnpu -i vnpu_id用于复位指定vNPU。

命令格式

npu-smi set -t reset-vnpu -i vnpu_id

参数说明

| 类型 | 描述 |
| --- | --- |
| vnpu_id | vNPU的id。Vnpu ID可通过9.4 查询指定芯片的vNPU查询。 |

使用指南

表9-14 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

复位编号为100的vNPU。 npu-smi set -t reset-vnpu -i 100

This device does not support setting reset-vnpu.

输出说明

无

---

## 10.1 获取CSR

10.1 获取CSR

功能说明

npu-smi info -t tls-csr-get -i id -c chip_id用于获取TLS证书对应的CSR文件。

命令格式

npu-smi info -t tls-csr-get -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

表10-1 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

获取设备0中编号为0的芯片的TLS证书对应的CSR文件。

npu-smi info -t tls-csr-get -i 0 -c 0

This device does not support querying tls-csr-get.

输出说明

无

---

## 10.2 预置/更新TLS证书

10.2 预置/更新TLS 证书

功能说明

npu-smi set -t tls-cert -i id -c chip_id -f "TLS证书 CA根证书 二级CA证书"用于导入 TLS证书。

命令格式

npu-smi set -t tls-cert -i id -c chip_id -f "TLS证书 CA根证书 二级CA证书"

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |
| TLS证书 CA根证书 二级CA证书 | TLS证书路径、CA根证书路径、二级CA证书路径。 |

使用指南

表10-2 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设备0中编号为0的芯片导入TLS证书。

npu-smi set -t tls-cert -i 2 -c 0 -f "rsa.d2.pem rsa.rca.pem rsa.oca.pem"

This device does not support setting tls-cert.

输出说明

无

---

## 10.3 查看证书信息

10.3 查看证书信息

功能说明

npu-smi info -t tls-cert -i id -c chip_id查看证书信息。

命令格式

npu-smi info -t tls-cert -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

表10-3 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

查看设备0中编号为0的芯片的证书信息。

npu-smi info -t tls-cert -i 0 -c 0 This device does not support querying tls-cert.

输出说明

无

---

## 10.4 设置证书过期阈值

10.4 设置证书过期阈值

功能说明

npu-smi set -t tls-cert-period -i id -c chip_id -s period用于设置TLS证书过期阈值。

命令格式

npu-smi set -t tls-cert-period -i id -c chip_id -s period

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |
| period | TLS证书过期告警阈值。 配置范围：7~180天，默认90天。 |

使用指南

表10-4 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

设置设备0中编号为0的芯片的TLS证书过期阈值。

npu-smi set -t tls-cert-period -i 0 -c 0 -s 90

This device does not support setting tls-cert-period.

输出说明

无

---

## 10.5 读取证书过期阈值

10.5 读取证书过期阈值

功能说明

npu-smi info -t tls-cert-period -i id -c chip_id用于读取配置的TLS过期告警阈值。

命令格式

npu-smi info -t tls-cert-period -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

表10-5 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组 （非root用户） | N root用户 | N root用户 | N root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

读取设备0中编号为0的芯片配置的TLS过期告警阈值。

npu-smi info -t tls-cert-period -i 0 -c 0 This device does not support querying tls-cert-period.

输出说明

无

---

## 10.6 恢复证书默认过期阈值

10.6 恢复证书默认过期阈值

功能说明

npu-smi clear -t tls-cert-period -i id -c chip_id恢复证书默认过期阈值。

命令格式

npu-smi clear -t tls-cert-period -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

表10-6 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

恢复设备0中编号为0的芯片的证书默认过期阈值。

npu-smi clear -t tls-cert-period -i 0 -c 0 This device does not support setting tls-cert-period.

输出说明

无

---

## 10.7 查询是否烧录rootkey根证书

10.7 查询是否烧录rootkey 根证书

功能说明

npu-smi info -t rootkey -i id -c chip_id用于数据加密硬件根密钥能力（例如模型）。

命令格式

npu-smi info -t rootkey -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备id。通过npu-smi info -l命令查出的NPU ID即为设备 id。 |
| chip_id | 芯片id。通过npu-smi info -m命令查出的Chip ID即为芯片id。 该命令不支持指定MCU的Chip ID。 |

使用指南

表10-7 部署场景

| 硬件型号/场景 | 物理机场景 | 物理机场景 | 物理机映射容器场景 | 直通虚拟机场景 | 直通虚拟机容器场景 |
| --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组 （非root用户） | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | N |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N |
| Atlas 800T A3 超节点 | N | N | N | NA | NA |
| Atlas 800I A3超节点 | N | N | N | NA | NA |
| A200T A3 Box8 超节点服务器 | N | N | N | N | N |

使用示例

用于查询设备0中编号为0的芯片是否支持数据加密硬件根密钥能力（例如模型）。

npu-smi info -t rootkey -i 0 -c 0

This device does not support querying rootkey.

输出说明

无
