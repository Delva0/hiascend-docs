# HDK 26.0.RCx Atlas A3 npu-smi Command Reference (ZH)

> Version: `HDK 26.0.RCx` | Sections: 162 | Source: HDK 26.0.RCx Atlas A3 npu-smi Command Reference (ZH) (HDK 26.0.RCx, official PDF)

## Table of Contents

1. 1.1 Ascend HDK接口和命令工具简介
2. 1.2 npu-smi工具使用导读
3. 2 查询帮助
4. 3 查询npu-smi工具版本
5. 4.1 信息查询帮助
6. 4.2 查询基本信息
7. 4.3 查询NPU的详细信息
8. 4.4 查询指定芯片信息
9. 4.5 查询所有芯片监测数据
10. 4.6 查询指定芯片监测数据
11. 4.7 查询所有NPU设备
12. 4.8 查询所有芯片映射关系信息
13. 4.9 查询所有芯片常用信息
14. 4.10 查询所有芯片闪存信息
15. 4.11 查询指定芯片闪存信息
16. 4.12 查询所有芯片内存信息
17. 4.13 查询指定芯片内存信息
18. 4.14 查询所有芯片统计信息
19. 4.15 查询指定芯片统计信息
20. 4.16 查询所有芯片温度
21. 4.17 查询指定芯片温度
22. 4.18 查询所有芯片功率
23. 4.19 查询指定芯片功率
24. 4.20 查询所有芯片电压
25. 4.21 查询指定芯片电压
26. 4.22 查询所有芯片健康状态
27. 4.23 查询指定芯片健康状态
28. 4.24 查询MCU监测信息
29. 4.25 查询所有芯片的SSH使能状态
30. 4.26 查询指定芯片的SSH使能状态
31. 4.27 查询所有芯片ECC错误计数
32. 4.28 查询指定芯片ECC错误计数
33. 4.29 查询ECC使能状态
34. 4.30 查询p2p使能状态
35. 4.31 查询指定芯片boot区
36. 4.32 查询指定芯片传感器信息
37. 4.33 查询指定芯片系统时间
38. 4.34 查询NPU与MCU之间的I2C通道是否正常
39. 4.35 查询产品类型
40. 4.36 查询指定芯片的产品类型
41. 4.37 查询指定芯片的Matrix进程监测数据
42. 4.38 查询用户证书
43. 4.39 查询用户自定义信息
44. 4.40 查询AI芯片的IP信息
45. 4.41 查询所有芯片的PCIe误码计数
46. 4.42 查询指定芯片的PCIe误码计数
47. 4.43 查询所有芯片的容器共享模式
48. 4.44 查询指定芯片的容器共享模式
49. 4.45 查询容器共享持久化使能状态
50. 4.46 查询指定芯片的算力等级
51. 4.47 查询指定芯片的AI CPU和control CPU的数量
52. 4.48 查询所有芯片的AI CPU、control CPU和data CPU数量
53. 4.49 查询指定芯片的AI CPU、control CPU和data CPU数量
54. 4.50 查询KMSAgent进程的服务状态
55. 4.51 查询NPU设备首次上电的时间
56. 4.52 查询所有芯片的进程占用内存
57. 4.53 查询指定芯片的进程占用内存
58. 4.54 查询指定芯片异步拷贝的业务数据长度
59. 4.55 根据芯片的物理ID查询对应的Logic ID、NPU ID和Chip ID信息
60. 4.56 查询PKCS使能状态
61. 4.57 查询所有芯片BAR空间拷贝使能状态
62. 4.58 查询指定芯片BAR空间拷贝使能状态
63. 4.59 查询风扇模式
64. 4.60 查询风扇调速比
65. 4.61 查询指定芯片MAC地址
66. 4.62 查询所有芯片MAC地址
67. 4.63 查询NPU工作模式
68. 4.64 查询启动介质
69. 4.65 查询多NPU的拓扑结构
70. 4.66 查询指定芯片超节点信息
71. 4.67 查询指定芯片die间SIO状态
72. 4.68 查询NPU指定芯片的HCCS链路信息
73. 4.69 查询NPU指定芯片端口的HCCS链路信息
74. 4.70 查询NPU指定芯片的HCCS链路拓扑信息
75. 4.71 查询NPU指定芯片端口的HCCS链路拓扑信息
76. 4.72 查询指定芯片的HCCS链路带宽
77. 4.73 查询CPU频率信息
78. 4.74 查询所有芯片的HCCS可用信用证数量
79. 4.75 查询指定芯片的HCCS可用信用证数量
80. 4.76 查询日志落盘持久化配置信息
81. 4.77 查询AI CPU算子用户自定义验签能力使能状态
82. 4.78 查询AI CPU算子验签模式
83. 4.79 查询AI CPU算子超时时间刻度
84. 4.80 查询所有芯片AI CPU算子验签导入的证书信息
85. 4.81 查询多Die通容器策略的模式
86. 4.82 查询多Die通容器策略的持久化使能状态
87. 4.83 查询BF16的饱和计算模式
88. 4.84 查询INT的饱和计算模式
89. 5.1 配置功能帮助
90. 5.2 收集日志
91. 5.3 复位标卡
92. 5.4 复位NPU
93. 5.5 设置MCU监测状态
94. 5.6 设置boot区
95. 5.7 设置机械硬盘上下电
96. 5.8 配置所有芯片的SSH使能状态
97. 5.9 配置指定芯片的SSH使能状态
98. 5.10 配置ECC使能状态
99. 5.11 配置用户证书
100. 5.12 配置用户自定义信息
101. 5.13 设置AI芯片的IP信息
102. 5.14 清除所有芯片的PCIe误码计数
103. 5.15 清除指定芯片的PCIe误码计数
104. 5.16 清除所有芯片ECC错误计数
105. 5.17 清除指定芯片ECC错误计数
106. 5.18 设置指定设备的所有芯片的容器共享模式
107. 5.19 设置指定设备的指定芯片的容器共享模式
108. 5.20 设置容器共享持久化使能状态
109. 5.21 设置指定芯片的算力等级
110. 5.22 设置指定芯片的AI CPU数量
111. 5.23 设置所有芯片的AI CPU、control CPU和data CPU数量
112. 5.24 设置指定芯片的AI CPU、control CPU和data CPU数量
113. 5.25 密钥吊销
114. 5.26 设置KMSAgent进程的服务状态
115. 5.27 设置指定芯片异步拷贝的业务数据长度
116. 5.28 设置PKCS的使能状态
117. 5.29 设置所有芯片BAR空间拷贝使能状态
118. 5.30 设置指定芯片BAR空间拷贝使能状态
119. 5.31 设置风扇模式
120. 5.32 设置风扇调速比
121. 5.33 设置指定芯片MAC地址
122. 5.34 设置指定芯片的休眠时间
123. 5.35 设置启动介质
124. 5.36 设置CPU频率
125. 5.37 设置日志落盘持久化功能开关模式
126. 5.38 设置持续收集所有设备的日志
127. 5.39 设置结束日志进程并清除配置
128. 5.40 设置AI CPU算子用户自定义验签能力使能状态
129. 5.41 设置AI CPU算子验签模式
130. 5.42 设置AI CPU算子超时时间刻度
131. 5.43 设置所有芯片AI CPU算子验签导入的证书信息
132. 5.44 设置指定芯片的QoS
133. 5.45 设置多Die通容器策略的模式
134. 5.46 设置多Die通容器策略的持久化使能状态
135. 5.47 设置BF16的饱和计算模式
136. 5.48 设置INT的饱和计算模式
137. 6.1 升级功能帮助
138. 6.2 查询固件升级状态
139. 6.3 查询固件版本信息
140. 6.4 升级固件
141. 6.5 生效固件
142. 7.1 清除功能帮助
143. 7.2 清除所有芯片ECC错误计数
144. 7.3 清除指定芯片ECC错误计数
145. 8.1 设置昇腾虚拟化实例（AVI）模式
146. 8.2 查询昇腾虚拟化实例（AVI）模式
147. 8.3 查询昇腾虚拟化实例（AVI）模板信息
148. 8.4 查询指定设备的昇腾虚拟化实例（AVI）模板信息
149. 8.5 查询指定芯片的vNPU
150. 8.6 查询vNPU的配置恢复使能状态
151. 8.7 创建指定芯片的vNPU
152. 8.8 销毁指定芯片的vNPU
153. 8.9 设置vNPU的配置恢复使能状态
154. 8.10 复位vNPU
155. 9.1 获取CSR
156. 9.2 预置/更新TLS证书
157. 9.3 查看证书信息
158. 9.4 设置证书过期阈值
159. 9.5 读取证书过期阈值
160. 9.6 恢复证书默认过期阈值
161. 9.7 查询是否烧录rootkey根证书
162. 10 返回码

---

## 1.1 Ascend HDK接口和命令工具简介

1.1 Ascend HDK 接口和命令工具简介

本章节介绍了npu-smi工具、DCMI接口和hccn_tool工具的定义、功能及使用场景。

-  npu-smi（NPU System Management Interface）是NPU的设备管理工具，在驱动安装完成后，可以使用该工具查询NPU设备的信息和使用情况，便于用户了解当前NPU的状态，并提供命令用于对NPU进行固件升级、清除设备信息、配置参数和资源复位等操作。驱动安装过程中会默认安装npu-smi工具至“/usr/local/sbin/”和“/usr/local/bin/”路径下。

-  DCMI（DaVinci Card Management Interface）是NPU的设备管理API接口，在驱动安装完成后，可以使用该接口查询NPU设备的信息和使用情况，便于用户了解当前NPU的状态，并提供接口用于对NPU进行固件升级、清除设备信息、配置参数和资源复位等操作。用户可以根据业务需要，调用DCMI接口完成第三方系统二次集成开发。

-  hccn_tool（Collective Communications Network Tool）是NPU的集群网络管理工具，可以使用该工具设置和获取NPU设备上的端口信息，并持久化NPU设备端口的配置信息，便于用户进行网络初始化、配置优化以及故障排查等工作。驱动安装过程中会默认安装hccn_tool工具，在驱动安装完成后，hccn_tool的软链接位于“/usr/bin/”下，实际路径为“/usr/local/Ascend/driver/tools”。

-  msnpureport工具是NPU的设备导出工具，在驱动安装完成后，可以使用该工具导出Device侧产生的系统类日志和文件，查询和设置Device侧的维测信息，便于用户进行后续的日志分析和问题定位等工作。

用户在使用npu-smi工具、DCMI接口和hccn_tool工具时，对于不同产品的不同命令或接口，在不同的部署场景下支持情况亦不相同，详细情况请参见相关命令或接口的 “不同部署场景下的支持情况”表，其对应部署场景分类定义及说明如表1-1所示。

说明

-  如果部分部署场景在本文档的相关命令或接口描述中未提及，则表明该产品不涉及此场景， 当前未规划。

-  本文档中“不同部署场景下的支持情况”表中的Y表示支持；N表示不支持；N/A表示不涉及，当前未规划此场景。

表1-1 部署场景分类定义及说明

| 部署场景分类 | 子场景分类 | 子场景说明 |
| --- | --- | --- |
| 物理机场景a | 物理机场景 （裸机） | NPU设备直接在物理机（裸机）上使用。 |
|  | 物理机+普通容器场景 | 将物理机的NPU设备映射进普通容器中使用。 |
|  | 物理机+特权容器场景 | 将物理机的NPU设备映射进特权容器中使用。 |
| 虚拟机场景b | 直通虚拟机场景 | 将单个物理NPU设备的资源全部分配给虚拟机使用，该虚拟机独占单个NPU资源。主要涉及整机全部NPU设备直通（整卡直通）、部分NPU设备直通 （部分卡直通）、单个NPU设备直通（单卡直通） 等不同使用场景。 |
|  | 直通虚拟机 +普通容器场景 | 将单个物理NPU设备的资源全部分配给虚拟机，然后将NPU设备资源映射进该虚拟机创建的普通容器中使用。 |
|  | 直通虚拟机 +特权容器场景 | 将单个物理NPU设备的资源全部分配给虚拟机，然后将NPU设备资源映射进该虚拟机创建的特权容器中使用。 |
| 昇腾虚拟化实例c（全称 Ascend Virtual Instance，简称为AVI） | 物理机+容器 AVI场景 | 在物理机上通过npu-smi工具或DCMI API接口对 NPU硬件资源根据用户指定的需求划分出vNPU， 将创建的vNPU挂载到容器中使用。 |
|  | 物理机+虚拟机AVI场景 | 在物理机上通过npu-smi工具或DCMI API接口对 NPU硬件资源根据用户指定的需求划分出vNPU， 将创建的vNPU分配给虚拟机使用。单个vNPU只能给单个虚拟机使用，但是单个虚拟机可以挂载多个 vNPU。 |
|  | 虚拟机+容器 AVI场景 | 在物理机上通过npu-smi或者DCMI API接口对NPU 硬件资源根据用户指定的需求划分出vNPU，通过虚拟机挂载指定的vNPU资源，然后在虚拟机内部进一步将创建的vNPU挂载到容器中使用。 |
|  | 直通虚拟机 +容器AVI场景 | 将单个物理NPU设备的资源全部分配给虚拟机后， 先在虚拟机上通过npu-smi或者DCMI API接口对 NPU资源根据用户指定的需求划分出vNPU，再映射到容器中使用。 |
| a：指在物理机环境中操作NPU资源的场景，包括物理机和物理机+容器。 b：指在虚拟机环境中操作NPU资源的场景，包括直通虚拟机和直通虚拟机+容器。 c：指通过资源虚拟化技术将1个NPU切分成若干个vNPU（虚拟NPU）实例挂载到虚拟机或容器中使用，使得1个NPU同时支持多个计算调度任务。AVI通过算力资源切分的方式，实现了资源虚拟化复用并保证了资源的安全隔离，大大降低了用户使用 NPU算力的门槛和成本，并且支持多租户按需进行资源申请或回收管理。 |  |  |

---

## 1.2 npu-smi工具使用导读

1.2 npu-smi 工具使用导读

-  不支持多线程并发使用npu-smi命令。

-  本文的命令回显信息主要以Atlas 9000 A3 SuperPoD 集群算力系统为示例，仅供用户参考，请以实际查询的回显信息为准。

-  本文涉及的容器场景除特殊说明外，均指普通容器。

---

## 2 查询帮助

2 查询帮助

功能说明

npu-smi -h | --help用于显示工具的帮助信息。

命令格式

npu-smi -h

npu-smi --help

参数说明

无

使用指南

表2-1 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | Y root用户 | Y root用户 | NA root用户 |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表2-2 打印信息说明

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

## 3 查询npu-smi工具版本

3 查询npu-smi 工具版本

功能说明

npu-smi -v用于查询npu-smi工具的版本信息。

命令格式

npu-smi -v

参数说明

无

使用指南

表3-1 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | Y root用户 | Y root用户 | NA root用户 |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询npu-smi的版本信息。

npu-smi -v

npu-smi version: xxx

输出说明

表3-2 打印信息说明

| 字段 | 说明 |
| --- | --- |
| npu-smi version | npu-smi的版本信息。 |

---

## 4.1 信息查询帮助

4.1 信息查询帮助

功能说明

npu-smi info -h | --help用于显示信息查询命令的帮助信息。

命令格式

npu-smi info -h

npu-smi info --help

参数说明

无

使用指南

表4-1 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

显示信息查询命令的帮助信息。

```
npu-smi info -h
   Usage: npu-smi info <watch|proc|-h|-m|-l|-t type> [Options...]
Commands:
       watch          Show all device's status in scrolling format
       proc           Show device's matrix process status in scrolling format
       -h, --help     Show this help text and exit
       -m             Show all device's mapping information
       -l             Show all device's topology information
       -t type        Show information for type
                      type: board, flash, memory, usages, sensors, temp, power, volt, mac-addr,
                            common, health, product, ecc, ip, sys-time, i2c_check, work-mode,
                            ecc-enable, p2p-enable, ssh-enable, license, customized-info, device-share,
                            device-share-cfg-recover, nve-level, aicpu-config, pcie-err, mcu-monitor,
                            err-count, boot-area, vnpu-mode, info-vnpu, vnpu-svm, cpu-num-cfg,
                            first-power-on-date, proc-mem, phyid-remap, vnpu-cfg-recover, key-manage,
                            template-info, pkcs-enable, p2p-mem-cfg, pwm-mode, pwm-duty-ratio,
                            boot-select, topo, hccs, sio-info, spod-info, tls-csr-get, tls-cert,
                            tls-cert-period, rootkey, hccs-bw, cpu-freq-up, sys-log-info, hccs-credit,
                            custom-op-secverify-enable, custom-op-secverify-mode, op-timeout,
                            custom-op-secverify-cert, multi-die-policy, multi-die-policy-cfg-recover,
                            bf16-saturation-mode, int-saturation-mode.
Options:
       -i %d          Card ID
       -c %d          Chip ID
       -p %d          Chip Physical ID
```

输出说明

表4-2 打印信息说明

| 字段 | 说明 |
| --- | --- |
| watch | 显示设备的监测信息。 |
| proc | 显示芯片的Matrix进程监测数据。 |
| -h | 命令的帮助信息。 |
| --help | 命令的帮助信息。 |
| -m | 显示所有芯片的映射关系信息。 |
| -l | 显示所有NPU设备。 |
| -t type | 命令类型。 |
| -i %d | 设备ID。 |
| -c %d | 芯片ID。 |
| -p %d | 芯片物理ID。 |

---

## 4.2 查询基本信息

4.2 查询基本信息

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
表4-3 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器 AVI场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | Y root用户 | Y root用户 | NA root用户 |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询所有设备的基本信息。

npu-smi info

```
+------------------------------------------------------------------------------------------------------------------+
| npu-smi xxx                                          Version: xxx                                                |
+---------------------------+---------------+----------------------------------------------------------------------+
| NPU   Name                | Health        | Power(W)            Temp(C)                  Hugepages-Usage(page)   |
| Chip  Phy-ID              | Bus-Id        | AICore(%)           Memory-Usage(MB)         HBM-Usage(MB)           |
+===========================+===============
+======================================================================+
| 0     xxx                 | OK            | 162.4               33                       0    / 0                |
| 0     0                   | 0000:9D:00.0  | 0                   0    / 0                 2964 / 65536            |
+------------------------------------------------------------------------------------------------------------------+
| 0     xxx                 | OK            | -                   36                       0    / 0                |
| 1     1                   | 0000:9F:00.0  | 0                   0    / 0                 2882 / 65536            |
+===========================+===============
+======================================================================+
| 1     xxx                 | OK            | 154.1               33                       0    / 0                |
| 0     2                   | 0000:99:00.0  | 0                   0    / 0                 2909 / 65536            |
+------------------------------------------------------------------------------------------------------------------+
| 1     xxx                 | OK            | -                   33                       0    / 0                |
| 1     3                   | 0000:9B:00.0  | 0                   0    / 0                 2870 / 65536            |
+===========================+===============
+======================================================================+
| 2     xxx                 | OK            | 160.0               32                       0    / 0                |
| 0     4                   | 0000:95:00.0  | 0                   0    / 0                 2901 / 65536            |
+------------------------------------------------------------------------------------------------------------------+
| 2     xxx                 | OK            | -                   72                       0    / 0                |
| 1     5                   | 0000:97:00.0  | 0                   0    / 0                 2877 / 65536            |
+===========================+===============
+======================================================================+
| 3     xxx                 | OK            | 156.8               35                       0    / 0                |
| 0     6                   | 0000:91:00.0  | 0                   0    / 0                 2890 / 65536            |
+------------------------------------------------------------------------------------------------------------------+
| 3     xxx                 | OK            | -                   33                       0    / 0                |
| 1     7                   | 0000:93:00.0  | 0                   0    / 0                 2870 / 65536            |
+===========================+===============
+======================================================================+
| 4     xxx                 | OK            | 159.7               59                       0    / 0                |
| 0     8                   | 0000:8D:00.0  | 0                   0    / 0                 2898 / 65536            |
+------------------------------------------------------------------------------------------------------------------+
| 4     xxx                 | OK            | -                   33                       0    / 0                |
| 1     9                   | 0000:8F:00.0  | 0                   0    / 0                 2882 / 65536            |
+===========================+===============
+======================================================================+
| 5     xxx                 | OK            | 161.8               34                       0    / 0                |
| 0     10                  | 0000:89:00.0  | 0                   0    / 0                 2897 / 65536            |
+------------------------------------------------------------------------------------------------------------------+
| 5     xxx                 | OK            | -                   32                       0    / 0                |
| 1     11                  | 0000:8B:00.0  | 0                   0    / 0                 2882 / 65536            |
+===========================+===============
+======================================================================+
| 6     xxx                 | OK            | 165.4               33                       0    / 0                |
| 0     12                  | 0000:85:00.0  | 0                   0    / 0                 2909 / 65536            |
+------------------------------------------------------------------------------------------------------------------+
| 6     xxx                 | OK            | -                   33                       0    / 0                |
| 1     13                  | 0000:87:00.0  | 0                   0    / 0                 2870 / 65536            |
+===========================+===============
+======================================================================+
| 7     xxx                 | OK            | 160.9               39                       0    / 0                |
| 0     14                  | 0000:81:00.0  | 0                   0    / 0                 2897 / 65536            |
+------------------------------------------------------------------------------------------------------------------+
| 7     xxx                 | OK            | -                   33                       0    / 0                |
| 1     15                  | 0000:83:00.0  | 0                   0    / 0                 2882 / 65536            |
+===========================+===============
+======================================================================+
+---------------------------+---------------+----------------------------------------------------------------------+
| NPU     Chip              | Process id    | Process name       | Process memory(MB)    | Process id in container |
+===========================+===============
+======================================================================+
| No running processes found in NPU 0                                                                              |
+===========================+===============
+======================================================================+
| No running processes found in NPU 1                                                                              |
+===========================+===============
+======================================================================+
| No running processes found in NPU 2                                                                              |
+===========================+===============
+======================================================================+
| No running processes found in NPU 3                                                                              |
+===========================+===============
+======================================================================+
| No running processes found in NPU 4                                                                              |
+===========================+===============
+======================================================================+
| No running processes found in NPU 5                                                                              |
+===========================+===============
+======================================================================+
| No running processes found in NPU 6                                                                              |
+===========================+===============
+======================================================================+
| No running processes found in NPU 7                                                                              |
+===========================+===============
+======================================================================+
```

输出说明

表4-4 打印信息说明

| 字段 | 说明 |
| --- | --- |
| npu-smi | npu-smi工具版本。 |
| Version | 驱动版本。 |
| NPU | 设备ID。 |
| Name | 芯片名称。 |
| Health | 芯片的健康状态。 有如下五种状态：OK、Warning、 Alarm、Critical或UNKNOWN; • OK：正常; • Warning：一般告警; • Alarm：重要告警; • Critical：紧急告警; • UNKNOWN：该设备不存在或未启动 |
| Power(W) | 芯片功率。 说明当Chip id为0时，Power(W)显示的功率为 NPU的总功率；当Chip id为1时，功耗显示为; - 。 |
| Temp(C) | 芯片温度（单位：°C）。 说明由于芯片本体、TIM材料形变、结构公差、上层应用等差异，芯片间会呈现温度差异，无过温告警则不影响功能和性能。 |
| Hugepages-Usage(page) | 大页内存占比（单位：page），每一个 page的大小是2048KB。 |
| Chip | 芯片ID。 |
| Phy-ID | 芯片物理ID。 |
| Bus-Id | BUS ID。 |
| AICore(%) | AICore占用率。 |
| Memory-Usage(MB) | DDR内存占比。 |
| HBM-Usage(MB) | 片上内存占比，无业务下系统会占用一部分内存。 |
| Process id | 进程ID。 |
| Process name | 进程名称。 |
| Process memory(MB) | 进程占用的内存（单位：MB）。 |

| 字段 | 说明 |
| --- | --- |
| Process id in container | 容器内启动的进程ID。 说明; • 物理机中查询，Process id in container显示为NA。; • 特权容器中查询; • 若为物理机中启动的进程ID，则在特权容器中查询到的Process id in container值与Process id值相同。; • 若为容器中启动的进程ID，则在特权容器中查询到的Process id in container 值与Process id值不同。; • 普通容器中查询; • 若为物理机或特权容器中启动的进程 ID，则在普通容器中查询不到相关进程。; • 若为普通容器中启动的进程ID，则在普通容器中查询到的Process id in container值与Process id值相同。; • 虚拟机场景中该字段查询结果与物理机保持一致。 |

说明

在非容器场景下执行npu-smi info命令后，回显信息的最后一行如果显示如下提醒，说明驱动包未完整安装，请重新安装驱动包。

[WARNING]The driver package may not be completely installed, which may cause function abnormal. Please reinstall it.

---

## 4.3 查询NPU的详细信息

4.3 查询NPU 的详细信息

功能说明

npu-smi info -t board -i id用于查询NPU的详细信息。

命令格式

npu-smi info -t board -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

查询Compatibility前NPU固件和NPU驱动的安装、升级必须生效。

表4-5 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0的具体信息。

npu-smi info -t board -i 0

```
NPU ID                         : 0
    Product Name                   : NA
    Model                          : NA
    Manufacturer                   : Huawei
    Serial Number                  : NA
    Software Version               : xxx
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

表4-6 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Product Name | 产品名称。 |
| Model | 产品型号。 |
| Manufacturer | 生产厂家。 |
| Serial Number | 产品序列号。 |
| Software Version | NPU驱动版本。 |
| Firmware Version | NPU固件版本。 说明非root用户查询NPU固件版本，查询结果为 NA。 |
| Compatibility | NPU驱动和NPU固件兼容性。; • OK：驱动和固件兼容。; • NOK：驱动和固件不兼容。; • UNKNOWN：驱动和固件配套关系未知。; • NOT SUPPORT：不支持查询驱动和固件兼容关系。 说明非root用户查询驱动和固件兼容关系，查询结果为NOT SUPPORT。 |
| Main Board ID | 主板ID。 |
| Board ID | 单板ID。 |
| PCB ID | PCB版本编号。 |
| BOM ID | BOM版本编号。 |
| PCIe Bus Info | PCIe总线信息。 |
| Slot ID | 槽位号信息。 |
| Class ID | 类型ID。 |
| PCI Vendor ID | PCI制造商ID。 |
| PCI Device ID | PCI设备ID。 |
| Subsystem Vendor ID | 子系统制造商ID。 |
| Subsystem Device ID | 子系统设备ID。 |
| Chip Count | 芯片个数。 |

---

## 4.4 查询指定芯片信息

4.4 查询指定芯片信息

功能说明

npu-smi info -t board -i id -c chip_id用于查询设备某一芯片的详细信息。

命令格式

npu-smi info -t board -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

该命令不支持在非root用户下查询NPU的Firmware Version。

表4-7 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的详细信息。

npu-smi info -t board -i 0 -c 0

```
NPU ID                         : 0
        NPU Name                       : 93xx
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

表4-8 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| NPU Name | 该模组上的NPU型号。 |
| Chip ID | 芯片ID。 |
| Chip Name | 芯片名称。 |
| Chip Version | 芯片版本。 |
| Board ID | 单板ID。 |
| PCB ID | PCB版本编号，取值固定显示为NA。 |
| BOM ID | BOM版本编号。 |
| VDie ID | 芯片VDie编号。 |
| NDie ID | 芯片NDie编号。 |
| Chip Position ID | 芯片位置。 |
| PCIe Bus Info | PCIe总线信息。 |
| Firmware Version | 固件版本。 |

---

## 4.5 查询所有芯片监测数据

4.5 查询所有芯片监测数据

功能说明

npu-smi info watch用于查询所有设备上所有芯片（MCU芯片除外）的监测数据。

npu-smi info watch -i id用于查询指定设备上所有芯片（MCU芯片除外）的监测数据。

命令格式

npu-smi info watch

npu-smi info watch -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备 ID。 |

使用指南

-  该命令在开启profiling时不支持查询AI Core(%)，返回值为0，实际无意义。

-  该命令不支持查询MCU芯片的监测数据。

表4-9 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

```
●
查询所有设备上所有芯片的监测数据。
npu-smi info watch
NpuID(Idx)  ChipId(Idx) Pwr(W)      Temp(C)     AI Core(%)  AI Cpu(%)   Ctrl Cpu(%) Memory(%)
Memory BW(%) NPU Util(%)   AI Cube(%)
0           0           185.4       48          0           0           0           0           0            0              0
0           1           -           48          0           0           1           0           0            0              0
1           0           184.4       48          0           0           0           0           0            0              0
1           1           -           48          0           0           0           0           0            0              0
3           0           189.4       49          0           0           0           0           0            0              0
3           1           -           49          0           0           0           0           0            0              0
0           0           185.4       48          0           0           0           0           0            0              0
0           1           -           48          0           0           0           0           0            0              0
1           0           183.5       48          0           0           1           0           0            0              0
1           1           -           48          0           0           0           0           0            0              0
3           0           189.6       49          0           0           0           0           0            0              0
3           1           -           49          0           0           2           0           0            0              0
0           0           184.1       48          0           0           0           0           0            0              0
0           1           -           48          0           0           0           0           0            0              0
1           0           183.8       48          0           0           1           0           0            0              0
1           1           -           48          0           0           2           0           0            0              0
3           0           188.2       49          0           0           0           0           0            0              0
3           1           -           49          0           0           2           0           0            0              0
●
查询指定设备上所有芯片的监测数据。
npu-smi info watch -i 0
NpuID(Idx)  ChipId(Idx) Pwr(W)      Temp(C)     AI Core(%)  AI Cpu(%)   Ctrl Cpu(%) Memory(%)
Memory BW(%) NPU Util(%)   AI Cube(%)
0           0           185.0       48          0           0           3           0           0            0             0
0           1           -           48          0           0           1           0           0            0             0
0           0           183.4       48          0           0           0           0           0            0             0
0           1           -           48          0           0           0           0           0            0             0
0           0           185.1       48          0           0           2           0           0            0             0
0           1           -           48          0           0           1           0           0            0             0
0           0           184.4       48          0           0           0           0           0            0             0
0           1           -           48          0           0           0           0           0            0             0
```

输出说明

表4-10 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NpuID(Idx) | 设备ID。 |
| ChipId(Idx) | 芯片ID。 |
| Pwr(W) | 功率（单位：W）。 说明当Chip id为0时，Pwr(W)显示的功率为NPU 的总功率；当Chip id为1时，功耗显示为 - 。 |
| Temp(C) | 温度（单位：°C）。 |
| AI Core(%) | AI Core占用率。 |
| AI Cpu(%) | AI Cpu占用率。 |
| Ctrl Cpu(%) | Ctrl Cpu占用率。 |
| Memory(%) | 片上内存占用率。 |
| Memory BW(%) | 片上内存带宽占用率。 |
| NPU Util(%) | NPU综合利用率。 |
| AI Cube(%) | AI Cube占用率。 |

---

## 4.6 查询指定芯片监测数据

4.6 查询指定芯片监测数据

功能说明

npu-smi info watch -i id -c chip_id -d delay_seconds -s watch_type用于查询指定芯片的监测数据。

命令格式

npu-smi info watch -i id -c chip_id -d delay_seconds -s watch_type

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备 ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片 ID。 该命令不支持指定MCU的Chip ID。 |
| delay_seconds | 每轮查询延迟时长，单位为秒。取值范围为1~100，默认为1 秒。 |
| watch_type | 监测类型。可以多个参数同时使用。; • p代表功率; • t代表温度; • a代表AI Core占用率; • i代表AI Cpu占用率; • c代表Ctrl Cpu占用率; • m代表内存占用率; • b代表内存带宽占用率; • n代表NPU综合利用率; • u代表AI Cube占用率 |

使用指南

该命令在开启profiling时不支持查询AI Core(%)，返回值为0，实际无意义。

表4-11 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0编号为0的芯片的监测数据。

npu-smi info watch -i 0 -c 0 -d 5 -s ptaicmbnu

```
NpuID(Idx)  ChipId(Idx) Pwr(W)      Temp(C)     AI Core(%)  AI Cpu(%)   Ctrl Cpu(%) Memory(%)
Memory BW(%) NPU Util(%)   AI Cube(%)
0           0           185.7       48          0           0           0           0           0            0             0
0           0           183.8       48          0           0           0           0           0            0             0
0           0           184.9       48          0           0           0           0           0            0             0
0           0           184.1       48          0           0           0           0           0            0             0
0           0           183.9       48          0           0           0           0           0            0             0
0           0           184.1       48          0           0           0           0           0            0             0
```

输出说明

表4-12 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NpuID(Idx) | 设备ID。 |
| ChipId(Idx) | 芯片ID。 |
| Pwr(W) | 功率（单位：W）。 说明当Chip id为0时，Pwr(W)显示的功率为NPU 的总功率；当Chip id为1时，功耗显示为 - 。 |
| Temp(C) | 温度（单位：°C）。 |
| AI Core(%) | AI Core占用率。 |
| AI Cpu(%) | AI Cpu占用率。 |
| Ctrl Cpu(%) | Ctrl Cpu占用率。 |
| Memory(%) | 片上内存占用率。 |
| Memory BW(%) | 片上内存带宽占用率。 |
| NPU Util(%) | NPU综合利用率。 |
| AI Cube(%) | AI Cube占用率。 |

---

## 4.7 查询所有NPU设备

4.7 查询所有NPU 设备

功能说明

npu-smi info -l用于查询所有NPU设备。

命令格式

npu-smi info -l

参数说明

无

使用指南

表4-13 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询所有NPU设备的相关信息。

npu-smi info -l

```
Total Count                    : 1
NPU ID                         : 0
        Chip Count                     : 2
```

输出说明

表4-14 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Total Count | 总个数。 |
| NPU ID | 设备ID。 |
| Chip Count | 芯片个数（或die个数）。 |

---

## 4.8 查询所有芯片映射关系信息

4.8 查询所有芯片映射关系信息

功能说明

npu-smi info -m用于查询所有芯片的映射关系信息。

命令格式

npu-smi info -m

参数说明

无

使用指南

表4-15 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | Y root用户 | Y root用户 | NA root用户 |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-16 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 说明 NPU ID回显为-1时，表示此NPU不可用，显示的芯片映射关系信息无效。 |
| Chip ID | 芯片ID。 |
| Chip Logic ID | 芯片逻辑ID。 |
| Chip Phy-ID | 芯片物理ID。 |
| Chip Name | 芯片名称。 |

---

## 4.9 查询所有芯片常用信息

4.9 查询所有芯片常用信息

功能说明

npu-smi info -t common -i id用于查询所有芯片常用信息。

命令格式

npu-smi info -t common -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-17 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-18 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip Count | 芯片个数。 |
| Chip ID | 芯片ID。 |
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

## 4.10 查询所有芯片闪存信息

4.10 查询所有芯片闪存信息

功能说明

npu-smi info -t flash -i id用于查询所有芯片的闪存信息。

命令格式

npu-smi info -t flash -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-19 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-20 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip Count | 芯片个数。 |
| Flash Count | Flash个数。 |
| Flash ID | Flash ID。 |
| Manufacturer ID | 制造商ID。 |
| Capacity(MB) | 容量（单位：MB）。 |
| Chip ID | 芯片ID。 |

---

## 4.11 查询指定芯片闪存信息

4.11 查询指定芯片闪存信息

功能说明

npu-smi info -t flash -i id -c chip_id用于查询某个芯片的闪存信息。

命令格式

npu-smi info -t flash -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

使用指南

表4-21 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-22 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Flash Count | Flash个数。 |
| Flash ID | Flash ID。 |
| Manufacturer ID | 制造商ID。 |
| Capacity(MB) | 容量（单位：MB）。 |

---

## 4.12 查询所有芯片内存信息

4.12 查询所有芯片内存信息

功能说明

npu-smi info -t memory -i id用于查询所有芯片的内存信息。

命令格式

npu-smi info -t memory -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-23 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-24 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip Count | 芯片个数。 |
| DDR Capacity(MB) | DDR容量（单位：MB）。 |
| DDR Clock Speed(MHz) | DDR时钟频率（单位：MHz）。 |
| HBM Capacity(MB) | 片上内存容量（单位：MB）。 说明片上内存为64G，无业务时系统占用4G。 |
| HBM Clock Speed(MHz) | 当前片上内存时钟频率（单位：MHz）。 |
| HBM Temperature(C) | 片上内存温度（单位：°C）。 |
| HBM Manufacturer ID | 片上内存制造商ID。 |
| Chip ID | 芯片ID。 |

---

## 4.13 查询指定芯片内存信息

4.13 查询指定芯片内存信息

功能说明

npu-smi info -t memory -i id -c chip_id用于查询某个芯片的内存信息。

命令格式

npu-smi info -t memory -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

使用指南

表4-25 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-26 打印信息说明

| 字段 | 说明 |
| --- | --- |
| DDR Capacity(MB) | DDR容量（单位：MB）。 |
| DDR Clock Speed(MHz) | DDR时钟频率（单位：MHz）。 |
| HBM Capacity(MB) | 片上内存容量（单位：MB）。 说明片上内存为64G，无业务时系统占用4G。 |
| HBM Clock Speed(MHz) | 当前片上内存时钟频率（单位：MHz）。 |
| HBM Temperature(C) | 片上内存温度（单位：°C）。 |
| HBM Manufacturer ID | 片上内存制造商ID。 |

---

## 4.14 查询所有芯片统计信息

4.14 查询所有芯片统计信息

功能说明

npu-smi info -t usages -i id用于查询所有芯片的统计信息。

命令格式

npu-smi info -t usages -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

该命令在开启profiling时不支持查询Aicore Usage Rate(%)和Aivector Usage Rate(%)，返回值为0，实际无意义。

表4-27 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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
        NPU Utilization(%)             : 0
        Aicube Usage Rate(%)           : 0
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
        NPU Utilization(%)             : 0
        Aicube Usage Rate(%)           : 0
        Chip ID                        : 1
```

输出说明

表4-28 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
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
| NPU Utilization(%) | NPU综合利用率。 |
| Aicube Usage Rate(%) | Aicube占用率。 |
| Chip ID | 芯片ID。 |

---

## 4.15 查询指定芯片统计信息

4.15 查询指定芯片统计信息

功能说明

npu-smi info -t usages -i id -c chip_id用于查询某个芯片的统计信息。

命令格式

npu-smi info -t usages -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

使用指南

该命令在开启profiling时不支持查询Aicore Usage Rate(%)和Aivector Usage Rate(%)，返回值为0，实际无意义。

表4-29 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | Y root用户 | Y root用户 | NA root用户 |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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
        NPU Utilization(%)             : 0
        Aicube Usage Rate(%)           : 0
```

输出说明

表4-30 打印信息说明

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
| NPU Utilization(%) | NPU综合利用率。 |
| Aicube Usage Rate(%) | Aicube占用率。 |

---

## 4.16 查询所有芯片温度

4.16 查询所有芯片温度

功能说明

npu-smi info -t temp -i id用于查询所有芯片的温度。

命令格式

npu-smi info -t temp -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-31 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-32 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip Count | 芯片个数。 |
| NPU Temperature (C) | NPU温度（单位：°C）。 |
| Chip ID | 芯片ID。 |
| LM75A_TE (C) | 进风口温度（单位：°C）。 |
| LM75B_TE (C) | 出风口温度（单位：°C）。 |
| Chip Name | 芯片名称。 |

---

## 4.17 查询指定芯片温度

4.17 查询指定芯片温度

功能说明

npu-smi info -t temp -i id -c chip_id用于查询某个芯片的温度。

命令格式

npu-smi info -t temp -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

表4-33 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

-  查询设备0中编号为0（NPU）的芯片的温度。 npu-smi info -t temp -i 0 -c 0 NPU Temperature (C)            : 81

-  查询设备0中编号为2（MCU）的芯片的温度。 npu-smi info -t temp -i 0 -c 2 LM75A_TE (C)                   : 52 LM75B_TE (C)                   : 55

输出说明

表4-34 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU Temperature (C) 说明 chip_id指定为NPU的Chip ID时输出该字段。 | NPU温度（单位：°C）。 |
| LM75A_TE (C) 说明 chip_id指定为MCU的Chip ID时输出该字段。 | 进风口温度（单位：°C）。 |
| LM75B_TE (C) 说明 chip_id指定为MCU的Chip ID时输出该字段。 | 出风口温度（单位：°C）。 |

---

## 4.18 查询所有芯片功率

4.18 查询所有芯片功率

功能说明

npu-smi info -t power -i id用于查询所有芯片的功率。

命令格式

npu-smi info -t power -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-35 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-36 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID |
| Chip Count | 芯片个数 |
| NPU Real-time Power(W) | NPU实时功率（单位：W） |
| Chip ID | 芯片ID |

---

## 4.19 查询指定芯片功率

4.19 查询指定芯片功率

功能说明

npu-smi info -t power -i id -c chip_id用于查询某个芯片的功率。

命令格式

npu-smi info -t power -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

使用指南

表4-37 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片功率。

npu-smi info -t power -i 0 -c 0

NPU Real-time Power(W)         : 152.4

输出说明

表4-38 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU Real-time Power(W) | NPU实时功率（单位：W）。 |

---

## 4.20 查询所有芯片电压

4.20 查询所有芯片电压

功能说明

npu-smi info -t volt -i id用于查询所有芯片的电压。

命令格式

npu-smi info -t volt -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

不支持查询MCU的电压。

表4-39 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-40 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip Count | 芯片个数。 |
| Chip ID | 芯片ID。 |
| Voltage(V) | 电压值（单位：V）。 |

---

## 4.21 查询指定芯片电压

4.21 查询指定芯片电压

功能说明

npu-smi info -t volt -i id -c chip_id用于查询某个芯片的电压。

命令格式

npu-smi info -t volt -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

不支持查询MCU的电压。

表4-41 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的电压。

npu-smi info -t volt -i 0 -c 0

Voltage(V)                     : 0.72

输出说明

表4-42 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Voltage(V) | 电压值（单位：V）。 |

---

## 4.22 查询所有芯片健康状态

4.22 查询所有芯片健康状态

功能说明

npu-smi info -t health -i id用于查询所有芯片的健康状态。

命令格式

npu-smi info -t health -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

该命令在物理机+容器AVI场景下不支持查询MCU的Health。

表4-43 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-44 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip Count | 芯片个数。 |
| Chip ID | 芯片ID。 |
| Health | 芯片的健康状态。 有如下五种状态：OK、Warning、 Alarm、Critical或UNKNOWN; • OK：正常; • Warning：一般告警; • Alarm：重要告警; • Critical：紧急告警; • UNKNOWN：该设备不存在或未启动 |
| Chip Name | 芯片名称。 |

---

## 4.23 查询指定芯片健康状态

4.23 查询指定芯片健康状态

功能说明

npu-smi info -t health -i id -c chip_id用于查询某个芯片的健康状态。

命令格式

npu-smi info -t health -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

该命令在物理机+容器AVI场景下不支持查询MCU的Health Status。

表4-45 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的健康状态。

```
npu-smi info -t health -i 0 -c 0
        Health Status                  : OK
        Error Code                     : NA
        Error Information              : NA
```

输出说明

表4-46 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Health Status | 芯片的健康状态。 有如下五种状态：OK、Warning、Alarm、Critical或 UNKNOWN。; • OK：正常; • Warning：一般告警; • Alarm：重要告警; • Critical：紧急告警; • UNKNOWN：该设备不存在或未启动 |
| Error Code | 错误码。 若打印信息中提示有错误码，请参考对应产品的《黑匣子错误码信息列表》或《健康管理故障定义》进行查看。 |
| Error Information | 错误信息。 |

---

## 4.24 查询MCU监测信息

4.24 查询MCU 监测信息

功能说明

npu-smi info -t mcu-monitor -i id -c chip_id用于查询MCU监测信息。

命令格式

npu-smi info -t mcu-monitor -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

表4-47 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询MCU监测信息。 npu-smi info -t mcu-monitor -i 0 -c 2

This device does not support querying mcu-monitor.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.25 查询所有芯片的SSH使能状态

4.25 查询所有芯片的SSH 使能状态

功能说明

npu-smi info -t ssh-enable -i id用于查询所有芯片的SSH使能状态。

命令格式

npu-smi info -t ssh-enable -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-48 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0所有芯片的SSH使能状态。

npu-smi info -t ssh-enable -i 0 This device does not support querying ssh-enable.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.26 查询指定芯片的SSH使能状态

4.26 查询指定芯片的SSH 使能状态

功能说明

npu-smi info -t ssh-enable -i id -c chip_id用于查询某个芯片的SSH使能状态。

命令格式

npu-smi info -t ssh-enable -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

表4-49 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的SSH使能状态。

npu-smi info -t ssh-enable -i 0 -c 0 This device does not support querying ssh-enable.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.27 查询所有芯片ECC错误计数

4.27 查询所有芯片ECC 错误计数

功能说明

npu-smi info -t ecc -i id用于查询所有芯片的ECC错误计数。

命令格式

npu-smi info -t ecc -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

该命令支持在物理机+特权容器场景下使用。

表4-50 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | NA root用户 | NA root用户 | N root用户 |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-51 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip Count | 芯片个数。 |
| Chip ID | 芯片ID。 |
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

## 4.28 查询指定芯片ECC错误计数

4.28 查询指定芯片ECC 错误计数

功能说明

npu-smi info -t ecc -i id -c chip_id用于查询某个芯片的ECC错误计数。

命令格式

npu-smi info -t ecc -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

使用指南

该命令支持在物理机+特权容器场景下使用。

表4-52 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-53 打印信息说明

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

## 4.29 查询ECC使能状态

4.29 查询ECC 使能状态

功能说明

npu-smi info -t ecc-enable -i id用于查询NPU设备的ECC使能状态。

命令格式

npu-smi info -t ecc-enable -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-54 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | NA root用户 | NA root用户 | N root用户 |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0的ECC使能状态。

npu-smi info -t ecc-enable -i 0

HBM ECC-Enable Status          : True

输出说明

表4-55 打印信息说明

| 字段 | 说明 |
| --- | --- |
| HBM ECC-Enable Status | 片上内存的ECC使能状态。 有如下两种状态：False、True 默认状态为True。 |

---

## 4.30 查询p2p使能状态

4.30 查询p2p 使能状态

功能说明

npu-smi info -t p2p-enable -i id用于查询NPU设备的p2p使能状态。

命令格式

npu-smi info -t p2p-enable -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-56 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0的p2p使能状态。

npu-smi info -t p2p-enable -i 0

This device does not support querying p2p-enable.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.31 查询指定芯片boot区

4.31 查询指定芯片boot 区

功能说明

npu-smi info -t boot-area -i id -c chip_id用于查询某个芯片boot区。

命令格式

npu-smi info -t boot-area -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

表4-57 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | N root用户 | N root用户 | NA root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的boot区。

npu-smi info -t boot-area -i 0 -c 0 This device does not support querying boot-area.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.32 查询指定芯片传感器信息

4.32 查询指定芯片传感器信息

功能说明

npu-smi info -t sensors -i id -c chip_id用于查询指定芯片传感器信息。

命令格式

npu-smi info -t sensors -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

使用指南

表4-58 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-59 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Soc Max Temperature (C) | SOC的最高温度（单位：°C）。 |
| SFP Temperature (C) | 光模块的温度（单位：°C）。 说明; • 若光模块为铜缆，无效温度显示为NA。; • 若未配置光模块，则不显示此字段。 |
| NDIE Temperature (C) | NDie的温度（单位：°C）。 |
| HBM Temperature (C) | 片上内存的温度（单位：°C）。 |

---

## 4.33 查询指定芯片系统时间

4.33 查询指定芯片系统时间

功能说明

npu-smi info -t sys-time -i id -c chip_id用于查询某个芯片的系统时间。

命令格式

npu-smi info -t sys-time -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

使用指南

表4-60 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0编号为0的芯片系统时间。

npu-smi info -t sys-time -i 0 -c 0

System Time(local)             : Sat Mar  8 20:15:38 2025

输出说明

表4-61 打印信息说明

| 字段 | 说明 |
| --- | --- |
| System Time(local) | NPU设备中指定芯片的系统时间，以 Host侧的本地时区表示。 |

---

## 4.34 查询NPU与MCU之间的I2C通道是否正常

4.34 查询NPU 与MCU 之间的I2C 通道是否正常

功能说明

npu-smi info -t i2c_check -i id用于查询NPU与MCU之间的I2C通道是否正常。

命令格式

npu-smi info -t i2c_check -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-62 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0与MCU之间的I2C通道状态。

npu-smi info -t i2c_check -i 0 This device does not support querying i2c_check.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.35 查询产品类型

4.35 查询产品类型

功能说明

npu-smi info -t product -i id用于查询产品类型。

命令格式

npu-smi info -t product -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-63 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0的产品类型。具体产品型号以实际查询的产品为准。

npu-smi info -t product -i 0

This device does not support querying product.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.36 查询指定芯片的产品类型

4.36 查询指定芯片的产品类型

功能说明

npu-smi info -t product -i id -c chip_id用于查询指定芯片的产品类型。

命令格式

npu-smi info -t product -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

表4-64 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | N root用户 | N root用户 | NA root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的产品类型。具体产品型号以实际查询的产品为准。

npu-smi info -t product -i 0 -c 0 This device does not support querying product.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.37 查询指定芯片的Matrix进程监测数据

4.37 查询指定芯片的Matrix 进程监测数据

功能说明

npu-smi info proc -i id -c chip_id -d delay_seconds用于查询指定芯片的Matrix进程监测数据。

命令格式

npu-smi info proc -i id -c chip_id -d delay_seconds

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| delay_seconds | 每轮查询延迟时长，单位为秒。取值范围为1~100，默认为1秒。 |

使用指南

表4-65 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0，编号为0的芯片每隔2秒内的Matrix进程监测数据。

npu-smi info proc -i 0 -c 0 -d 2 This device does not support querying proc info.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.38 查询用户证书

4.38 查询用户证书

功能说明

npu-smi info -t license -i id用于查询用户的证书。

命令格式

npu-smi info -t license -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-66 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

获取设备0的证书。

npu-smi info -t license -i 0 This device does not support querying license.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.39 查询用户自定义信息

4.39 查询用户自定义信息

功能说明

npu-smi info -t customized-info -i id用于查询用户自定义信息。

命令格式

npu-smi info -t customized-info -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-67 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

获取设备0的用户自定义信息。

npu-smi info -t customized-info -i 0

This device does not support querying customized-info.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.40 查询AI芯片的IP信息

4.40 查询AI 芯片的IP 信息

功能说明

npu-smi info -t ip -i id -c chip_id用于查询AI芯片的IP信息。

命令格式

npu-smi info -t ip -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

表4-68 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | N root用户 | N root用户 | NA root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的AI芯片的IP信息。

npu-smi info -t ip -i 0 -c 0 This device does not support querying ip.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.41 查询所有芯片的PCIe误码计数

4.41 查询所有芯片的PCIe 误码计数

功能说明

npu-smi info -t err-count -i id用于查询所有芯片PCIe误码计数。

npu-smi info -t pcie-err -i id用于查询所有芯片PCIe误码计数。

命令格式

npu-smi info -t err-count -i id

npu-smi info -t pcie-err -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

npu-smi info -t err-count -i id

表4-69 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

npu-smi info -t pcie-err -i id

对于A200T A3 Box8 系列硬件产品，该命令支持在物理机+特权容器场景下使用。

表4-70 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

该命令不支持的回显如下：

查询设备0所有芯片的PCIe误码统计。

npu-smi info -t err-count -i 0 This device does not support querying err-count.npu-smi info -t pcie-err -i 0 This device does not support querying pcie-err.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

在A200T A3 Box8 系列硬件产品设备上支持的回显如下：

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

表4-71 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip count | 设备中NPU芯片个数。 |
| TX Error Count | PCIe发送错误计数。 |
| RX Error Count | PCIe接收错误计数。 |
| Lcrc Error Count | PCIe DDLP LCRC校验错误计数。 |
| Ecrc Error Count | PCIe TLP ECRC校验错误计数。 |
| Retry Count | PCIe链路重传计数。 |
| Chip ID | 芯片ID。 |

---

## 4.42 查询指定芯片的PCIe误码计数

4.42 查询指定芯片的PCIe 误码计数

功能说明

npu-smi info -t err-count -i id -c chip_id用于查询指定芯片的PCIe误码计数。

npu-smi info -t pcie-err -i id -c chip_id用于查询指定芯片的PCIe误码计数。

命令格式

npu-smi info -t err-count -i id -c chip_id

npu-smi info -t pcie-err -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

npu-smi info -t err-count -i id -c chip_id

表4-72 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

npu-smi info -t pcie-err -i id -c chip_id

对于A200T A3 Box8 系列硬件产品支持在物理机+特权容器场景下使用该命令。

表4-73 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

该命令不支持的回显如下：

查询设备0中编号为0的芯片的PCIe误码计数。

npu-smi info -t err-count -i 0 -c 0 This device does not support querying err-count.npu-smi info -t pcie-err -i 0 -c 0 This device does not support querying pcie-err.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

在A200T A3 Box8 系列硬件产品设备上支持的回显如下：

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

表4-74 打印信息说明

| 字段 | 说明 |
| --- | --- |
| TX Error Count | PCIe发送错误计数。 |
| RX Error Count | PCIe接收错误计数。 |
| Lcrc Error Count | PCIe DDLP LCRC校验错误计数。 |
| Ecrc Error Count | PCIe TLP ECRC校验错误计数。 |
| Retry Count | PCIe链路重传计数。 |

---

## 4.43 查询所有芯片的容器共享模式

4.43 查询所有芯片的容器共享模式

功能说明

npu-smi info -t device-share -i id用于查询指定设备的所有芯片的容器共享模式。

命令格式

npu-smi info -t device-share -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

-  虚拟机场景不支持容器共享功能，该命令查询结果无实际意义。

-  设置容器共享模式后，重启系统后容器使能状态默认为禁用。

-  该命令支持在物理机+特权容器场景下使用。

表4-75 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0所有芯片的容器共享模式。

```
npu-smi info -t device-share -i 0
        NPU ID                         : 0
        Chip Count                     : 2
Device-share Status            : True
        Chip ID                        : 0
Device-share Status            : True
        Chip ID                        : 1
```

输出说明

表4-76 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip Count | 芯片个数。 |
| Device-share Status | 设备共享状态。 有如下两种状态：False、True。 |
| Chip ID | 芯片ID。 |

---

## 4.44 查询指定芯片的容器共享模式

4.44 查询指定芯片的容器共享模式

功能说明

npu-smi info -t device-share -i id -c chip_id用于查询指定设备的指定芯片的容器共享模式。

命令格式

npu-smi info -t device-share -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

-  虚拟机场景不支持容器共享功能，该命令查询结果无实际意义。

-  设置容器共享模式后，重启系统后容器使能状态默认为禁用。

-  该命令支持在物理机+特权容器场景下使用。

表4-77 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的容器共享模式。

```
npu-smi info -t device-share -i 0 -c 0
        Device-share Status            : True
        Chip ID                        : 0
```

输出说明

表4-78 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Device-share Status | 设备共享状态。 有如下两种状态：False、True。 |
| Chip ID | 芯片ID。 |

---

## 4.45 查询容器共享持久化使能状态

4.45 查询容器共享持久化使能状态

功能说明

npu-smi info -t device-share-cfg-recover用于查询容器共享持久化使能状态。

命令格式

npu-smi info -t device-share-cfg-recover

参数说明

无

使用指南

-  设置容器共享模式后，若持久化功能为开启状态，则重启系统后容器使能状态与重启前保持一致。

-  该命令支持在物理机+特权容器场景下使用。

表4-79 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询当前环境的容器共享持久化使能状态。 npu-smi info -t device-share-cfg-recover

Device-share config recover mode : Enable

输出说明

表4-80 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Device-share config recover mode | 命令执行的结果，有如下两种状态：; • mode = 1（Enable）; • mode = 0（Disable） |

---

## 4.46 查询指定芯片的算力等级

4.46 查询指定芯片的算力等级

功能说明

npu-smi info -t nve-level -i id -c chip_id用于查询指定芯片的算力等级。

命令格式

npu-smi info -t nve-level -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

表4-81 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片算力等级。

npu-smi info -t nve-level -i 0 -c 0 This device does not support querying nve-level.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.47 查询指定芯片的AI CPU和control CPU的数量

4.47 查询指定芯片的AI CPU 和control CPU 的数量

功能说明

npu-smi info -t aicpu-config -i id -c chip_id用于查询指定芯片的AI CPU和control CPU的数量。

命令格式

npu-smi info -t aicpu-config -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

表4-82 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片AI CPU和control CPU的数量。

npu-smi info -t aicpu-config -i 0 -c 0 This device does not support querying aicpu-config.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.48 查询所有芯片的AI CPU、control CPU和data CPU数量

4.48 查询所有芯片的AI CPU、control CPU 和data CPU 数量

功能说明

npu-smi info -t cpu-num-cfg -i id用于查询所有芯片的AI CPU、control CPU和data CPU数量。

命令格式

npu-smi info -t cpu-num-cfg -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-83 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | N root用户 | N root用户 | NA root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0所有芯片的AI CPU、control CPU和data CPU数量。

npu-smi info -t cpu-num-cfg -i 0 This device does not support querying cpu-num-cfg.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.49 查询指定芯片的AI CPU、control CPU和data CPU数量

4.49 查询指定芯片的AI CPU、control CPU 和data CPU 数量

功能说明

npu-smi info -t cpu-num-cfg -i id -c chip_id用于查询指定芯片的AI CPU、control CPU和data CPU数量。

命令格式

npu-smi info -t cpu-num-cfg -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

表4-84 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的AI CPU、control CPU和data CPU数量。

npu-smi info -t cpu-num-cfg -i 0 -c 0 This device does not support querying cpu-num-cfg.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.50 查询KMSAgent进程的服务状态

4.50 查询KMSAgent 进程的服务状态

功能说明

npu-smi info -t key-manage用于查询KMSAgent进程（密钥管理进程）的服务状态。

命令格式

npu-smi info -t key-manage

参数说明

无

使用指南

表4-85 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y root用户 | N 运行用户组（非 root用户） | N root用户 | Y root用户 | N root用户 | NA root用户 |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | Y | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询KMSAgent进程的服务状态。 npu-smi info -t key-manage service auto startup           : Disable service running status         : Stop

输出说明

表4-86 打印信息说明

| 字段 | 说明 |
| --- | --- |
| service auto startup | 服务自启动状态。 有如下两种状态：Enable、Disable。 默认状态为：Disable。 |
| service running status | 服务的运行状态。 有如下两种状态：Running、Stop。 默认状态为：Stop。 |

---

## 4.51 查询NPU设备首次上电的时间

4.51 查询NPU 设备首次上电的时间

功能说明

npu-smi info -t first-power-on-date -i id用于查询NPU设备首次上电的时间。

命令格式

npu-smi info -t first-power-on-date -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

若NPU设备首次上电时间未记录时，请24小时之后再执行此命令。

表4-87 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询NPU设备首次上电的时间。 npu-smi info -t first-power-on-date -i 0

This device does not support querying first-power-on-date.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.52 查询所有芯片的进程占用内存

4.52 查询所有芯片的进程占用内存

功能说明

npu-smi info -t proc-mem -i id用于查询所有芯片的进程占用内存。

命令格式

npu-smi info -t proc-mem -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-88 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-89 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip Count | 芯片个数。 |
| Process id | 进程ID。 |
| Process name | 进程名称。 |
| Process memory(MB) | 进程占用的内存（单位：MB）。 |
| Chip ID | 芯片ID。 |

---

## 4.53 查询指定芯片的进程占用内存

4.53 查询指定芯片的进程占用内存

功能说明

npu-smi info -t proc-mem -i id -c chip_id用于查询指定芯片的进程占用内存。

命令格式

npu-smi info -t proc-mem -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

使用指南

在宿主机和特权容器场景下执行该命令时可查询到宿主机、普通容器、特权容器中运行的所有进程，在普通容器场景下执行该命令时仅能查询到普通容器中运行的所有进程。

表4-90 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的进程占用内存。

npu-smi info -t proc-mem -i 0 -c 0

```
Process id:38329   Process name:hlt_host_devmm_   Process memory(MB):96
        Process id:38321   Process name:hlt_host_devmm_   Process memory(MB):96
```

输出说明

表4-91 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Process id | 进程ID。 |
| Process name | 进程名称。 |
| Process memory(MB) | 进程占用的内存（单位：MB）。 |

---

## 4.54 查询指定芯片异步拷贝的业务数据长度

4.54 查询指定芯片异步拷贝的业务数据长度

功能说明

npu-smi info -t vnpu-svm -i id -c chip_id用于查询指定芯片异步拷贝的业务数据长度。

命令格式

npu-smi info -t vnpu-svm -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

表4-92 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片异步拷贝的业务数据长度。

npu-smi info -t vnpu-svm -i 0 -c 0 This device does not support querying vnpu-svm.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.55 根据芯片的物理ID查询对应的Logic ID、NPU ID和Chip ID信息

4.55 根据芯片的物理ID 查询对应的Logic ID、NPU ID 和 Chip ID 信息

功能说明

npu-smi info -t phyid-remap -p phy_id根据芯片的物理ID查询对应的Logic ID、 NPU ID和Chip ID信息。

命令格式

npu-smi info -t phyid-remap -p phy_id

参数说明

表4-93 参数说明

| 类型 | 描述 |
| --- | --- |
| phy_id | 芯片物理ID。 可通过执行ls /dev/davinci*命令获取芯片的物理ID。例如：显示/dev/davinci0，表示芯片的物理ID为0。 |

使用指南

表4-94 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | Y root用户 | Y root用户 | NA root用户 |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

根据芯片的物理ID为0，查询对应的Logic ID、NPU ID和Chip ID信息。

```
npu-smi info -t phyid-remap -p 0
    Chip Physical ID              :0
    Chip Logic ID                 :0
    NPU ID                        :0
    Chip ID                       :0
```

输出说明

表4-95 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Chip Physical ID | 芯片物理ID |
| Chip Logic ID | 芯片逻辑ID |
| NPU ID | 设备ID |
| Chip ID | 芯片ID |

---

## 4.56 查询PKCS使能状态

4.56 查询PKCS 使能状态

功能说明

npu-smi info -t pkcs-enable用于查询设备的PKCS使能状态。

命令格式

npu-smi info -t pkcs-enable

参数说明

无

使用指南

表4-96 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备的PKCS使能状态。

npu-smi info -t pkcs-enable This device does not support querying pkcs-enable.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.57 查询所有芯片BAR空间拷贝使能状态

4.57 查询所有芯片BAR 空间拷贝使能状态

功能说明

npu-smi info -t p2p-mem-cfg -i id用于查询所有芯片BAR空间拷贝使能状态。

命令格式

npu-smi info -t p2p-mem-cfg -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-97 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询所有芯片BAR空间拷贝使能状态。

npu-smi info -t p2p-mem-cfg -i 0 This device does not support querying p2p-mem-cfg.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.58 查询指定芯片BAR空间拷贝使能状态

4.58 查询指定芯片BAR 空间拷贝使能状态

功能说明

npu-smi info -t p2p-mem-cfg -i id -c chip_id用于查询指定芯片BAR空间拷贝使能状态。

命令格式

npu-smi info -t p2p-mem-cfg -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

表4-98 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询指定芯片BAR空间拷贝使能状态。

npu-smi info -t p2p-mem-cfg -i 0 -c 0 This device does not support querying p2p-mem-cfg.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.59 查询风扇模式

4.59 查询风扇模式

功能说明

npu-smi info -t pwm-mode用于查询风扇模式。

命令格式

npu-smi info -t pwm-mode

参数说明

无

使用指南

表4-99 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N root用户 | N 运行用户组（非 root用户） | N root用户 | N root用户 | N root用户 | NA root用户 |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备的风扇模式。

npu-smi info -t pwm-mode This device does not support querying pwm-mode.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.60 查询风扇调速比

4.60 查询风扇调速比

功能说明

npu-smi info -t pwm-duty-ratio用于查询风扇调速比。

命令格式

npu-smi info -t pwm-duty-ratio

参数说明

无

使用指南

表4-100 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备风扇调速比。

npu-smi info -t pwm-duty-ratio This device does not support querying pwm-duty-ratio.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.61 查询指定芯片MAC地址

4.61 查询指定芯片MAC 地址

功能说明

npu-smi info -t mac-addr -i id -c chip_id用于查询指定芯片MAC地址。

命令格式

npu-smi info -t mac-addr -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

表4-101 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的MAC地址。

npu-smi info -t mac-addr -i 0 -c 0 This device does not support querying mac-addr.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.62 查询所有芯片MAC地址

4.62 查询所有芯片MAC 地址

功能说明

npu-smi info -t mac-addr -i id用于查询所有芯片MAC地址。

命令格式

npu-smi info -t mac-addr -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-102 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0所有芯片的MAC地址。

npu-smi info -t mac-addr -i 0 This device does not support querying mac-addr.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.63 查询NPU工作模式

4.63 查询NPU 工作模式

功能说明

npu-smi info -t work-mode -i id用于查询NPU工作模式。

命令格式

npu-smi info -t work-mode -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-103 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0的NPU工作模式。

npu-smi info -t work-mode -i 0 This device does not support querying work-mode.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.64 查询启动介质

4.64 查询启动介质

功能说明

npu-smi info -t boot-select -i id -c chip_id用于查询启动介质。

命令格式

npu-smi info -t boot-select -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令仅支持指定MCU。 |

使用指南

表4-104 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0的启动介质。

npu-smi info -t boot-select -i 0 -c 1 This device does not support querying boot-select.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.65 查询多NPU的拓扑结构

4.65 查询多NPU 的拓扑结构

功能说明

npu-smi info -t topo用于查询设备CPU和NPU的亲和性关系、多NPU之间的拓扑结构。

命令格式

npu-smi info -t topo

参数说明

无

使用指南

对于A200T A3 Box8 系列硬件产品，该命令支持在物理机+特权容器场景下使用。

表4-105 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | N | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | NA root用户 | NA root用户 | Y root用户 |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备CPU和NPU的亲和性关系、多NPU之间的拓扑结构。

Atlas 9000 A3 SuperPoD 集群算力系统和Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品的同一个NPU与所有CPU的亲和性相同，不体现亲和性关系。回显如下：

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

A200T A3 Box8 系列硬件产品与Host CPU之间通过PCIe相连，体现亲和性关系。回显如下：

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

表4-106 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Phy-ID | 芯片物理ID。 |
| CPU Affinity | 与NPU具有亲和性关系的CPU。 仅支持A200T A3 Box8 系列硬件产品。 |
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

## 4.66 查询指定芯片超节点信息

4.66 查询指定芯片超节点信息

功能说明

npu-smi info -t spod-info -i id -c chip_id用于查询指定芯片超节点信息。

命令格式

npu-smi info -t spod-info -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

表4-107 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-108 打印信息说明

| 字段 | 说明 |
| --- | --- |
| SDID | 超节点系统里每个NPU的唯一标识。 |
| Super Pod Size | 超节点集群规模。 |
| Super Pod ID | 超节点ID，指整个超节点集群。 |
| Server Index | 计算服务器在超节点集群内index。 |

---

## 4.67 查询指定芯片die间SIO状态

4.67 查询指定芯片die 间SIO 状态

功能说明

npu-smi info -t sio-info -i id -c chip_id查询指定芯片die间SIO状态。

命令格式

npu-smi info -t sio-info -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的 Chip ID即为芯片ID。 |

使用指南

表4-109 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的die间SIO状态。

npu-smi info -t sio-info -i 0 -c 0

```
TX Error Count : 0
RX Error Count : 0
```

输出说明

表4-110 打印信息说明

| 字段 | 说明 |
| --- | --- |
| TX Error Count | SIO发送错误的个数。 |
| RX Error Count | SIO接收错误的个数。 |

---

## 4.68 查询NPU指定芯片的HCCS链路信息

4.68 查询NPU 指定芯片的HCCS 链路信息

功能说明

npu-smi info -t hccs -i id -c chip_id用于查询链路标准速率、链路状态、每个链路的收发包统计、误码数量。

命令格式

npu-smi info -t hccs -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的 Chip ID即为芯片ID。 |

使用指南

该命令支持在物理机+特权容器场景下使用。

表4-111 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的HCCS链路信息。

npu-smi info -t hccs -i 0 -c 0

```
hccs health status             : OK
        hccs lane mode                 : [4            4            4            4             4            4              4           ]
        hccs link lane list            : [1111         1111         1111         1111          1111         1111
1111        ]
        hccs link speed                : [224          224          224          224           224          224
224         ]
        hccs tx packets                : [0            0            0            0             0            6898581360     0           ]
        hccs tx bytes                  : [0            0            0            0             0            137971627200   0           ]
        hccs rx packets                : [0            0            0            0             0            3743416320     0           ]
        hccs rx bytes                  : [0            0            0            0             0            74868326400    0           ]
        hccs retry count               : [0            0            0            0             0            0              0           ]
        hccs error count               : [0            0            0            0             0            0              0           ]
        hccs first error lane          : NA
```

输出说明

表4-112 打印信息说明

| 字段 | 说明 |
| --- | --- |
| hccs health status | HCCS健康状态。 有如下两种状态：OK，NOK。 |
| hccs lane mode | HCCS当前建链lane模式。 |
| hccs link lane list | HCCS当前建链lane ID。 |
| hccs link speed | 表示链路的标准速率，范围：0~224，单位Gb/s。 |
| hccs tx packets | 表示累积发包数量，范围： 0~18,446,744,073,709,551,615。 20*tx packets=tx bytes |
| hccs tx bytes | 表示累积发出字节数量，范围： 0~18,446,744,073,709,551,615。 |
| hccs rx packets | 表示累积收包数量，范围： 0~18,446,744,073,709,551,615。 20*rx packets=rx bytes |
| hccs rx bytes | 表示累积收到字节数量，范围： 0~18,446,744,073,709,551,615。 |
| hccs retry count | 表示数据包的重传次数，范围： 0~18,446,744,073,709,551,615。 0：表示无重传其他：表示重传的次数 |
| hccs error count | 表示误码数量，范围： 0~18,446,744,073,709,551,615。 |
| hccs first error lane | HCCS当前最小异常的lane ID。 说明当HCCS健康状态为OK时，此字段显示为 NA。 |

---

## 4.69 查询NPU指定芯片端口的HCCS链路信息

4.69 查询NPU 指定芯片端口的HCCS 链路信息

功能说明

npu-smi info -t hccs -i id -c chip_id -lane lane_id用于查询指定链路速率、链路状态、链路的收发包统计、误码率。

命令格式

npu-smi info -t hccs -i id -c chip_id -lane lane_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的 Chip ID即为芯片ID。 |
| lane_id | NPU HCCS链路编号范围：2~7（Atlas 9000 A3 SuperPoD 集群算力系统），1~7（Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品）。 |

使用指南

该命令支持在物理机+特权容器场景下使用。

表4-113 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | NA root用户 | NA root用户 | N root用户 |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的第2条链路的HCCS链路信息。

npu-smi info -t hccs -i 0 -c 0 -lane 2

```
hccs health status             : OK
        hccs lane mode                 : [4                   ]
        hccs link lane list            : [1111                ]
        hccs link speed                : [224                 ]
        hccs tx packets                : [6898581360          ]
        hccs tx bytes                  : [137971627200        ]
        hccs rx packets                : [3743416320          ]
        hccs rx bytes                  : [74868326400         ]
        hccs retry count               : [0                   ]
        hccs error count               : [0                   ]
        hccs first error lane          : NA
```

输出说明

表4-114 打印信息说明

| 字段 | 说明 |
| --- | --- |
| hccs health status | HCCS健康状态。 有如下两种状态：OK，NOK。 |
| hccs lane mode | HCCS当前建链lane模式。 |
| hccs link lane list | HCCS当前建链lane ID。 |
| hccs link speed | 表示链路的标准速率，范围：0~224，单位Gb/s。 |
| hccs tx packets | 表示累积发包数量，范围： 0~18,446,744,073,709,551,615。 20*tx packets=tx bytes |
| hccs tx bytes | 表示累积发出字节数量，范围： 0~18,446,744,073,709,551,615。 |
| hccs rx packets | 表示累积收包数量，范围： 0~18,446,744,073,709,551,615。 20*rx packets=rx bytes |
| hccs rx bytes | 表示累积收到字节数量，范围： 0~18,446,744,073,709,551,615。 |
| hccs retry count | 表示数据包的重传次数，范围： 0~18,446,744,073,709,551,615。 0：表示无重传其他：表示重传的次数 |
| hccs error count | 表示误码数量，范围： 0~18,446,744,073,709,551,615。 |
| hccs first error lane | HCCS当前最小异常的lane ID。 说明当HCCS健康状态为OK时，此字段显示为 NA。 |

---

## 4.70 查询NPU指定芯片的HCCS链路拓扑信息

4.70 查询NPU 指定芯片的HCCS 链路拓扑信息

功能说明

npu-smi info -t hccs -i id -c chip_id -R用于查询NPU的HCCS链路拓扑信息。

命令格式

npu-smi info -t hccs -i id -c chip_id -R

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的 Chip ID即为芯片ID。 |

使用指南

表4-115 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-116 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU_PORT | 表示NPU端口号 |
| HCCS_REMOTE_CHIP | 表示交换芯片编号 |
| HCCS_REMOTE_PORT | 表示交换芯片端口编号 |

---

## 4.71 查询NPU指定芯片端口的HCCS链路拓扑信息

4.71 查询NPU 指定芯片端口的HCCS 链路拓扑信息

功能说明

npu-smi info -t hccs -i id -c chip_id -lane lane_id -R用于显示NPU的指定端口的 HCCS链路拓扑信息。

命令格式

npu-smi info -t hccs -i id -c chip_id -lane lane_id -R

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的 Chip ID即为芯片ID。 |
| lane_id | NPU的指定端口编号范围：2~7（Atlas 9000 A3 SuperPoD 集群算力系统），1~7（Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品）。 |

使用指南

表4-117 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的第3条HCCS链路拓扑信息。

```
npu-smi info -t hccs -i 0 -c 0 -lane 3 -R
NPU_PORT    HCCS_REMOTE_CHIP     HCCS_REMOTE_PORT
M3          2                    M10
```

输出说明

表4-118 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU_PORT | 表示NPU端口号。 |
| HCCS_REMOTE_CHIP | 表示交换芯片编号。 |
| HCCS_REMOTE_PORT | 表示交换芯片端口编号。 |

---

## 4.72 查询指定芯片的HCCS链路带宽

4.72 查询指定芯片的HCCS 链路带宽

功能说明

npu-smi info -t hccs-bw -i id -c chip_id -time profiling_time用于查询指定芯片的 HCCS链路带宽。

命令格式

npu-smi info -t hccs-bw -i id -c chip_id -time profiling_time

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的 Chip ID即为芯片ID。 |
| profiling_time | 采样间隔时间，取值范围1~1000，单位ms。 |

使用指南

-  该命令支持在物理机+特权容器场景下使用。

-  执行此命令前，请确保HCCS链路正常。

表4-119 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-120 打印信息说明

| 字段 | 说明 |
| --- | --- |
| hccs link | 链路编号（Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品：1~7， Atlas 9000 A3 SuperPoD 集群算力系统：2~7） |
| tx_bandwidth(GB/S) | 链路发送带宽，单位GB/S。 |
| rx_bandwidth(GB/S) | 链路接收带宽，单位GB/S。 |
| total | 总带宽。 |

---

## 4.73 查询CPU频率信息

4.73 查询CPU 频率信息

功能说明

npu-smi info -t cpu-freq-up -i id用于查询CPU频率信息。

命令格式

npu-smi info -t cpu-freq-up -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表4-121 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0所有芯片的CPU频率配置信息。

npu-smi info -t cpu-freq-up -i 0 This device does not support querying cpu-freq-up.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 4.74 查询所有芯片的HCCS可用信用证数量

4.74 查询所有芯片的HCCS 可用信用证数量

功能说明

npu-smi info -t hccs-credit -i id用于查询所有芯片（MCU芯片除外）的HCCS可用信用证数量。

命令格式

npu-smi info -t hccs-credit -i id

参数说明

表4-122 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

该命令支持在物理机+特权容器场景使用。

表4-123 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | NA root用户 | NA root用户 | N root用户 |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-124 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip Count | 芯片个数。 |
| HCCS Avail Credit Count Mx | 第x个macro口的可用信用证数量。 说明 Atlas 9000 A3 SuperPoD 集群算力系统的第 2~7个macro口用于HCCS，支持查询可用信用证数量；Atlas 900 A3 SuperPoD 超节点、 Atlas 800I A3 系列硬件产品、Atlas 800T A3 超节点、A200T A3 Box8 系列硬件产品的第 1~7个macro口用于HCCS，支持查询可用信用证数量。 |
| Chip ID | 芯片ID。 |

---

## 4.75 查询指定芯片的HCCS可用信用证数量

4.75 查询指定芯片的HCCS 可用信用证数量

功能说明

npu-smi info -t hccs-credit -i id -c chip_id用于查询指定芯片的HCCS可用信用证数量。

命令格式

npu-smi info -t hccs-credit -i id -c chip_id

参数说明

表4-125 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

使用指南

该命令支持在物理机+特权容器场景使用。

表4-126 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-127 打印信息说明

| 字段 | 说明 |
| --- | --- |
| HCCS Avail Credit Count Mx | 第x个macro口的可用信用证数量。 说明 Atlas 9000 A3 SuperPoD 集群算力系统的第 2~7个macro口用于HCCS，支持查询可用信用证数量；Atlas 900 A3 SuperPoD 超节点、 Atlas 800I A3 系列硬件产品、Atlas 800T A3 超节点、A200T A3 Box8 系列硬件产品的第 1~7个macro口用于HCCS，支持查询可用信用证数量。 |

---

## 4.76 查询日志落盘持久化配置信息

4.76 查询日志落盘持久化配置信息

功能说明

npu-smi info -t sys-log-info用于查询设备日志落盘持久化配置信息，包括日志落盘配置持久化开关模式、日志容量档位、日志存放路径和持续收集设备日志的进程。

命令格式

npu-smi info -t sys-log-info

参数说明

无

使用指南

如果日志落盘持久化配置信息查询失败，返回“ERROR: The configuration file has been maliciously modified, please clear configuration and stop syslog collecting process first. Failed to query "sys-log-info" info.”，则用户需要先执行npu-smi set -t clear-syslog-cfg命令将配置文件恢复为默认配置且结束日志落盘相关进程，再查询日志落盘持久化配置信息。

表4-128 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | Y | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表4-129 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Current syslog dump confgi recover mode | 日志落盘配置持久化开关模式，有disable和 enable两种状态。 |
| Current syslog dump confgi gear | 日志容量档位。 |
| Current syslog dump config path | 日志存放路径。 |
| NPU X syslog collecting process is existed | 持续收集设备日志的进程。 |

---

## 4.77 查询AI CPU算子用户自定义验签能力使能状态

4.77 查询AI CPU 算子用户自定义验签能力使能状态

功能说明

npu-smi info -t custom-op-secverify-enable -i id用于查询AI CPU算子用户自定义验签能力使能状态。

命令格式

npu-smi info -t custom-op-secverify-enable -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

-  重启系统后AI CPU算子用户自定义验签能力使能状态与重启前保持一致。

-  该命令支持root用户在物理机+特权容器场景和虚拟机+特权容器场景使用（仅 root用户）。

表4-130 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | Y | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0的AI CPU算子用户自定义验签能力使能状态。

```
npu-smi info -t custom-op-secverify-enable -i 0
    NPU ID                         : 0
    Chip Count                     : 2
Custom-op-secverify-enable     : False
    Chip ID                        : 0
Custom-op-secverify-enable     : False
    Chip ID                        : 1
```

输出说明

表4-131 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip Count | 芯片个数。 |
| Custom-op-secverify-enable | AI CPU算子用户自定义验签能力使能状态，有False、True两种状态。; • False：关闭用户自定义验签能力; • True：开启用户自定义验签能力 |
| Chip ID | 芯片ID。 |

---

## 4.78 查询AI CPU算子验签模式

4.78 查询AI CPU 算子验签模式

功能说明

npu-smi info -t custom-op-secverify-mode -i id用于查询AI CPU算子验签模式。

命令格式

npu-smi info -t custom-op-secverify-mode -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

-  重启系统后AI CPU算子验签模式与重启前保持一致。

-  该命令支持在物理机+特权容器场景和虚拟机+特权容器场景使用。

表4-132 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0的AI CPU算子验签模式。

```
npu-smi info -t custom-op-secverify-mode -i 0
    NPU ID                         : 0
    Chip Count                     : 2
Custom-op-secverify-mode       : 1
    Chip ID                        : 0
Custom-op-secverify-mode       : 1
    Chip ID                        : 1
```

输出说明

表4-133 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip Count | 芯片个数。 |
| Custom-op-secverify-mode | AI CPU算子验签模式，默认为5。; • 0：关闭验证，不验签; • 1：华为证书，使用华为证书验签; • 2：客户证书，使用客户证书验签; • 3：华为证书验签或客户证书验签; • 4：社区证书，使用社区证书验签; • 5：华为证书验签或社区证书验签; • 6：客户证书验签或社区证书验签; • 7：华为证书验签、客户证书验签或社区证书验签 |
| Chip ID | 芯片ID。 |

---

## 4.79 查询AI CPU算子超时时间刻度

4.79 查询AI CPU 算子超时时间刻度

功能说明

npu-smi info -t op-timeout -i id -c chip_id用于查询指定芯片的AI CPU算子超时时间刻度。

命令格式

npu-smi info -t op-timeout -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

使用指南

该命令支持root用户在物理机+特权容器场景使用和虚拟机+特权容器场景使用。

表4-134 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的AI CPU算子超时时间刻度。

```
npu-smi info -t op-timeout -i 0 -c 0
    Timeout Exponent : 32
    Timeout Duration : 4295ms
```

输出说明

表4-135 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Timeout Exponent | 超时时间刻度值，默认32，取值范围为 [20，32]。 |
| Timeout Duration | 超时时间，单位ms。 说明; • 超时时间的计算公式： Timeout Duration=2^Timeout Exponent/1000,000,000*1000。; • 1000,000,000等于1 GHz。 |

---

## 4.80 查询所有芯片AI CPU算子验签导入的证书信息

4.80 查询所有芯片AI CPU 算子验签导入的证书信息

功能说明

npu-smi info -t custom-op-secverify-cert -i id用于查询所有芯片AI CPU算子验签导入的证书信息。

命令格式

npu-smi info -t custom-op-secverify-cert -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

该命令支持root用户在物理机+特权容器场景和虚拟机+特权容器场景使用。

表4-136 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | Y | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0所有芯片的AI CPU算子验签导入的证书信息。

```
npu-smi info -t custom-op-secverify-cert -i 0
        NPU ID                         : 0
        Chip Count                     : 2
        custom_op_secverify_cert1 info
        Subject                        : /C=CN/O=xxx/CN=Test RSA CA
        Issuer                         : /C=CN/O=xxx/CN=Test RSA CA
        Start time                     : Apr  5 07:26:13 2025 GMT
        End time                       : Apr  8 07:26:13 2055 GMT
        custom_op_secverify_cert2 info
        Subject                        : /C=CN/O=xxx/CN=111.test.xxx.com
        Issuer                         : /C=CN/O=xxx/CN=Test RSA PSS Sub CA
        Start time                     : Apr  5 07:27:32 2025 GMT
        End time                       : Aug 21 07:27:32 2052 GMT
        Chip ID                        : 0
custom_op_secverify_cert1 info
Subject                        : /C=CN/O=xxx/CN=Test RSA CA
        Issuer                         : /C=CN/O=xxx/CN=Test RSA CA
        Start time                     : Apr  5 07:26:13 2025 GMT
        End time                       : Apr  8 07:26:13 2055 GMT
        custom_op_secverify_cert2 info
        Subject                        : /C=CN/O=xxx/CN=111.test.xxx.com
        Issuer                         : /C=CN/O=xxx/CN=Test RSA PSS Sub CA
        Start time                     : Apr  5 07:27:32 2025 GMT
        End time                       : Aug 21 07:27:32 2052 GMT
        Chip ID                        : 1
```

输出说明

表4-137 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip Count | 芯片个数。 |
| custom_op_secverify_certX info | 证书对象。 X表示该芯片的证书编号。 |
| Subject | 证书持有者的身份信息。 |
| Issuer | 证书颁发机构。 |
| Start time | 证书生效时间。 |
| End time | 证书失效时间。 |
| Chip ID | 芯片ID。 |

---

## 4.81 查询多Die通容器策略的模式

4.81 查询多Die 通容器策略的模式

功能说明

npu-smi info -t multi-die-policy用于查询多Die通容器策略的模式。

命令格式

npu-smi info -t multi-die-policy

参数说明

无

使用指南

-  查询多Die通容器策略的模式为UNION_POLICY时，若存在vNPU未销毁，单Die通容器场景在容器中执行npu-smi info命令将会显示成功，建议销毁vNPU后再使用。

-  该命令支持在物理机+特权容器场景下使用。

表4-138 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询多Die通容器策略的模式。

npu-smi info -t multi-die-policy Multi_die policy         : UNION_POLICY

输出说明

表4-139 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Multi_die policy | 多Die通容器策略的模式。有如下两种策略：; • UNION_POLICY：每个设备的所有 NPU芯片同时通容器; • INDEP_POLICY：每个设备的1个NPU 芯片可以单独通容器 |

---

## 4.82 查询多Die通容器策略的持久化使能状态

4.82 查询多Die 通容器策略的持久化使能状态

功能说明

npu-smi info -t multi-die-policy-cfg-recover用于查询多Die通容器策略的持久化使能状态。

命令格式

npu-smi info -t multi-die-policy-cfg-recover

参数说明

无

使用指南

该命令支持在物理机+特权容器场景下使用。

表4-140 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询多Die通容器策略的持久化使能状态。

npu-smi info -t multi-die-policy-cfg-recover Multi-die-policy config recover mode : Disable

输出说明

表4-141 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Multi-die-policy config recover mode | 命令执行的结果。有如下两种状态：; • mode = 1（Enable）; • mode = 0（Disable） |

---

## 4.83 查询BF16的饱和计算模式

4.83 查询BF16 的饱和计算模式

功能说明

npu-smi info -t bf16-saturation-mode用于查询NPU的BF16的饱和计算模式。

命令格式

npu-smi info -t bf16-saturation-mode

参数说明

无

使用指南

-  该命令支持物理机+特权容器场景和直通虚拟机+特权容器场景下使用。

-  若未设置NPU的BF16的饱和计算模式，则查询结果如下。请先参见5.47 设置 BF16的饱和计算模式章节设置BF16的饱和计算模式，再执行该命令查询BF16的饱和计算模式。 The valid state is not set, please set saturation mode first. Failed to query "bf16-saturation-mode" info.

表4-142 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | NA root用户 | NA root用户 | N root用户 |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询NPU的BF16的饱和计算模式。

```
npu-smi info -t bf16-saturation-mode
+------------------------------------------------+
| NPU ID | Chip ID | Data Type | Saturation Mode |
+------------------------------------------------+
| 0      | 0       | bf16      | 1               |
+------------------------------------------------+
| 0      | 1       | bf16      | 1               |
+------------------------------------------------+
| 1      | 0       | bf16      | 1               |
+------------------------------------------------+
| 1      | 1       | bf16      | 1               |
+------------------------------------------------+
| 2      | 0       | bf16      | 1               |
+------------------------------------------------+
| 2      | 1        | bf16     | 1               |
+------------------------------------------------+
| 3      | 0       | bf16      | 1               |
+------------------------------------------------+
| 3      | 1        | bf16     | 1               |
+------------------------------------------------+
| 4      | 0       | bf16      | 1               |
+------------------------------------------------+
| 4      | 1        | bf16     | 1               |
+------------------------------------------------+
| 5      | 0       | bf16      | 1               |
+------------------------------------------------+
| 5      | 1        | bf16     | 1               |
+------------------------------------------------+
| 6      | 0       | bf16      | 1               |
+------------------------------------------------+
| 6      | 1       | bf16      | 1               |
+------------------------------------------------+
| 7      | 0       | bf16      | 1               |
+------------------------------------------------+
| 7      | 1       | bf16      | 1               |
+------------------------------------------------+
```

输出说明

表4-143 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip ID | 芯片ID。 |
| Data Type | 数据类型。 |
| Saturation Mode | BF16的饱和计算模式。; • 1：饱和模式; • 0：截断模式 |

---

## 4.84 查询INT的饱和计算模式

4.84 查询INT 的饱和计算模式

功能说明

npu-smi info -t int-saturation-mode用于查询NPU的INT的饱和计算模式。

命令格式

npu-smi info -t int-saturation-mode

参数说明

无

使用指南

该命令支持物理机+特权容器场景和直通虚拟机+特权容器场景下使用。

表4-144 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | Y 运行用户组（非 root用户） | Y root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询NPU的INT的饱和计算模式。

```
npu-smi info -t int-saturation-mode
+------------------------------------------------+
| NPU ID | Chip ID | Data Type | Saturation Mode |
+------------------------------------------------+
| 0      | 0       | int       | 0               |
+------------------------------------------------+
| 0      | 1       | int       | 0               |
+------------------------------------------------+
| 1      | 0       | int       | 0               |
+------------------------------------------------+
| 1      | 1       | int       | 0               |
+------------------------------------------------+
| 2      | 0       | int       | 0               |
+------------------------------------------------+
| 2      | 1       | int       | 0               |
+------------------------------------------------+
| 3      | 0       | int       | 0               |
+------------------------------------------------+
| 3      | 1       | int       | 0               |
+------------------------------------------------+
| 4      | 0       | int       | 0               |
+------------------------------------------------+
| 4      | 1       | int       | 0               |
+------------------------------------------------+
| 5      | 0       | int       | 0               |
+------------------------------------------------+
| 5      | 1       | int       | 0               |
+------------------------------------------------+
| 6      | 0       | int       | 0               |
+------------------------------------------------+
| 6      | 1       | int       | 0               |
+------------------------------------------------+
| 7      | 0       | int       | 0               |
+------------------------------------------------+
| 7      | 1       | int       | 0               |
+------------------------------------------------+
```

输出说明

表4-145 打印信息说明

| 字段 | 说明 |
| --- | --- |
| NPU ID | 设备ID。 |
| Chip ID | 芯片ID。 |
| Data Type | 数据类型。 |
| Saturation Mode | INT的饱和计算模式。; • 1：饱和模式; • 0：截断模式 |

---

## 5.1 配置功能帮助

5.1 配置功能帮助

功能说明

npu-smi set -h | --help用于显示配置命令的帮助信息。

命令格式

npu-smi set -h

npu-smi set --help

参数说明

无

使用指南

表5-1 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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
                            sys-log-dump, clear-syslog-cfg, sys-log-enable, device-share-cfg-recover,
                            custom-op-secverify-enable, custom-op-secverify-mode, op-timeout-cfg,
                            custom-op-secverify-cert, qos-master-config, multi-die-policy,
                            multi-die-policy-cfg-recover, bf16-saturation-mode, int-saturation-mode.
Options:
       -i %d          Card ID
       -c %d          Chip ID
       -d %d          Config value
       -s             String format configuration
       -f             License (1-255) or path of SoC certificate files
                      or path of all device logs are continuously collected
       -m             By in-band reset, only can input 1
```

输出说明

表5-2 打印信息说明

| 字段 | 说明 |
| --- | --- |
| -h | 命令的帮助信息。 |
| --help | 命令的帮助信息。 |
| -t type | 命令类型。 |
| -i %d | 设备ID。 |
| -c %d | 芯片ID。 |
| -d %d | 配置值。 |
| -s | 字符串格式配置。 |
| -f | 证书（1-255）或SoC证书文件路径或持续收集所有设备日志的路径。 |
| -m | 通过带内复位，只能输入1。 |

---

## 5.2 收集日志

5.2 收集日志

功能说明

npu-smi set -t collect-log -i id用于收集MCU的日志。收集的日志存放在/run/mcu_log目录下。

命令格式

npu-smi set -t collect-log -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

-  系统不会自动删除日志文件，为避免日志文件占用磁盘空间，建议用户在下载后手动删除。

-  为避免收集MCU日志失败，不支持npu-smi set -t collect-log -i id命令和iBMC 同时进行收集MCU日志。

表5-3 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

## 5.3 复位标卡

5.3 复位标卡

软件准备

带外标卡复位功能依赖ipmitool软件，需要提前下载并加载驱动。

1. 下载ipmitool软件，例如：

– CentOS：yum install ipmitool

– Ubuntu：apt-get install ipmitool

2. 加载驱动：

modprobe ipmi_msghandler

modprobe ipmi_devintf

modprobe ipmi_si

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
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

-  业务运行过程中，请不要执行此命令。

-  第三方服务器不支持带外复位标卡。

-  带外复位标卡需要依赖iBMC，为保障复位功能，请升级服务器iBMC到最新的版本。

-  复位标卡时网口状态由UP变为DOWN，iBMC网管上报网口闪断相关告警，复位标卡完成后网口状态恢复为UP，告警消除，属于正常现象。

-  设备复位成功后，请至少等待20s，通过npu-smi info可以查到该设备的健康状态后，再执行信息查询、复位或业务运行操作，请耐心等待。

表5-4 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表5-5 打印信息说明

| 字段 | 说明 |
| --- | --- |
| -h | 命令的帮助信息。 |
| --help | 命令的帮助信息。 |
| -t type | 命令类型。 |
| -i %d | 设备ID。 |
| -c %d | 芯片ID。 |
| -d %d | 配置值。 |
| -s | 字符串格式配置。 |
| -f | 证书 (1-255) 或SoC证书文件路径。 |
| -m | 通过带内复位，只能输入1。 |

---

## 5.4 复位NPU

5.4 复位NPU

功能说明

npu-smi set -t reset -i id -c chip_id [-m 1]用于复位指定NPU。

命令格式

npu-smi set -t reset -i id -c chip_id [-m 1]

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |
| -m 1 | 可选。使用或不使用该参数，本命令均为带内复位。 |

使用指南

-  执行热复位操作前，请停掉NPU处理器上的所有业务。

-  若存在vNPU，需要先参考8.8 销毁指定芯片的vNPU销毁vNPU，再对NPU使用复位命令。

-  第三方服务器不支持带外热复位命令。

-  该命令支持在物理机+特权容器场景下使用。

-  当执行此复位命令时，会复位此节点内的全部NPU。

-  复位NPU时网口状态由UP变为DOWN，iBMC网管上报网口闪断相关告警，复位 NPU完成后网口状态恢复为UP，告警消除，属于正常现象。

-  针对非单NPU复位，NPU复位成功后，请至少等待150秒，再执行当前或其他 NPU信息查询操作，请耐心等待。

-  复位NPU失败需要执行hccn_tool -a -cfg recovery命令恢复所有RoCE网卡的配置。

表5-6 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y root用户 | N 运行用户组（非 root用户） | N root用户 | N root用户 | N root用户 | NA root用户 |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

复位设备2编号为0的NPU。 npu-smi set -t reset -i 2 -c 0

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

表5-7 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 复位状态。 有如下两种状态：OK，Fail。 |
| Message | 复位提示信息。 |

---

## 5.5 设置MCU监测状态

5.5 设置MCU 监测状态

功能说明

npu-smi set -t mcu-monitor -i id -c chip_id -d value用于设置MCU监测状态。

命令格式

npu-smi set -t mcu-monitor -i id -c chip_id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| value | MCU监测模式：分为禁用、开启。; • 0：False; • 1：True |

使用指南

表5-8 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | N root用户 | N root用户 | NA root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0的MCU监测状态为开启。

npu-smi set -t mcu-monitor -i 0 -c 1 -d 1 This device does not support setting mcu-monitor.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.6 设置boot区

5.6 设置boot 区

功能说明

npu-smi set -t boot-area -i id -c chip_id用于设置boot区。

命令格式

npu-smi set -t boot-area -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

表5-9 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0的boot区。

npu-smi set -t boot-area -i 0 -c 0 This device does not support setting boot-area.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.7 设置机械硬盘上下电

5.7 设置机械硬盘上下电

功能说明

npu-smi set -t disk-power -i id -c chip_id -d value通过MCU上下电机械硬盘。

命令格式

npu-smi set -t disk-power -i id -c chip_id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| value | 机械硬盘上下电状态。取值为0或1：; • 0：下电; • 1：上电 |

使用指南

表5-10 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

通过MCU上下电机械硬盘。

npu-smi set -t disk-power -i 0 -c 0 -d 1 This device does not support setting disk-power.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.8 配置所有芯片的SSH使能状态

5.8 配置所有芯片的SSH 使能状态

功能说明

npu-smi set -t ssh-enable -i id -d value用于配置所有芯片的SSH使能状态。

命令格式

npu-smi set -t ssh-enable -i id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| value | SSH使能状态：分为禁用、使能。; • 0：禁用; • 1：使能 |

使用指南

表5-11 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

开启设备0中所有芯片的SSH使能。

npu-smi set -t ssh-enable -i 0 -d 1 This device does not support setting ssh-enable.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.9 配置指定芯片的SSH使能状态

5.9 配置指定芯片的SSH 使能状态

功能说明

npu-smi set -t ssh-enable -i id -c chip_id -d value用于配置指定芯片的SSH使能状态。

命令格式

npu-smi set -t ssh-enable -i id -c chip_id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| value | SSH使能模式：分为禁用、使能。; • 0：禁用; • 1：使能 |

使用指南

表5-12 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

禁用设备0中编号为0的芯片的SSH使能状态。

npu-smi set -t ssh-enable -i 0 -c 0 -d 0 This device does not support setting ssh-enable.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.10 配置ECC使能状态

5.10 配置ECC 使能状态

功能说明

npu-smi set -t ecc-enable -i id -d value用于配置所有芯片的ECC使能状态。

命令格式

npu-smi set -t ecc-enable -i id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| value | ECC模式：分为禁用、使能。; • 0：禁用; • 1：使能 |

使用指南

表5-13 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

开启设备0的ECC使能。

npu-smi set -t ecc-enable -i 0 -d 1 This device does not support setting ecc-enable.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.11 配置用户证书

5.11 配置用户证书

功能说明

npu-smi set -t license -i id -f "license"用于配置用户的证书。证书只能配置一次， 否则会配置失败。

命令格式

npu-smi set -t license -i id -f "license"

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| license | 证书内容。 格式为字符串，大小为1~255个Byte。 说明由于Linux命令行的Shell对部分特殊字符具有保留含义，如$$表示Shell进程ID，$?表示上个命令的退出状态，故如需要设置特殊字符，用户需要对特殊字符进行转义操作。 |

使用指南

表5-14 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | N root用户 | N root用户 | NA root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

配置设备0的证书为abcde。

npu-smi set -t license -i 0 -f "abcde" This device does not support setting license.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.12 配置用户自定义信息

5.12 配置用户自定义信息

功能说明

npu-smi set -t customized-info -i id -f customized info用于配置用户自定义信息。 自定义信息只能配置一次，否则会配置失败。

命令格式

npu-smi set -t customized-info -i id -f customized info

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| customized info | 用户自定义信息。 格式为字符串，大小为1~255个Byte。 说明由于Linux命令行的Shell对部分特殊字符具有保留含义，如$$表示Shell进程ID，$?表示上个命令的退出状态，故如需要设置特殊字符，用户需要对特殊字符进行转义操作。 |

使用指南

表5-15 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

配置设备0的用户自定义信息。

npu-smi set -t customized-info -i 0 -f abcde This device does not support setting customized-info.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.13 设置AI芯片的IP信息

5.13 设置AI 芯片的IP 信息

功能说明

npu-smi set -t ip -i id -c chip_id -s ipstring用于设置AI芯片的IP信息。

命令格式

npu-smi set -t ip -i id -c chip_id -s ipstring

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| ipstring | IP地址及子网掩码。 格式如下：“XX.XX.XX.XX/XX.XX.XX.XX” 其中，“/”前半部分为IP地址，后半部分为子网掩码。 |

使用指南

重启系统和复位芯片后配置的IP信息都会丢失，恢复为默认IP地址。需要重新设置AI芯片的IP信息。

表5-16 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0中编号为0的AI芯片的IP信息为192.168.5.199，子网掩码为255.255.255.0。

npu-smi set -t ip -i 0 -c 0 -s 192.168.5.199/255.255.255.0 This device does not support setting ip.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.14 清除所有芯片的PCIe误码计数

5.14 清除所有芯片的PCIe 误码计数

功能说明

npu-smi set -t errcount-clear -i id用于清除所有芯片PCIe误码计数。

npu-smi set -t clear-pcie-err -i id用于清除所有芯片PCIe误码计数。

命令格式

npu-smi set -t errcount-clear -i id

npu-smi set -t clear-pcie-err -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

npu-smi set -t errcount-clear -i id

表5-17 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

npu-smi set -t clear-pcie-err -i id

表5-18 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

清除设备0所有芯片的PCIe误码计数。

npu-smi set -t errcount-clear -i 0 This device does not support setting errcount-clear.npu-smi set -t clear-pcie-err -i 0 This device does not support setting clear-pcie-err.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.15 清除指定芯片的PCIe误码计数

5.15 清除指定芯片的PCIe 误码计数

功能说明

npu-smi set -t errcount-clear -i id -c chip_id用于清除指定芯片PCIe误码计数。

npu-smi set -t clear-pcie-err -i id -c chip_id用于清除指定芯片PCIe误码计数。

命令格式

npu-smi set -t errcount-clear -i id -c chip_id

npu-smi set -t clear-pcie-err -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |

使用指南

npu-smi set -t errcount-clear -i id -c chip_id

表5-19 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

npu-smi set -t clear-pcie-err -i id -c chip_id

表5-20 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

清除设备0中编号为0的芯片的PCIe误码计数。

npu-smi set -t errcount-clear -i 0 -c 0 This device does not support setting errcount-clear.npu-smi set -t clear-pcie-err -i 0 -c 0 This device does not support setting clear-pcie-err.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.16 清除所有芯片ECC错误计数

5.16 清除所有芯片ECC 错误计数

功能说明

npu-smi set -t clear-ecc-info -i id用于清除所有芯片ECC错误计数。

命令格式

npu-smi set -t clear-ecc-info -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

须知

该命令会导致需要隔离的片上内存多bit ECC故障地址被清除，故障地址冷隔离失效， 具有较高风险，请谨慎使用。

该命令只能清除历史累计统计及隔离页统计的所有芯片ECC错误计数，ECC错误计数重启设备后会自动清除。

表5-21 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

清除设备0所有芯片ECC错误计数。

```
npu-smi set -t clear-ecc-info -i 0
       Status                         : OK
       Message                        : Set card clear-ecc-info successfully
```

输出说明

表5-22 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 5.17 清除指定芯片ECC错误计数

5.17 清除指定芯片ECC 错误计数

功能说明

npu-smi set -t clear-ecc-info -i id -c chip_id用于清除指定芯片ECC错误计数。

命令格式

npu-smi set -t clear-ecc-info -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

使用指南

须知

该命令会导致需要隔离的片上内存多bit ECC故障地址被清除，故障地址冷隔离失效， 具有较高风险，请谨慎使用。

该命令只能清除历史累计统计及隔离页统计的指定芯片ECC错误计数，ECC错误计数重启设备后会自动清除。

表5-23 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

清除设备0中编号为0的芯片的ECC错误计数。

```
npu-smi set -t clear-ecc-info -i 0 -c 0
      Status                         : OK
      Message                        : Set chip clear-ecc-info successfully
```

输出说明

表5-24 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 5.18 设置指定设备的所有芯片的容器共享模式

5.18 设置指定设备的所有芯片的容器共享模式

功能说明

npu-smi set -t device-share -i id -d value用于设置指定设备的所有芯片的容器共享模式。

命令格式

npu-smi set -t device-share -i id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| value | 容器使能状态：分为禁用、使能。; • 0：禁用; • 1：使能默认禁用。 |

使用指南

-  设置容器共享模式后，重启系统后容器使能状态默认为禁用。

-  若物理机的NPU设备映射进普通容器且在该容器内对NPU执行过任意操作，则不支持修改容器共享模式。

-  该命令支持在物理机+特权容器场景下使用。

表5-25 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0所有芯片的容器共享模式为使能。

```
npu-smi set -t device-share -i 0 -d 1
There are security risks when opening device sharing, Please ensure that only a single user uses the chip.
Are you sure you want to continue setting?(Y/N)
y
        Status                         : OK
        Message                        : The device-share is set successfully.
```

输出说明

表5-26 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 5.19 设置指定设备的指定芯片的容器共享模式

5.19 设置指定设备的指定芯片的容器共享模式

功能说明

npu-smi set -t device-share -i id -c chip_id -d value用于设置指定设备的指定芯片的容器共享模式。

命令格式

npu-smi set -t device-share -i id -c chip_id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| value | 容器使能状态：分为禁用、使能。; • 0：禁用; • 1：使能默认禁用。 |

使用指南

-  设置容器共享模式后，重启系统后容器使能状态默认为禁用。

-  若物理机的NPU设备映射进普通容器且在该容器内对NPU执行过任意操作，则不支持修改容器共享模式。

-  chip_id设置为0或1时，会同时设置设备的两个芯片的容器共享模式。

-  该命令支持在物理机+特权容器场景下使用。

表5-27 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0中编号为0的芯片的容器共享模式为使能。

```
npu-smi set -t device-share -i 0 -c 0 -d 1
Setting device sharing for single chip is not allowed for this product, all chips belong to the npu card will
keep same device-share status!
There are security risks when enabling or disabling the device sharing, Please ensure that only a single user
operating the card at the same time.
Are you sure you want to continue setting?(Y/N)
y
    Status                         : OK
    Message                        : Set chip device-share successfully
```

输出说明

表5-28 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 5.20 设置容器共享持久化使能状态

5.20 设置容器共享持久化使能状态

功能说明

npu-smi set -t device-share-cfg-recover -d value用于设置容器共享持久化使能状态。

命令格式

npu-smi set -t device-share-cfg-recover -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| value | 容器共享持久化的使能状态。取值为0或1，默认是0。; • 1：使能; • 0：禁用 |

使用指南

-  设置容器共享模式后，若持久化功能为开启状态，则重启系统后容器使能状态与重启前保持一致。

-  该命令支持在物理机+特权容器场景下使用。

表5-29 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置当前环境的容器共享持久化使能状态为使能。

```
npu-smi set -t device-share-cfg-recover -d 1
Device share config recover will be allowed when opening device share enable, Please ensure that the
custom code is secure and trustworthy.
Are you sure you want to continue setting?(Y/N)
y
    Status                         : OK
    Message                        : The device-share config recover mode Enable is set successfully.
```

输出说明

表5-30 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果，有OK，Fail两种状态。 |
| Message | 使能提示信息。 |

---

## 5.21 设置指定芯片的算力等级

5.21 设置指定芯片的算力等级

功能说明

npu-smi set -t nve-level -i id -c chip_id -d value用于设置指定芯片的算力等级。

命令格式

npu-smi set -t nve-level -i id -c chip_id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| value | 算力等级：分为Low、Middle、High、Full。; • 0：Low; • 1：Middle; • 2：High; • 3：Full |

使用指南

表5-31 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0中编号为0的芯片算力等级。

npu-smi set -t nve-level -i 0 -c 0 -d 3 This device does not support setting nve-level.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.22 设置指定芯片的AI CPU数量

5.22 设置指定芯片的AI CPU 数量

功能说明

npu-smi set -t aicpu-config -i id -c chip_id -d value用于设置指定芯片的AI CPU数量。

命令格式

npu-smi set -t aicpu-config -i id -c chip_id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| value | 芯片的AI CPU数量。可设置为2、4、6。 |

使用指南

表5-32 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0中编号为0的芯片中AI CPU数量为4。

npu-smi set -t aicpu-config -i 0 -c 0 -d 4 This device does not support setting aicpu-config.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.23 设置所有芯片的AI CPU、control CPU和data CPU数量

5.23 设置所有芯片的AI CPU、control CPU 和data CPU 数量

功能说明

npu-smi set -t cpu-num-cfg -i id -v ai_cpu_num:ctrl_cpu_num:data_cpu_num用于设置所有芯片的AI CPU、control CPU和data CPU数量。

命令格式

npu-smi set -t cpu-num-cfg -i id -v ai_cpu_num:ctrl_cpu_num:data_cpu_num

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| ai_cpu_num:ctrl_cpu_n um:data_cpu_num | 芯片的AI CPU数量：control CPU数量：data CPU数量 |

使用指南

表5-33 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0所有芯片中AI CPU、control CPU和data CPU数量为7:1:0。

npu-smi set -t cpu-num-cfg -i 0 -v 7:1:0 This device does not support setting cpu-num-cfg.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.24 设置指定芯片的AI CPU、control CPU和data CPU数量

5.24 设置指定芯片的AI CPU、control CPU 和data CPU 数量

功能说明

npu-smi set -t cpu-num-cfg -i id -c chip_id -v ai_cpu_num:ctrl_cpu_num:data_cpu_num用于设置指定芯片的AI CPU、control CPU 和data CPU数量。

命令格式

npu-smi set -t cpu-num-cfg -i id -c chip_id -v ai_cpu_num:ctrl_cpu_num:data_cpu_num

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| ai_cpu_num:ctrl_cpu_n um:data_cpu_num | 芯片的AI CPU数量：control CPU数量：data CPU数量 |

使用指南

设置CPU数量后，需要复位芯片生效。

表5-34 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0编号0的芯片中AI CPU、control CPU和data CPU数量为7:1:0。

npu-smi set -t cpu-num-cfg -i 0 -c 0 -v 7:1:0 This device does not support setting cpu-num-cfg.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.25 密钥吊销

5.25 密钥吊销

功能说明

npu-smi set -t revocate -i id -c chip_id -f file_path用于实现密钥吊销功能。

命令格式

npu-smi set -t revocate -i id -c chip_id -f file_path

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令仅支持指定Chip ID为0。 |
| file_path | 密钥吊销文件路径。 文件路径仅支持英文字母、数字、下划线（_）、点 （.）、斜线（/）、连字符（-）。 说明密钥吊销文件的获取请联系华为技术支持。 |

使用指南

-  此命令在确定需要进行对应的吊销操作时才可以使用，并且需要正确的吊销文件才可以吊销成功。否则，执行此命令会返回失败。

-  在执行吊销操作前必须先获取设备个数，然后对所有的设备均执行吊销操作。

-  该命令需调入TEEOS，耗时可能较长，不支持在接口调用时触发休眠唤醒，如果触发休眠，有较大可能造成休眠失败。

-  密钥吊销操作是不可逆的过程，吊销成功操作后，无法进行恢复，需谨慎使用。

-  执行吊销操作成功后，设备将不可用。

表5-35 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

对设备0进行密钥吊销。

```
npu-smi set -t revocate -i 0 -c 0 -f ***_CERT.data
        Status                         : OK
        Message                        : Set server revocate successfully
```

说明

***_CERT.data请用实际的密钥吊销文件名替换。

输出说明

表5-36 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 5.26 设置KMSAgent进程的服务状态

5.26 设置KMSAgent 进程的服务状态

功能说明

npu-smi set -t key-manage -s value用于设置KMSAgent进程（密钥管理进程）的服务状态。

命令格式

npu-smi set -t key-manage -s value

参数说明

| 类型 | 描述 |
| --- | --- |
| value | 服务状态：分为启动服务并使能服务自启动、关闭服务并禁止服务自启动。; • start：启动服务并使能服务自启动; • stop：关闭服务并禁止服务自启动默认状态为：stop |

使用指南

OpenSSL版本需在3.0.0及以上，若版本不满足要求，请升级OpenSSL版本，建议安装最新且无漏洞版本。

表5-37 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | Y | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

启动服务并使能服务自启动。 npu-smi set -t key-manage -s start Status                         : OK Message                        : Set key-manage start successfully

输出说明

表5-38 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 5.27 设置指定芯片异步拷贝的业务数据长度

5.27 设置指定芯片异步拷贝的业务数据长度

功能说明

npu-smi set -t vnpu-svm -i id -c chip_id -v length用于设置指定芯片异步拷贝的业务数据长度。

命令格式

npu-smi set -t vnpu-svm -i id -c chip_id -v length

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| length | 异步拷贝的业务数据长度。单位：Byte 取值范围为：[0,18446744073709551615]，默认值： 137438953472 |

使用指南

表5-39 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0中编号为0的芯片异步拷贝的业务数据长度。

npu-smi set -t vnpu-svm -i 0 -c 0 -v 100 This device does not support setting vnpu-svm.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.28 设置PKCS的使能状态

5.28 设置PKCS 的使能状态

功能说明

npu-smi set -t pkcs-enable -d value用于设置设备的PKCS（Public Key Cryptography Standards）的使能状态。

命令格式

npu-smi set -t pkcs-enable -d value

参数说明

表5-40 参数说明

| 类型 | 描述 |
| --- | --- |
| value | PKCS的使能状态。分为禁用、使能。; • 0：使能; • 1：禁用默认为禁用状态。 |

使用指南

表5-41 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

开启设备的PKCS使能。

npu-smi set -t pkcs-enable -d 0 This device does not support setting pkcs-enable.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.29 设置所有芯片BAR空间拷贝使能状态

5.29 设置所有芯片BAR 空间拷贝使能状态

功能说明

npu-smi set -t p2p-mem-cfg -i id -d value用于设置所有芯片BAR空间拷贝使能状态。

命令格式

npu-smi set -t p2p-mem-cfg -i id -d value

参数说明

表5-42 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| value | BAR空间拷贝的使能状态。分为禁用、使能。; • 0：禁用; • 1：使能默认为使能状态。 |

使用指南

表5-43 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0的BAR空间拷贝状态为使能。

npu-smi set -t p2p-mem-cfg -i 0 -d 1 This device does not support setting p2p-mem-cfg.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.30 设置指定芯片BAR空间拷贝使能状态

5.30 设置指定芯片BAR 空间拷贝使能状态

功能说明

npu-smi set -t p2p-mem-cfg -i id -c chip_id -d value用于设置指定芯片BAR空间拷贝使能状态。

命令格式

npu-smi set -t p2p-mem-cfg -i id -c chip_id -d value

参数说明

表5-44 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| value | BAR空间拷贝的使能状态。分为禁用、使能。; • 0：禁用; • 1：使能默认为使能状态。 |

使用指南

表5-45 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0中编号为0的芯片的BAR空间拷贝状态为使能。

npu-smi set -t p2p-mem-cfg -i 0 -c 0 -d 1 This device does not support setting p2p-mem-cfg.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.31 设置风扇模式

5.31 设置风扇模式

功能说明

npu-smi set -t pwm-mode -d value用于设置风扇模式。

命令格式

npu-smi set -t pwm-mode -d value

参数说明

表5-46 参数说明

| 类型 | 描述 |
| --- | --- |
| value | 风扇使能模式。分为手动模式、自动模式。; • 0：手动模式; • 1：自动模式默认为手动模式。 |

使用指南

表5-47 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备的风扇模式为手动模式。

npu-smi set -t pwm-mode -d 0 This device does not support setting pwm-mode.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.32 设置风扇调速比

5.32 设置风扇调速比

功能说明

npu-smi set -t pwm-duty-ratio -d value用于设置风扇调速比。

命令格式

npu-smi set -t pwm-duty-ratio -d value

参数说明

表5-48 参数说明

| 类型 | 描述 |
| --- | --- |
| value | 风扇调速比。 取值范围：0~100，单位为%。 默认40。 |

使用指南

表5-49 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备的风扇调速比为40。

npu-smi set -t pwm-duty-ratio -d 40 This device does not support setting pwm-duty-ratio.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.33 设置指定芯片MAC地址

5.33 设置指定芯片MAC 地址

功能说明

npu-smi set -t mac-addr -i id -c chip_id -d mac_id -s mac_string用于设置指定芯片 MAC地址。

命令格式

npu-smi set -t mac-addr -i id -c chip_id -d mac_id -s mac_string

参数说明

表5-50 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| mac_id | MAC地址编号，取值范围[0,3]。; • 0：eth0; • 1：eth1; • 2：eth2; • 3：eth3 |
| mac_string | 为网口配置的MAC地址。 格式如下：“XX:XX:XX:XX:XX:XX” |

使用指南

表5-51 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0中编号为0的芯片的MAC地址为00:05:xx:xx:55:07。

npu-smi set -t mac-addr -i 0 -c 0 -d 0 -s 00:05:xx:xx:55:07 This device does not support setting mac-addr.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.34 设置指定芯片的休眠时间

5.34 设置指定芯片的休眠时间

功能说明

npu-smi set -t power-state -i id -c chip_id -d value用于设置指定芯片的休眠时间。

命令格式

npu-smi set -t power-state -i id -c chip_id -d value

参数说明

表5-52 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| value | 休眠时间，取值为[200,604800000]（单位：ms）。 |

使用指南

命令执行后设备立即进入休眠状态，休眠时间结束后自动唤醒。

表5-53 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | N root用户 | N root用户 | NA root用户 |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0中编号为0的芯片的休眠时间为200毫秒。

npu-smi set -t power-state -i 0 -c 0 -d 200 This device does not support setting power-state.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.35 设置启动介质

5.35 设置启动介质

功能说明

npu-smi set -t boot-select -i id -c chip_id -d value用于设置启动介质。

命令格式

npu-smi set -t boot-select -i id -c chip_id -d value

参数说明

表5-54 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| value | 启动介质，分为M.2 SSD与eMMC，默认eMMC。; • 3：M.2 SSD; • 4：eMMC |

使用指南

表5-55 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0中编号为0的芯片的启动介质为M.2 SSD。

npu-smi set -t boot-select -i 0 -c 0 -d 3 This device does not support setting boot-select.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.36 设置CPU频率

5.36 设置CPU 频率

功能说明

npu-smi set -t cpu-freq-up -i id -d value用于设置CPU频率。

命令格式

npu-smi set -t cpu-freq-up -i id -d value

参数说明

表5-56 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| value | CPU频率配置状态。取值为0或1：; • 0：CPU 1.9GHz, AICore 800MHz; • 1：CPU 1.0GHz, AICore 800MHz |

使用指南

表5-57 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置CPU的频率为1.0GHz。

npu-smi set -t cpu-freq-up -i 0 -d 1

This device does not support setting cpu-freq-up.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 5.37 设置日志落盘持久化功能开关模式

5.37 设置日志落盘持久化功能开关模式

功能说明

npu-smi set -t sys-log-enable -d mode用于设置日志落盘持久化功能开关模式。

命令格式

npu-smi set -t sys-log-enable -d mode

参数说明

表5-58 参数说明

| 类型 | 描述 |
| --- | --- |
| mode | 设置日志落盘持久化功能开关模式。取值为0或1，默认是 0。; • 0：日志落盘持久化功能关闭模式; • 1：日志落盘持久化功能开启模式 |

使用指南

-  该命令为持久化命令，重启系统后日志落盘持久化功能开关模式不变。

-  如果日志落盘配置持久化开关模式设置失败，返回“ERROR: The configuration file has been maliciously modified, please clear configuration and stop syslog collecting process first.”，则用户需要先执行npu-smi set -t clear-syslog-cfg 命令将配置文件恢复为默认配置且结束日志落盘相关进程，再设置日志落盘持久化功能开关模式。

表5-59 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | Y | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置日志落盘为持久化功能开启模式。

npu-smi set -t sys-log-enable -d 1 Set syslog mode success, mode = 1

输出说明

表5-60 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Set syslog mode success, mode = 1 | 命令执行成功的结果。 有如下两种状态：mode = 1，mode = 0。 |
| Set syslog mode failed. | 命令执行失败后的提示信息。 |

---

## 5.38 设置持续收集所有设备的日志

5.38 设置持续收集所有设备的日志

功能说明

npu-smi set -t sys-log-dump -s level -f path用于持续收集所有设备的日志。

命令格式

npu-smi set -t sys-log-dump -s level -f path

参数说明

表5-61 参数说明

| 类型 | 描述 |
| --- | --- |
| level | 日志落盘档位。档位需为整数，取值范围为1~10。 |
| path | 日志存放路径。 须为已存在的绝对路径且确保当前用户有读、写、执行权限。 |

使用指南

-  若开启日志落盘持久化功能和设置持续收集所有设备的日志，则重启系统后会自动持续收集所有设备的日志。开启日志落盘持久化功能操作，详细参见5.37 设置日志落盘持久化功能开关模式。

-  日志存放路径中，每个设备下都有一个时间戳文件用来保存持续收集的日志，该日志文件为当前时间戳文件。当前时间戳文件的日志容量或日志数量达到最大限制后，新日志将覆盖最早的日志。档位为1对应单个NPU设备当前时间戳文件存储日志最大容量约为100MB，每增加1档对应单个NPU设备的当前时间戳文件存储日志最大容量增加约100MB。

-  重启设备和重新执行当前命令，当前时间戳文件会变成历史时间戳文件，当历史时间戳文件的日志容量或日志数量达到最大限制后，会删除最早的历史时间戳文件直到历史时间戳文件的日志容量和日志数量同时满足限制。档位为1时对应单个 NPU设备历史时间戳文件存储日志最大容量为200MB，每增加1档对应单个NPU 设备的历史时间戳文件存储日志最大容量增加200MB。同时，系统最多保存99份历史时间戳文件。

-  档位为1对应单个NPU设备需要300MB的日志存储空间，每增加1档对应单个NPU 设备所需的存储空间增加300MB，用户可根据实际设备数量和日志落盘档位计算所需的日志存储空间，并确保日志存放路径下有当前所需的存储空间。

-  如果设置持续收集所有设备的日志，升级（或覆盖安装）驱动时会先关闭日志收集任务，升级（或覆盖安装）完成后，会自动重新开启日志收集任务。

表5-62 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | Y | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

## 5.39 设置结束日志进程并清除配置

5.39 设置结束日志进程并清除配置

功能说明

npu-smi set -t clear-syslog-cfg用于结束所有持续收集设备日志的进程，并清除设置持续收集所有设备日志的相关配置。

命令格式

npu-smi set -t clear-syslog-cfg

参数说明

无

使用指南

表5-63 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| A200T A3 Box8 系列硬件产品 | Y | N | N | Y | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置结束所有持续收集设备日志的进程，并清除设置持续收集所有设备日志的相关配置。

npu-smi set -t clear-syslog-cfg Clear syslog config success.

输出说明

无

---

## 5.40 设置AI CPU算子用户自定义验签能力使能状态

5.40 设置AI CPU 算子用户自定义验签能力使能状态

功能说明

npu-smi set -t custom-op-secverify-enable -i id -d value用于设置AI CPU算子用户自定义验签能力使能状态。

命令格式

npu-smi set -t custom-op-secverify-enable -i id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| value | AI CPU算子用户自定义验签能力使能状态，默认为0。; • 0：关闭用户自定义验签能力; • 1：开启用户自定义验签能力 |

使用指南

-  重启系统后AI CPU算子用户自定义验签能力使能状态与重启前保持一致。

-  关闭或开启AI CPU算子用户自定义验签能力，不会影响AI CPU算子验签模式。

表5-64 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0的AI CPU算子用户自定义验签能力使能状态。

```
npu-smi set -t custom-op-secverify-enable -i 0 -d 1
Customizable operator secverifying will be allowed when opening custom-op-secverify-enable, Please
ensure that the custom code is secure and trustworthy.
Are you sure you want to continue setting?(Y/N)
y
    Status                         : OK
    Message                        : The custom-op-secverify-enable is set successfully.
```

输出说明

表5-65 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果，有OK，Fail两种状态。 |
| Message | 使能提示信息。 |

---

## 5.41 设置AI CPU算子验签模式

5.41 设置AI CPU 算子验签模式

功能说明

npu-smi set -t custom-op-secverify-mode -i id -d value用于设置AI CPU算子验签模式。

命令格式

npu-smi set -t custom-op-secverify-mode -i id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| value | AI CPU算子验签模式，默认为5。; • 0：关闭验证，不验签; • 1：华为证书，使用华为证书验签; • 2：客户证书，使用客户证书验签; • 3：华为证书验签或客户证书验签; • 4：社区证书，使用社区证书验签; • 5：华为证书验签或社区证书验签; • 6：客户证书验签或社区证书验签; • 7：华为证书验签、客户证书验签或社区证书验签 |

使用指南

-  AI CPU算子用户自定义验签能力使能状态默认为False，设置AI CPU算子验签模式前，需要确保AI CPU算子用户自定义验签能力使能状态为True。查询AI CPU算子用户自定义验签能力使能状态请参考4.77 查询AI CPU算子用户自定义验签能力使能状态章节和设置AI CPU算子用户自定义验签能力使能状态请参考5.40 设置AI CPU算子用户自定义验签能力使能状态章节。

-  重启系统后AI CPU算子验签模式与重启前保持一致。

-  若在容器中设置AI CPU算子验签模式，需要将宿主机AI CPU算子验签模式持久化文件目录“/var/asdrv”挂载到容器中。具体操作可参考《Atlas A3 中心推理和训练硬件 26.0.RCx NPU驱动和固件安装指南》的“容器内安装与卸载 > 安装场景 > 宿主机目录挂载到容器”章节内容。

-  该命令支持root用户在物理机+特权容器场景和虚拟机+特权容器场景使用。

表5-66 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | Y | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0的AI CPU算子验签模式。

```
npu-smi set -t custom-op-secverify-mode -i 0 -d 1
    Status                         : OK
    Message                        : The custom-op-secverify-mode is set successfully.
```

输出说明

表5-67 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果，有OK，Fail两种状态。 |
| Message | 模式提示信息。 |

---

## 5.42 设置AI CPU算子超时时间刻度

5.42 设置AI CPU 算子超时时间刻度

功能说明

npu-smi set -t op-timeout-cfg -i id -c chip_id -d value用于设置指定芯片的AI CPU 算子超时时间刻度。

命令格式

npu-smi set -t op-timeout-cfg -i id -c chip_id -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |
| value | 超时时间刻度值，取值范围为[20, 32]。 |

使用指南

该命令支持root用户在物理机+特权容器场景和虚拟机+特权容器场景使用。

表5-68 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | Y | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0中编号为0的芯片的AI CPU算子超时时间刻度。

```
npu-smi set -t op-timeout-cfg -i 0 -c 0 -d 20
Configuring the timeout value will enable customizable operations, Please ensure that any custom code is
secure and trustworthy.
Are you sure you want to continue setting?(Y/N)
y
    Status                         : OK
    Message                        : Set chip op-timeout-cfg successfully
```

输出说明

表5-69 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果，有OK，Fail两种状态。 |
| Message | 命令执行后的提示信息。 |

---

## 5.43 设置所有芯片AI CPU算子验签导入的证书信息

5.43 设置所有芯片AI CPU 算子验签导入的证书信息

功能说明

npu-smi set -t custom-op-secverify-cert -i id -f "证书路径"用于设置所有芯片AI CPU算子验签导入的证书信息。

命令格式

npu-smi set -t custom-op-secverify-cert -i id -f "证书路径"

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| "证书路径" | 可以同时输入多个证书路径，证书路径之间用空格隔开。; • 全部证书内容总长度不超过8192个Byte。; • "证书路径"总长度不超过256个Byte。 |

使用指南

-  若在容器中设置AI CPU算子验签导入的证书信息，需要将宿主机AI CPU算子验签导入的证书持久化文件目录“/var/asdrv”挂载到容器中。具体操作可参考 《Atlas A3 中心推理和训练硬件 26.0.RCx NPU驱动和固件安装指南》的“容器内安装与卸载 > 安装场景 > 宿主机目录挂载到容器”章节内容。

-  该命令支持root用户在物理机+特权容器场景和虚拟机+特权容器场景使用。

表5-70 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | Y | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0所有芯片的AI CPU算子验签导入的证书信息。

```
npu-smi set -t custom-op-secverify-cert -i 0 -f "client_rsa-pss.pem"
        Status                         : OK
        Message                        : The custom-op-secverify-cert of the chip0 is set successfully.
        Status                         : OK
        Message                        : The custom-op-secverify-cert of the chip1 is set successfully.
```

输出说明

表5-71 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 5.44 设置指定芯片的QoS

5.44 设置指定芯片的QoS

功能说明

npu-smi set -t qos-master-config -i id -c chip_id -s master_id mpamid qos bitmap[0] bitmap[1] bitmap[2] bitmap[3] mode用于设置指定芯片的QoS。

命令格式

npu-smi set -t qos-master-config -i id -c chip_id -s master_id mpamid qos bitmap[0] bitmap[1] bitmap[2] bitmap[3] mode

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 |
| master_id | master ID，表示芯片加速器的枚举值。 支持项： vdec=1,vpc=2,jpge=3,jpgd=4,roce=5,nic=6,pcie=7,aic_ins =10,aiv_ins=12,sdma=13 说明; • master_id取值为vdec、vpc、jpge、jpgd时，对应设备ID生效。; • master_id取值为roce、nic、pcie、aic_ins、aiv_ins、sdma 时，对应芯片ID生效。 |
| mpamid | 识别芯片加速器数据流的标签，取值范围为[0,127]。 说明当master_id取值为pcie时，对应mpamid的取值范围为[0,31]。 |
| qos | 带宽调度优先级，取值范围为[0,7]。 |
| bitmap[0]、 bitmap[1]、 bitmap[2]、bitmap[3] | 预留字段。输入十六进制数，建议设置为 0xFFFFFFFFFFFFFFFF，不建议修改。 |
| mode | 设置mpamid的生效位置（建议设置为0，不建议修改）。; • 0：芯片加速器中的mpamid生效。; • 2：SQE中的mpamid生效，透传过芯片加速器、 SMMU。 说明; • master_id取值为vdec、vpc、jpge、jpgd、pcie时，mode仅支持设置为0；mode设置为2时，mode参数不生效，其余参数设置生效。; • master_id取值为roce、nic时，mode仅支持设置为0；mode 设置为2时，返回失败信息。; • master_id取值为sdma，且mode设置为2时，仅mode参数设置生效，其余参数设置不生效。 |

使用指南

-  若在容器中设置指定芯片的QoS，需要将宿主机qos_master.cfg配置文件“/etc/qos_master.cfg”挂载到容器中。具体操作可参考《Atlas A3 中心推理和训练硬件 26.0.RCx NPU驱动和固件安装指南》的“容器内安装与卸载 > 安装场景 > 宿主机目录挂载到容器”章节内容。

-  该命令支持root用户在物理机+特权容器场景使用。

表5-72 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y root用户 | N 运行用户组（非 root用户） | N root用户 | N root用户 | N root用户 | NA root用户 |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0编号0芯片的QoS。

```
npu-smi set -t qos-master-config -i 0 -c 0 -s 1 127 7 0xFFFFFFFFFFFFFFFF
0xFFFFFFFFFFFFFFFF 0xFFFFFFFFFFFFFFFF 0xFFFFFFFFFFFFFFFF 0
QoS master info will be configured, Please ensure that the custom code is secure and trustworthy.
Are you sure you want to continue setting?(Y/N)
Y
qos-master-config is set successfully!
```

输出说明

无

---

## 5.45 设置多Die通容器策略的模式

5.45 设置多Die 通容器策略的模式

功能说明

npu-smi set -t multi-die-policy -d value用于设置多Die通容器策略的模式。

命令格式

npu-smi set -t multi-die-policy -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| value | 多Die通容器策略的模式，默认为 UNION_POLICY。; • 0：模式为UNION_POLICY，每个设备的所有NPU芯片同时通容器; • 1：模式为INDEP_POLICY，每个设备的1个NPU芯片可以单独通容器 |

使用指南

-  同一个NPU模组下的所有davinci设备使用同一个OS，如果将不同的davinci设备 （如davinci0或davinci1）分配给不同的用户并通到容器内，则不同用户可以看到或操作另一个davinci设备在内的资源，可能引起安全和可靠性问题。

-  设置多Die通容器策略的模式后，相关配置在Host侧使能，执行复位NPU命令不影响其原有配置，查询多Die通容器策略的模式与复位前保持一致。

-  设置多Die通容器策略的模式为UNION_POLICY时，若存在vNPU未销毁，单Die通容器场景在容器中执行npu-smi info命令将会显示成功，建议销毁vNPU后再使用。

-  该命令支持在物理机+特权容器场景下使用。

表5-73 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置多Die通容器的策略为INDEP_POLICY。

```
npu-smi set -t multi-die-policy -d 1
Support for single-die pass-through containers may lead to potential security risks, Please ensure that the
custom code is secure and trustworthy.
Are you sure you want to continue setting?(Y/N)
y
        Status                         : OK
        Message                        : The multi_die policy INDEP_POLICY is set successfully.
```

输出说明

表5-74 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 5.46 设置多Die通容器策略的持久化使能状态

5.46 设置多Die 通容器策略的持久化使能状态

功能说明

npu-smi set -t multi-die-policy-cfg-recover -d value用于设置多Die通容器策略的持久化使能状态。

命令格式

npu-smi set -t multi-die-policy-cfg-recover -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| value | 多Die通容器策略的持久化使能状态，默认为0。; • 1：使能; • 0：禁用 |

使用指南

-  同一个NPU模组下的所有davinci设备使用同一个OS，如果将不同的davinci设备 （如davinci0或davinci1）分配给不同的用户并通到容器内，则不同用户可以看到或操作另一个davinci设备在内的资源，可能引起安全和可靠性问题。

-  若在容器中设置多Die通容器策略的持久化使能状态信息，需要将宿主机多Die通容器策略的持久化文件目录“/etc/multi_die_policy.cfg”挂载到容器中。具体操作可参考《Atlas A3 中心推理和训练硬件 26.0.RCx NPU驱动和固件安装指南》的 “容器内安装与卸载 > 安装场景 > 宿主机目录挂载到容器”章节内容。

-  设置多Die通容器策略的模式后，若持久化功能为开启状态，则重启系统后查询多 Die通容器策略的模式与重启前保持一致。

-  该命令支持在物理机+特权容器场景下使用。

表5-75 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | N root用户 | N root用户 | NA root用户 |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置多Die通容器策略的持久化使能状态为开启。

```
npu-smi set -t multi-die-policy-cfg-recover -d 1
Multi die policy config recover will be configured, Please ensure that the custom code is secure and
trustworthy.
Are you sure you want to continue setting?(Y/N)
y
        Status                         : OK
        Message                        : The multi-die-policy config recover mode Enable is set successfully.
```

输出说明

表5-76 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 5.47 设置BF16的饱和计算模式

5.47 设置BF16 的饱和计算模式

功能说明

npu-smi set -t bf16-saturation-mode -d value设置NPU的BF16的饱和计算模式。

命令格式

npu-smi set -t bf16-saturation-mode -d value

参数说明

| 类型 | 描述 |
| --- | --- |
| value | BF16的饱和计算模式。; • 1：饱和模式; • 0：截断模式 |

使用指南

-  该命令支持root用户在物理机+特权容器场景和虚拟机+特权容器场景使用。

-  设置BF16的饱和计算模式后，若重启系统，则会清除已设置的BF16的饱和计算模式，4.83 查询BF16的饱和计算模式结果如下。 The valid state is not set, please set saturation mode first. Failed to query "bf16-saturation-mode" info.

表5-77 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y root用户 | N 运行用户组（非 root用户） | N root用户 | Y root用户 | N root用户 | NA root用户 |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | Y | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置NPU的BF16的饱和计算模式。

```
npu-smi set -t bf16-saturation-mode -d 0
        Status                         : OK
        Message                        : The bf16-saturation-mode is set successfully.
```

输出说明

表5-78 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果，有OK，Fail两种状态。 |
| Message | 模式提示信息。 |

---

## 5.48 设置INT的饱和计算模式

5.48 设置INT 的饱和计算模式

功能说明

npu-smi set -t int-saturation-mode -d value用于设置NPU的INT的饱和计算模式。

命令格式

npu-smi set -t int-saturation-mode -d

参数说明

| 类型 | 描述 |
| --- | --- |
| value | INT的饱和计算模式，默认为0。; • 1：饱和模式; • 0：截断模式 |

使用指南

-  设置INT的饱和计算模式后，重启系统后INT的饱和计算模式默认为截断模式。

-  该命令支持root用户在物理机+特权容器场景和虚拟机+特权容器场景使用。

表5-79 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | Y | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y root用户 | N 运行用户组（非 root用户） | N root用户 | Y root用户 | N root用户 | NA root用户 |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置NPU的INT的饱和计算模式。

```
npu-smi set -t int-saturation-mode -d 0
        Status                         : OK
        Message                        : The int-saturation-mode is set successfully.
```

输出说明

表5-80 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果，有OK，Fail两种状态。 |
| Message | 模式提示信息。 |

---

## 6.1 升级功能帮助

6.1 升级功能帮助

功能说明

npu-smi upgrade -h | --help用于显示升级命令的帮助信息。

命令格式

npu-smi upgrade -h

npu-smi upgrade --help

参数说明

无

使用指南

表6-1 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | Y |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | Y |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表6-2 打印信息说明

| 字段 | 说明 |
| --- | --- |
| -h | 命令的帮助信息。 |
| --help | 命令的帮助信息。 |
| -t type | 升级设备固件。 |
| -q type | 查询升级状态。 |
| -b type | 查询固件版本。 |
| -a type | 激活固件版本。 类型：mcu、bootloader、vrd。 |
| -i ID | 设备ID。 |
| -f file | 固件文件路径。 |

---

## 6.2 查询固件升级状态

6.2 查询固件升级状态

功能说明

npu-smi upgrade -q item -i id用于查询固件的升级状态。

命令格式

npu-smi upgrade -q item -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| item | 固件类型。 有如下三种类型：mcu、bootloader、vrd。 该命令不支持bootloader、vrd。 |

使用指南

表6-3 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中MCU的固件升级状态。

说明

6.5 生效固件命令执行后，立即执行查询固件升级状态的命令会提示“This device does not support upgrading mcu.”，建议等待一分钟后执行。

```
npu-smi upgrade -q mcu -i 0
      Conclusion                     : PASS
      Message                        : Device upgrade successfully.
```

查询设备0中VRD的固件升级状态。

npu-smi upgrade -q vrd -i 0

This device does not support querying upgrade progress. 查询设备0中bootloader的固件升级状态。 npu-smi upgrade -q bootloader -i 0 This device does not support querying upgrade progress.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

表6-4 MCU 固件升级状态打印信息说明

| 字段 | 说明 |
| --- | --- |
| Conclusion | 升级结果。 有如下两种状态：PASS，Running。 |
| Message | 命令执行后的提示信息。 |

---

## 6.3 查询固件版本信息

6.3 查询固件版本信息

功能说明

npu-smi upgrade -b item -i id用于查询固件的版本信息。

命令格式

npu-smi upgrade -b item -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| item | 固件类型。 有如下三种类型：mcu、bootloader、vrd。 该命令不支持bootloader。 |

使用指南

表6-5 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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
```

VRD Name                       : CORE0 Current Version                : 5 Target Version                 : 5 Remaining Upgrade Count        : 255 查询设备0中bootloader的固件版本信息。 npu-smi upgrade -b bootloader -i 0 This device does not support querying version.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

表6-6 MCU 固件版本信息打印信息说明

| 字段 | 说明 |
| --- | --- |
| Version | 版本号。 |

表6-7 VRD 固件版本信息打印信息说明

| 字段 | 说明 |
| --- | --- |
| VRD Count | VRD固件个数。 |
| VRD Name | VRD固件名称。 |
| Current Version | 当前运行的VRD固件版本。 |
| Target Version | 待升级的VRD固件版本。 |
| Remaining Upgrade Count | 当前剩余的VRD固件升级次数。 |

---

## 6.4 升级固件

6.4 升级固件

功能说明

npu-smi upgrade -t item -i id -f file_path用于启动固件升级。

命令格式

npu-smi upgrade -t item -i id -f file_path

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| item | 固件类型。 有如下三种类型：mcu、bootloader、vrd。 该命令不支持bootloader、vrd。 |
| file_path | 升级文件路径。 文件路径仅支持英文字母、数字、下划线（_）、点 （.）、斜线（/）、连字符（-）。 |

使用指南

-  该命令不支持多NPU并发升级MCU固件。

-  MCU固件升级过程中，不支持执行MCU相关的其他操作，否则其他操作会返回超时，并在/var/log/nputools_LOG_ERR.log日志文件中打印“call mcu_get_lock failed. ret is -8005.”相关记录，但不会影响当前MCU固件升级操作执行。

-  如果MCU升级被强制终止，则建议用户等待10分钟以上再升级MCU。

表6-8 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y root用户 | N 运行用户组（非 root用户） | N root用户 | N root用户 | N root用户 | NA root用户 |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

npu-smi upgrade -t vrd -i 0 This device does not support upgrading vrd. 升级设备0中的bootloader固件。 npu-smi upgrade -t bootloader -i 0 -f ./bootloader.bin This device does not support upgrading bootloader.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

表6-9 升级MCU 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Validity | 固件合法性校验结果。 |
| transfile | 固件传输状态。 有如下两种状态：Fail，successfully。 |
| Status | 固件升级状态。 有如下两种状态：Fail，OK。 |
| Message | 命令执行后的提示信息。 |

---

## 6.5 生效固件

6.5 生效固件

功能说明

npu-smi upgrade -a item -i id在固件升级完成之后，用该命令生效固件的新版本。

命令格式

npu-smi upgrade -a item -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| item | 固件类型。 有如下三种类型：mcu、bootloader、vrd。 该命令不支持bootloader、vrd。 |

使用指南

表6-10 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

生效设备0中MCU的新版本固件。

```
npu-smi upgrade -a mcu -i 0
      Status                         : OK
      Message                        : The upgrade has taken effect after performed reboot successfully.
```

生效设备0中VRD的新版本固件。 npu-smi upgrade -a vrd -i 0 This device does not support activating vrd. 生效设备0中bootloader的新版本固件。 npu-smi upgrade -a bootloader -i 0 This device does not support activating bootloader.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

表6-11 生效MCU 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：Fail，OK。 |
| Message | 命令执行后的提示信息。 |

---

## 7.1 清除功能帮助

7.1 清除功能帮助

功能说明

npu-smi clear -h | --help用于显示清除命令的帮助信息。

命令格式

npu-smi clear -h

npu-smi clear --help

参数说明

无

使用指南

表7-1 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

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

表7-2 打印信息说明

| 字段 | 说明 |
| --- | --- |
| -h | 命令的帮助信息。 |
| --help | 命令的帮助信息。 |
| -t type | 设备的清除类型。 |
| -i %d | 设备ID。 |
| -c %d | 芯片ID。 |

---

## 7.2 清除所有芯片ECC错误计数

7.2 清除所有芯片ECC 错误计数

功能说明

npu-smi clear -t ecc-info -i id用于清除所有芯片ECC错误计数。

命令格式

npu-smi clear -t ecc-info -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

须知

该命令会导致需要隔离的片上内存多bit ECC故障地址被清除，故障地址冷隔离失效， 具有较高风险，请谨慎使用。

该命令只能清除历史累计统计及隔离页统计的所有芯片ECC错误计数，ECC错误计数重启设备后会自动清除。

表7-3 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

清除设备0所有芯片ECC错误计数。

```
npu-smi clear -t ecc-info -i 0
      Status                         : OK
      Message                        : Clear ecc-info successfully.
```

输出说明

表7-4 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK、Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 7.3 清除指定芯片ECC错误计数

7.3 清除指定芯片ECC 错误计数

功能说明

npu-smi clear -t ecc-info -i id -c chip_id用于清除指定芯片ECC错误计数。

命令格式

npu-smi clear -t ecc-info -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

使用指南

须知

该命令会导致需要隔离的片上内存多bit ECC故障地址被清除，故障地址冷隔离失效， 具有较高风险，请谨慎使用。

该命令只能清除历史累计统计及隔离页统计的指定芯片ECC错误计数，ECC错误计数重启设备后会自动清除。

表7-5 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

清除设备0指定芯片ECC错误计数。

```
npu-smi clear -t ecc-info -i 0 -c 0
        Status                         : OK
        Message                        : Clear ecc-info successfully.
```

输出说明

表7-6 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK、Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 8.1 设置昇腾虚拟化实例（AVI）模式

8.1 设置昇腾虚拟化实例（AVI）模式

功能说明

npu-smi set -t vnpu-mode -d mode用于设置昇腾虚拟化实例（AVI）模式。

命令格式

npu-smi set -t vnpu-mode -d mode

参数说明

表8-1 参数说明

| 类型 | 描述 |
| --- | --- |
| mode | 昇腾虚拟化实例（AVI）模式。取值为0或1：; • 0：容器模式，表示创建的vNPU挂载到容器中使用。; • 1：虚拟机模式（预留，当前暂不可用），表示创建的 vNPU分配给虚拟机使用。 |

使用指南

执行此命令前，请确保未创建vNPU，可通过8.5 查询指定芯片的vNPU命令进行查询。

表8-2 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N root用户 | N 运行用户组（非 root用户） | N root用户 | N root用户 | N root用户 | NA root用户 |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置vNPU的模式为昇腾虚拟化实例（AVI）容器模式。

```
npu-smi set -t vnpu-mode -d 0
    Status                         : OK
    Message                        : Set vnpu docker mode success
```

输出说明

表8-3 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 8.2 查询昇腾虚拟化实例（AVI）模式

8.2 查询昇腾虚拟化实例（AVI）模式

功能说明

npu-smi info -t vnpu-mode用于查询昇腾虚拟化实例（AVI）模式。

命令格式

npu-smi info -t vnpu-mode

参数说明

无

使用指南

表8-4 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询昇腾虚拟化实例（AVI）模式。

npu-smi info -t vnpu-mode vnpu-mode                      : docker

输出说明

表8-5 打印信息说明

| 字段 | 说明 |
| --- | --- |
| vnpu-mode | 昇腾虚拟化实例（AVI）模式。 有如下两种模式：docker，VM。 |

---

## 8.3 查询昇腾虚拟化实例（AVI）模板信息

8.3 查询昇腾虚拟化实例（AVI）模板信息

功能说明

npu-smi info -t template-info用于查询昇腾虚拟化实例（AVI）模板信息。

命令格式

npu-smi info -t template-info

参数说明

无

使用指南

表8-6 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询昇腾虚拟化实例（AVI）模板信息。

npu-smi info -t template-info

```
●
对于单板ID为0xb1产品，回显如下信息：
+------------------------------------------------------------------------------------------+
|NPU instance template info is:                                                            |
|Name                AICORE    Memory    AICPU     VPC            VENC           JPEGD     |
|                               GB                 PNGD           VDEC           JPEGE     | |
=================================================================================
=========|
|vir12_3c_32g        12        32        3         5              0              14        |
|                                                  0              1              2         |
+------------------------------------------------------------------------------------------+
|vir06_1c_16g        6         16        1         2              0              7         |
|                                                  0              0              1         |
+------------------------------------------------------------------------------------------+
●
对于单板ID为0xb2产品，回显如下信息：
+------------------------------------------------------------------------------------------+
|NPU instance template info is:                                                            |
|Name                AICORE    Memory    AICPU     VPC            VENC           JPEGD     |
|                               GB                 PNGD           VDEC           JPEGE     | |
=================================================================================
=========|
|vir10_3c_32g        10        32        3         4              0              12        |
|                                                  0              1              2         |
+------------------------------------------------------------------------------------------+
|vir05_1c_16g        5         16        1         2              0              6         |
|                                                  0              0              1         |
+------------------------------------------------------------------------------------------+
●
对于单板ID为0xb3产品，回显如下信息：
+------------------------------------------------------------------------------------------+
|NPU instance template info is:                                                            |
|Name                AICORE    Memory    AICPU     VPC            VENC           JPEGD     |
|                               GB                 PNGD           VDEC           JPEGE     | |
=================================================================================
=========|
|vir10_3c_32g        10        32        3         4              0              12        |
|                                                  0              1              2         |
+------------------------------------------------------------------------------------------+
|vir05_1c_16g        5         16        1         2              0              6         |
|                                                  0              0              1         |
+------------------------------------------------------------------------------------------+
```

输出说明

表8-7 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Name | 模板名称，目前支持如下昇腾虚拟化实例 （AVI）模板名称。; • 对于0xb1产品 – vir12_3c_32g – vir06_1c_16g; • 对于0xb3、0xb2产品 – vir10_3c_32g – vir05_1c_16g 其中0xb1、0xb2、0xb3的具体查询方法请参见4.4 查询指定芯片信息，通过 Board ID字段信息获取。 |
| AICORE | AICORE分配个数 |
| Memory GB | 内存（单位：GB） |
| AICPU | AICPU个数 |
| VPC | VPC个数 |
| PNGD | PNGD个数 |
| VENC | VENC个数 |
| VDEC | VDEC个数 |
| JPEGD | JPEGD个数 |
| JPEGE | JPEGE个数 |

---

## 8.4 查询指定设备的昇腾虚拟化实例（AVI）模板信息

8.4 查询指定设备的昇腾虚拟化实例（AVI）模板信息

功能说明

npu-smi info -t template-info -i id用于查询指定设备的昇腾虚拟化实例（AVI）模板信息。

命令格式

npu-smi info -t template-info -i id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |

使用指南

表8-8 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0的昇腾虚拟化实例（AVI）模板信息。

npu-smi info -t template-info -i 0

```
+------------------------------------------------------------------------------------------+
|NPU instance template info is:                                                            |
|Name                AICORE    Memory    AICPU     VPC            VENC           JPEGD     |
|                               GB                 PNGD           VDEC           JPEGE     | |
======================================================================================
====|
|vir10_3c_32g        10        32        3         4              0              12        |
|                                                  0              1              2         |
+------------------------------------------------------------------------------------------+
|vir05_1c_16g        5         16        1         2              0              6         |
|                                                  0              0              1         |
+------------------------------------------------------------------------------------------+
```

输出说明

表8-9 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Name | 模板名称，目前支持如下昇腾虚拟化实例 （AVI）模板名称。; • 对于0xb1产品 – vir12_3c_32g – vir06_1c_16g; • 对于0xb3、0xb2产品 – vir10_3c_32g – vir05_1c_16g 其中0xb1、0xb2、0xb3的具体查询方法请参见4.4 查询指定芯片信息，通过 Board ID字段信息获取。 |
| AICORE | AICORE分配个数 |
| Memory GB | 内存（单位：GB） |
| AICPU | AICPU个数 |
| VPC | VPC个数 |
| PNGD | PNGD个数 |
| VENC | VENC个数 |
| VDEC | VDEC个数 |
| JPEGD | JPEGD个数 |
| JPEGE | JPEGE个数 |

---

## 8.5 查询指定芯片的vNPU

8.5 查询指定芯片的vNPU

功能说明

npu-smi info -t info-vnpu -i id -c chip_id用于查询指定芯片的vNPU信息。

命令格式

npu-smi info -t info-vnpu -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

使用指南

-  未创建vNPU时，该命令的回显中不会有Vnpu ID、Vgroup ID、Container ID、 Status以及Template Name的具体信息。

-  对于Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品，该命令支持在物理机 +特权容器场景使用。

表8-10 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | N root用户 | N root用户 | NA root用户 |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询设备0中编号为0的芯片的vNPU信息。

npu-smi info -t info-vnpu -i 0 -c 0

```
+-------------------------------------------------------------------------------+
| NPU resource static info as follow:                                           |
| Format:Free/Total                   NA: Currently, query is not supported.    |
| AICORE    Memory    AICPU    VPC    VENC    VDEC    JPEGD    JPEGE    PNGD    |
|            GB                                                                 |
|===============================================================================|
| 15/20     46/64     6/7      7/9    0/0     2/2     18/24    3/4      NA/NA   |
+-------------------------------------------------------------------------------+
| Total number of vnpu: 1                                                       |
+-------------------------------------------------------------------------------+
|  Vnpu ID  |  Vgroup ID     |  Container ID  |  Status  |  Template Name       |
+-------------------------------------------------------------------------------+
|  116      |  0             |  be96db7a511b  |  1       |  vir05_1c_16g        |
+-------------------------------------------------------------------------------+
```

输出说明

表8-11 打印信息说明

| 字段 | 说明 |
| --- | --- |
| AICORE | AICORE分配个数 |
| Memory GB | 内存（单位：GB） 说明; • 创建的vNPU实际占用内存是系统按比例自动分配，与8.3 查询昇腾虚拟化实例 （AVI）模板信息查出的vNPU模板中所需的内存大小略有差异。; • Free/Total表示空闲内存和总资源内存。其中Free为Total减去已创建的vNPU实际占用内存和系统占用内存。 |
| AICPU | AICPU个数说明昇腾虚拟化实例（AVI）（创建指定芯片的 vNPU）会使能SRIOV，将data CPU转化为AI CPU，因此会导致NPU信息中的AI CPU个数发生变化。 |
| VPC | VPC个数 |
| VENC | VENC个数 |
| VDEC | VDEC个数 |
| JPEGD | JPEGD个数 |
| JPEGE | JPEGE个数 |
| PNGD | PNGD个数 |
| Total number of vnpu | vNPU总数量 |
| Vnpu ID | vNPU的ID |
| Vgroup ID | vNPU所属群组的ID |
| Container ID | 容器ID 容器ID取0时，返回为000000000000 |
| Status | 容器是否使用vNPU，有如下两种取值：; • 0：表示未使用; • 1：表示使用 |
| Template Name | 昇腾虚拟化实例（AVI）模板名称 |

---

## 8.6 查询vNPU的配置恢复使能状态

8.6 查询vNPU 的配置恢复使能状态

功能说明

npu-smi info -t vnpu-cfg-recover用于查询vNPU的配置恢复使能状态。

命令格式

npu-smi info -t vnpu-cfg-recover

参数说明

无

使用指南

重启系统之后需等待150秒再执行此命令。

表8-12 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查询vNPU的配置恢复使能状态。

npu-smi info -t vnpu-cfg-recover VNPU config recover mode       : Enable

输出说明

表8-13 打印信息说明

| 字段 | 说明 |
| --- | --- |
| VNPU config recover mode | vNPU的配置恢复状态，默认为Enable。 有如下两种模式：; • Enable：能够恢复vNPU的配置。; • Disable：还原为整卡状态。 |

---

## 8.7 创建指定芯片的vNPU

8.7 创建指定芯片的vNPU

功能说明

npu-smi set -t create-vnpu -i id -c chip_id -f vnpu_config [-v vnpu_id] [-g vgroup_id]用于创建指定模板的vNPU，也可指定vNPU的ID和vNPU所属群组的ID。

命令格式

npu-smi set -t create-vnpu -i id -c chip_id -f vnpu_config [-v vnpu_id] [-g vgroup_id]

参数说明

表8-14 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

| 类型 | 描述 |
| --- | --- |
| vnpu_config | 昇腾虚拟化实例（AVI）模板名称。; • 对于0xb1产品 – vir12_3c_32g – vir06_1c_16g; • 对于0xb3、0xb2产品 – vir10_3c_32g – vir05_1c_16g 其中0xb1、0xb2、0xb3的具体查询方法请参见4.4 查询指定芯片信息，通过Board ID字段信息获取。 各模板对应的资源配置请参见8.3 查询昇腾虚拟化实例 （AVI）模板信息。 |
| vnpu_id | 指定需要创建的vNPU的ID。 说明; • 首次创建不需要指定该参数，由系统默认分配；重启后若业务需要使用重启前的vnpu_id，可以使用-v参数指定重启前的 vnpu_id进行恢复。; • vnpu_id的取值范围为[phy_id*16 + 100, phy_id * 16+115]。 phy_id：芯片物理ID。; • 可通过执行ls /dev/davinci*命令获取芯片的物理ID。例如： 显示/dev/davinci0，表示芯片的物理ID为0。; • vnpu_id传入4294967295时表示不指定虚拟设备号。; • 同一设备内不可重复创建相同vnpu_id的vNPU。 |
| vgroup_id | vNPU所属群组的ID，取值为：0,1,2,3。 该命令不支持vgroup_id。 |

使用指南

-  设置vNPU配置恢复状态为使能状态后，若重启系统，已创建的vNPU会自动创建。

-  以上命令中[-v vnpu_id]与 [-g vgroup_id]表示可选参数。如果使用[-v vnpu_id] 表示指定需要创建的vNPU的ID，否则不指定。如果使用[-g vgroup_id]表示指定 vNPU所属群组的ID，否则不指定。

表8-15 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

在设备0中编号为0的芯片上指定vnpu_id为116创建vNPU设备，此vNPU的模板为 vir05_1c_16g。

```
npu-smi set -t create-vnpu -i 0 -c 0 -f vir05_1c_16g -v 116
Status                         : OK
Message                        : Create vnpu success
```

输出说明

表8-16 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 8.8 销毁指定芯片的vNPU

8.8 销毁指定芯片的vNPU

功能说明

npu-smi set -t destroy-vnpu -i id -c chip_id -v vnpu_id用于销毁指定vNPU。

命令格式

npu-smi set -t destroy-vnpu -i id -c chip_id -v vnpu_id

参数说明

表8-17 参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |
| vnpu_id | 销毁的vNPU的ID |

使用指南

在销毁指定vNPU之前，请确保此设备未被使用。vNPU的使用状态可参考8.5 查询指定芯片的vNPU查询。

表8-18 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

销毁设备0编号0的芯片中编号为116的vNPU设备。

```
npu-smi set -t destroy-vnpu -i 0 -c 0 -v 116
Status                         : OK
Message                        : Destroy vnpu 116 success
```

输出说明

表8-19 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 8.9 设置vNPU的配置恢复使能状态

8.9 设置vNPU 的配置恢复使能状态

功能说明

npu-smi set -t vnpu-cfg-recover -d mode用于设置vNPU的配置恢复使能状态。

命令格式

npu-smi set -t vnpu-cfg-recover -d mode

参数说明

表8-20 参数说明

| 类型 | 描述 |
| --- | --- |
| mode | vNPU的配置恢复使能状态。分为禁用、使能。默认为使能状态。; • 0：禁用; • 1：使能 |

使用指南

-  设置vNPU配置恢复状态为使能状态后，若重启系统，已创建的vNPU会自动创建。

-  设置vNPU配置恢复状态为禁用状态后，会清空原有配置，且后续创建或销毁 vNPU的配置也不会保存，系统重启会自动销毁复位前创建的vNPU。

表8-21 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置vNPU的配置恢复状态为禁用。

```
npu-smi set -t vnpu-cfg-recover -d 0
    Status                         : OK
    Message                        : The VNPU config recover mode Disable is set successfully.
```

输出说明

表8-22 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 8.10 复位vNPU

8.10 复位vNPU

功能说明

npu-smi set -t reset-vnpu -i vnpu_id用于复位指定vNPU。

命令格式

npu-smi set -t reset-vnpu -i vnpu_id

参数说明

| 类型 | 描述 |
| --- | --- |
| vnpu_id | vNPU的ID。Vnpu ID可通过8.5 查询指定芯片的vNPU查询。 |

使用指南

-  执行热复位操作前，请停掉vNPU处理器上的所有业务。

-  仅支持复位单个vNPU，vNPU复位成功后，请至少等待50s，再执行当前或其他 vNPU信息查询操作，请耐心等待。

-  对于Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品，该命令支持在物理机 +特权容器场景使用。

表8-23 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

```
复位编号为116的vNPU回显如下所示。
npu-smi set -t reset-vnpu -i 116
Resetting the vnpu may cause a system hang or abnormal reset during service running.
Are you sure you want to continue resetting?(Y/N)
y
         Message                        : resetting ...
         Status                         : OK
         Message                        : Reset vnpu successfully.
```

输出说明

表8-24 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Message | 复位提示信息 |
| Status | 复位状态。 有如下两种状态：OK，Fail。 |

---

## 9.1 获取CSR

9.1 获取CSR

功能说明

npu-smi info -t tls-csr-get -i id -c chip_id用于获取TLS证书对应的CSR文件。

命令格式

npu-smi info -t tls-csr-get -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令仅支持指定Chip ID为0。 |

使用指南

表9-1 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

获取设备0中编号为0的芯片的TLS证书对应的CSR文件。

npu-smi info -t tls-csr-get -i 0 -c 0

```
Enter country_name|province_name|city_name|organization_name|department_name.
Example: CN|ZHEJIANG|HANGZHOU|Huawei|Marketing
CN|ZHEJIANG|HANGZHOU|Huawei|Marketing
        Message                        : The tls csr file of the chip is obtained successfully.
```

查看已生成的CSR文件

```
Cat /run/csr/cert_type_PKI2.0_tls_*.csr
-----BEGIN CERTIFICATE REQUEST-----
MIIEzzCCArkCAQAwgYsxCzAJBgNVBAYTAkNOMQ8wDQYDVQQKDAZIdWF3ZWkxETAP
BgNVBAgMCFpIRUpJQU5HMREwDwYDVQQHDAhIQU5HWkhPVTESMBAGA1UECwwJTWFy
*********************************************************
-----END CERTIFICATE REQUEST-----
```

说明

/run/csr/是CSR文件路径。

输出说明

表9-2 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Message | 命令执行后的提示信息。 |

---

## 9.2 预置/更新TLS证书

9.2 预置/更新TLS 证书

功能说明

npu-smi set -t tls-cert -i id -c chip_id -f "TLS证书 CA根证书 二级CA证书"用于导入 TLS证书。

命令格式

npu-smi set -t tls-cert -i id -c chip_id -f "TLS证书 CA根证书 二级CA证书"

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令仅支持指定Chip ID为0。 |
| TLS证书 CA根证书 二级CA证书 | TLS证书路径、CA根证书路径、二级CA证书路径。 |

使用指南

表9-3 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设备0中编号为0的芯片导入TLS证书。

```
npu-smi set -t tls-cert -i 0 -c 0 -f "rsa.d2.pem rsa.rca.pem rsa.oca.pem"
        Status                         : OK
        Message                        : The tls-cert of the chip is set successfully.
```

输出说明

表9-4 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 9.3 查看证书信息

9.3 查看证书信息

功能说明

npu-smi info -t tls-cert -i id -c chip_id用于查看证书信息。

命令格式

npu-smi info -t tls-cert -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令仅支持指定Chip ID为0。 |

使用指南

表9-5 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

查看设备0中编号为0的芯片的证书信息。

```
npu-smi info -t tls-cert -i 0 -c 0
        Alarm status                   : 0
    Start time                     : Fri Aug  1 12:09:19 2025
    End time                       : Mon Jul 30 12:09:19 2035
    Common name                    : CC2CF66480E095F3116BC392A67A7B05144301E3
```

输出说明

表9-6 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Alarm status | 标识证书过期状态。 0：证书在有效期内 1：证书即将过期 2：证书已经过期 3：证书在有效期内不可用 |
| Start time | 证书生效时间 |
| End time | 证书失效时间 |
| Common name | 证书名称。 |

---

## 9.4 设置证书过期阈值

9.4 设置证书过期阈值

功能说明

npu-smi set -t tls-cert-period -i id -c chip_id -s period用于设置TLS证书过期阈值。

命令格式

npu-smi set -t tls-cert-period -i id -c chip_id -s period

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令仅支持指定Chip ID为0。 |
| period | TLS证书过期告警阈值。 配置范围：7~180天，默认90天。 |

使用指南

表9-7 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

设置设备0中编号为0的芯片的TLS证书过期阈值。

```
npu-smi set -t tls-cert-period -i 0 -c 0 -s 90
        Status                         : OK
        Message                        : The tls-cert-period of the chip is set successfully.
```

输出说明

表9-8 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 9.5 读取证书过期阈值

9.5 读取证书过期阈值

功能说明

npu-smi info -t tls-cert-period -i id -c chip_id用于读取配置的TLS过期告警阈值。

命令格式

npu-smi info -t tls-cert-period -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令仅支持指定Chip ID为0。 |

使用指南

表9-9 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | NA |
| Atlas 800T A3 超节点 | Y | Y | Y | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

读取设备0中编号为0的芯片配置的TLS过期告警阈值。

npu-smi info -t tls-cert-period -i 0 -c 0 Certificate validity period    : 90 days

输出说明

表9-10 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Certificate validity period | 证书有效期。显示TLS证书过期阈值。 |

---

## 9.6 恢复证书默认过期阈值

9.6 恢复证书默认过期阈值

功能说明

npu-smi clear -t tls-cert-period -i id -c chip_id用于恢复证书默认过期阈值。

命令格式

npu-smi clear -t tls-cert-period -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令仅支持指定Chip ID为0。 |

使用指南

表9-11 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | NA root用户 |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | N | N | N | NA |
| Atlas 800T A3 超节点 | Y | N | N | NA | NA | N |
| Atlas 800I A3 系列硬件产品 | Y | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | Y | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

恢复设备0中编号为0的芯片的证书默认过期阈值。

```
npu-smi clear -t tls-cert-period -i 0 -c 0
        Status                         : OK
        Message                        : Clear tls-cert-period successfully.
```

输出说明

表9-12 打印信息说明

| 字段 | 说明 |
| --- | --- |
| Status | 命令执行结果。 有如下两种状态：OK，Fail。 |
| Message | 命令执行后的提示信息。 |

---

## 9.7 查询是否烧录rootkey根证书

9.7 查询是否烧录rootkey 根证书

功能说明

npu-smi info -t rootkey -i id -c chip_id用于数据加密硬件根密钥能力（例如模型）。

命令格式

npu-smi info -t rootkey -i id -c chip_id

参数说明

| 类型 | 描述 |
| --- | --- |
| id | 设备ID。通过npu-smi info -l命令查出的NPU ID即为设备ID。 |
| chip_id | 芯片ID。通过npu-smi info -m命令查出的Chip ID即为芯片ID。 该命令不支持指定MCU的Chip ID。 |

使用指南

表9-13 不同部署场景下的支持情况

| 硬件型号/场景 | 物理机场景（裸机） |  | 物理机 +普通容器场景 | 直通虚拟机场景 | 直通虚拟机+普通容器场景 | 物理机 +容器AVI 场景 |
| --- | --- | --- | --- | --- | --- | --- |
|  | root用户 | 运行用户组（非 root用户） | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | N | N | N | N | N | NA |
| Atlas 800T A3 超节点 | N root用户 | N 运行用户组（非 root用户） | N root用户 | NA root用户 | NA root用户 | N root用户 |
| Atlas 800I A3 系列硬件产品 | N | N | N | NA | NA | N |
| A200T A3 Box8 系列硬件产品 | N | N | N | N | N | NA |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |  |  |  |  |  |  |

使用示例

用于查询设备0中编号为0的芯片是否支持数据加密硬件根密钥能力（例如模型）。

npu-smi info -t rootkey -i 0 -c 0

This device does not support querying rootkey.

注：因为本设备不支持此命令，所以回显为“This device does not support xxx”。

输出说明

无

---

## 10 返回码

10 返回码

| 返回码类别 | NPU返回码 | 值 | 含义 | 处理建议 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 执行成功 | NPU_OK | 0 | 执行成功。 | N/A | N/A |
| 入参非法、 设备状态或环境异常 | NPU_ERR_CODE_INVALID_PARAMETER | -9001 | 输入参数错误。 | 请检查传入参数的合法性。 | 若按建议处理后仍无法处理，请联系工程师。 |
|  | NPU_ERR_CODE_MEM_OPERATE_FAIL | -9003 | 内存接口操作失败。 | 请检查用户空间内存是否充足。 |  |
|  | NPU_ERR_CODE_INVALID_DEVICE_ID | -9007 | 无效的 device ID。 | 请检查传入的 device ID是否有效。 |  |
|  | NPU_ERR_CODE_DEVICE_NOT_EXIST | -9008 | 设备不存在。 | 请检查设备是否正常运行或是否存在该设备。 |  |
|  | NPU_ERR_CODE_FILE_OPERATE_FAIL | -9014 | 文件操作失败。 | 请先检查文件是否存在，再检查文件权限是否满足要求，最后检查文件是否损坏。 |  |
| 权限或功能不支持 | NPU_ERR_CODE_OPER_NOT_PERMITTED | -9002 | 权限错误。 | 请检查用户权限及当前场景是否符合接口权限要求。 |  |
|  | NPU_ERR_CODE_NOT_SUPPORT_IN_CONTAINER NPU_ERR_CODE_NOT_SUPPORT | -9013 -9255 | 在容器中不支持该命令。 设备ID/功能不支持。 | 容器中不支持的命令。 该设备不支持该功能。 |  |
| 超时重试 | NPU_ERR_CODE_TIME_OUT NPU_ERR_CODE_NOT_REDAY NPU_ERR_CODE_IS_UPGRADING NPU_ERR_CODE_RESOURCE_OCCUPIED | -9006 -9012 -9021 -9020 | 响应超时。 尚未就绪，请重试。 正在升级中。 设备资源被占用。 | 响应超时，请稍后重试 设备尚未就绪， 请稍后重试。 设备正在升级中，请稍后再试。 设备资源已被占用，请排查设备是否被其他容器、进程等占用后再重试。 |  |
| 内部执行异常 | NPU_ERR_CODE_SECURE_FUN_FAIL NPU_ERR_CODE_INNER_ERR NPU_ERR_CODE_IOCTL_FAIL NPU_ERR_CODE_SEND_MSG_FAIL NPU_ERR_CODE_RECV_MSG_FAIL NPU_ERR_CODE_RESET_FAIL NPU_ERR_CODE_ABORT_OPERATE | -9004 -9005 -9009 -9010 -9011 -9015 -9016 | 安全函数执行失败。 内部错误。 ioctl返回失败。 消息发送失败。 消息接收失败。 复位失败。 复位取消。 | 请提供日志联系工程师处理。 | N/A |
