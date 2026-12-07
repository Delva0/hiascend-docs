# HDK 26.1.0 Atlas A3 HCCN Tool Interface Reference (ZH)

> Version: `HDK 26.1.0` | Sections: 160 | Source: https://www.hiascend.com/document/HDK/llms.txt

## Table of Contents

1. Ascend HDK接口和命令工具简介
2. hccn_tool工具使用导读
3. 获取hccn_tool帮助提示信息
4. 获取IP地址和子网掩码
5. 获取RoCE网卡默认网关
6. 查询网络检测对象IP
7. 查询RoCE网卡MAC地址接口
8. 查询LLDP接口
9. 查询配置恢复状态
10. 查询网口link状态
11. 查看网口实时带宽收发速率
12. 查询网口速率
13. 查询双工模式
14. 获取RoCE网卡MTU
15. 获取网络健康状态
16. 查询双栈健康状态
17. 获取指定设备到目的地址的ping结果
18. 获取超节点下指定设备到目的设备的ping结果
19. 获取DSCP与TC的映射关系
20. 获取网口队列优先级与TC的映射
21. 获取PFC优先级队列的启用状态
22. 获取网卡TC Buffer和PFC水线
23. 获取网卡当前已记录的最大的TC Buffer
24. 获取免费ARP报文配置信息
25. 获取邻接表
26. 获取ARP表项
27. 获取路由表
28. 获取PCI设备信息
29. 获取QPC信息
30. 获取AEQC信息
31. 获取CEQC信息
32. 获取CQC信息
33. 获取MPT信息
34. 获取光模块信息
35. 获取寄存器信息
36. 获取Network寄存器值
37. 获取统计信息
38. 获取RoCE网卡限速信息
39. 获取Network版本号信息
40. 获取SERDES信息
41. 获取TLS证书信息
42. RoCE带宽时延测试
43. 查询网口状态信息
44. 查询Device侧进程信息
45. 获取vNIC IP及link状态
46. 获取RoCE的UDP源端口号
47. 获取网口在offline状态下的自检结果
48. 获取网口link历史状态
49. 获取QP和CQ和MR等资源使用统计信息
50. 获取DCQCN的status信息
51. 获取DCQCN的cnp_dscp信息
52. 获取DCQCN的算法参数信息
53. 获取网口down时刻DFX信息
54. 获取路由途径和各网关响应时间
55. 获取网口扩展统计信息
56. 获取IP rule规则
57. 获取IP route表项
58. 获取CDR厂家、型号、固件版本号及其它信息
59. 获取本端LLDP接口
60. 获取FEC错误直方统计信息
61. 获取降lane开关与实际状态
62. 获取PFC反压持续累计时间以及检测计数
63. 查询TC统计信息
64. 查询QP context信息
65. 查询HiLink信息
66. 查询BAD_THD阈值
67. 查询PFC风暴检测watchdog信息
68. 查询CA证书信息
69. 查询CDR寄存器信息
70. Dump光模块寄存器信息到日志
71. 获取光模块指定page页的寄存器信息
72. 获取光模块DFX配置信息
73. 获取光模块v2信息
74. 查询网口down告警滤抖时间
75. 获取CDR重传检测相关信息
76. 获取CDR交换板的ESD检测结果
77. 获取诊断模式的状态
78. 查询TC服务质量
79. 查询光模块SNR相关信息
80. 查询预留内存信息
81. 配置RoCE网卡IP地址和子网掩码
82. 配置RoCE网卡默认网关接口
83. 配置网络检测对象IP
84. 设置RoCE网卡MAC地址
85. 配置恢复功能接口
86. 设置RoCE网卡MTU
87. Shut down网口
88. 设置DSCP与TC的映射关系
89. 配置网口队列优先级与TC的映射
90. 配置启用PFC优先级队列
91. 配置网卡TC Buffer和PFC上水线
92. 设置免费ARP报文发送周期
93. 设置免费ARP报文发送功能
94. 配置光模块环回
95. 设置RoCE网卡限速
96. 恢复所有RoCE网卡配置功能
97. 替换证书套件
98. 开启或关闭TLS
99. 配置TLS证书过期告警阈值
100. 配置RoCE的UDP源端口号为固定模式
101. 配置RoCE的UDP源端口号为自动模式
102. 使用udhcpc获取IP
103. 使用udhcpc释放IP
104. 开启或关闭DCQCN
105. 配置DCQCN的cnp_dscp信息
106. 配置DCQCN信息
107. 配置和查询CDR相关信息
108. Link up网口
109. 配置本端LLDP信息中Port ID类型
110. 配置降lane信息
111. 配置BAD_THD阈值
112. 配置风暴检测watchdog信息
113. 配置导入CA证书
114. 配置光模块硬复位
115. 配置光模块软复位
116. 配置光模块关光
117. 配置光模块开光
118. 配置光模块高功耗
119. 配置光模块低功耗
120. 配置网口down滤抖时间
121. 配置CDR重传检测滤抖时间
122. 配置CRL文件
123. 配置RoCE的UDP源端口号为code模式
124. 配置RoCE的UDP源端口号为多QP模式
125. 配置诊断模式
126. 配置I2C进行写操作
127. 配置I2C进行读操作
128. 配置TC服务质量
129. 配置光模块SNR查询开关
130. 导出DFX维测信息
131. 配置预留内存
132. 添加邻接表
133. 添加ARP表项
134. 添加路由表项
135. 添加IP rule规则
136. 添加IP route表项
137. 删除邻接表
138. 删除ARP表项
139. 删除路由表项
140. 删除TLS证书信息
141. 删除基于IP对配置的RoCE UDP源端口号
142. 删除IP rule规则
143. 删除IP route表项
144. 删除CA证书
145. 删除CRL文件
146. 清除路由表
147. 清零网卡报文统计信息
148. 清零网口link历史状态信息
149. 清除基于IP对配置的RoCE UDP源端口号
150. 清零网口扩展统计信息
151. 清零PFC反压持续累计时间以及检测计数
152. 清零TC统计信息
153. 如何区分产品超节点组网场景和非超节点组网场景
154. 如何查看日志记录
155. 使用NPU打流工具打流之后hccn_tool工具查询NPU网口建链状态为down
156. RoCE带宽测试结果说明
157. 如何区分光模块环回模式
158. 执行配置网口队列优先级与TC的映射命令出现“Get invalid parameters, please check tc_qos config.”的报错
159. 执行配置TC服务质量命令出现“Get invalid parameters, please check prio_tc config.”的报错
160. 缩略语

---

## Ascend HDK接口和命令工具简介

- npu-smi（NPU System Management Interface）是NPU的设备管理工具，在驱动安装完成后，可以使用该工具查询NPU设备的信息和使用情况，便于用户了解当前NPU的状态，并提供命令用于对NPU进行固件升级、清除设备信息、配置参数和资源复位等操作。驱动安装过程中会默认安装npu-smi工具至“/usr/local/sbin/”和“/usr/local/bin/”路径下。
- DCMI（DaVinci Card Management Interface）是NPU的设备管理API接口，在驱动安装完成后，可以使用该接口查询NPU设备的信息和使用情况，便于用户了解当前NPU的状态，并提供接口用于对NPU进行固件升级、清除设备信息、配置参数和资源复位等操作。用户可以根据业务需要，调用DCMI接口完成第三方系统二次集成开发。
- hccn_tool（Huawei Collective Communications Network Tool）是NPU的集群网络管理工具，可以使用该工具设置和获取NPU设备上网口的信息，并持久化NPU设备网口的配置信息，便于用户进行网络初始化、配置优化以及故障排查等工作。驱动安装过程中会默认安装hccn_tool工具，在驱动安装完成后，hccn_tool放置在软链接“/usr/bin/”下，实际路径为“/usr/local/Ascend/driver/tools”。
- msnpureport工具是NPU的设备导出工具，在驱动安装完成后，可以使用该工具导出Device侧产生的系统类日志和文件，查询和设置Device侧的维测信息，便于用户进行后续的日志分析和问题定位等工作。

用户在使用npu-smi工具、DCMI接口和hccn_tool工具时，对于不同产品的不同命令或接口，在不同的部署场景下支持情况亦不相同，详细情况请参见相关命令或接口的“不同部署场景下的支持情况”表，其对应部署场景分类定义及说明如表1所示。

- 如果部分部署场景在本文档的相关命令或接口描述中未提及，则表明该产品不涉及此场景，当前未规划。
- 本文档中“不同部署场景下的支持情况”表中的Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。

**表1 部署场景分类定义及说明**

| 部署场景分类 | 子场景分类 | 子场景说明 |
| --- | --- | --- |
| 物理机场景a | 物理机场景（裸机） | NPU设备直接在物理机（裸机）上使用。 |
| 物理机场景a | 物理机+普通容器场景 | 将物理机的NPU设备映射进普通容器中使用。 |
| 物理机场景a | 物理机+特权容器场景 | 将物理机的NPU设备映射进特权容器中使用。 |
| 虚拟机场景b | 直通虚拟机场景 | 将单个物理NPU设备的资源全部分配给虚拟机使用，该虚拟机独占单个NPU资源。主要涉及整机全部NPU设备直通（整卡直通）、部分NPU设备直通（部分卡直通）、单个NPU设备直通（单卡直通）等不同使用场景。 |
| 虚拟机场景b | 直通虚拟机+普通容器场景 | 将单个物理NPU设备的资源全部分配给虚拟机，然后将NPU设备资源映射进该虚拟机创建的普通容器中使用。 |
| 虚拟机场景b | 直通虚拟机+特权容器场景 | 将单个物理NPU设备的资源全部分配给虚拟机，然后将NPU设备资源映射进该虚拟机创建的特权容器中使用。 |
| 昇腾虚拟化实例c（全称Ascend Virtual Instance，简称为AVI） | 物理机+容器AVI场景 | 在物理机上通过npu\-smi工具或DCMI API接口对NPU硬件资源根据用户指定的需求划分出vNPU，将创建的vNPU挂载到容器中使用。 |
| 昇腾虚拟化实例c（全称Ascend Virtual Instance，简称为AVI） | 物理机+虚拟机AVI场景 | 在物理机上通过npu\-smi工具或DCMI API接口对NPU硬件资源根据用户指定的需求划分出vNPU，将创建的vNPU分配给虚拟机使用。单个vNPU只能给单个虚拟机使用，但是单个虚拟机可以挂载多个vNPU。 |
| 昇腾虚拟化实例c（全称Ascend Virtual Instance，简称为AVI） | 虚拟机+容器AVI场景 | 在物理机上通过npu\-smi或者DCMI API接口对NPU硬件资源根据用户指定的需求划分出vNPU，通过虚拟机挂载指定的vNPU资源，然后在虚拟机内部进一步将创建的vNPU挂载到容器中使用。 |
| 昇腾虚拟化实例c（全称Ascend Virtual Instance，简称为AVI） | 直通虚拟机+容器AVI场景 | 将单个物理NPU设备的资源全部分配给虚拟机后，先在虚拟机上通过npu\-smi或者DCMI API接口对NPU资源根据用户指定的需求划分出vNPU，再映射到容器中使用。 |
| a：指在物理机环境中操作NPU资源的场景，包括物理机和物理机+容器。 b：指在虚拟机环境中操作NPU资源的场景，包括直通虚拟机和直通虚拟机+容器。 c：指通过资源虚拟化技术将1个NPU切分成若干个vNPU（虚拟NPU）实例挂载到虚拟机或容器中使用，使得1个NPU同时支持多个计算调度任务。AVI通过算力资源切分的方式，实现了资源虚拟化复用并保证了资源的安全隔离，显著降低了用户使用NPU算力的门槛和成本，并且支持多租户按需进行资源申请或回收管理。 | a：指在物理机环境中操作NPU资源的场景，包括物理机和物理机+容器。 b：指在虚拟机环境中操作NPU资源的场景，包括直通虚拟机和直通虚拟机+容器。 c：指通过资源虚拟化技术将1个NPU切分成若干个vNPU（虚拟NPU）实例挂载到虚拟机或容器中使用，使得1个NPU同时支持多个计算调度任务。AVI通过算力资源切分的方式，实现了资源虚拟化复用并保证了资源的安全隔离，显著降低了用户使用NPU算力的门槛和成本，并且支持多租户按需进行资源申请或回收管理。 | a：指在物理机环境中操作NPU资源的场景，包括物理机和物理机+容器。 b：指在虚拟机环境中操作NPU资源的场景，包括直通虚拟机和直通虚拟机+容器。 c：指通过资源虚拟化技术将1个NPU切分成若干个vNPU（虚拟NPU）实例挂载到虚拟机或容器中使用，使得1个NPU同时支持多个计算调度任务。AVI通过算力资源切分的方式，实现了资源虚拟化复用并保证了资源的安全隔离，显著降低了用户使用NPU算力的门槛和成本，并且支持多租户按需进行资源申请或回收管理。 |

---

## hccn_tool工具使用导读

- 使用本工具前需要已完成驱动安装，驱动安装过程中会默认安装hccn_tool工具。待安装完成后，hccn_tool放置在软链接“/usr/bin/”下，实际路径为“/usr/local/Ascend/driver/tools”。
- Host操作系统启动完成后NPU驱动的加载时间上限为150秒，建议用户在Host操作系统启动完成后等待180秒再执行hccn_tool网络配置相关命令。
- 若需在容器中使用hccn_tool工具，需将宿主机hccn_tool工具“/usr/bin/hccn_tool”挂载到容器中，具体操作可参考对应版本的《Atlas A3 中心推理和训练硬件 26.1.x NPU驱动和固件安装指南》的“容器内安装与卸载 > 安装场景 > 宿主机目录挂载到容器(https://support.huawei.com/enterprise/zh/doc/EDOC1100591783/25832de7)”章节内容。
- 本文档中hccn_tool接口命令中的参数i取值均对应实际设备的Phy-ID（即NPU模组的AI芯片物理Die ID，简称芯片物理ID），该字段可使用npu-smi info命令查询获取，详见《Atlas A3 中心推理和训练硬件 26.1.x npu-smi 命令参考》中的“查询基本信息(https://support.huawei.com/enterprise/zh/doc/EDOC1100591789/4541a18f)”章节，如  图1
所示。
  图1 通过npu-smi info命令查询Phy-ID

- hccn_tool工具不支持多线程并发操作。
- hccn_tool工具无昇腾虚拟化实例场景。
- 铜缆不支持NPU RoCE端口间对接环回，需和外部交换机连接。
- 光模块、铜缆、AOC线缆拔插时间间隔需不低于2秒。
- NPU启动后初次使用hccn_tool配置命令前，建议使用  查询配置恢复状态
（hccn_tool [-i %d] -cfg status）命令查询状态是否为“SUCCESS”，待状态为“SUCCESS”后再执行hccn_tool配置命令。
- 执行hccn_tool命令触发网口状态由“UP”变为“DOWN”，iBMC网管会上报网口闪断相关告警，网口状态恢复为“UP”后告警消除，属于正常现象。
- 对于IPv6命令：Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持，Atlas 9000 A3 SuperPoD 集群算力系统不支持。

---

## 获取hccn_tool帮助提示信息

##### 命令格式

hccn_tool -h

##### 功能说明

获取hccn_tool可用的命令帮助和提示信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-h | 获取帮助信息。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -h

```
hccn_tool -i devid -ip
[-inet6]             : use IPv6, when not specified default is IPv4
[-s]                 : set ip cfg
address %s       : set IPv4 ip address, such as x.x.x.x
netmask %s       : set IPv4 ip netmask, such as x.x.x.x
ipv6_address  %s : set IPv6 ip address, such as x:x:x:x:x:x:x:x
prefix_length %d : set prefix length of IPv6 address, [0
~
128]
[-g]                 : get ip address and netmask/prefix_length
...
```

##### 输出说明

无。

---

## 获取IP地址和子网掩码

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -ip -g

- IPv6命令如下：
  hccn_tool [-i %d] -ip -inet6 -g

##### 功能说明

获取IP地址、子网掩码。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-ip | 指定IP属性。 |
| \-inet6（可选） | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-g | 获取属性。 |

##### 使用指南

Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持IPv6命令。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例：
  hccn_tool -i 0 -ip -g

  获取芯片0的IP地址和子网掩码。

```
ipaddr:172.16.2.10
netmask:255.255.255.0
```

- IPv6使用示例：
  hccn_tool -i 0 -ip -inet6 -g

  获取芯片0的IP地址和IP地址的前缀长度。

```
ipv6_address:20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34
prefix_length:64
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| ipaddr | IPv4地址。 |
| netmask | IPv4子网掩码。 |
| ipv6\_address | IPv6地址。 |
| prefix\_length | IPv6地址的前缀长度。 |

---

## 获取RoCE网卡默认网关

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -gateway -g

- IPv6命令如下：
  hccn_tool [-i %d] -gateway -inet6 -g

##### 功能说明

获取RoCE网卡的默认网关。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-gateway | 指定网关属性。 |
| \-inet6（可选） | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-g | 获取属性。 |

##### 使用指南

Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持IPv6命令。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例：
  hccn_tool -i 0 -gateway -g

  获取芯片0的网关。

```
default gateway:172.16.2.1, Iface:eth0
```

- IPv6使用示例：
  hccn_tool -i 0 -gateway -inet6 -g

  获取芯片0的网关。

```
gateway:20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxff
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| default gateway | 网关IPv4地址。 |
| Iface | 目标网口。 |
| gateway | 网关IPv6地址。 |

---

## 查询网络检测对象IP

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -netdetect -g

- IPv6命令如下：
  hccn_tool [-i %d] -netdetect -inet6 -g

##### 功能说明

查询网络检测对象IP。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-netdetect | 指定网络检测对象IP属性。 |
| \-inet6（可选） | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-g | 获取属性。 |

##### 使用指南

Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持IPv6命令。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例：
  hccn_tool -i 0 -netdetect -g

  获取芯片0的网络检测对象IP。

```
netdetect address: 172.16.2.11
```

- IPv6使用示例：
  hccn_tool -i 0 -netdetect -inet6 -g

  查询芯片0的网络检测对象IP。

```
netdetect address: 20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| netdetect address | 网络检测对象IP地址。 |

---

## 查询RoCE网卡MAC地址接口

##### 命令格式

hccn_tool [-i %d] -mac -g

##### 功能说明

查询RoCE网卡的MAC地址信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-mac | 指定MAC属性。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -mac -g

获取芯片0的MAC地址。

```
mac addr: xx:xx:xx:xx:xx:xx
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| mac addr | MAC地址。 |

---

## 查询LLDP接口

##### 命令格式

hccn_tool [-i %d] -lldp -g

##### 功能说明

查询对端LLDP信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-lldp | 指定LLDP属性。 |
| \-g | 获取属性。 |

##### 使用指南

- 当网口link状态为down时，不支持查询。
- 可查询服务器网口对应的网线另一端的信息，如查询对应交换机口的ID信息。
- 部分邻居信息修改需网口down或up生效，如修改MAC信息等。
- LLDP支持最大帧长度为网卡的MTU值，超出帧长度的TLV将被废弃；LLDP报文最大帧长度1500，获取LLDP信息时建议设置MTU值大于1500。
- 该命令会因  设置DSCP与TC的映射关系
与  配置网口队列优先级与TC的映射
命令配置的TC值大小差异而存在查询异常，此时用户可执行  设置DSCP与TC的映射关系
（hccn_tool [-i %d] -dscp_to_tc -s [dscp %u] [tc %u]）命令设置TC值（要求小于或等于  配置网口队列优先级与TC的映射
hccn_tool [-i %d] -prio_tc -s [map %s]命令所配置的参数map最大值）排除异常。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -lldp -g

获取芯片0的对端LLDP信息。

```
Chassis ID TLV
MAC: e0:01:a6:ba:55:a1
Port ID TLV
Ifname: 400GE1/1/28:1
Time to Live TLV
120
System Name TLV
Switch
System Description TLV
Versatile Routing Platform Software
VRP (R) software, Version 8.211 (DX511 V200R021C10SPC600)
Huarong DX511
System Capabilities TLV
System capabilities:  Bridge, Router
Enabled capabilities: Bridge, Router
Management Address TLV
IPv4: 90.91.15.29
Ifindex: 4
Port VLAN ID TLV
PVID: 1
Port and Protocol VLAN ID TLV
PVID: 0, not supported, not enabled
VLAN Name TLV
VID 1: Name VLAN1
MAC/PHY Configuration Status TLV
Auto-negotiation not supported and not enabled
PMD auto-negotiation capabilities: 0x0000
MAU type: Unknown [0x0000]
Link Aggregation TLV
Aggregation capable
Currently not aggregated
Aggregated Port ID: 0
Maximum Frame Size TLV
9216
End of LLDPDU TLV
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Chassis ID TLV | 标识发送设备的MAC地址。 |
| MAC | MAC地址。 |
| Port ID TLV | 标识LLDPDU发送端的接口。 |
| Ifname | 接口名称。 |
| Time to Live TLV | 标识本设备信息在邻居节点上的存活时间。 |
| System Name TLV | 标识设备的名称。 |
| System Description TLV | 标识系统描述信息。 |
| System Capabilities TLV | 标识系统的主要功能以及有哪些主要功能被启用。 |
| System capabilities | 系统的主要功能。 |
| Enabled capabilities | 系统启用的功能。 |
| Management Address TLV | 标识管理地址。 |
| IPv4 | IPv4地址。 |
| Ifindex | 接口索引号。 |
| Port VLAN ID TLV | 用于传递端口所属的虚拟局域网ID信息。 |
| PVID | 端口所属的虚拟局域网ID。 |
| VLAN Name TLV | 标识该设备接口所在的虚拟局域网名称 |
| MAC/PHY Configuration Status TLV | 链路上的媒体访问控制和物理层配置状态信息。 |
| PMD auto\-negotiation capabilities | 描述物理媒介侦听器的自动协商能力。 |
| MAU type | 介质访问单元的类型。 |
| Link Aggregation TLV | 标识接口是否支持链路聚合以及是否已启用链路聚合。 |
| Aggregated Port ID | 聚合端口标识符。 |
| Maximum Frame Size TLV | 标识接口支持的最大帧长度，取接口的最大传输单元MTU。 |
| End of LLDPDU TLV | 标识LLDPDU结束。 |
| TLV：TLV是组成LLDPDU（LLDP Data Unit）的最小单元，表示一个对象的类型、长度和信息。每个TLV代表设备的一种信息，例如设备ID、接口ID、管理地址等都各自对应Chassis ID TLV、Port ID TLV、Management Address TLV等固定的TLV。LLDPDU：LLDP数据单元，LLDP信息交换的主体。 | TLV：TLV是组成LLDPDU（LLDP Data Unit）的最小单元，表示一个对象的类型、长度和信息。每个TLV代表设备的一种信息，例如设备ID、接口ID、管理地址等都各自对应Chassis ID TLV、Port ID TLV、Management Address TLV等固定的TLV。LLDPDU：LLDP数据单元，LLDP信息交换的主体。 |

---

## 查询配置恢复状态

##### 命令格式

hccn_tool [-i %d] -cfg status

##### 功能说明

查询配置恢复的状态。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-cfg | 指定cfg属性。 |
| status | 查询配置恢复状态。 |

##### 使用指南

- 网络支持持久化配置，这些配置会在驱动加载时自动应用。用户在部署网络业务前，可通过该命令查询配置的恢复状态，确认配置是否正确完成。若配置未完成，业务运行可能会失败。
- 执行命令后若提示“Recovery failed. Check '/var/log/hccn_tool/hccn_config.log' for details.”，表示配置恢复失败，请根据提示的路径查看hccn_config.log日志文件。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -cfg status

获取芯片0的配置恢复状态。

```
config status: SUCCESS
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| config status | 恢复状态。有如下几种恢复状态： NONE：未启动recovery。 START：启动recovery但recovery未完成。 FAIL：recovery失败。 SUCCESS：recovery成功。 |

---

## 查询网口link状态

##### 命令格式

hccn_tool [-i %d] -link -g

##### 功能说明

获取网口link状态。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-link | 指定link属性。 |
| \-g | 获取属性。 |

##### 使用指南

网口正常初始化时，若对端交换机故障隔离功能参数配置过小，会使对端交换机对应端口触发故障隔离，导致NPU侧网口down，如需恢复网口状态为up，需重启交换机侧对应连接的网口。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -link -g

获取芯片0的link状态。

```
link status: DOWN
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| link status | 连接状态。有“UP”、“DOWN”两种状态。 |

---

## 查看网口实时带宽收发速率

##### 命令格式

hccn_tool [-i %d] -bandwidth -g [time %d]

##### 功能说明

获取网口实时带宽收发速率，单位：MB/sec。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-bandwidth | 指定bandwidth属性。 |
| \-g | 获取属性。 |
| time | 指定测量具体时间段内的带宽收发速率，取值范围：100~10000，单位：ms。未指定time时，默认查询1000ms（1s）内的带宽值。Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |

##### 使用指南

命令查询出来的结果是指定时间段内的实时带宽收发速率，若网口流量没有达到最大值，查询出的bandwidth会比理论值小。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -bandwidth -g time 10000

获取芯片0的网口实时带宽收发速率。

```
Bandwidth TX:   213.28 MB/sec
Bandwidth RX: 11405.93 MB/sec
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Bandwidth TX | 带宽发送速率。 |
| Bandwidth RX | 带宽接收速率。 |

---

## 查询网口速率

##### 命令格式

hccn_tool [-i %d] -speed -g

##### 功能说明

获取网口速率。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-speed | 指定speed属性。 |
| \-g | 获取属性。 |

##### 使用指南

若使用查询网口link状态命令查询到的网口状态为“DOWN”，使用该命令查询网口速率会返回“Speed: Unknown！”提示信息。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -speed -g

获取芯片0的网口速率。

```
Speed:100000 Mb/s
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Speed | 网口速率。默认速率为200000Mb/s。 |

---

## 查询双工模式

##### 命令格式

hccn_tool [-i %d] -duplex -g

##### 功能说明

获取网口双工模式。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-duplex | 指定duplex属性。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -duplex -g

获取芯片0的双工模式。

```
Duplex: Full
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Duplex | 双工模式。Full和Half模式，默认双工模式为Full。 |

---

## 获取RoCE网卡MTU

##### 命令格式

hccn_tool [-i %d] -mtu -g

##### 功能说明

获取RoCE网卡MTU。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-mtu | 指定MTU属性。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -mtu -g

获取芯片0的MTU。

```
mtu:4096
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| mtu | 最大传输单元。 |

---

## 获取网络健康状态

##### 命令格式

hccn_tool [-i %d] -net_health -g

##### 功能说明

本功能支持用户执行命令获取网络健康状态（本端与所配置的检测IP之间的连通状态），用户可指定上报的状态信息名称。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-net\_health | 指定网络健康状态属性。 |
| \-g | 获取属性。 |

##### 使用指南

- 使用本功能前，请先参见  配置网络检测对象IP
配置对象IP地址。
- 对于超节点组网场景的产品（参考  如何区分产品超节点组网场景和非超节点组网场景
），子网IP 192.x.x.x用于板内vNIC网络通信使用，不支持配置；对于非超节点组网场景的产品，子网IP 192.168.0.x~192.168.7.x用于板内vNIC网络通信使用，不支持配置。若使用  配置网络检测对象IP
命令配置这些IP后，获取网络健康状态时，net health status会回显为“Receive timeout”。
- 该命令会因  设置DSCP与TC的映射关系
与  配置网口队列优先级与TC的映射
命令配置的TC值大小差异而存在查询异常，此时用户可执行  设置DSCP与TC的映射关系
（hccn_tool [-i %d] -dscp_to_tc -s [dscp %u] [tc %u]）命令设置TC值（要求小于或等于  配置网口队列优先级与TC的映射
hccn_tool [-i %d] -prio_tc -s [map %s]命令所配置的参数map最大值）排除异常。
- 该命令仅返回最近一次配置的IPv4或IPv6网络检测对象IP的健康状态。如需获取IPv4与IPv6共存网络的双栈健康状态，请参考  查询双栈健康状态
。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -net_health -g

获取芯片0的网络健康状态。

```
net health status: Init
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| net health status | 网络健康状态。 状态信息如下： Success：成功 Socket fail：网络连接失败 Receive timeout：接收超时 Unreachable：目标不可达 Time exceeded：超时 Fault：故障 Init：初始化 Thread error：线程错误 Detect ip set：检测IP配置 Unknown：其它未知 |

---

## 查询双栈健康状态

##### 命令格式

hccn_tool [-i %d] -net_health -g all

##### 功能说明

本功能支持用户执行命令获取IPv4与IPv6共存网络健康状态（本端与所配置的检测IP之间的连通状态）。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-net\_health | 指定网络健康状态属性。 |
| \-g | 获取属性。 |
| all | 启用ipv4与ipv6共存健康状态查询 |

##### 使用指南

- 使用本功能前，请先参见  配置网络检测对象IP
配置对象IP地址。
- 对于超节点组网场景的产品（参考  如何区分产品超节点组网场景和非超节点组网场景
），子网IP 192.x.x.x用于板内vNIC网络通信使用，不支持配置；对于非超节点组网场景的产品，子网IP 192.168.0.x~192.168.7.x用于板内vNIC网络通信使用，不支持配置。若使用  配置网络检测对象IP
命令配置这些IP后，获取网络健康状态时，net health status会回显为“Receive timeout”。
- 该命令会因  设置DSCP与TC的映射关系
与  配置网口队列优先级与TC的映射
命令配置的TC值大小差异而存在查询异常，此时用户可执行  设置DSCP与TC的映射关系
（hccn_tool [-i %d] -dscp_to_tc -s [dscp %u] [tc %u]）命令设置TC值（要求小于或等于  配置网口队列优先级与TC的映射
hccn_tool [-i %d] -prio_tc -s [map %s]命令所配置的参数map最大值）排除异常。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -net_health -g all

获取芯片0的网络健康状态。

```
IPv4 net health status: Detect ip set
IPv6 net health status: Fault
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| net health status | 网络健康状态。 状态信息如下： Success：成功 Socket fail：网络连接失败 Receive timeout：接收超时 Unreachable：目标不可达 Time exceeded：超时 Fault：故障 Init：初始化 Thread error：线程错误 Detect ip set：检测IP配置 Unknown：其它未知 |

---

## 获取指定设备到目的地址的ping结果

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -ping -g [address %s] [pkt %d]

- IPv6命令如下：
  hccn_tool [-i %d] -ping -inet6 -g [ipv6_address %s] [pkt %d]

##### 功能说明

获取指定设备到目的地址的ping结果。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-ping | 指定ping功能。 |
| \-g | 获取属性。 |
| address | 指定ping的目的IPv4地址。 |
| \-inet6 | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| ipv6\_address | 指定ping的目的IPv6地址。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| pkt | 可选参数。指定ping的数据包的数据大小，取值范围：0~65507，默认值为4096。 |

##### 使用指南

- device侧支持的并发ping操作（-ping命令和-hccs_ping命令）不大于8个。
- 目的地址需要开启ping功能才能准确获取其网络状态信息。
- 如果ping发送的IP包大小大于MTU大小，则ping失败。IP包大小 = ping的数据包大小（pkt大小）+ IP包报文头部（IPv4场景时为20Byte，IPv6场景时为40Byte）+ ICMP包报文头部（8Byte）。
- Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持IPv6命令。
- Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品不支持获取同一个NPU两个chip间的ping结果。
- 该命令会因  设置DSCP与TC的映射关系
与  配置网口队列优先级与TC的映射
命令配置的TC值大小差异而存在查询异常，此时用户可执行  设置DSCP与TC的映射关系
（hccn_tool [-i %d] -dscp_to_tc -s [dscp %u] [tc %u]）命令设置TC值（要求小于或等于  配置网口队列优先级与TC的映射
hccn_tool [-i %d] -prio_tc -s [map %s]命令所配置的参数map最大值）排除异常。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例：
  hccn_tool -i 0 -ping -g address 172.16.2.1 pkt 128

  获取芯片0到目的地址的ping结果。

```
device 0 PING 172.16.2.1
recv seq=0,time=0.006000ms
recv seq=1,time=0.001000ms
recv seq=2,time=0.001000ms
3 packets transmitted, 3 received, 0.00% packet loss
```

- IPv6使用示例：
  命令中的20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34需替换为实际的IPv6地址。

  hccn_tool -i 0 -ping -inet6 -g ipv6_address 20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34 pkt 128

  获取芯片0到目的地址的ping结果。

```
device 0 PING6 20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34
recv seq=0,time=0.005000ms
recv seq=1,time=0.001000ms
recv seq=2,time=0.001000ms
3 packets transmitted, 3 received, 0.00% packet loss
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| recv seq | 接收的序列号。 |
| time | 发送和接收的间隔时间。 |

---

## 获取超节点下指定设备到目的设备的ping结果

##### 命令格式

hccn_tool [-i %d] -hccs_ping -g [address/sdid %s ] [pkt %d] [cnt %d] [interval %d] [timeout %d]

##### 功能说明

获取超节点下，指定设备到目的设备的ping结果。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-hccs\_ping | 指定HCCS Ping功能。 |
| \-g | 获取属性。 |
| address | 指定ping的IP目的地址。 IP地址格式：[192].[Server ID].[2 + Chip ID].[199 \- Phy ID]（其中Chip ID，Phy ID可使用npu\-smi info命令获取。） 可直接通过获取vnic IP及Link状态命令查询该IP地址。 |
| sdid | 指定ping设备的sdid值。指定目的地址时，参数sdid和address二选一。 sdid数值格式共32位，依次为10位Server ID，4位NPU ID，2位Chip ID，16位Phy ID。其中NPU ID，Chip ID，Phy ID可使用npu\-smi info命令获取。 |
| pkt（可选） | ping的数据包的数据大小。取值范围：1792~3000，单位：Byte。 |
| cnt（可选） | 指定ping的数据包数量。取值范围：1~1000。默认值为3。 |
| interval（可选） | 指定ping的延迟发包间隔时间。取值范围：0~10，单位：ms。默认值为0，表示收到应答后立即发送。 |
| timeout（可选） | ping的每包超时等待时间。取值范围：1~20000，单位：ms。配置不生效。 |

##### 使用指南

- 指定设备与目的设备的NPU驱动版本号需保持一致。
- 目的地址需要开启ping功能才能准确获取其网络状态信息。
- 同一device不允许并发操作，若执行并发操作，会提示“The device is occupied. Please try again later.”。
- 受链路质量影响，执行该命令后，最大等待60秒返回结果。
- pkt校验方法：
  其中报文头大小为1024Byte，后续1025Byte~pkt字段进行正确性校验，每1024Byte的字段类型分布为：0xFF（256Byte）、0x00（256Byte）、0xAA（256Byte）、0x55（256Byte）。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -hccs_ping -g address 192.x.x.x pkt 1792

获取芯片0到目的地址的ping结果。

```
device 0 PING 192.x.x.x
This pkt ping success!
recv seq 0, time = 49.140us, L1 plane check result = 0x8
This pkt ping success!
recv seq 1, time = 3.940us, L1 plane check result = 0x80
This pkt ping success!
recv seq 2, time = 3.580us, L1 plane check result = 0x88
3 packets transmitted, 3 received, 0.00% packets loss
max time 49.140us
min time 3.580us
average time 18.886us
TP95 time 49.140us
Cmd executed successfully!
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| recv seq | 接收的序列号。 |
| time | 发送和接收的间隔时间。 |
| L1 plane check result | L1平面检查结果。回显中的0x8、0x80、0x88具体说明如下。 0x8，即1000，代表第3个L1平面接收数据存在问题。 0x80，即1000 0000，代表第7个L1平面接收数据存在问题。 0x88，即1000 1000，代表第3、7个L1平面接收数据存在问题。 |
| max time | 接收回复报文中最大时延。 |
| min time | 接收回复报文中最小时延。 |
| average time | 接收回复报文中平均时延。 |
| TP95 time | 接收回复报文中95分位数时延。 |

---

## 获取DSCP与TC的映射关系

##### 命令格式

hccn_tool [-i %d] -dscp_to_tc -g [dscp %u]

##### 功能说明

获取DSCP与TC的映射关系。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-dscp\_to\_tc | 指定DSCP与TC的映射属性。 |
| \-g | 获取属性。 |
| dscp | DSCP值。取值范围：0~63。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -dscp_to_tc -g

获取芯片0所有对应关系。

```
dscp      tc
0       3
1       0
...
62       0
63       0
```

hccn_tool -i 0 -dscp_to_tc -g dscp 0

获取芯片0指定DSCP的对应关系。

```
dscp      tc
0       3
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| dscp | 标记网络流量的服务等级。 |
| tc | 用于网络流量管理和质量服务的工具，允许网络管理员对网络接口上的数据包进行精细的控制。 |

---

## 获取网口队列优先级与TC的映射

##### 命令格式

hccn_tool [-i %d] -prio_tc -g

##### 功能说明

获取网口队列优先级与TC的映射。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-prio\_tc | 指定网口队列优先级与TC的映射。 |
| \-g | 获取属性。 |

##### 使用指南

当网口link状态为down时（如配置网口队列优先级与TC的映射命令配置未生效等），不支持查询。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -prio_tc -g

获取芯片0的网口队列优先级与TC的映射。

```
Priority mapping:
priority   0 1 2 3 4 5 6 7
TC         3 3 3 2 2 1 0 3
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Priority mapping | 优先级映射。 |
| priority | 队列优先级。 |
| TC | 用于网络流量管理和质量服务的工具，允许网络管理员对网络接口上的数据包进行精细的控制。 |

---

## 获取PFC优先级队列的启用状态

##### 命令格式

hccn_tool [-i %d] -pfc -g

##### 功能说明

获取PFC优先级队列启用状态。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-pfc | 指定PFC优先级启用状态。 |
| \-g | 获取属性。 |

##### 使用指南

当网口link状态为down时（如配置启用PFC优先级队列命令配置未生效等），不支持查询。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -pfc -g

获取芯片0的PFC优先级队列状态信息。

```
priority   0 1 2 3 4 5 6 7
enabled    0 0 0 0 1 0 0 0
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| priority | 优先级队列。 |
| enabled | 启用情况。取值0、1。 |

---

## 获取网卡TC Buffer和PFC水线

##### 命令格式

hccn_tool [-i %d] -tc_cfg -g

##### 功能说明

获取网卡TC Buffer和PFC水线。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tc\_cfg | 指定TC的配置。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -tc_cfg -g

获取芯片0的TC Buffer和PFC水线。

```
TC configuration:
TC id          0 1 2 3 4 5 6 7
Buffer         816512 81792 81792 816384 0 0 0 0
Up waterline   774528 45952 45952 780672 0 0 0 0
Low waterline  768384 39808 39808 774528 0 0 0 0
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| TC configuration | TC配置信息。 |
| TC id | TC号。 |
| Buffer | 传输控制缓冲区。 |
| Up waterline | 上行流量水线。 |
| Low waterline | 下行流量水线。 |

---

## 获取网卡当前已记录的最大的TC Buffer

##### 命令格式

hccn_tool [-i %d] -cur_tc_buf -g [tc %d]

##### 功能说明

获取网卡当前已记录的最大的TC Buffer，该命令调用后会做值清除操作。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-cur\_tc\_buf | 指定当前已记录的TC Buffer大小。 |
| \-g | 获取属性。 |
| tc | 指定要获取的TC。取值范围：0~7。 当前未启用tc 4~7，不支持获取tc 4~7的当前已记录的最大的TC Buffer。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -cur_tc_buf -g tc 0

获取芯片0网卡当前已记录的最大的TC Buffer。

```
Current TC used buffer:    256
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Current TC used buffer | 当前已记录的最大已使用过的缓冲区大小。 |

---

## 获取免费ARP报文配置信息

##### 命令格式

hccn_tool [-i %d] -send_arp -g

##### 功能说明

获取免费ARP报文配置信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-send\_arp | 指定send\_arp属性。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -send_arp -g

获取芯片0的ARP报文配置信息。

```
The setting of the gratuitous arp:
current enable status: disable
gratuitous arp period: 120
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| The setting of the gratuitous arp | 免费ARP报文设置。 |
| current enable status | 当前启用状态。 |
| gratuitous arp period | 发送免费ARP应答的时间间隔。 |

---

## 获取邻接表

##### 命令格式

hccn_tool [-i %d] -neigh -inet6 -g

##### 功能说明

获取邻接表表项。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-neigh | 指定邻接表属性。 |
| \-inet6 | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-g | 获取属性。 |

##### 使用指南

刚配置完IP后，缓存机制可能导致查询到的部分neigh表项为FAILED。一分钟后有网络活动（例如ping）时，可恢复正常。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -neigh -inet6 -g

获取芯片0的邻接表表项。

```
neigh table:
xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx dev eth0 lladdr e8:a6:60:de:f2:ff PERMANENT
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| neigh table | 邻接表。 |

---

## 获取ARP表项

##### 命令格式

hccn_tool [-i %d] -arp -g

##### 功能说明

获取ARP表项。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-arp | 指定ARP属性。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -arp -g

获取芯片0的ARP表项。

```
arp table:
(x.x.x.x) at 52:12:36:26:82:66 [ether]  on eth1
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| arp table | ARP表项。 |

---

## 获取路由表

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -route -g

- IPv6命令如下：
  hccn_tool [-i %d] -route -inet6 -g

##### 功能说明

获取路由表。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-route | 指定路由表属性。 |
| \-inet6（可选） | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-g | 获取属性。 |

##### 使用指南

- Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持IPv6命令。
- IPv6指令中路由表项查询结果为全表。由于  添加路由表项
和  删除路由表项
指令操作的是main表（主路由表）table 254，建议使用  获取IP route表项
命令查询路由信息。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例：
  hccn_tool -i 0 -route -g

  获取芯片0的路由表。

```
Routing table:
Destination     Gateway         Genmask         Flags Metric Ref    Use Iface
127.0.0.1       *               255.255.255.255 UH    0      0        0 lo
172.16.2.0     *               255.255.255.0   U     0      0        0 end1v0
172.16.3.0     *               255.255.255.0   U     0      0        0 end1v0
172.16.4.0    *               255.255.255.0   U     0      0        0 eth0
```

- IPv6使用示例：
  hccn_tool -i 0 -route -inet6 -g

  获取芯片0的路由表。

```
Routing table:
Destination                                 Next Hop                                Flags Metric Ref    Use Iface
20xx:xxxx:xxxx::xxxx:xxxx:xxxx/64            ::                                      U     256    1        0 eth2
fexx:xxxx::/64                             20xx:xxxx:xxxx::xxxx:xxxx:xx35            UG    1024   1        0 eth2
20xx:xxxx:xxxx::xxxx:xxxx:xx34/128           ::                                      Un    0      2        0 eth2
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Routing table | 路由表。 |
| Destination | 目的网段。 |
| Next Hop | IPv6协议的本端网关IP。 |
| Flags | 状态标志。 |
| Metric | 到达目的地址路径的度量值。 |
| Ref | 引用计数。 |
| Use | 使用计数。 |
| Iface | 接口。 |
| Gateway | IPv4协议的本端网关IP。 |
| Genmask | 目的网段子网掩码。 |

---

## 获取PCI设备信息

##### 命令格式

hccn_tool [-i %d] -pci -g

##### 功能说明

获取PCI设备信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-pci | 指定PCI设备属性。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -pci -g

获取芯片0的PCI设备信息。

```
pci:
7b:00.0 Class 0880: 19e5:a122
76:00.0 Class 1000: 19e5:a255
...
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| pci | PCI设备信息。 |

---

## 获取QPC信息

##### 命令格式

hccn_tool [-i %d] -context -g [qpc %d]

##### 功能说明

获取QPC信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-context | 指定RoCE context属性。 |
| \-g | 获取属性。 |
| qpc | context的索引编号。 |

##### 使用指南

在业务未部署的场景下，默认不会创建QP资源，执行该命令查询会返回失败。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -context -g qpc 0

该命令的详细回显信息请联系华为技术支持工程师获取。

---

## 获取AEQC信息

##### 命令格式

hccn_tool [-i %d] -context -g [aeqc %d]

##### 功能说明

获取AEQC信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-context | 指定RoCE context属性。 |
| \-g | 获取属性。 |
| aeqc | context的索引编号。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -context -g aeqc 0

该命令的详细回显信息请联系华为技术支持工程师获取。

---

## 获取CEQC信息

##### 命令格式

hccn_tool [-i %d] -context -g [ceqc %d]

##### 功能说明

获取CEQC信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-context | 指定RoCE context属性。 |
| \-g | 获取属性。 |
| ceqc | context的索引编号。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -context -g ceqc 0

该命令的详细回显信息请联系华为技术支持工程师获取。

---

## 获取CQC信息

##### 命令格式

hccn_tool [-i %d] -context -g [cqc %d]

##### 功能说明

获取CQC信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-context | 指定RoCE context属性。 |
| \-g | 获取属性。 |
| cqc | context的索引编号。 |

##### 使用指南

在业务未部署或业务停止运行时，执行该命令查询会返回失败。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -context -g cqc 0

该命令的详细回显信息请联系华为技术支持工程师获取。

---

## 获取MPT信息

##### 命令格式

hccn_tool [-i %d] -context -g [mpt %d]

##### 功能说明

获取MPT信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-context | 指定RoCE context属性。 |
| \-g | 获取属性。 |
| mpt | key索引编号。 |

##### 使用指南

在业务未部署或业务停止运行时，执行该命令查询会返回失败。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -context -g mpt 0

该命令的详细回显信息请联系华为技术支持工程师获取。

---

## 获取光模块信息

##### 命令格式

hccn_tool [-i %d] -optical -g

##### 功能说明

获取光模块信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-optical | 指定光模块属性。 |
| \-g | 获取属性。 |

##### 使用指南

- 铜缆场景下不支持温度和功率。
- 该命令支持情况以实际光模块为准。
- 执行光模块复位命令后，光模块会进行初始化，初始化过程中不支持获取光模块信息。
- 当使用该命令查询到host侧和media侧的字段都为“not supported”时，存在该光模块不在兼容性列表中的情况，可使用  查询光模块SNR相关信息
命令查看host侧和media侧具体支持情况。host侧或media侧支持，且“Query switch ”为“disable”时，可使用  配置光模块SNR查询开关
命令打开光模块SNR查询开关，再使用获取光模块信息命令获取光模块SNR值。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -optical -g

获取芯片0的光模块信息。

```
optical info:
present              : present
temperature          : 48 C
high power enable reg: enabled
vendor name          : Hisense
vendor part number   : LMQ8611-PC+
vendor serial number : V8BD4H20277
vendor org unique id : 0xac 0x4a 0x0
xsfp identifier      : QSFP+ or later
xsfp wave length     : 850 nm
manufact date code   : 2023.4.29
Vcc                  : 3256.30 mV
Tx Power0            : 1.3549 mW
Rx Power0            : 1.4556 mW
Tx Power1            : 1.2557 mW
Rx Power1            : 1.4126 mW
Tx Power2            : 1.4015 mW
Rx Power2            : 1.4752 mW
Tx Power3            : 1.2601 mW
Rx Power3            : 1.3186 mW
Vcc High Thres       : 3465.00 mV
Vcc Low Thres        : 3135.00 mV
Temp High Thres      : 70 C
Temp Low Thres       : 0 C
TxPower High Thres   : 3.5481 mW
TxPower Low Thres    : 0.2818 mW
RxPower High Thres   : 3.5481 mW
RxPower Low Thres    : 0.1445 mW
Tx Bias0             : 7.9340 mA
Tx Bias1             : 7.9280 mA
Tx Bias2             : 7.9020 mA
Tx Bias3             : 7.9280 mA
Tx Los Flag          : 0x0
Rx Los Flag          : 0x0
Tx LoL Flag          : 0x0
Rx LoL Flag          : 0x0
Host SNR Lane0       : 25.6406 dB
Host SNR Lane1       : 25.6406 dB
Host SNR Lane2       : 25.6406 dB
Host SNR Lane3       : 25.6406 dB
Media SNR Lane0      : 25.6406 dB
Media SNR Lane1      : 25.6406 dB
Media SNR Lane2      : 25.6406 dB
Media SNR Lane3      : 25.6406 dB
Physical Code        : NA
vendor rev           : C0
Specification compliance: 0x80 0x00 0x00 0x00 0x00 0x00 0x00 0x00
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| optical info | 光模块信息。 |
| present | 光模块在位情况。 |
| temperature | 光模块温度。 |
| high power enable reg | 高功耗启用寄存器状态。 |
| vendor name | 制造商名称。 |
| vendor part number | 制造商设备编号。 |
| vendor serial number | 制造商序列号。 |
| vendor org unique id | 制造商组织唯一标识符。 |
| xsfp identifier | 光模块身份信息。 |
| xsfp wave length | 光模块波长。 |
| manufact date code | 制造日期代码。 |
| Vcc | 光模块电源电压。 |
| Tx Power | 光模块发送功率。 |
| Rx Power | 光模块接收功率。 |
| Vcc High Thres | 光模块电源电压警告上限。 |
| Vcc Low Thres | 光模块电源电压警告下限。 |
| Temp High Thres | 光模块温度警告上限。 |
| Temp Low Thres | 光模块温度警告下限。 |
| TxPower High Thres | 光模块发送功率警告上限。 |
| TxPower Low Thres | 光模块发送功率警告下限。 |
| RxPower High Thres | 光模块接收功率警告上限。 |
| RxPower Low Thres | 光模块接收功率警告下限。 |
| Tx Bias | 偏置电流。当光模块不在位或为铜缆时，该回显字段不显示。 |
| Tx Los Flag | 光模块发送端光功率丢失的标志位。当光模块不在位或为铜缆时，该回显字段不显示。 |
| Rx Los Flag | 光模块接收端光功率丢失的标志位。当光模块不在位或为铜缆时，该回显字段不显示。 |
| Tx LoL Flag | 光模块发送端信号失锁的标志位。当光模块不在位或为铜缆时，该回显字段不显示。 |
| Rx LoL Flag | 光模块接收端信号失锁的标志位。当光模块不在位或为铜缆时，该回显字段不显示。 |
| Host SNR Lane | host侧（电侧）信噪比。当光模块不在位或为铜缆时，该回显字段不显示。 |
| Media SNR Lane | media侧（光侧）信噪比。当光模块不在位或为铜缆时，该回显字段不显示。 |
| Physical Code | 回显字段有3种：UPC、APC、NA。 UPC：Ultra Physical Contact，超物理接触。 APC：Angled Physical Contact，斜面物理接触。 NA：非华为部件编码的光模块。 当光模块不在位或为铜缆时，该回显字段不显示。 |
| vendor rev | 设备供应商的修订版本信息。当光模块不在位或为铜缆时，该回显字段不显示。 |
| Specification compliance | 设备对各种规范的支持情况。当光模块不在位或为铜缆时，该回显字段不显示。 |

---

## 获取寄存器信息

##### 命令格式

hccn_tool [-i %d] -reg -g

##### 功能说明

获取寄存器信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-reg | 指定寄存器属性。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -reg -g

获取芯片0的寄存器信息。

```
eth reg info:
Offset          Values
------          ------
0x0000:         00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
0x0010:         00 00 00 00 00 00 00 00 00 00 c2 3f 00 00 00 00
0x0020:         fc ff ff ff ff 7f 80 07 00 00 00 00 00 00 00 00
0x0030:         00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
0x0040:         01 10 00 00 40 01 00 00 0c 00 00 00 01 00 00 00
0x0050:         00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
...
ROCEE reg info:
0x0000: 02000021 b0771129 00000006 0000005c 00000000 00000000 00000001 00000000
0x0008: 00000000 00000000 09c00000 00000000 0016a000 00000000 0001f00d 00000000
0x0010: 4000f01c 00000000 0000ccff 00000000 00000000 00000000 00000000 00000000
0x0018: 7fffffff 1fff0ff0 3ffff87f 3fffe01a 700ff0ff 00000000 00000000 00000f0f
0x0020: 00000000 07f80000 00000000 00000000 00010000 00000000 00000000 00000000
0x0028: 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000
...
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| eth reg info | 设备寄存器信息。 |
| Offset | 偏移量。 |
| Values | 数值。 |
| ROCEE reg info | RoCE寄存器信息。 |

---

## 获取Network寄存器值

##### 命令格式

hccn_tool [-i %d] -reg -a %x

##### 功能说明

获取Network寄存器的值。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-reg | 指定寄存器属性。 |
| \-a | 指定寄存器地址偏移。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -reg -a 0x10000000

获取芯片0的寄存器值。

```
addr: 0x10000000; value:0x2
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| addr | 寄存器地址。 |
| value | 寄存器值。 |

---

## 获取统计信息

##### 命令格式

hccn_tool [-i %d] -stat -g

##### 功能说明

获取统计信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-stat | 指定统计属性。 |
| \-g | 获取属性。 |

##### 使用指南

- roce_unexpected_ack_num、roce_out_of_order_num、roce_verification_err_num、roce_qp_status_err_num这四个报文数是通过软件统计的，可能会比实际异常报文数量少。
- 当执行  RoCE带宽时延测试
命令设置包大小（-s参数）较大，打流测试时长（-D参数）较小，打流结束时RoCE还在收发包，会导致收发方向存在包异常情况，执行当前的获取统计信息命令查看到回显中的“roce_rx_err_pkt_num”值为非0。
- 执行  Shut down网口
命令使网口link状态为down后，使用该命令查询nic_tx_all_pkg_num、nic_tx_all_oct_num、nic_rx_all_pkg_num和nic_rx_all_oct_num数据返回值会为0。此时可执行  Link up网口
命令使网口link状态为up后，恢复正常数据值的查询。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -stat -g

获取芯片0的统计信息。

```
packet statistics:
mac_tx_mac_pause_num:0
mac_rx_mac_pause_num:0
mac_tx_pfc_pkt_num:0
mac_tx_pfc_pri0_pkt_num:0
mac_tx_pfc_pri1_pkt_num:0
mac_tx_pfc_pri2_pkt_num:0
mac_tx_pfc_pri3_pkt_num:0
mac_tx_pfc_pri4_pkt_num:0
mac_tx_pfc_pri5_pkt_num:0
mac_tx_pfc_pri6_pkt_num:0
mac_tx_pfc_pri7_pkt_num:0
mac_rx_pfc_pkt_num:0
mac_rx_pfc_pri0_pkt_num:0
mac_rx_pfc_pri1_pkt_num:0
mac_rx_pfc_pri2_pkt_num:0
mac_rx_pfc_pri3_pkt_num:0
mac_rx_pfc_pri4_pkt_num:0
mac_rx_pfc_pri5_pkt_num:0
mac_rx_pfc_pri6_pkt_num:0
mac_rx_pfc_pri7_pkt_num:0
mac_tx_total_pkt_num:0
mac_tx_total_oct_num:0
mac_tx_bad_pkt_num:0
mac_tx_bad_oct_num:0
mac_rx_total_pkt_num:0
mac_rx_total_oct_num:0
mac_rx_bad_pkt_num:0
mac_rx_bad_oct_num:0
mac_rx_fcs_err_pkt_num:0
roce_rx_rc_pkt_num:0
roce_rx_all_pkt_num:0
roce_rx_err_pkt_num:0
roce_tx_rc_pkt_num:0
roce_tx_all_pkt_num:0
roce_tx_err_pkt_num:0
roce_cqe_num:0
roce_rx_cnp_pkt_num:0
roce_tx_cnp_pkt_num:0
roce_unexpected_ack_num:0
roce_out_of_order_num:0
roce_verification_err_num:0
roce_qp_status_err_num:0
roce_new_pkt_rty_num:0
roce_ecn_db_num:0
nic_tx_all_pkg_num:0
nic_tx_all_oct_num:0
nic_rx_all_pkg_num:0
nic_rx_all_oct_num:0
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| mac\_tx\_mac\_pause\_num | MAC发送的pause帧总报文数。 |
| mac\_rx\_mac\_pause\_num | MAC接收的pause帧总报文数。 |
| mac\_tx\_pfc\_pkt\_num | MAC发送的PFC帧总报文数。 |
| mac\_tx\_pfc\_pri0\_pkt\_num | MAC 0号调度队列发送的PFC帧总报文数。 |
| mac\_tx\_pfc\_pri1\_pkt\_num | MAC 1号调度队列发送的PFC帧总报文数。 |
| mac\_tx\_pfc\_pri2\_pkt\_num | MAC 2号调度队列发送的PFC帧总报文数。 |
| mac\_tx\_pfc\_pri3\_pkt\_num | MAC 3号调度队列发送的PFC帧总报文数。 |
| mac\_tx\_pfc\_pri4\_pkt\_num | MAC 4号调度队列发送的PFC帧总报文数。 |
| mac\_tx\_pfc\_pri5\_pkt\_num | MAC 5号调度队列发送的PFC帧总报文数。 |
| mac\_tx\_pfc\_pri6\_pkt\_num | MAC 6号调度队列发送的PFC帧总报文数。 |
| mac\_tx\_pfc\_pri7\_pkt\_num | MAC 7号调度队列发送的PFC帧总报文数。 |
| mac\_rx\_pfc\_pkt\_num | MAC接收的PFC帧总报文数。 |
| mac\_rx\_pfc\_pri0\_pkt\_num | MAC 0号调度队列接收的PFC帧总报文数。 |
| mac\_rx\_pfc\_pri1\_pkt\_num | MAC 1号调度队列接收的PFC帧总报文数。 |
| mac\_rx\_pfc\_pri2\_pkt\_num | MAC 2号调度队列接收的PFC帧总报文数。 |
| mac\_rx\_pfc\_pri3\_pkt\_num | MAC 3号调度队列接收的PFC帧总报文数。 |
| mac\_rx\_pfc\_pri4\_pkt\_num | MAC 4号调度队列接收的PFC帧总报文数。 |
| mac\_rx\_pfc\_pri5\_pkt\_num | MAC 5号调度队列接收的PFC帧总报文数。 |
| mac\_rx\_pfc\_pri6\_pkt\_num | MAC 6号调度队列接收的PFC帧总报文数。 |
| mac\_rx\_pfc\_pri7\_pkt\_num | MAC 7号调度队列接收的PFC帧总报文数。 |
| mac\_tx\_total\_pkt\_num | MAC发送的总报文数。 |
| mac\_tx\_total\_oct\_num | MAC发送的总报文字节数。 |
| mac\_tx\_bad\_pkt\_num | MAC发送的坏包总报文数。 |
| mac\_tx\_bad\_oct\_num | MAC发送的坏包总报文字节数。 |
| mac\_rx\_total\_pkt\_num | MAC接收的总报文数。 |
| mac\_rx\_total\_oct\_num | MAC接收的总报文字节数。 |
| mac\_rx\_bad\_pkt\_num | MAC接收的坏包总报文数。 |
| mac\_rx\_bad\_oct\_num | MAC接收的坏包总报文字节数。 |
| mac\_rx\_fcs\_err\_pkt\_num | MAC接收的FCS错误报文数。FCS：帧校验序列。 字段值为0时，表示情况正常。 字段值为非0时，表示当前网络通信质量不佳。网络通信质量不佳不一定会导致FCS位出现错误，只有特定的错误（上一个检查点到本端传输过程中，报文内容发生改变）会反映在FCS上。 Atlas A3 中心推理和训练硬件产品中，Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品有该回显字段。 |
| roce\_rx\_rc\_pkt\_num | RoCEE接收的RC类型报文数。 |
| roce\_rx\_all\_pkt\_num | RoCEE接收的总报文数。 |
| roce\_rx\_err\_pkt\_num | RoCEE接收的坏包总报文数。 |
| roce\_tx\_rc\_pkt\_num | RoCEE发送的RC类型报文数。 |
| roce\_tx\_all\_pkt\_num | RoCEE发送的总报文数。 |
| roce\_tx\_err\_pkt\_num | RoCEE发送的坏包总报文数。 |
| roce\_cqe\_num | RoCEE任务完成的总元素个数。 |
| roce\_rx\_cnp\_pkt\_num | RoCEE接收的CNP类型报文数。 |
| roce\_tx\_cnp\_pkt\_num | RoCEE发送的CNP类型报文数。 |
| roce\_unexpected\_ack\_num | RoCEE接收的非预期ACK报文数，NPU做丢弃处理，不影响业务。 |
| roce\_out\_of\_order\_num | RoCEE接收的PSN>预期PSN的报文，或重复PSN报文数。乱序或丢包，会触发重传。 |
| roce\_verification\_err\_num | RoCEE接收的字段校验错误报文数，如：ICRC、报文长度、目的端口号等校验失败。 |
| roce\_qp\_status\_err\_num | RoCEE接收的QP连接状态异常产生的报文数。 |
| roce\_new\_pkt\_rty\_num | RoCEE发送的重传的数量统计。 |
| roce\_ecn\_db\_num | RoCEE接收的存在ECN标记位的报文数。ECN：拥塞控制标记。 字段值为0时，表示网段内不曾发生过拥塞。 字段值为非0时，表示网段内发生拥塞，需注意网段内是否存在组网的设计问题，或是否有某个节点故障导致了拥塞的产生。 Atlas A3 中心推理和训练硬件产品中，Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品有该回显字段。 |
| nic\_tx\_all\_pkg\_num | NIC发送的总报文数。 |
| nic\_tx\_all\_oct\_num | NIC发送的总报文字节数。 |
| nic\_rx\_all\_pkg\_num | NIC接收的总报文数。 |
| nic\_rx\_all\_oct\_num | NIC接收的总报文字节数。 |
| 注：RoCEE，全称为RoCE Engine，是基于RoCE（RDMA over Converged Ethernet）协议开发的硬件设备，实现传输层和网络层的RDMA功能。 roce\_unexpected\_ack\_num、roce\_out\_of\_order\_num、roce\_verification\_err\_num、roce\_qp\_status\_err\_num这四个报文数是通过软件统计的，会比实际异常报文数量少。 | 注：RoCEE，全称为RoCE Engine，是基于RoCE（RDMA over Converged Ethernet）协议开发的硬件设备，实现传输层和网络层的RDMA功能。 roce\_unexpected\_ack\_num、roce\_out\_of\_order\_num、roce\_verification\_err\_num、roce\_qp\_status\_err\_num这四个报文数是通过软件统计的，会比实际异常报文数量少。 |

---

## 获取RoCE网卡限速信息

##### 命令格式

hccn_tool [-i %d] -shaping -g

##### 功能说明

获取RoCE网卡限速信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-shaping | 指定限速属性。 |
| \-g | 获取属性。 |

##### 使用指南

降lane、主动切速、更换介质等操作会影响当前的查询结果，会出现bw_limit大于bw_max的现象。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -shaping -g

```
bw_limit[50000 Mbps], bw_max[100000 Mbps], bw_cur[50000 Mbps]
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| bw\_limit | 设置的带宽限速。 |
| bw\_max | 当前最大物理带宽。 |
| bw\_cur | 当前有效带宽，该字段值为bw\_limit和bw\_max两者中的最小值。 |

---

## 获取Network版本号信息

##### 命令格式

hccn_tool [-i %d] -version -g

##### 功能说明

获取Network版本号信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-version | 指定版本属性。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -version -g

获取芯片0的Network版本号信息。

```
Network Driver Version:    1.0.4.0
Network Firmware Version:  2.9.5.51
```

##### 输出说明

**表2 打印信息说明**

| 参数 | 说明 |
| --- | --- |
| Network Driver Version | 网络适配器的驱动程序版本。 |
| Network Firmware Version | 网络适配器的固件版本。 |

---

## 获取SERDES信息

##### 命令格式

hccn_tool [-i %d] -serdes -g

##### 功能说明

获取SERDES信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-serdes | 指定SERDES属性。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -serdes -g

获取芯片0的SERDES信息。

- 对于Atlas 9000 A3 SuperPoD 集群算力系统，回显如下：

```
----PHY 0 RX SNR INFO:-----------------------------
npu serdes lane0  :  00649384
npu serdes lane1  :  00639430
npu serdes lane2  :  00618588
npu serdes lane3  :  00587706
npu serdes speed  :  56.125G
npu lane cnt      :  4
----THE SERDES INFO OF PORT 0----------------------
npu serdes speed  :  56.125G
npu lane cnt      :  4
----THE SERDES INFO OF PORT 1----------------------
```

- 对于非Atlas 9000 A3 SuperPoD 集群算力系统，回显如下：

```
----PHY 0 RX SNR INFO:---------------------------
npu serdes lane0 : 00620532
npu serdes lane1 : 00630269
npu serdes lane2 : 00642389
npu serdes lane3 : 00577319
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| npu serdes lane | npu serdes通道信噪比，非分贝值。 |
| npu serdes speed | lane链路速率，仅Atlas 9000 A3 SuperPoD 集群算力系统有该回显字段。 |
| npu lane cnt | lane数量，仅Atlas 9000 A3 SuperPoD 集群算力系统有该回显字段。 |

---

## 获取TLS证书信息

##### 命令格式

hccn_tool [-i %d] -tls -g [host]

##### 功能说明

- 获取TLS开关状态，初始证书标记，证书过期告警时间阈值。
- 获取TLS证书基本信息（颁发者、开始时间、结束时间和过期状态）。
- 如果有多级证书，按照如下顺序排列：设备证书、根证书、二级根证书……

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tls | 指定TLS相关命令。 |
| \-g | 获取属性。 |
| host | 查询host侧的TLS证书信息的标志，命令不带“host”时，查询Device侧的TLS证书信息。 |

##### 使用指南

- 该功能只能在证书套件预置完成后使用。
- 建议用户主动管理证书过期信息，并及时更换有效证书。用户可通过产品文档《DCMI API参考》的dcmi_get_fault_event设备管理接口，订阅证书过期告警事件。
- 用户可根据证书或者吊销列表即将过期或者已过期的显示提醒，主动管理证书过期信息。
- 不支持回退，若当前版本已使用  替换证书套件
命令替换过证书套件，当回退到24.1.RC3.2之前版本，使用当前命令查询TLS证书信息会失败，需使用  替换证书套件
命令重新替换证书套件。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） |
| Atlas 800T A3 超节点 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -tls -g

获取芯片0的TLS证书信息。

```
dev_id:0, tls switch[0](0:disable, 1:enable), tls preconfigured[1](0:non-preset, 1:preset), tls alarm time threshold[60]days
dev_id:0, [pub cert] info:
subject[/C=CN/O=Huawei/CN=www.huawei.com]
issuer[/C=CN/O=Huawei/CN=Huawei IT Product CA]
start_time[Thu Jan 16 07:31:51 2020 GMT]
end_time[Sat Jun 29 07:31:51 2071 GMT]
tls expiration status[0](0:normal, 1:near expiration, 2:has expired)
dev_id:0, [ca1 cert] info:
subject[/C=CN/O=Huawei/CN=Huawei Equipment CA]
issuer[/C=CN/O=Huawei/CN=Huawei Equipment CA]
start_time[Tue Dec  6 07:34:23 2011 GMT]
end_time[Thu Nov 28 07:34:23 2041 GMT]
tls expiration status[0](0:normal, 1:near expiration, 2:has expired)
dev_id:0, [ca2 cert] info:
subject[/C=CN/O=Huawei/CN=Huawei IT Product CA]
issuer[/C=CN/O=Huawei/CN=Huawei Equipment CA]
start_time[Tue Oct 18 06:50:53 2016 GMT]
end_time[Sat Oct 12 06:50:53 2041 GMT]
tls expiration status[0](0:normal, 1:near expiration, 2:has expired)
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| dev\_id | 设备ID。 |
| [pub cert] info | 用户证书信息。 |
| subject | TLS证书持有者的身份信息。 |
| tls switch | TLS证书开关状态。0：关闭；1：开启。 |
| tls preconfigured | TLS证书预置标记。0：未预配置；1：已预配置。 |
| issuer | TLS证书颁发机构。 |
| start\_time | TLS证书开始时间。 |
| end\_time | TLS证书结束时间。 |
| tls alarm time threshold | 证书过期告警时间阈值。 |
| tls expiration status | TLS证书过期状态。0：正常；1：即将过期；2：已经过期。 |
| [ca1 cert] info | 一级CA证书信息。 |
| [ca2 cert] info | 二级CA证书信息。 |

---

## RoCE带宽时延测试

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] [-roce_test %s] [-d %s] [-s %d] [-a] [-b] [-f %d] [-D %d] [-l %d] [-m %d] [-ib %d] [-p %d] [-q %d] [-Q %d] [-t %d] [-u %d] [-V] [-x %d] [-n %d] [-tclass %d] [address %s] [-tcp] [-report_gbits] [-S] [-bind_source_ip %s]

- IPv6命令如下：
  hccn_tool [-i %d] [-roce_test -inet6 %s] [-d %s] [-s %d] [-a] [-b] [-f %d] [-D %d] [-l %d] [-m %d] [-ib %d] [-p %d] [-q %d] [-Q %d] [-t %d] [-u %d] [-V] [-x %d] [-n %d] [-tclass %d] [address %s] [-tcp] [-report_gbits] [-S] [-bind_source_ip %s]

##### 功能说明

进行RoCE带宽/时延测试。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-roce\_test | 指定roce\_test属性。 ib\_read\_bw：读操作带宽测试。 ib\_write\_bw：写操作带宽测试。 ib\_send\_bw：发送操作带宽测试。 ib\_read\_lat：读操作时延测试。当参数\-roce\_test取ib\_read\_lat进行读操作时延测试时，仅在客户端返回bytes、iterations、t\_min[usec]、t\_max[usec]等时延测试结果，服务端不返回。 ib\_write\_lat：写操作时延测试。 ib\_send\_lat：发送操作时延测试。 reset：复位指令，可终止对应device侧的所有roce\_test进程。当roce\_test测试异常时，需要使用此指令结束device侧的测试进程。 |
| \-inet6（可选） | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-d（可选） | 指定昇腾芯片网卡设备。Chip ID为0取值hns\_0、Chip ID为1取值hns\_1。 |
| \-s（可选） | 指定msg包的大小。取值范围：1~874736000，单位：Byte。 当设置的包大小（\-s参数）较大，打流测试时长（\-D参数）较小时，打流结束时RoCE还在收发包，会导致收发方向存在包异常情况，执行获取统计信息命令查看到回显中的“roce\_rx\_err\_pkt\_num”值为非0。 |
| \-a（可选） | 指定包的大小遍历2~223，单位：Byte。不支持和参数D同时使用。 |
| \-b（可选） | 指定测试双向带宽。默认为单向。该参数仅支持与\-roce\_test参数取ib\_read\_bw、ib\_send\_bw、ib\_write\_bw同时使用。 |
| \-f（可选） | 指定测试结果的精度。默认为2，取值范围：(0~D/2\-1)s，单位：s。 |
| \-D（可选） | 自定义测试时长。默认为5，取值范围：1~500，单位：s。不支持和参数a同时使用。 |
| \-l（可选） | 使用指定大小的WQE（Work Queue Element）列表进行测试。默认值为1，取值范围：1~1024。该参数为非默认值时仅支持与\-roce\_test参数取ib\_read\_bw、ib\_send\_bw、ib\_write\_bw同时使用。 当同时设置\-n、\-l时，\-n值需设置为\-l值的整倍数。 当同时设置\-t和\-l时，\-t取值需大于等于\-l值。 |
| \-m（可选） | 指定MTU大小，可取256、512、1024、2048、4096。 实际打流MTU有效值与m参数设置值和当前MTU设置值（可通过获取RoCE网卡MTU命令查询获取当前MTU设置值）有关。 当设置m值小于等于当前MTU设置值，则实际打流MTU有效值等于当前m设置值。 当设置m值大于当前MTU设置值，实际打流MTU值将从[256,512,1024,2048,4096]数组中选取小于且最接近于当前MTU设置值的数字作为有效值。如：当前MTU设置值为3000，打流时参数m设置为4096，则实际打流MTU有效值为2048。 当不设置m参数，且使用设置RoCE网卡MTU命令设置的MTU值大于4096时，m值默认为4096。建议打流时无需设置m参数。 |
| \-ib（可选） | 使用指定的IB设备端口号，取值：1。 |
| \-p（可选） | 指定UDP端口号，默认为18515，端口号范围为0~65535。建议取值范围4097~65535，0~1023通常作为系统端口使用，若取值小于1024，可能和系统端口冲突，导致打流失败。 |
| \-q（可选） | 指定QP（Queue Pair）数量。默认值为1，取值范围：1~100。该参数仅支持与\-roce\_test参数取ib\_read\_bw、ib\_send\_bw、ib\_write\_bw同时使用。 |
| \-Q（可选） | 指定每隔多少次完成一个CQE（Completion Queue Entry）。默认值为100，取值范围：1~1024。 当\-l取2~1024值时，\-Q取\-l的值。 当\-l取值为1时： 配置\-a时，\-Q取默认值100。 不配置\-a和\-Q时，\-Q取1。 配置\-Q时，取\-Q、\-n、\-t三个参数中的最小值。 |
| \-t（可选） | 指定发送队列的大小。取值范围：1~15000。 当设置\-t和\-l时，\-t取值应大于等于\-l值。当\-t参数取值小于\-l参数取值时，不支持打流测试。 当\-roce\_test参数取ib\_read\_bw、ib\_send\_bw、ib\_write\_bw时，默认为128。 当\-roce\_test参数取ib\_read\_lat、ib\_send\_lat、ib\_write\_lat时，默认为1。 |
| \-u（可选） | 指定QP超时时间，数值计算方式为4\*2u，默认为14，u取值范围：0~255，单位：usec。 指定QP超时时间大于等于总的超时时间，即4\*2u ≥ 3.8\*m\*q/带宽值。 m为指定MTU大小。 q为指定QP数量。 带宽为200G时，带宽值取200；带宽为100G时，带宽值取100。 |
| \-V（可选） | 显示版本号（当指定参数V时，其它可选参数无效）。 |
| \-x（可选） | 指定使用的GID（Global IDentifier）索引，取值范围：0~5。 该参数选值已在hccn\_tool工具中适配，建议不配置此参数。 若配置此参数后，执行命令后回显提示“Found Incompatibility issue with GID types.”，请尝试配置范围内的其它取值。 |
| \-n（可选） | 指定迭代次数。取值范围：5~20000。\-n参数取值较小时数据流传输可能不稳定，建议取值大于等于默认值。 当\-roce\_test参数取ib\_write\_bw时，默认为5000。 当\-roce\_test参数取ib\_read\_bw、ib\_read\_lat、ib\_send\_bw、ib\_send\_lat、ib\_write\_lat时，默认为1000。 当同时设置\-n、\-l时，\-n值需设置为\-l值的整倍数。 |
| \-tclass（可选） | 指定traffic class，取值范围：0~255，RoCE报文中该字段共8bit，其中bit0~bit1用于存储ECN值，bit2~bit7用于存储DSCP值，DSCP值为tclass值除以4的结果的整数部分。 |
| address | 指定对端服务器昇腾芯片网卡设备IP地址。 对于IPv4，可以通过hccn\_tool \-i x \-ip \-g命令查询（x为对应的设备ID）。 对于IPv6，可以通过hccn\_tool \-i x \-ip \-inet6 \-g命令查询（x为对应的设备ID）。 |
| \-tcp | 指定建链方式为tcp建链。 |
| \-report\_gbits（可选） | 将BW peak带宽峰值和BW average带宽平均值的单位MB/sec转化为Gb/sec。 |
| \-S（可选） | 指定报文发送时的优先级priority。取值范围：0~7，默认值为0。该优先级用于网卡发送时映射到不同的TC Buffer物理缓冲区、收到PFC反压后暂停对应priority优先级的报文发送做流控，防止对端丢包。 通过配置参数\-S，设置roce\_test打流发送RoCE报文的priority优先级，且设置的priority优先级对应的tc需和对端设置的priority优先级对应的tc值相同。可使用获取网口队列优先级与TC的映射（hccn\_tool [\-i %d] \-prio\_tc \-g）命令获取priority与tc的对应关系，使用配置网口队列优先级与TC的映射（hccn\_tool [\-i %d] \-prio\_tc \-s [map %s]）命令设置priority与tc的对应关系。 |
| \-bind\_source\_ip（可选） | 指定在建立连接时绑定的源IP地址。在多个NPU芯片都配置了IP的多IP场景下，执行打流测试时，在客户端和服务端通过配置该参数指定源IP地址，可确保两端能通过特定的网络接口建立连接。 |

##### 使用指南

- 测试命令必须成对使用，即服务端和客户端均需输入命令，且需先在服务端输入，服务端正常启动后，再在客户端输入。
- 收或发只支持单进程，即单方向上只支持点到点的方式。
- 配置不同参数会影响roce_test打流结果，可通过调整参数取值测试最优的网络性能。
- 同时配置所有参数的较大取值，打流时回显可能会提示“There is not enough memory to perform the requested, please decrease your parameters”，表示内存不足，请减小参数取值执行命令。若提示“There isn't enough memory to perform the requested, only -n and -s parameters are allowed here.”，表示当前内存不足3500MB，请仅使用-n和-s参数执行命令。
- Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持IPv6命令。
- 在IPv6场景下，需预先配置IPv4地址。

- 在RoCE网卡设置IPv4和IPv6的地址时，GID index生成方式按照RoCE V1占用0、2、4，RoCE V2占用1、3、5，本地链路地址优先占用0和1。打流使用RoCE V2版本，根据IPv4和IPv6地址配置顺序，GID index占用3和5。
- 若执行强制中断host侧的指令，则还需执行hccn_tool [-i %d] -roce_test reset命令结束device侧进程，-i参数的值可根据实际情况替换为对应的设备ID。
- Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品同一个NPU的两个chip需配置成不同网段的IP。当同一个NPU的两个chip配置成同网段IP时，会导致HCCN Tool roce_test打流不通。
- 不支持同一个NPU的两个chip互相进行HCCN Tool roce_test打流。
- 一个NPU的两个chip都做服务端或者都做客户端同时进行HCCN Tool roce_test打流时，需使用-p参数指定两个打流进程使用不同的UDP端口号。一个chip同时做服务端和客户端进行HCCN Tool roce_test打流时，可能会存在打流异常，建议进行HCCN Tool roce_test打流时设置NPU的一个chip只做服务端或客户端。
- 由于roce_test带宽测试指令时首先会进行tcp通信，该tcp报文使用DSCP 0优先级，不受参数tclass控制，因此需保证使用  设置DSCP与TC的映射关系
（hccn_tool [-i %d] -dscp_to_tc -s [dscp %u] [tc %u]）命令设置参数tc值小于或等于使用  配置网口队列优先级与TC的映射
（hccn_tool [-i %d] -prio_tc -s [map %s]）命令所配置的参数map最大值。
- 对于Atlas 9000 A3 SuperPoD 集群算力系统进行HCCN Tool roce_test打流时，若需指定TC Buffer物理缓冲区，可通过参数-S配置优先级，再使用  配置网口队列优先级与TC的映射
命令设置priority与tc的对应关系。
- RoCE带宽测试命令查询出来的结果是以业务数据测算的，所以比有效带宽低，有效带宽需加上包头包尾等。RoCE带宽测试结果说明请参见  RoCE带宽测试结果说明
。
- 除参数roce_test取reset时日志记录在“hccn_config.log”日志文件中外，其余的日志都记录在“hccn.log”日志文件中。
- 对于Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、Atlas 900 A3 SuperPoD 超节点，使用该命令打流测试前需将“PowerMode”恢复到默认配置（非节能模式），详情请参见《  Atlas 系列硬件产品 iBMC 300 Redfish 接口参考(https://support.huawei.com/enterprise/zh/doc/EDOC1100401665/a8fc3b0d)
》的“Systems资源的操作 > 修改指定系统资源属性”章节。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例1：显示版本号。
  hccn_tool -i 0 -roce_test ib_write_bw -d hns_0 -s 874736000 -n 19456 -tclass 255 -ib 1 -D 500 -f 249 -l 1024 -m 4096 -p 65535 -q 100 -Q 1024 -t 15000 -u 255 -x 3 -V -tcp

```
Dsmi get perftest status end. (status=1)
Dsmi get perftest status end. (status=1)
Dsmi start roce perftest end. (out=1)
Dsmi get perftest status end. (status=1)
roce_report:
Version: 5.60
```

- IPv4使用示例2：发送操作带宽测试。xxx.xxx.xxx.xxx需替换为接收端实际的IPv4地址。

  1. 在接收端执行hccn_tool -i 0 -roce_test ib_send_bw -s 1048576 -n 1000 -tclass 132-tcp命令，进入等待连接状态。

```
...
---------------------------------------------------------------------------------------
Send BW Test
Dual-port       : OFF          Device         : hns_0
Number of qps   : 1            Transport type : IB
Connection type : RC           Using SRQ      : OFF
RX depth        : 512
CQ Moderation   : 100
Mtu             : 4096[B]
Link type       : Ethernet
GID index       : 5
Max inline data : 0[B]
rdma_cm QPs     : OFF
Data ex. method : Ethernet
---------------------------------------------------------------------------------------
local address: LID 0000 QPN 0x0002 PSN 0x4ffb44
GID: 00:00:00:00:00:00:00:00:00:00:255:255:01:01:01:01
remote address: LID 0000 QPN 0x0003 PSN 0x926bbf
GID: 00:00:00:00:00:00:00:00:00:00:255:255:01:01:01:01
---------------------------------------------------------------------------------------
#bytes     #iterations    BW peak[MB/sec]    BW average[MB/sec]   MsgRate[Mpps]
1048576      1000             23265.74               23256.69            0.023257
---------------------------------------------------------------------------------------
```

  2. 在发送端执行hccn_tool -i 0 -roce_test ib_send_bw -s 1048576 -n 1000 -tclass 132 address xxx.xxx.xxx.xxx -tcp命令。

```
---------------------------------------------------------------------------------------
Send BW Test
Dual-port       : OFF          Device         : hns_0
Number of qps   : 1            Transport type : IB
Connection type : RC           Using SRQ      : OFF
TX depth        : 128
CQ Moderation   : 100
Mtu             : 4096[B]
Link type       : Ethernet
GID index       : 5
Max inline data : 0[B]
rdma_cm QPs     : OFF
Data ex. method : Ethernet
---------------------------------------------------------------------------------------
local address: LID 0000 QPN 0x0003 PSN 0x926bbf
GID: 00:00:00:00:00:00:00:00:00:00:255:255:01:01:01:01
remote address: LID 0000 QPN 0x0002 PSN 0x4ffb44
GID: 00:00:00:00:00:00:00:00:00:00:255:255:01:01:01:01
---------------------------------------------------------------------------------------
#bytes     #iterations    BW peak[MB/sec]    BW average[MB/sec]   MsgRate[Mpps]
1048576      1000             23266.07            23256.94                   0.023257
---------------------------------------------------------------------------------------
```

- IPv6使用示例1：发送操作带宽测试。
20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34需替换为接收端实际的IPv6地址。

  1. 在接收端执行hccn_tool -i 0 -roce_test -inet6 ib_send_bw -s 1048576 -n 1000 -tclass 132-tcp命令，进入等待连接状态。部分回显如下。

```
...
---------------------------------------------------------------------------------------
Send BW Test
Dual-port       : OFF          Device         : hns_0
Number of qps   : 1            Transport type : IB
Connection type : RC           Using SRQ      : OFF
RX depth        : 512
CQ Moderation   : 100
Mtu             : 4096[B]
Link type       : Ethernet
GID index       : 5
Max inline data : 0[B]
rdma_cm QPs     : OFF
Data ex. method : Ethernet
---------------------------------------------------------------------------------------
local address: LID 0000 QPN 0x0002 PSN 0x4ffb44
GID: 00:00:00:00:00:00:00:00:00:00:255:255:01:01:01:01
remote address: LID 0000 QPN 0x0003 PSN 0x926bbf
GID: 00:00:00:00:00:00:00:00:00:00:255:255:01:01:01:01
---------------------------------------------------------------------------------------
#bytes     #iterations    BW peak[MB/sec]    BW average[MB/sec]   MsgRate[Mpps]
1048576      1000             23265.74               23256.69            0.023257
---------------------------------------------------------------------------------------
```

  2. 在发送端执行hccn_tool -i 0 -roce_test -inet6 ib_send_bw -s 1048576 -n 1000 -tclass 132 address 20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34-tcp命令。部分回显如下。

```
...
---------------------------------------------------------------------------------------
Send BW Test
Dual-port       : OFF          Device         : hns_0
Number of qps   : 1            Transport type : IB
Connection type : RC           Using SRQ      : OFF
TX depth        : 128
CQ Moderation   : 100
Mtu             : 4096[B]
Link type       : Ethernet
GID index       : 5
Max inline data : 0[B]
rdma_cm QPs     : OFF
Data ex. method : Ethernet
---------------------------------------------------------------------------------------
local address: LID 0000 QPN 0x0003 PSN 0x926bbf
GID: 00:00:00:00:00:00:00:00:00:00:255:255:01:01:01:01
remote address: LID 0000 QPN 0x0002 PSN 0x4ffb44
GID: 00:00:00:00:00:00:00:00:00:00:255:255:01:01:01:01
---------------------------------------------------------------------------------------
#bytes     #iterations    BW peak[MB/sec]    BW average[MB/sec]   MsgRate[Mpps]
1048576      1000             23266.07            23256.94                   0.023257
---------------------------------------------------------------------------------------
```

- IPv6使用示例2：发送操作时延测试。
20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34需替换为接收端实际的IPv6地址。

  1. 在接收端执行hccn_tool -i 0 -roce_test -inet6 ib_send_lat -s 2 -n 1000 -tclass 132-tcp命令，进入等待连接状态。部分回显如下。

```
...
---------------------------------------------------------------------------------------
Send Latency Test
Dual-port       : OFF          Device         : hns_0
Number of qps   : 1            Transport type : IB
Connection type : RC           Using SRQ      : OFF
RX depth        : 512
Mtu             : 4096[B]
Link type       : Ethernet
GID index       : 5
Max inline data : 0[B]
rdma_cm QPs     : OFF
Data ex. method : Ethernet
---------------------------------------------------------------------------------------
local address: LID 0000 QPN 0x0044 PSN 0x9a8f47
GID: 00:01:00:00:00:00:00:00:00:00:00:00:00:00:01:25
remote address: LID 0000 QPN 0x0024 PSN 0xef8175
GID: 00:01:00:00:00:00:00:00:00:00:00:00:00:00:01:03
---------------------------------------------------------------------------------------
#bytes #iterations    t_min[usec]    t_max[usec]  t_typical[usec]    t_avg[usec]    t_stdev[usec]   99% percentile[usec]   99.9% percentile[usec]
2       1000          3.29           47.03        3.61                3.76             0.92            6.40                    47.03
---------------------------------------------------------------------------------------
```

  2. 在发送端执行hccn_tool -i 0 -roce_test -inet6 ib_send_lat -s 2 -n 1000 -tclass 132 address 20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34-tcp命令。部分回显如下。

```
...
---------------------------------------------------------------------------------------
Send Latency Test
Dual-port       : OFF          Device         : hns_0
Number of qps   : 1            Transport type : IB
Connection type : RC           Using SRQ      : OFF
TX depth        : 1
Mtu             : 4096[B]
Link type       : Ethernet
GID index       : 5
Max inline data : 0[B]
rdma_cm QPs     : OFF
Data ex. method : Ethernet
---------------------------------------------------------------------------------------
local address: LID 0000 QPN 0x0024 PSN 0xef8175
GID: 00:01:00:00:00:00:00:00:00:00:00:00:00:00:01:03
remote address: LID 0000 QPN 0x0044 PSN 0x9a8f47
GID: 00:01:00:00:00:00:00:00:00:00:00:00:00:00:01:25
---------------------------------------------------------------------------------------
#bytes #iterations    t_min[usec]    t_max[usec]  t_typical[usec]    t_avg[usec]    t_stdev[usec]   99% percentile[usec]   99.9% percentile[usec]
2       1000          3.29           46.32        3.59                3.77             0.94            7.01                    46.32
---------------------------------------------------------------------------------------
```

完成以上步骤并等待带宽测试结束后，将返回测试结果。

- 成功则打印带宽值，回显如上
- 异常可通过以下命令主动终止-i对应device侧OS的roce_test进程。
  hccn_tool -i 0 -roce_test reset

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Dual\-port | 双端口适配器的状态。 |
| Device | 昇腾芯片网卡设备。 |
| Number of qps | 每秒钟发生的服务请求次数。 |
| Transport type | 传输类型。 |
| Connection type | 连接类型。 |
| Using SRQ | 使用SRQ。 |
| TX depth | 发送队列中可以同时处理的未完成发送操作的数量。 当\-roce\_test参数取ib\_read\_bw/ib\_send\_bw/ib\_write\_bw，“TX depth”字段值为128；当\-roce\_test参数取/ib\_send\_lat/ib\_write\_bw/ib\_write\_lat，“TX depth”字段值为1。 当\-t参数取值小于或等于\-n参数的值时，“TX depth”字段值为\-t的取值；\-t参数取值大于\-n参数值时，“TX depth”字段值为\-n的取值。 |
| RX depth | 接收队列中可以同时处理的未完成接收操作的数量。仅当\-roce\_test参数取ib\_send\_bw/ib\_send\_lat，有“RX depth”字段，“RX depth”字段值默认为512，若\-n参数取值小于512时，“RX depth”字段值为\-n参数的取值。 |
| Post List | WQE列表个数。 |
| CQ Moderation | 调整完成队列中事件的通知频率。 当\-l取2~1024值时，“CQ Moderation”字段值为\-l的值。 当\-l取值为1时： 配置\-a时，“CQ Moderation”字段值为100。 不配置\-a和\-Q时，“CQ Moderation”字段值为1。 配置\-Q时，“CQ Moderation”字段值为\-Q、\-n、\-t三个参数中的最小值。 |
| Mtu | 最大传输单元。 |
| Link type | 链路类型。 |
| GID index | GID索引号。 |
| Max inline data | 能直接包含在发送操作中的额外数据的最大大小。 |
| Outstand reads | 已发出但尚未收到完成通知的读操作数量。 |
| rdma\_cm QPs | 使用rdma\_cm 创建QPs。 |
| Data ex. method | 数据交换方法。 |
| local address | 本地地址。 |
| GID | GID。 |
| remote address | 远程地址。 |
| bytes | 字节。 |
| iterations | 循环的次数。 当\-roce\_test参数取ib\_write\_bw，“iterations”字段值为5000。 当\-roce\_test参数取ib\_read\_bw、ib\_read\_lat、ib\_send\_bw、ib\_send\_lat、ib\_write\_lat时，“iterations”字段值为1000。 |
| BW peak[MB/sec]或BW peak[Gb/sec] | 带宽峰值。该值检测打流的网络速率波动情况，若打流的网络速率未波动该字段值为0。 |
| BW average[MB/sec]或BW average[Gb/sec] | 带宽平均值。 |
| MsgRate[Mpps] | 消息传输速率。 |
| t\_min[usec] | 最小传输时间。 |
| t\_max[usec] | 最大传输时间。 |
| t\_typical[usec] | 典型传输时间。 |
| t\_avg[usec] | 平均传输时间。 |
| t\_stdev[usec] | 传输时间的波动程度。 |
| percentile[usec] | 传输时间的百分位数。 |

---

## 查询网口状态信息

##### 命令格式

hccn_tool [-i %d] -status -g

##### 功能说明

查询网口状态信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-status | 网口状态信息。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | N | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -status -g

查询芯片0的网口状态信息。

```
Netdev status:Settings for eth0:
Supported ports: [ FIBRE ]
Supported link modes:   40000baseCR4/Full
40000baseSR4/Full
40000baseLR4/Full
25000baseCR/Full
25000baseSR/Full
50000baseCR2/Full
100000baseSR4/Full
100000baseCR4/Full
100000baseLR4_ER4/Full
50000baseSR2/Full
1000baseX/Full
10000baseCR/Full
10000baseSR/Full
10000baseLR/Full
200000baseSR4/Full
200000baseLR4_ER4_FR4/Full
200000baseCR4/Full
Supported pause frame use: Symmetric
Supports auto-negotiation: No
Supported FEC modes: None        RS      LLRS
Advertised link modes:  Not reported
Advertised pause frame use: No
Advertised auto-negotiation: No
Advertised FEC modes: None       RS      LLRS
Speed: 200000Mb/s
Duplex: Full
Auto-negotiation: off
Port: FIBRE
PHYAD: 0
Transceiver: internal
Supports Wake-on: d
Wake-on: d
Current message level: 0x00000036 (54)
probe link ifdown ifup
Link detected: yes
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Supported ports | 支持的端口。 |
| Supported link modes | 支持的链路模式。 |
| Supported pause frame use | 支持暂停帧，支持在网络中暂时停止数据传输。 |
| Supports auto\-negotiation | 支持自协商。 |
| Supported FEC modes | 支持FEC模式。 |
| Advertised link modes | 是否通知使用的链路模式。 |
| Advertised pause frame use | 是否通知暂停帧的使用。 |
| Advertised auto\-negotiation | 是否通知自协商。 |
| Advertised FEC modes | 是否通知FEC模式 |
| Speed | 网口速率。 |
| Duplex | 双工模式。 |
| Auto\-negotiation | 自协商。 |
| Port | 端口类型。 |
| PHYAD | 网卡连接的物理层设备的地址标识符。 |
| Transceiver | 网络设备中的收发器。 |
| Link detected | 链路检测。 |
| Supports Wake\-on | 支持远程唤醒的模式。 |
| Wake\-on | 是否开启远程唤醒。 |
| Current message level | 表示当前系统日志记录的消息级别。 |

---

## 查询Device侧进程信息

##### 命令格式

hccn_tool [-i %d] -process -g

##### 功能说明

查询Device侧进程信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-process | 指定获取进程信息。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -process -g

查询芯片0的Device侧进程信息。

```
device hccp process: not exist
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| device hccp process | 设备上运行的HCCP进程。 |

---

## 获取vNIC IP及link状态

##### 命令格式

hccn_tool [-i %d] -vnic -g

##### 功能说明

获取vNIC IP地址及link状态。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-vnic | 指定vNIC。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -vnic -g

获取芯片0的vNIC IP地址及link状态。

```
vnic link status: UP
vnic ipaddr : 192.x.x.x
vnic netmask: 255.255.255.0
```

##### 输出说明

**表2 打印信息说明**

| 参数 | 说明 |
| --- | --- |
| vnic link status | 虚拟网口的链接状态。 |
| vnic ipaddr | 虚拟网口的IP地址。 vNIC IP地址格式为[192].[server\_id].[2+local\_id].[199\-dev\_id]。 [192].[Server ID].[2 + Chip ID].[199 \- Phy ID] |
| vnic netmask | 虚拟网口的掩码。 |

---

## 获取RoCE的UDP源端口号

##### 命令格式

hccn_tool [-i %d] -udp -g [sip %s] [dip %s]

##### 功能说明

获取RoCE的UDP源端口号。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-udp | 指定UDP。 |
| \-g | 获取属性。 |
| sip（可选） | 源IP地址，用于配置基于IP对的RoCE UDP源端口号。 |
| dip（可选） | 目的IP地址，用于配置基于IP对的RoCE UDP源端口号。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- hccn_tool -i 0 -udp -g
  获取芯片0的UDP源端口号信息。

```
udp_port: 4791
status: custom
```

- hccn_tool -i 0 -udp -gsip 172.16.0.1 dip 172.16.0.2
  获取芯片0某个IP对（源IP：172.16.0.1；目的IP：172.16.0.2）配置的UDP源端口号信息。

```
udp_port:4791
status:custom
UDP port list(based on IP pair):
index   src_ip                               dst_ip                                 udp_port
0       172.16.0.1                           172.16.0.2                             4567
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| udp\_port | 对于custom模式，udp\_port为该模式下配置的UDP源端口号值。 对于auto模式，udp\_port在4097~65535之间随机取值。若设备刚启动未进行过UDP报文发送操作，此时不会获取到上次使用的UDP端口信息，会出现Unknown。 对于code模式，udp\_port仅说明当前UDP源端口号为NSLB\-DP算法计算得出，不显示实际生效的端口号。 对于多QP模式，udp\_port为基于QP配置的UDP源端口号列表。 |
| status | 配置UDP源端口号模式，有custom、auto、code(nslb\_dp)模式，默认为custom模式。 custom：UDP源端口号配置模式为固定模式，由用户指定UDP源端口号。 auto：UDP源端口号配置模式为自动模式，UDP源端口号会在4097~65535之间随机取值。 code(nslb\_dp)：UDP源端口号配置模式为code模式，由业务面指定UDP源端口号。 multi\_qp：UDP源端口号配置模式为多QP模式，由业务面在配置的可选范围内指定UDP源端口号。 |
| UDP port list(based on IP pair) | UDP源端口号列表（基于IP对）。 |
| index | 基于IP对的UDP端口列表成员索引，为[0,127]范围内的值。 |
| src\_ip | 源IP地址。 |
| dst\_ip | 目的IP地址。 |
| listen\_port | 侦听端口号，为[10000,57999]范围内的值。 |
| qp\_count | QP数。 |

---

## 获取网口在offline状态下的自检结果

##### 命令格式

hccn_tool [-i %d] -eth_test -g offline

##### 功能说明

获取网口在offline状态下的自检结果。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-eth\_test | 网口自检测试。 |
| \-g | 获取属性。 |
| offline | 离线状态。 |

##### 使用指南

- 执行该命令前若网口link状态为up，执行该命令会触发网口link状态闪断，网口自检测试完成后，恢复网口link状态为up。
- 当网口link状态为up时，自检过程中会短暂的关闭网口服务，但不切断物理连接。在网口正常运行时频繁调用该命令，会造成网口服务频繁link down，可能触发交换机的故障隔离。该命令的重复执行时间需间隔10s及以上，建议在网口未工作时使用该命令。

- 该命令的操作日志记录在hccn_config文件中。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -eth_test -g offline

获取芯片0的网口在offline状态下的自检结果

```
[WARNING]Running this command may cause errors to other programs that are using the network port. Please ensure that all other programs are stopped before proceeding with this command.
Are you sure you want to continue?(y/n)
y
The test result is PASS
The test extra info:
External Loopback test     4
App      Loopback test     0
Serdes   parallel Loopback test    0
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| The test extra info | 自检信息。 |
| External Loopback test | 外部环回测试。默认情况下值为4，表示外部环回无线缆，不支持外部环回测试。 |
| App Loopback test | 应用程序环回测试。 |
| Serdes parallel Loopback test | Serdes并行环回测试。 |

---

## 获取网口link历史状态

##### 命令格式

hccn_tool [-i %d] -link_stat -g

##### 功能说明

获取网口link历史状态信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-link\_stat | 指定link历史状态属性。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -link_stat -g

获取芯片0的网口link历史状态

```
[devid 0]current time        : Mon Oct 23 21:02:10 2023
[devid 0]link up count       : 2
[devid 0]link down count     : 1
[devid 0]link change records :
[devid 0]    Mon Oct 23 09:00:51 2023    LINK UP
[devid 0]    Mon Oct 23 09:00:47 2023    LINK DOWN
[devid 0]    Mon Oct 23 09:00:33 2023    LINK UP
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| devid | 设备。 |
| current time | 当前时间。 |
| link up count | 网口up的统计数量。 |
| link down count | 网口down统计数量。 |
| link change records | 网口状态改变的记录条数。最多会返回当前查询时间之前的最新10条记录。 |
| LINK UP | 网口up。 |
| LINK DOWN | 网口down。 |

---

## 获取QP和CQ和MR等资源使用统计信息

##### 命令格式

hccn_tool [-i %d] -hw_stats -g

##### 功能说明

获取系统内当前QP、CQ、MR等资源使用情况。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-hw\_stats | 资源使用情况统计属性。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -hw_stats -g

获取芯片0的系统内当前QP、CQ、MR等资源使用情况。

```
[devid 1] pd_alloc: 1
[devid 1] pd_dealloc: 0
[devid 1] mr_alloc: 0
[devid 1] mr_dealloc: 0
[devid 1] cq_alloc: 1
[devid 1] cq_dealloc: 0
[devid 1] qp_alloc: 1
[devid 1] qp_dealloc: 0
[devid 1] pd_active: 1
[devid 1] mr_active: 0
[devid 1] cq_active: 1
[devid 1] qp_active: 1
[devid 1] aeqe: 0
[devid 1] ceqe: 0
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| pd\_alloc | 已分配的PD数量。 |
| pd\_dealloc | 已释放的PD数量。 |
| mr\_alloc | 已分配的MR数量。 |
| mr\_dealloc | 已释放的MR数量。 |
| cq\_alloc | 已分配的CQ数量。 |
| cq\_dealloc | 已释放的CQ数量。 |
| qp\_alloc | 已分配的QP数量。 |
| qp\_dealloc | 已释放的QP数量。 |
| pd\_active | 活跃的PD数量。 |
| mr\_active | 活跃的MR数量。 |
| cq\_active | 活跃的CQ数量。 |
| qp\_active | 活跃的QP数量。 |
| aeqe | 活跃的aeqe数量。 |
| ceqe | 活跃的ceqe数量。 |

---

## 获取DCQCN的status信息

##### 命令格式

hccn_tool [-i %d] -dcqcn -g status

##### 功能说明

获取DCQCN的启用状态信息和算法模式信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-dcqcn | 指定DCQCN。 |
| \-g | 获取属性。 |
| status | 启用状态。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -dcqcn -g status

获取芯片0的status信息。

```
dcqcn enable status: enable
dcqcn enable alg mode: 0
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| dcqcn enable status | 启用状态。enable或disable。 |
| dcqcn enable alg mode | 算法模式。0或1。 0：DCQCN；1：预留。 |

---

## 获取DCQCN的cnp_dscp信息

##### 命令格式

hccn_tool [-i %d] -dcqcn -g cnp_dscp

##### 功能说明

获取DCQCN的cnp_dscp信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-dcqcn | 指定DCQCN。 |
| \-g | 获取属性。 |
| cnp\_dscp | CNP的DSCP报文优先级。合理范围：0~63。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -dcqcn -g cnp_dscp

获取芯片0的cnp_dscp信息。

```
cnp_dscp : 20
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| cnp\_dscp | CNP的DSCP报文优先级。 |

---

## 获取DCQCN的算法参数信息

##### 命令格式

hccn_tool [-i %d] -dcqcn -g param [alg_mode %d]

##### 功能说明

获取DCQCN的算法参数信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-dcqcn | 指定DCQCN。 |
| \-g | 获取属性。 |
| param | 参数信息。 |
| alg\_mode | 算法模式。取值0、1，默认值为0。 0：DCQCN；1：预留。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -dcqcn -g param alg_mode 0

获取芯片0的算法参数信息。

```
f              : 5
g_shift        : 7
alpha_min     : 64
tkp_shift      : 3
max_speed      : 200000
ai             : 100
tmp_shift      : 6
alp            : 32
cnp_time       : 10
alpha_shift    : 10
alg_mode       : 0
max_des_shift  : 7
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| f | Fast Recover迭代计数。 |
| g\_shift | 用来更新α的参数g的偏移。 |
| alpha\_min | 由命令字al配置，α的最小值。 |
| tkp\_shift | 由命令字tkp配置，token桶更新周期的偏移，例如配置为8，则为2的8次方。 |
| max\_speed | DCQCN目标速率的上限值（和实际发送最大速率有一定比例关系）。 |
| ai | 目标速率的固定步长。 |
| tmp\_shift | 由命令字tmp配置，升速周期的偏移。 |
| alp | α更新周期。 |
| cnp\_time | CNP过滤周期。 |
| alpha\_shift | 由命令字alp\_shift配置，α初始值的偏移。 |
| alg\_mode | 算法模式。0或1。 0：DCQCN；1：预留。 |
| max\_des\_shift | 每次降速可以达到的最大比例为1\-(2max\_des\_shift/1024)，例如配置为9，则对应的最大降速比例为1/2。 |

---

## 获取网口down时刻DFX信息

##### 命令格式

hccn_tool [-i %d] -down_data -g

##### 功能说明

获取网口down时刻DFX信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-down\_data | 指定网口历史down状态属性。 |
| \-g | 获取属性。 |

##### 使用指南

网口历史link down信息最多记录5次，对应[time 0]~[time 4]，[time 0]为最近一次网口down时刻DFX信息。仅有网口从up变为down的操作后才会有down_data记录。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -down_data -g

获取芯片0的网口历史down信息。

```
...
[devid 0]link down record :
[time 0] =======================
[time 0] ber_cnt          : 0x0
[time 0] err_block_cnt    : 0x0
[time 0] e_blk_cnt        : 0x0
[time 0] dec_err_blk_cnt  : 0x0
[time 0] test_err_cnt     : 0x0
[time 0] lane_bip_err_cnt : 0x0
[time 0] pcs_link         : 0x0
[time 0] mac_link         : 0x0
[time 0] rf_lf            : 0x1
...
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| link down record | 网口down时刻DFX信息。 |
| ber\_cnt | 比特错误统计。 |
| err\_block\_cnt | 错误块计数。 |
| e\_blk\_cnt | 错误CODE(/E/)统计。 |
| dec\_err\_blk\_cnt | 解码错误块统计。 |
| test\_err\_cnt | 测试错误统计。 |
| lane\_bip\_err\_cnt | bip错误统计。 |
| pcs\_link | PCS层link状态。 |
| mac\_link | MAC层link状态。 |
| rf\_lf | remote fault或local fault，即远端错误或本端错误。 |

---

## 获取路由途径和各网关响应时间

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -traceroute [reset] -g [-m %d] [-t %d] [-sport %d] [-w %d] [-dport %d] [-d %s]

- IPv6命令如下：
  hccn_tool [-i %d] -traceroute [reset] -inet6 -g [-m %d] [-t %d] [-sport %d] [-w %d] [-dport %d] [-d %s]

##### 功能说明

配置探测报文参数，获取路由途径和各网关响应时间。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-traceroute | 指定traceroute属性。 |
| \-inet6（可选） | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-g | 获取属性。 |
| \-m（可选） | 探测报文的最大跳数。默认为30，取值范围：1~255。 |
| \-t（可选） | IPv4设置TOS优先级，默认为0，数值越大优先级越高，取值范围：0~63。 IPv6设置流量控制值，默认为0，取值范围：0~255。 |
| \-sport（可选） | 设置源端口号。默认值为大于30000的随机值，取值范围：0~65535。设置为0时，系统会使用大于30000的随机值。 |
| \-w（可选） | 设置等待探测响应的时间。默认为3，取值范围：1~60，单位：s。 |
| \-d | 目标主机IP。 |
| reset（可选） | 终止device侧traceroute所有后台进程，当traceroute测试异常时使用此指令结束device侧进程。 命令格式为：hccn\_tool [\-i %d] \-traceroute reset |
| \-dport（可选） | 设置目的端口号。默认值为大于30000的随机值，取值范围：0~65535。设置为0时，系统会使用大于30000的随机值。 |

##### 使用指南

- 防止由于ICMP报文被丢弃出现traceroute指令停止响应的情况，IPv4的两条指令之间建议间隔3s执行。
- 若强制中断host侧指令或执行指令时提示“Traceroute is running, please kill the running process and start a new one.”，则需执行hccn_tool [-i %d] -traceroute reset命令结束device侧进程，-i参数的值可根据实际情况替换为对应的设备ID。
- Traceroute指令结束后，建议使用reset指令结束device侧相关进程，防止进程持续运行影响NPU性能。
- Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持IPv6命令。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例：
hccn_tool -i 0 -traceroute -g -m 5 -t 8 -sport 40000 -w 4 -dport 30000 -d 172.16.2.2
执行如上命令获取芯片0到172.16.2.2的路由途径信息，等待路由探测结束。

  - 执行成功返回如下回显信息。

```
traceroute to 172.16.2.2 (172.16.2.2), 5 hops max, 46 byte packets
1  172.16.2.2 (172.16.2.2)  0.139 ms  0.033 ms  0.023 ms
2  *  *  *
```

  - 执行异常可通过以下命令主动终止device侧OS的traceroute进程。
    hccn_tool [-i %d] -traceroute reset

- IPv6使用示例：
  命令中的20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34需替换为实际的IPv6地址。

  hccn_tool -i 0 -traceroute -inet6 -g -m 255 -t 1 -sport 3000 -w 1 -dport 30000 -d 20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34

  获取芯片0到20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34的路由途径信息，等待路由探测结束。

  执行成功返回如下回显信息。

```
traceroute to 20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34 (20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34), 255 hops max, 80 byte packets
1  20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34%eth3 (20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34%eth3)  0.067 ms  0.040 ms  0.035 ms
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| 172.16.2.2 | 目标NPU名称，默认为IP地址。 |
| (172.16.2.2) | 目标NPU的IP。 |
| hops max | 最大路由跳数。 |
| 0.139 ms | 发送的UDP报文的响应时间。 |
| packets | 发送的数据包大小。 |
| 序号1 | 报文经过的跳数为1。 |
| \* | 目标IP不可达或响应的ICMP报文被拦截。 |

---

## 获取网口扩展统计信息

##### 命令格式

hccn_tool [-i %d] -stat_extra -g

##### 功能说明

获取网口扩展统计信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-stat\_extra | 指定网口扩展统计信息。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -stat_extra -g

获取芯片0的网口扩展统计信息。

```
extra statistics info:
cw_total_cnt           : 0
cw_before_correct_cnt  : 0
cw_correct_cnt         : 0
cw_uncorrect_cnt       : 0
cw_bad_cnt             : 0
trans_total_bit        : 0
cw_total_correct_bit   : 0
rx_full_drop_cnt       : 0
pcs_err_cnt            : 0
rx_send_app_good_pkts  : 0
rx_send_app_bad_pkts   : 0
correcting_bit_rate    : 0
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| cw\_total\_cnt | 码字总数。 |
| cw\_before\_correct\_cnt | 码字纠前误码统计。 |
| cw\_correct\_cnt | 码字可纠误码统计。 |
| cw\_uncorrect\_cnt | 码字不可纠误码统计。 |
| cw\_bad\_cnt | cw\_bad事件次数。 |
| trans\_total\_bit | 传输的总bit数。 |
| cw\_total\_correct\_bit | 码字可纠的总bit数。 |
| rx\_full\_drop\_cnt | 接收方向buffer满后的丢包计数。 |
| pcs\_err\_cnt | PCS层错误块计数。 |
| rx\_send\_app\_good\_pkts | 发送到APP侧的好帧总数，不包括fc\-consumed\-error帧。fc\-consumed\-error：MAC发送标记了abort的流控帧。 |
| rx\_send\_app\_bad\_pkts | 发送到APP侧的坏帧或fc\-consumed\-error帧总数。 |
| correcting\_bit\_rate | 可纠比特率。correcting\_bit\_rate = cw\_total\_correct\_bit / trans\_total\_bit，码字可纠的总bit数占传输的总bit数的比例。 |

---

## 获取IP rule规则

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -ip_rule -g

- IPv6命令如下：
  hccn_tool [-i %d] -ip_rule -inet6 -g

##### 功能说明

获取IP rule规则。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-ip\_rule | 指定IP rule。 |
| \-inet6 | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv6使用示例：
  hccn_tool -i 0 -ip_rule -inet6 -g

  获取芯片0的IP rule规则。

```
ip rule ipv6 table:
0:	from all lookup local
32757:	from ::2:300:10:0:df00:300 lookup main
32759:	from ::2:300:10:0:df00:300 lookup 102
32760:	from ::2:300:10:0:df00:300 lookup 101
32761:	from ::2:300:10:0:df00:300 lookup 104
32762:	from ::2:300:10:0:df00:300 lookup 102
32763:	from ::2:300:10:0:df00:300 lookup 103
32764:	from ::2:300:10:0:df00:300 lookup 100
32765:	from ::2:300:10:0:df00:300 lookup 100
32766:	from all lookup main
```

- IPv4使用示例：
  hccn_tool -i 0 -ip_rule -g

  获取芯片0的IP rule规则。

```
ip rule table:
0:      from all lookup local
32765:  from 172.16.100.116 lookup 116
32766:  from all lookup main
32767:  from all lookup default
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| ip rule ipv6 table | IPv6规则表。 |
| ip rule table | IPv4规则表。 |

---

## 获取IP route表项

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -ip_route -g [table %d]

- IPv6命令如下：
  hccn_tool [-i %d] -ip_route -inet6 -g [table %d]

##### 功能说明

获取IP route表项。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-ip\_route | 指定IP route。 |
| \-inet6 | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-g | 获取属性。 |
| table | 指定路由表的位置。取值范围为0~255，默认值为254（即main表：主路由表）。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv6使用示例：
  hccn_tool -i 0 -ip_route -inet6 -g table 254

  获取芯片0的IP route规则。

```
ip route ipv6 table:
fe80::/64 dev end0v0 proto kernel metric 256 pref medium
```

- IPv4使用示例：
  hccn_tool -i 0 -ip_route -g table 116

  获取芯片0的IP route规则。

```
ip route table:
172.16.100.0 via 172.16.100.116 dev eth0
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| ip route ipv6 table | IPv6路由表项。 |
| ip route table | IPv4路由表项。 |

---

## 获取CDR厂家、型号、固件版本号及其它信息

##### 命令格式

hccn_tool [-i %d] -scdr -g

##### 功能说明

获取CDR厂家、型号、固件版本号及其它信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-scdr | 指定SCDR属性。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -scdr -g

获取芯片0的CDR厂家、型号、固件版本号及其它信息。例如，以Huawei CDR芯片厂家为例。

```
CDR info:
Manufacturer:  Huawei
Chip Model  :  SD5901L
Chip Version: x.x.x.x - x.x.x.x
Reset Switch: disable
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| CDR info | CDR信息。 |
| Manufacturer | CDR芯片厂家。有“Huawei”和“HUYANG024”两种芯片厂家。 |
| Chip Model | CDR芯片型号。 |
| Chip Version | CDR固件版本号。 |
| Reset Switch | CDR复位自恢复开关状态，自恢复开为“enable”，自恢复关为“disable”，默认为“disable”。 |

---

## 获取本端LLDP接口

##### 命令格式

hccn_tool [-i %d] -local_lldp -g

##### 功能说明

获取本端LLDP信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-local\_lldp | 指定本端LLDP属性。 |
| \-g | 获取属性。 |

##### 使用指南

当网口link状态为down时不支持查询，如配置网口队列优先级与TC的映射命令或配置启用PFC优先级队列命令配置未生效等。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -local_lldp -g

获取芯片0的LLDP信息。

```
Chassis ID TLV
MAC: e0:0c:e5:f4:41:fd
Port ID TLV
MAC: e0:0c:e5:f4:41:fd
Time to Live TLV
120
Port Description TLV
Interface   3 as eth5
System Name TLV
hw
System Description TLV
AscendNPU Linux hw 5.15.0-25-generic #25-Ubuntu SMP Wed Mar 30 15:54:22 UTC 2022 x86_64
Management Address TLV
IPv4: 172.16.10.6
Ifindex: 3
Link Aggregation TLV
Aggregation not capable
Currently not aggregated
Aggregated Port ID: 0
Maximum Frame Size TLV
8210
IEEE 8021QAZ ETS Configuration TLV
Willing: yes
CBS: not supported
MAX_TCS: 4
PRIO_MAP: 0:3 1:3 2:3 3:2 4:2 5:1 6:0 7:3
TC Bandwidth: 0% 30% 30% 40% 0% 0% 0% 0%
TSA_MAP: 0:strict 1:ets 2:ets 3:ets 4:strict 5:strict 6:strict 7:strict
IEEE 8021QAZ PFC TLV
Willing: no
MACsec Bypass Capable: no
PFC capable traffic classes: 4
PFC enabled: 4
End of LLDPDU TLV
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Chassis ID TLV | 标识发送设备的桥MAC地址。 |
| MAC | MAC地址。 |
| Port ID TLV | 标识LLDPDU发送端的接口。有MAC和Ifname两种类型可配置。 |
| Time to Live TLV | 标识本设备信息在邻居节点上的存活时间。 |
| Port Description TLV | 标识以太网接口的描述信息。 |
| System Name TLV | 标识设备的名称。 |
| System Description TLV | 标识系统描述信息。 |
| Management Address TLV | 标识管理地址。 |
| IPv4 | IPv4地址。 |
| Ifindex | 接口索引号。 |
| Link Aggregation TLV | 标识接口是否支持链路聚合以及是否已启用链路聚合。 |
| Aggregated Port ID | 聚合端口标识符。 |
| Maximum Frame Size TLV | 标识接口支持的最大帧长度，取接口的最大传输单元MTU。 |
| IEEE 8021QAZ ETS Configuration TLV | 标识接口是否支持以及是否启用IEEE 8021QAZ ETS协议。 |
| Willing | 设备是否愿意接受和处理ETS配置。 |
| CBS | 设备允许在规定时间间隔内发送的最大数据量。 |
| MAX\_TCS | 设备支持的最大流量类别数。 |
| PRIO\_MAP | 用于将以太网帧的优先级映射到ETS的流量类别。 |
| TC Bandwidth | TC的带宽分配。 |
| TSA\_MAP | TC的调度算法。 |
| IEEE 8021QAZ PFC TLV | 标识接口是否支持以及是否启用IEEE 8021QAZ PFC协议。 |
| MACsec Bypass Capable | 是否启用MACsec的旁路。 |
| PFC capable traffic classes | 帧转发控制的流量类别。 |
| PFC enabled | PFC启用。 |
| End of LLDPDU TLV | 标识LLDPDU结束。 |
| TLV：TLV是组成LLDPDU（LLDP Data Unit）的最小单元，表示一个对象的类型、长度和信息。每个TLV代表设备的一种信息，例如设备ID、接口ID、管理地址等都各自对应Chassis ID TLV、Port ID TLV、Management Address TLV等固定的TLV。LLDPDU：LLDP数据单元，LLDP信息交换的主体。 | TLV：TLV是组成LLDPDU（LLDP Data Unit）的最小单元，表示一个对象的类型、长度和信息。每个TLV代表设备的一种信息，例如设备ID、接口ID、管理地址等都各自对应Chassis ID TLV、Port ID TLV、Management Address TLV等固定的TLV。LLDPDU：LLDP数据单元，LLDP信息交换的主体。 |

---

## 获取FEC错误直方统计信息

##### 命令格式

hccn_tool [-i %d] -fec_err -g

##### 功能说明

获取FEC错误直方统计信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-fec\_err | 指定FEC错误直方统计信息。 |
| \-g | 获取属性。 |

##### 使用指南

- 该命令获取的FEC错误直方统计信息为当前命令执行到上一次命令执行时间间隔内的统计值，即每次读取后清除。
- 当光模块不在位或网口down时，FEC错误直方图统计信息值不会增加。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -fec_err -g

获取芯片0的FEC错误直方统计信息。

```
Number of all CW
cw_dec_all_cnt: 0
----------------------------
Number of uncorrectable CW
cw_fail_err_cnt: 0
----------------------------
Number of correctable CW
cw1_sym_err_cnt : 0
cw2_sym_err_cnt : 0
cw3_sym_err_cnt : 0
cw4_sym_err_cnt : 0
cw5_sym_err_cnt : 0
cw6_sym_err_cnt : 0
cw7_sym_err_cnt : 0
cw8_sym_err_cnt : 0
cw9_sym_err_cnt : 0
cw10_sym_err_cnt: 0
cw11_sym_err_cnt: 0
cw12_sym_err_cnt: 0
cw13_sym_err_cnt: 0
cw14_sym_err_cnt: 0
cw15_sym_err_cnt: 0
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| cw\_dec\_all\_cnt | 码字总数，包含正确和错误码字数。 |
| cw\_fail\_err\_cnt | 不可纠错误码字数。 |
| cw1\_sym\_err\_cnt~cw15\_sym\_err\_cnt | 可纠1~15个字符错误码字数。 |

---

## 获取降lane开关与实际状态

##### 命令格式

hccn_tool [-i %d] -auto_downgrade -g

##### 功能说明

获取降lane开关与实际状态。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-auto\_downgrade | 指定降lane属性。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -auto_downgrade -g

获取芯片0的降lane开关与实际状态。

```
setting          : enable
ability          : support
filter time      : 7 s
downgrade status : not downgrade
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| setting | 开关状态。 enable：开启。 disable：关闭。 |
| ability | 光模块降lane支持能力。 support：支持。 not support：不支持。 |
| filter time | 滤抖时间，24.1.RC3.3及之后默认为7s。 |
| downgrade status | 降lane状态。 not downgrade：未降lane。 downgrade success：降lane成功。 downgrade failure：降lane失败。 |

---

## 获取PFC反压持续累计时间以及检测计数

##### 命令格式

hccn_tool [-i %d] -pfc_stat -g

##### 功能说明

获取设备发送端/接收端每一个优先级队列暂停发送数据的持续累计时间以及PFC风暴检测watchdog的告警和差错计数。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-pfc\_stat | 指定PFC统计信息。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -pfc_stat -g

获取芯片0发送端/接收端每一个优先级队列暂停发送数据的持续累计时间以及PFC风暴检测watchdog的告警和差错计数。

```
tx_pfc0_duration_time=0.000ms
tx_pfc1_duration_time=0.000ms
tx_pfc2_duration_time=0.000ms
tx_pfc3_duration_time=0.000ms
tx_pfc4_duration_time=0.000ms
tx_pfc5_duration_time=0.000ms
tx_pfc6_duration_time=0.000ms
tx_pfc7_duration_time=0.000ms
rx_pfc0_duration_time=0.000ms
rx_pfc1_duration_time=0.000ms
rx_pfc2_duration_time=0.000ms
rx_pfc3_duration_time=0.000ms
rx_pfc4_duration_time=0.000ms
rx_pfc5_duration_time=0.000ms
rx_pfc6_duration_time=0.000ms
rx_pfc7_duration_time=0.000ms
tx_pfc0_duration_warn_cnt: 0
tx_pfc1_duration_warn_cnt: 0
tx_pfc2_duration_warn_cnt: 0
tx_pfc3_duration_warn_cnt: 0
tx_pfc4_duration_warn_cnt: 0
tx_pfc5_duration_warn_cnt: 0
tx_pfc6_duration_warn_cnt: 0
tx_pfc7_duration_warn_cnt: 0
tx_pfc0_duration_err_cnt: 0
tx_pfc1_duration_err_cnt: 0
tx_pfc2_duration_err_cnt: 0
tx_pfc3_duration_err_cnt: 0
tx_pfc4_duration_err_cnt: 0
tx_pfc5_duration_err_cnt: 0
tx_pfc6_duration_err_cnt: 0
tx_pfc7_duration_err_cnt: 0
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| tx\_pfc0\_duration\_time~tx\_pfc7\_duration\_time | 在当前PFC优先级队列中，对端停止发送数据包到设备的持续累计时间。 |
| rx\_pfc0\_duration\_time~rx\_pfc7\_duration\_time | 在当前PFC优先级队列中，设备停止发送数据包到对端的持续累计时间。 |
| tx\_pfc0\_duration\_warn\_cnt~tx\_pfc7\_duration\_warn\_cnt | 在当前PFC优先级队列中，在已配置的检测周期下，PFC风暴watchdog两次检测TX方向PFC反压累计时间差与检测间隔的比超过告警门限的次数。 |
| tx\_pfc0\_duration\_err\_cnt~tx\_pfc7\_duration\_err\_cnt | 在当前PFC优先级队列中，在已配置的检测周期下，PFC风暴watchdog两次检测TX方向PFC反压累计时间差与检测间隔的比超过差错门限的次数。 |

---

## 查询TC统计信息

##### 命令格式

hccn_tool [-i %d] -tc_stat -g

##### 功能说明

查询TC统计信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tc\_stat | 指定TC统计信息。 |
| \-g | 获取属性。 |

##### 使用指南

执行重启、复位等操作，NPU已有的TC统计信息会清零。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -tc_stat -g

查询芯片0的TC统计信息。

```
tc packet statistics:
tc_tx_pkt_num[0]:0
tc_rx_pkt_num[0]:0
tc_tx_pkt_num[1]:0
tc_rx_pkt_num[1]:0
tc_tx_pkt_num[2]:0
tc_rx_pkt_num[2]:0
tc_tx_pkt_num[3]:0
tc_rx_pkt_num[3]:0
tc_tx_pkt_num[4]:0
tc_rx_pkt_num[4]:0
tc_tx_pkt_num[5]:0
tc_rx_pkt_num[5]:0
tc_tx_pkt_num[6]:0
tc_rx_pkt_num[6]:0
tc_tx_pkt_num[7]:0
tc_rx_pkt_num[7]:0
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| tc\_tx\_pkt\_num[0] | 编号为0的TC的累计发送的流量包数量。 |
| tc\_rx\_pkt\_num[0] | 编号为0的TC的累计接收的流量包数量。 |

---

## 查询QP context信息

##### 命令格式

hccn_tool [-i %d] -qp_info -g

##### 功能说明

查询QP context信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-qp\_info | 指定QP context信息。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -qp_info -g

查询芯片0当前所有活跃QP的Context信息。

```
qpn    status    type   dst_qpn          ip                             src_port     send_psn        recv_psn
1        3        0       2           x.x.x.x                             4791           0            12643537
total_qp_count: 1
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| qpn | 源QP编号。 |
| status | QP状态。值为0~6，0：Reset；1：Initialize；2：Ready To Receive；3：Ready To Send；4：Send Queue Drained；5：Send Queue Error；6：Error。其中1~6表示活跃状态。 |
| type | QP类型。 |
| dst\_qpn | 目标QP编号。 |
| ip | 目标IP地址。 |
| src\_port | 源UDP端口号。 |
| send\_psn | 发送端PSN。 |
| recv\_psn | 接收端PSN。 |
| total\_qp\_count | 活跃的QP总数。 |

---

## 查询HiLink信息

##### 命令格式

hccn_tool [-i %d] -hilink_info [-t %d]

##### 功能说明

查询HiLink信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-hilink\_info | 指定HiLink信息。 |
| \-t | type类型，用于指定稳态查询或闪断记录查询模式，取值0、1。 0：稳态查询，实时获取寄存器信息。 1：闪断记录查询，输出上一次闪断时的寄存器信息。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -hilink_info -t 0

实时获取芯片0的HiLink信息。

```
---------------------lane 0 info------------------------
pll 0 out of lock: 0
pll 1 out of lock: 0
pll 0 pwrdb trigger: 1
pll 1 pwrdb trigger: 1
pll 0 ref clk sel: 1
pll 0 core clk divrstn: 1
heh: 415
snr metric msb: 9
snr metric lsb: 17321
snr metric his min msb: 0
snr metric his min lsb: 2090
snr cycles: 1463
txfir post sign: 0
txfir post: 0
txfir pre sign: 1
txfir pre: 9
tx drv hswing en: 1
tx drv hswing cs p: 7
tx drv hswing cs m: 7
txcp dcd adj: 3
txcp dcd adj sign: 1
txpwrdb: 1
txratemode: 0
txalignmode: 0
txphsval: 46
rxpwrdb: 1
rxratemode: 0
boost index: 14
boost vals[0]: 9
boost vals[1]: 63
boost vals[2]: 0
boost vals[3]: 40
boost vals[4]: 3
boost vals[5]: 6
boost vals[6]: 2
boost vals[7]: 6
boost vals[8]: 6
rx ctle st1 agc: 12
cdrphscodeout: 99
cdrphasegain: 3
cdrvcogain: 3
cdr2ndlpcfg: 1
cdrfreqgain: 2
cursorconfig: 2
integrator out: 64
cs calib en api: 1
cs calib status api: 1
ds calib en api: 0
dc calib status api: 1
init apapt en api: 1
init apapt status api: 1
cont apapt en api: 1
cont apapt status api: 1
ds state api: 4
los det status api: 0
lms los det status api: 0
cdr los det status api: 0
rnd los det status api: 0
los history status api: 1
lms los history status api: 0
cdr los history status api: 0
rnd los history status api: 1
ds rx insertion loss api: 24
ds power mode api: 0
rx ctle st1 offset: 45
dp coef read indx: 4
...
```

##### 输出说明

该命令的详细回显信息请联系华为技术支持工程师获取。

---

## 查询BAD_THD阈值

##### 命令格式

hccn_tool [-i %d] -bad_thd -g

##### 功能说明

获取BAD_THD阈值。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-bad\_thd | 指定BAD\_THD信息。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -bad_thd -g

获取芯片0的BAD_THD阈值。

```
cw_bad_cnt_thd: 3
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| cw\_bad\_cnt\_thd | 连续错包触发link down的水线值，即连续错包超过cw\_bad\_cnt\_thd会触发端口link down。 |

---

## 查询PFC风暴检测watchdog信息

##### 命令格式

hccn_tool [-i %d] -pfc_storm -g

##### 功能说明

查询PFC风暴watchdog的配置参数，包括工作模式、PFC自动关闭时间、风暴检测周期、告警门限、差错门限。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-pfc\_storm | 指定pfc\_storm。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -pfc_storm -g

查询芯片0的PFC风暴watchdog信息。

```
Config info:
mode: 0 [Disable PFC storm detection]
close_time: 100 ms
detect_period: 2.0 s
warn_threshold: 50%
err_threshold: 90%
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| mode | PFC风暴watchdog工作模式。mode 0、1、2的回显如下： mode: 0 [Disable PFC storm detection] mode: 1 [Only warn and err counts are counted, and no closing action is performed] mode: 2 [Enable PFC storm detection] |
| close\_time | PFC自动关闭时间。 |
| detect\_period | 风暴检测周期。 |
| warn\_threshold | 告警门限。 |
| err\_threshold | 差错门限。 |

---

## 查询CA证书信息

##### 命令格式

hccn_tool -i %d -tlsca -showcert { alias %s | all }

##### 功能说明

查询设备CA证书库中的CA证书信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tlsca | 指定CA证书库功能。 |
| \-showcert | 指定查询CA证书库中的CA证书信息。 |
| alias | 指定查询CA证书库中别名对应的CA证书，长度为1~63，可在大写字母、小写字母、数字、中划线、下划线格式中任选一种或几种或全部。 |
| all | 查询该设备CA证书库中的所有CA证书。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- 查询芯片0的CA证书库中别名为2041_CA1的CA证书。hccn_tool -i 0 -tlsca -showcert alias 2041_CA1

```
dev_id:0, alias:2041_CA1, info:
subject[/C=CN/O=Huawei/CN=Huawei Equipment CA]
issuer[/C=CN/O=Huawei/CN=Huawei Equipment CA]
start_time[Tue Dec 12 14:12:11 2011 GMT]
end_time[Thu Nov 28 14:12:11 2041 GMT]
```

- 查询芯片0的CA证书库中的所有CA证书信息。
  hccn_tool -i 0 -tlsca -showcert all

```
dev_id:0, alias:2041_CA1, info:
subject[/C=CN/O=Huawei/CN=Huawei Equipment CA]
issuer[/C=CN/O=Huawei/CN=Huawei Equipment CA]
start_time[Tue Dec  6 07:34:23 2011 GMT]
end_time[Thu Nov 28 07:34:23 2041 GMT]
dev_id:0, alias:2041_CA2, info:
subject[/C=CN/O=Huawei/CN=Huawei IT Product CA]
issuer[/C=CN/O=Huawei/CN=Huawei Equipment CA]
start_time[Tue Oct 18 06:50:53 2016 GMT]
end_time[Sat Oct 12 06:50:53 2041 GMT]
dev_id:0, alias:2071_CA1, info:
subject[/O=Huawei/CN=Huawei RSA Equipment Root CA 2]
issuer[/O=Huawei/CN=Huawei RSA Equipment Root CA 2]
start_time[Sat Jul 31 13:01:18 2021 GMT]
end_time[Fri Jul 31 13:01:18 2071 GMT]
dev_id:0, alias:2071_CA2, info:
subject[/C=CN/O=Huawei/CN=Huawei Computing RSA-PSS Equipment CA 1]
issuer[/O=Huawei/CN=Huawei RSA Equipment Root CA 2]
start_time[Thu Jul 20 13:25:03 2023 GMT]
end_time[Thu Jul 30 13:25:03 2071 GMT]
dev_id:0, alias:2099_CA1, info:
subject[/C=CN/O=Huawei/CN=Huawei RSA-PSS Equipment Root CA 1]
issuer[/C=CN/O=Huawei/CN=Huawei RSA-PSS Equipment Root CA 1]
start_time[Wed Sep 11 07:02:31 2024 GMT]
end_time[Wed Dec 30 07:02:31 2099 GMT]
dev_id:0, alias:2099_CA2, info:
subject[/C=CN/O=Huawei/CN=Huawei Computing RSA-PSS Equipment CA 2]
issuer[/C=CN/O=Huawei/CN=Huawei RSA-PSS Equipment Root CA 1]
start_time[Thu Sep 19 13:33:25 2024 GMT]
end_time[Tue Dec 29 13:33:25 2099 GMT]
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| dev\_id | 设备ID。 |
| alias | CA证书库中CA证书的别名，例如2041\_CA1。 |
| info | 用户证书信息。 |
| subject | TLS证书持有者的身份信息。 |
| issuer | TLS证书颁发机构。 |
| start\_time | TLS证书开始时间。 |
| end\_time | TLS证书结束时间。 |

---

## 查询CDR寄存器信息

##### 命令格式

hccn_tool -i %d -scdr -reg_read address %s [nums %s]

##### 功能说明

查询CDR寄存器信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-scdr | 指定SCDR属性。 |
| \-reg\_read | 指定读取寄存器。 |
| address | 寄存器地址，地址格式需为十六进制，以0x或0X开头，取值范围为：0x02000000~0x02079FFF、0x04000000~0x0400FFFF、0x08000000~0x080FFFFF，该地址值需能被4整除。 |
| nums | 连续读取的寄存器地址个数，取值范围为：1~62。不指定该参数值时，默认为1。 |

##### 使用指南

使用获取CDR厂家、型号、固件版本号及其它信息命令查看回显“Manufacturer”字段值为“HUYANG024”，支持使用该命令功能。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -scdr -reg_read address 0x08090288 nums 17

获取芯片0的CDR寄存器信息。

```
The valid result of the reg read address from 0x8090288  to 0x80902c8  is as follows:
+====================================================================================+
| start address:0x8090288               nums:17                                      |
+=========+==============+==============+==============+==============+==============+
| address | 0x8090288    | 0x809028c    | 0x8090290    | 0x8090294    | 0x8090298    |
|  value  | 0x1020f01    | 0x0          | 0x0          | 0x0          | 0x0          |
+=========+==============+==============+==============+==============+==============+
| address | 0x809029c    | 0x80902a0    | 0x80902a4    | 0x80902a8    | 0x80902ac    |
|  value  | 0x0          | 0x0          | 0x0          | 0x0          | 0x0          |
+=========+==============+==============+==============+==============+==============+
| address | 0x80902b0    | 0x80902b4    | 0x80902b8    | 0x80902bc    | 0x80902c0    |
|  value  | 0x0          | 0x0          | 0x0          | 0x0          | 0x0          |
+=========+==============+==============+==============+==============+==============+
| address | 0x80902c4    | 0x80902c8    | NA           | NA           | NA           |
|  value  | 0x0          | 0x0          | NA           | NA           | NA           |
+=========+==============+==============+==============+==============+==============+
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| start address | 起始寄存器地址。 |
| nums | 读取的寄存器地址个数。 |
| address | 寄存器地址。 |
| value | 寄存器值。 |

---

## Dump光模块寄存器信息到日志

##### 命令格式

hccn_tool -i %d -optical -dump all

##### 功能说明

Dump光模块的寄存器信息到日志。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-optical | 指定光模块属性。 |
| \-dump | 指定dump属性，读取光模块寄存器信息。 |
| all | 获取光模块的所有寄存器信息，并打印到日志中。 |

##### 使用指南

- 支持在光模块、铜缆、AOC线缆场景下Dump寄存器信息到日志。
- 执行该命令后提示“Cmd executed successfully!”，表示命令执行成功。需执行msnpureport -f搜集NPU侧日志，会在当前路径下生成一个以时间命名的日志文件夹，在该日志文件夹的路径/slog/device-X/debug/device-X的NPU-IMP日志里查看目标寄存器信息。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -optical -dump all

Dump光模块或铜缆的寄存器信息到日志。

```
Cmd executed successfully!
```

##### 输出说明

无。

---

## 获取光模块指定page页的寄存器信息

##### 命令格式

hccn_tool -i %d -optical -dump page %x

##### 功能说明

获取光模块指定page页的寄存器信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-optical | 指定光模块属性。 |
| \-dump | 指定dump属性，读取光模块寄存器信息。 |
| page | 获取光模块指定page页的寄存器信息。page页取值：[0x0~0xFF]。 |

##### 使用指南

- 支持在光模块、铜缆、AOC线缆场景下获取指定page页的寄存器信息。铜缆场景下，仅支持获取page 00h寄存器信息。
- page 00h包含Low Memory和High Memory，其它页仅有High Memory。
**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- hccn_tool -i 0 -optical-dump page 0x0
  获取光模块指定page 00h的寄存器信息。

```
Dump Optical Register: Page 00h
Page 00h Low Memory : 0 - 127
[128]: 63 85 00 01 00 32 32 23 00 00 42 68 07 d0 24 f0
[144]: 68 00 46 00 00 00 9d 18 00 fa 77 2a 02 07 06 03
[160]: 07 09 3d 57 0f 8f 80 44 44 00 00 00 00 00 00 00
[176]: 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
[192]: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
[208]: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
[224]: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
[240]: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 78
Page 00h High Memory : 128 - 255
[128]: 63 85 00 01 00 32 32 23 00 00 42 68 07 d0 24 f0
[144]: 68 00 46 00 00 00 9d 18 00 fa 77 2a 02 07 06 03
[160]: 07 09 3d 57 0f 8f 80 44 44 00 00 00 00 00 00 00
[176]: 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
[192]: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
[208]: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
[224]: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
[240]: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 78
```

- hccn_tool -i 0 -optical-dump page 0x1
  获取光模块指定page 01h的寄存器信息。

```
Dump Optical Register: Page 01h
Page 01h : 128 - 255
[128]: 63 85 00 01 00 32 32 23 00 00 42 68 07 d0 24 f0
[144]: 68 00 46 00 00 00 9d 18 00 fa 77 2a 02 07 06 03
[160]: 07 09 3d 57 0f 8f 80 44 44 00 00 00 00 00 00 00
[176]: 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
[192]: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
[208]: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
[224]: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
[240]: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 78
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Dump Optical Register | 指定page页的寄存器信息。 |

---

## 获取光模块DFX配置信息

##### 命令格式

hccn_tool -i %d -optical -g dfx_cfg

##### 功能说明

获取光模块DFX配置信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-optical | 指定光模块属性。 |
| \-g | 获取属性。 |
| dfx\_cfg | DFX配置信息。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -optical -g dfx_cfg

获取光模块DFX配置信息。

```
loopback status   : host side input loopback mode
tx disable status : 0x0
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| loopback status | 存在以下5种状态： no loopback mode：无环回模式。 host side input loopback mode：host侧input环回。 media side output loopback mode：media侧output环回。 host side output loopback mode：host侧output环回。 media side input loopback mode：media侧input环回。 |
| tx disable status | 控制光模块信号发送开关。该值为8bit，每bit表示光模块lane0~lane7开关光情况，1表示关闭光信号，0表示开启光信号。 |

---

## 获取光模块v2信息

##### 命令格式

hccn_tool -i %d -optical -g v2

##### 功能说明

获取光模块v2的信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-optical | 指定光模块属性。 |
| \-g | 获取属性。 |
| v2 | 指定版本号。 |

##### 使用指南

- 执行光模块复位命令后，光模块会进行初始化，初始化过程中不支持获取光模块v2信息。
- 当使用该命令查询到host侧和media侧的字段都为“-”时，存在该光模块不在兼容性列表中的情况，可使用  查询光模块SNR相关信息
命令查看host侧和media侧具体支持情况。host侧或media侧支持，且“Query switch ”为“disable”时，可使用  配置光模块SNR查询开关
命令打开光模块SNR查询开关，再使用获取光模块信息命令获取光模块SNR值。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -optical -g v2

获取芯片0的光模块v2信息。

```
============================================================================================
State-flag Diagnostic Monitoring:
--------------------------------------------------------------------------------------------
Items            Status
--------------------------------------------------------------------------------------------
TxFault Flag     Normal    | Normal    | Normal    | Normal
RxLos Flag       Normal    | Normal    | Normal    | Normal
TxLos Flag       Normal    | Normal    | Normal    | Normal
TxLol Flag       Normal    | Normal    | Normal    | Normal
RxLol Flag       Normal    | Normal    | Normal    | Normal
High power enable reg: enabled
--------------------------------------------------------------------------------------------
============================================================================================
Digital Diagnostic Monitoring:
--------------------------------------------------------------------------------------------
Items                Value       HighAlarm   HighWarn    LowAlarm    LowWarn     Status
Temperature(C)      54.00       80.00       70.00       -10.00      0.00        -
Voltage(V)          3.24        3.63        3.46        2.97        3.13        -
Bias lane0(mA)      7.93        15.00       12.00       0.00        0.00        -
Bias lane1(mA)      7.93        15.00       12.00       0.00        0.00        -
Bias lane2(mA)      7.93        15.00       12.00       0.00        0.00        -
Bias lane3(mA)      7.93        15.00       12.00       0.00        0.00        -
RxPower Lane0(dBm)  1.31        7.00        5.50        -11.40      -8.40       -
RxPower Lane1(dBm)  1.64        7.00        5.50        -11.40      -8.40       -
RxPower Lane2(dBm)  1.53        7.00        5.50        -11.40      -8.40       -
RxPower Lane3(dBm)  1.27        7.00        5.50        -11.40      -8.40       -
TxPower Lane0(dBm)  0.84        7.00        5.50        -8.50       -5.50       -
TxPower Lane1(dBm)  0.91        7.00        5.50        -8.50       -5.50       -
TxPower Lane2(dBm)  1.03        7.00        5.50        -8.50       -5.50       -
TxPower Lane3(dBm)  1.14        7.00        5.50        -8.50       -5.50       -
MediaSNR Lane0(dB)  24.09       -           -           -           -           -
MediaSNR Lane1(dB)  23.68       -           -           -           -           -
MediaSNR Lane2(dB)  23.30       -           -           -           -           -
MediaSNR Lane3(dB)  23.88       -           -           -           -           -
HostSNR Lane0(dB)   -           -           -           -           -           -
HostSNR Lane1(dB)   -           -           -           -           -           -
HostSNR Lane2(dB)   -           -           -           -           -           -
HostSNR Lane3(dB)   -           -           -           -           -           -
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| State\-flag Diagnostic Monitoring | 光模块状态标志监测。 |
| TxFault Flag | 光模块发送端错误标志位。 |
| RxLos Flag | 光模块接收端光功率丢失的标志位。 |
| TxLos Flag | 光模块发送端光功率丢失的标志位。 |
| TxLol Flag | 光模块发送端信号失锁的标志位。 |
| RxLol Flag | 光模块接收端信号失锁的标志位。 |
| High power enable reg | 高功耗启用寄存器状态。 |
| Digital Diagnostic Monitoring | 光模块数据监测。 |
| Temperature(C) | 光模块温度。 |
| Voltage(V) | 光模块电源电压。 |
| Bias lane0(mA) | 偏置电流。 |
| RxPower Lane0(dBm) | 光模块接收功率。 |
| TxPower Lane0(dBm) | 光模块发送功率。 |
| MediaSNR Lane0(dB) | media侧（光侧）信噪比。 |
| HostSNR Lane0(dB) | host侧（电侧）信噪比。 |

---

## 查询网口down告警滤抖时间

##### 命令格式

hccn_tool -i %d -link -g down_fault_time

##### 功能说明

查询网口down告警的滤抖时间。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-link | 指定网口link状态。 |
| \-g | 获取属性。 |
| down\_fault\_time | 网口down事件滤抖时间。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -link -g down_fault_time

获取芯片0的网口down滤抖时间。

```
down_fault_time: 1s
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| down\_fault\_time | 网口down告警的滤抖时间，持续时间小于该值的网口down事件会被视为正常的网口抖动被过滤，不会在npu\-smi和iBMC页面上触发告警，但获取网口link历史状态命令仍会记录所有网口状态变化。 |

---

## 获取CDR重传检测相关信息

##### 命令格式

hccn_tool -i %d -scdr_reset -g

##### 功能说明

获取CDR固件重传检测相关信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-scdr\_reset | 指定CDR固件重传检测。 |
| \-g | 获取属性。 |

##### 使用指南

当表1中的支持情况为Y且使用获取CDR厂家、型号、固件版本号及其它信息命令查询出的“Manufacturer”字段为“HUYANG024”时，支持使用该命令功能。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -scdr_reset -g

获取芯片0的CDR固件重传检测相关信息。

```
delay_time(s): 10s
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| delay\_time(s) | CDR固件重传检测滤抖时间，单位为s。 |

---

## 获取CDR交换板的ESD检测结果

##### 命令格式

hccn_tool -i %d -esd -g

##### 功能说明

获取CDR交换板的ESD检测结果，通过读取CDR芯片的寄存器信息判定是否存在ESD损伤。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-esd | 指定ESD属性。 |
| \-g | 获取属性。 |

##### 使用指南

- 该命令支持使用  获取CDR厂家、型号、固件版本号及其它信息
命令查询“Chip Model”为“HUYANG024”的CDR交换板的ESD检测结果。
- 共用一个CDR的两个NPU芯片物理ID，一个执行该命令查询时，会触发两个的网口状态由“UP”变为“DOWN”，iBMC网管会上报网口闪断相关告警，网口状态恢复为“UP”后告警消除，属于正常现象。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -esd -g

获取芯片0的CDR交换板的ESD检测结果。

```
[WARNING] Running this command will influence another device that shares the same CDR, causing link down and related alerts.
Are you sure you want to continue?(y/n)
y
The status of cdr serdes esd:
Type     Index   ESD Flag        Voltage Offset
host      0      PASS             2
host      1      PASS             0
host      2      PASS             7
host      3      PASS             2
media     0      PASS             2
media     1      PASS             3
media     2      PASS             2
media     3      PASS             1
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Type | 类型，分为CDR Host侧和CDR Media侧。 |
| Index | CDR信号通道序号，Host侧和lane侧为lane0~lane3。 |
| ESD Flag | ESD检测是否通过的标志。 |
| Voltage Offset | 输出电压到mid code预期值的偏移量。 |

---

## 获取诊断模式的状态

##### 命令格式

hccn_tool -i %d -diagnostic -g

##### 功能说明

获取诊断模式的状态。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-diagnostic | 指定诊断模式。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -diagnostic -g

获取芯片0的诊断模式的状态。

```
Diagnostic mode: off
Configured duration: 60 minutes
Remaining time: 0 minutes 0 seconds
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Diagnostic mode | 诊断模式开启状态。 |
| Configured duration | 配置的持续时间。 |
| Remaining time | 当前剩余持续时间。 |

---

## 查询TC服务质量

##### 命令格式

hccn_tool -i %d -tc_qos -g

##### 功能说明

查询TC服务质量。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tc\_qos | 指定TC服务质量。 |
| \-g | 获取属性。 |

##### 使用指南

当网口link状态为down时，不支持查询。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -tc_qos -g

获取芯片0的TC服务质量。

```
TC Bandwidth: 0% 30% 30% 40% 0% 0% 0% 0%
TSA_MAP: 0:strict 1:ets 2:ets 3:ets 4:strict 5:strict 6:strict 7:strict
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| TC Bandwidth | TC的带宽分配。 |
| TSA\_MAP | TC的调度算法。 |

---

## 查询光模块SNR相关信息

##### 命令格式

hccn_tool -i %d -optical_snr -g

##### 功能说明

查询光模块SNR相关信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-optical\_snr | 指定optical\_snr属性。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -optical_snr -g

查询光模块SNR相关信息。

```
Query switch        : disable
Host side ability   : not support
Media side ability  : support
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Query switch | 光模块SNR查询使能开关状态。 |
| Host side ability | 光模块host侧输入SNR检测支持情况。若光模块不在位或光模块处于初始化过程中时，该字段回显为NA。 |
| Media side ability | 光模块media侧输入SNR检测支持情况。若光模块不在位或光模块处于初始化过程中时，该字段回显为NA。 |

---

## 查询预留内存信息

##### 命令格式

hccn_tool -i %d -mem_reserve -g

##### 功能说明

查询Device侧的片上内存资源预留大小。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-mem\_reserve | 指定预留内存。 |
| \-g | 获取属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -mem_reserve -g

查询芯片0的内存预留信息。

```
process Type              :  pdccl
Cur Reserve HBM Size      :  0 MB
Rebooted Reserve HBM Size :  0 MB
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| process Type | 业务类型。 |
| Cur Reserve HBM Size | 当前Device侧生效的预留内存，再次重启前无法更改。 |
| Rebooted Reserve HBM Size | 最后一次调用配置命令生效的预留内存值，重启后可生效。 |

---

## 配置RoCE网卡IP地址和子网掩码

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -ip -s [address %s] [netmask %s]

- IPv6命令如下：
  hccn_tool [-i %d] -ip -inet6 -s [ipv6_address %s] [prefix_length %d]

##### 功能说明

配置RoCE网卡的IP地址、子网掩码。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-ip | 指定IP属性。 |
| \-s | 设置属性。 |
| address | IPv4地址。 |
| netmask | IPv4子网掩码。 |
| \-inet6 | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| ipv6\_address | IPv6地址。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| prefix\_length | IPv6地址的前缀长度。取值范围：0~128。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |

##### 使用指南

- 对于超节点组网场景的产品（参考  如何区分产品超节点组网场景和非超节点组网场景
），子网IP 192.x.x.x用于板内vNIC网络通信使用，不支持配置；对于非超节点组网场景的产品，子网IP 192.168.0.x~192.168.7.x用于板内vNIC网络通信使用，不支持配置。
- 可使用  获取路由表
查询已被Device侧OS使用的网段，已使用的网段不建议配置。
- 不建议配置广播地址和多播地址，否则会导致HCCN Tool roce_test打流不通。
- 因IPv6协议中MTU的最小限制为1280Byte，需在MTU值大于或等于1280Byte时才能配置IPv6，否则会配置失败。
- 使用该命令配置指定NPU的IP时，系统会删除该NPU已配置的与新IP不同网段的gateway、route和IP route。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例：
  hccn_tool -i 0 -ip -s address 172.16.2.10 netmask 255.255.255.0

```
Cmd executed successfully!
```

- IPv6使用示例：
  命令中的20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34需替换为实际的IPv6地址。

  hccn_tool -i 0 -ip -inet6 -s ipv6_address 20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34 prefix_length 64

```
Cmd executed successfully!
```

---

## 配置RoCE网卡默认网关接口

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -gateway -s [gateway %s]

- IPv6命令如下：
  hccn_tool [-i %d] -gateway -inet6 -s [ipv6_gateway %s]

##### 功能说明

设置RoCE网卡的默认网关。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-gateway | 指定网关属性。 |
| \-s | 设置属性。 |
| gateway | 网关IPv4地址。 |
| \-inet6 | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| ipv6\_gateway | 网关IPv6地址。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |

##### 使用指南

- 设置的目标网关必须与当前芯片物理ID IP在同一网段。
- Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持IPv6命令。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例：
  hccn_tool -i 0 -gateway -s gateway 172.16.2.1

```
Cmd executed successfully!
```

- IPv6使用示例：
  命令中的20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxff需替换为实际的IPv6地址。

  hccn_tool -i 0 -gateway -inet6 -s ipv6_gateway 20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxff

```
Cmd executed successfully!
```

---

## 配置网络检测对象IP

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -netdetect -s [address %s]

- IPv6命令如下：
  hccn_tool [-i %d] -netdetect -inet6 -s [ipv6_address %s]

##### 功能说明

配置网络检测对象IP。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-netdetect | 指定网络检测对象IP属性。 |
| \-s | 设置属性。 |
| address | IPv4地址。 |
| \-inet6 | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| ipv6\_address | IPv6地址。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |

##### 使用指南

- Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持IPv6命令。
- 该功能主要用于检测网络状态，当多台服务器进行分布式训练时，可将检测对象IP配置为网段内的网关地址，服务器会定时检测和网关地址通信是否正常，从而实现检测服务器参数面网络状态是否正常的效果。该功能需配合  获取网络健康状态
使用。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例：
  hccn_tool -i 0 -netdetect -s address 172.16.2.11

```
Cmd executed successfully!
```

- IPv6使用示例：
  命令中的20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34需替换为实际的IPv6地址。

  hccn_tool -i 0 -netdetect -inet6 -s ipv6_address 20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34

```
Cmd executed successfully!
```

---

## 设置RoCE网卡MAC地址

##### 命令格式

hccn_tool [-i %d] -mac -s [mac %s]

##### 功能说明

设置RoCE网卡的MAC地址信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-mac | 指定MAC属性。 |
| \-s | 设置属性。 |
| mac | MAC地址。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -mac -s mac xx:xx:xx:xx:xx:xx

```
Cmd executed successfully!
```

xx:xx:xx:xx:xx:xx需替换为实际的MAC地址。

---

## 配置恢复功能接口

##### 命令格式

hccn_tool [-i %d] -cfg recovery

##### 功能说明

恢复RoCE网卡的配置功能，包含：IP地址、子网掩码、网关地址、网络检测IP地址等保存在配置文件中的功能。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-cfg | 指定cfg属性。 |
| recovery | 恢复属性。 |

##### 使用指南

命令执行后若提示“Recovery failed. Check '/var/log/hccn_tool/hccn_config.log' for details.”，表示命令执行失败，请查看hccn_config.log日志文件。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -cfg recovery

```
Cmd executed successfully!
```

---

## 设置RoCE网卡MTU

##### 命令格式

hccn_tool [-i %d] -mtu -s [size %d]

##### 功能说明

设置RoCE网卡MTU。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-mtu | 指定MTU属性。 |
| \-s | 设置属性。 |
| size | MTU值。Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的MTU取值范围：68~9702，默认值为8192；Atlas 9000 A3 SuperPoD 集群算力系统MTU取值范围：68~4192，默认值为4192。 |

##### 使用指南

- 执行该命令会触发网口link状态闪断，网口link会跳变为link down后自动恢复为link up，该过程等待时间建议为5秒以上。等待过程中可使用  查询网口link状态
命令查询网口link状态，待网口link状态恢复为link up后，该配置方可生效。
- 因IPv6协议中MTU的最小限制为1280Byte，若配置MTU值小于1280Byte，则当前系统的IPv6地址会丢失，配置文件中的IPv6地址会自动删除，且无法配置IPv6地址和使用IPv6协议。
- RDMA用例：MTU建议配置成1120及以上，否则PMTU会校验失败，导致RoCE通信失败。
- 使用  设置RoCE网卡MTU
命令打流时建议使用该命令设置MTU大小为4200及以上数值。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -mtu -s size 4096

```
Cmd executed successfully!
```

---

## Shut down网口

##### 命令格式

hccn_tool [-i %d] -link -s down

##### 功能说明

关闭RoCE网口。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-link | 指定link属性。 |
| \-s | 设置属性。 |
| down | shut down属性。 |

##### 使用指南

- 可配合  配置RoCE网卡IP地址和子网掩码
命令使网口link状态为up，或使用  Link up网口
命令恢复网口状态为up，可使用  查询网口link状态
命令查询网口状态。
- 执行该命令后若提示“This link down command will result in the loss of the IPv6 address, continue?”，表示IPv6场景下使用该命令后IPv6地址会丢失，请谨慎操作。
- 执行该命令使网口link状态由up变为down后，此时配置光模块环回（参数t取值1、2时）或配置CDR环回（参数t取值3时），无法使网口up。
- 执行该命令使网口link状态由up变为down，拔插光模块后，使用  获取光模块信息
命令查询到的Tx Power和Rx Power字段值为0。使用  Link up网口
命令恢复网口link状态为up后，查询到的Tx Power和Rx Power值在正常范围内。
- 执行该命令使网口link状态由up变为down后，执行  配置光模块低功耗
命令配置低功耗，再执行  配置光模块高功耗
命令配置高功耗，使用  获取光模块信息
命令查询到的Tx Power和Rx Power字段值为0。使用  Link up网口
命令恢复网口link状态为up后，查询到的Tx Power和Rx Power值在正常范围内。
- 执行该命令使网口link状态由up变为down后，已配置的网关、IP route表项、路由表项会丢失，可执行  配置恢复功能接口
、  Link up网口
命令恢复丢失的网关、IP route表项、路由表项。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -link -s down

```
[WARNING] This Link down command will result in the loss of the IPv6 address, continue?(y/n)
y
Cmd executed successfully!
```

---

## 设置DSCP与TC的映射关系

##### 命令格式

hccn_tool [-i %d] -dscp_to_tc -s [dscp %u] [tc %u]

##### 功能说明

设置DSCP与TC的映射关系。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-dscp\_to\_tc | 指定DSCP与TC的映射属性。 |
| \-s | 设置属性。 |
| dscp | DSCP值。取值范围：0~63。 |
| tc | TC值。取值范围：0~3。 |

##### 使用指南

DSCP与TC默认的映射关系为：DSCP值为0时对应TC值为3，DSCP值为33时对应TC值为2，其余DSCP值对应TC值都为0。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -dscp_to_tc -s dscp 0 tc 0

```
Cmd executed successfully!
```

---

## 配置网口队列优先级与TC的映射

##### 命令格式

hccn_tool [-i %d] -prio_tc -s [map %s]

##### 功能说明

配置网口队列优先级与TC的映射。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-prio\_tc | 指定网口队列优先级与TC的映射。 |
| \-s | 设置属性。 |
| map | 优先级与TC的映射配置。共有8个优先级，每个优先级映射的TC序号的取值范围为0~3。map默认配置为3,3,3,2,2,1,0,3。 |

##### 使用指南

- 执行该命令会触发网口link状态闪断，网口link会跳变为link down后自动恢复为link up，该过程等待时间建议为5秒以上。等待过程中可使用  查询网口link状态
命令查询网口link状态，待网口link状态恢复为link up后，该配置方可生效。
- 使用该命令前若已使用  配置TC服务质量
命令设置过TC调度算法类型和带宽分配，执行该命令设置队列优先级与TC的映射中使用的TC数量如果小于  配置TC服务质量
命令设置的TC调度算法类型为ets的数量，会有报错提示“Get invalid parameters, please check tc_qos config.”，可参见  执行配置网口队列优先级与TC的映射命令出现“Get invalid parameters, please check tc_qos config.”的报错
解决报错问题。
- 使用该命令配置网口队列优先级与TC的映射后，可能因为DSCP与TC的映射关系冲突影响链路连通性状态导致部分查询命令执行异常（如  查询LLDP接口
返回空值、  获取网络健康状态
返回“Receive timeout”、  获取指定设备到目的地址的ping结果
返回失败、  RoCE带宽时延测试
测试失败等）。此时用户可执行  设置DSCP与TC的映射关系
（hccn_tool [-i %d] -dscp_to_tc -s [dscp %u] [tc %u]）命令设置TC值（要求小于或等于hccn_tool [-i %d] -prio_tc -s [map %s]命令所配置的参数map最大值）排除异常。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -prio_tc -s map 3,3,3,2,2,1,0,3

```
Cmd executed successfully!
```

---

## 配置启用PFC优先级队列

##### 命令格式

hccn_tool [-i %d] -pfc -s [bitmap %s]

##### 功能说明

配置启用PFC优先级队列。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-pfc | 指定PFC优先级启用状态。 |
| \-s | 设置属性。 |
| bitmap | PFC优先级队列启用配置，每个bit位对应一个优先级队列，共有8个优先级队列，对应位为1表示启用PFC，0表示禁用。最多同时配置启用4位PFC优先级队列。bitmap默认配置为0,0,0,0,1,0,0,0，即仅启用优先级队列4。 |

##### 使用指南

- 执行该命令会触发网口link状态闪断，网口link会跳变为link down后自动恢复为link up，该过程等待时间建议为5秒以上。等待过程中可使用  查询网口link状态
命令查询网口link状态，待网口link状态恢复为link up后，该配置方可生效。
- 当同时配置启用PFC优先级队列超过4位时，会提示“The number of pfc priority queues exceeds the maximum value(4).”。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -pfc -s bitmap 0,0,0,0,1,0,0,0

```
Cmd executed successfully!
```

---

## 配置网卡TC Buffer和PFC上水线

##### 命令格式

hccn_tool [-i %d] -tc_cfg -s [size %s] [waterline %s]

##### 功能说明

配置网卡RX TC Buffer和PFC上水线，下水线值为PFC上水线值减去6144Byte。配置的值会以128Byte为单位取整。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tc\_cfg | 指定TC的配置。 |
| \-s | 设置属性。 |
| size | 要配置的TC缓冲区大小，所有TC缓冲区总和不能超过1797120。共有8个TC缓冲区，每一个TC缓冲区非0时值必须不小于6272。TC缓冲区取值范围：0~1797120，单位：B。 对于Atlas 9000 A3 SuperPoD 集群算力系统，size默认配置为164608,164608,164608,164608,164608,164608,164608,164608。 对于Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品，size默认配置为413440,413440,413440,413440,0,0,0,0。 |
| waterline | TC达到发送PFC帧的上水线，PFC上水线取值须小于等于TC size，单位：B。 对于Atlas 9000 A3 SuperPoD 集群算力系统，waterline默认配置为36096,36096,36096,36096,36096,36096,36096,36096。 对于Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品，waterline默认配置为250880,250880,250880,250880,36096,36096,36096,36096。 |

##### 使用指南

对于Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品，TC队列实际只用前4个（序号0， 1， 2， 3），且必须保证PFC上水线取值小于等于TC size，由于后4个TC缓冲区大小默认值为0，所以PFC上水线值配置时，也需对应配置为0。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -tc_cfg -s size 816512,81792,81792,816384,0,0,0,0 waterline 774528,45952,45952,780672,0,0,0,0

```
Cmd executed successfully!
```

---

## 设置免费ARP报文发送周期

##### 命令格式

hccn_tool [-i %d] -send_arp -s [period %s]

##### 功能说明

设置免费ARP报文发送周期。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-send\_arp | 指定ARP报文发送属性。 |
| \-s | 设置属性。 |
| period | 发送周期，取值范围：1~3600，单位：s。若未配置ARP发送周期，默认为60s。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -send_arp -s period 120

```
Cmd executed successfully!
```

---

## 设置免费ARP报文发送功能

##### 命令格式

hccn_tool [-i %d] -send_arp -s [enable %s]

##### 功能说明

设置免费ARP报文发送功能。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-send\_arp | 指定ARP报文发送属性。 |
| \-s | 设置属性。 |
| enable | 是否启用功能。默认值为0，取值：0或1。0表示禁用，1表示启用。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -send_arp -s enable 1

```
Cmd executed successfully!
```

---

## 配置光模块环回

##### 命令格式

hccn_tool [-i %d] -optical [-t %d]

##### 功能说明

配置光模块环回。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-optical | 指定光模块属性。 |
| \-t | type类型，用于指定光模块环回模式。 取值0、1、2、3、4： 0：解除回环。 1：设置host侧电信号input环回。 2：设置media侧光信号output环回。 3：设置host侧电信号output环回。 4：设置media侧光信号input环回。 参数其他配置说明： 执行该命令配置光模块环回，当参数t取值1、2时，环回完毕后对端网口状态up或down视光模块情况而定；当参数t取值3、4时，环回完毕后本端网口状态up或down视光模块情况而定。 光模块环回配置（参数t取值1、2、3、4）之间存在互斥，光模块同一时刻仅能配置一种环回模式，环回模式如如何区分光模块环回模式。例如先设置host侧电信号input环回（参数t取值1），再设置media侧光信号input环回（参数t取值4），会解除host侧电信号input环回的配置，生效media侧光信号input环回的配置，使用获取光模块DFX配置信息查询当前的环回状态为“media side input loopback mode”。 若使用Shut down网口命令使网口link状态由up变为down后，此时配置光模块环回（参数t取值1、2时），无法使网口up。 |

##### 使用指南

- 当设备具有光模块且光模块本身有环回能力时，该命令才能配置成功。
- 铜缆条件下，不支持该命令功能。
- 光模块的环回能力由光模块厂家自行决定，若该光模块不支持环回，命令会执行失败，并告知用户该光模块不支持环回。
- 执行该命令且二次确认后若提示“Running...”，表示资源正在抢占或底层周转。
- 共用一个光模块的两个NPU芯片物理ID，一个设置环回模式，另一个也同步被设置。
- 执行该命令后若提示“Loopback can not be operated, because the xsfp has already been auto-downgraded. Please retry after disable the auto-downgrade switch.”，表示当前已触发降lane，不可配置环回。降lane状态下，需使用  配置降lane信息
命令关闭降lane，再进行环回配置。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -optical -t 0

```
[WARNING]This optical module set mode will influence co-groups.
[WARNING]Running this command may cause errors to other programs that are using the network port. Please ensure that all other programs are stopped before proceeding with this command.
Are you sure you want to continue?(y/n)
y
Cmd executed successfully!
```

---

## 设置RoCE网卡限速

##### 命令格式

hccn_tool [-i %d] -shaping -s [bw_limit %d]

##### 功能说明

设置RoCE网卡限速功能。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-shaping | 指定限速属性。 |
| \-s | 设置属性。 |
| bw\_limit | 带宽值，取值范围：10000~200000，单位：Mbps。 |

##### 使用指南

- 执行该命令设置网卡限速，仅当NPU网卡作为发送端时生效配置。
- 若执行命令后提示“The value of bw limit you input is out of the valid range!”，说明配置文件中设置的限速速率超过了光模块或铜缆器件的最大限速速率，需使用该命令将限速速率重新配置在合理范围内。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -shaping -s bw_limit 100000

```
Cmd executed successfully!
```

---

## 恢复所有RoCE网卡配置功能

##### 命令格式

hccn_tool -a -cfg recovery

##### 功能说明

恢复所有RoCE网卡的保存在配置文件中的配置信息功能。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-a | 所有RoCE网卡属性。 |
| \-cfg | 指定cfg属性。 |
| recovery | 恢复属性。 |

##### 使用指南

命令执行后若提示“Recovery failed. Check '/var/log/hccn_tool/hccn_config.log' for details.”，表示命令执行失败，请查看hccn_config.log日志文件。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -a -cfg recovery

```
dev:0 recovery success
dev:1 recovery success
dev:2 recovery success
...
Cmd executed successfully!
```

---

## 替换证书套件

- 初始证书仅用于部署阶段为设备接入用户网络建立初始安全通道，华为不对初始证书的安全性做承诺与保证。
- 对于将华为初始证书作为业务证书使用而导致的安全风险和安全事件，由用户自行处置并承担后果。
- 华为初始证书有效期自生产制造之日起计算，因设备生产批次不同，有效期截止于2041年10月或2071年7月。
- 建议用户通过部署PKI系统对现网设备、软件签发证书并做好证书的生命周期管理（为保证安全性推荐使用短有效期的证书）。
- 初始证书过期后，使用初始证书的业务会中断。

##### 命令格式

hccn_tool [-i %d] -tls -s [path %s] [pri %s] [pub %s] [ca1 %s] [ca2 %s] ... [ca14 %s] [crl %s] [host]

##### 功能说明

证书套件的替换。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tls | 指定TLS相关命令。 |
| \-s | 设置属性。 |
| path | 指定证书/私钥/吊销列表的存放路径（建议放在执行该命令的用户的家目录下，避免文件被非法用户篡改或删除），建议使用绝对路径。 |
| pri | 私钥的文件名称。 |
| pub | 设备证书的文件名称。 |
| ca1 | 根证书（第一级）证书文件名称。 |
| ca2 | 二级根证书（第二级）证书文件名称。 |
| caN | N级根证书（第N级，0<N<15）证书文件名称。 |
| crl | 吊销列表文件名称。 |
| host | 将证书预置在host侧的标志，命令不带“host”时，预置在Device侧。 |

##### 使用指南

- 预置（首次）通常在装备阶段完成，用户可使用该命令替换已存在的证书（自己生成，或从设备厂商或第三方机构获取）。建议用户运行业务前替换装备阶段的初始证书。
- 证书、私钥和吊销列表配置：

  - 文件名长度：最多255Byte，包括后缀（如：pub.pem，文件名长度为7）。
  - 文件大小：

    - 证书：Device侧最大3072Byte，Host侧最大2048Byte。
    - 私钥：最大4096Byte。
    - 吊销列表：最大20480Byte。
  - 证书签发者名称：最大长度为64Byte。
  - 证书必须是X.509v3格式；根CA和中级CA证书的“基本限制”扩展域必须标明为“CA”，“密钥用法”扩展域中必须包含“证书签名”；所有数字证书和吊销列表必须处于有效期内，建议定期更新配置。
  - 证书的级数是可选择的，最少两级（只包含设备证书和根证书），最多十五级（设备证书、根证书、二级根证书…十四级根证书），默认使用三级（设备证书、根证书、二级根证书）。设备证书中建议带有唯一性信息，保障一机一密。
  - 仅支持pem类型的证书和私钥，crl类型的吊销列表。
  - 仅支持RSA私钥，RSA长度为[2048,4096]；私钥必须是密文的，且私钥的加密算法仅支持AES-256。
  - 用户需确保私钥、证书、吊销列表的配套，否则可能导致替换失败。
  - 私钥和设备证书需要配套替换。
  - 用户可以选择只替换证书，或使用    配置CRL文件
命令单独更新Device侧吊销列表，但需保证在使用TLS前，证书和吊销列表是配套的。
  - 预置或者更新私钥时，输入的口令必须和生成私钥时输入的口令一致。
- 口令使用：

  - 口令使用交互式命令行输入，且不回显，口令的长度为8~15位，且最少包含大写字母、小写字母、数字、特殊符号中的2种字符组合。
  - 输入的口令不能在弱口令字典中，否则会配置失败。弱口令字典在“/etc”（root用户）或者“/home/${USER}”（非root用户）目录下，文件名为“hccn_weak_dict.conf”，权限为600。用户可增删该文件内容，但不能重命名或者删除该文件，否则弱口令字典校验功能失效。
- Host侧证书配置：

  - 普通用户（属组必须是HwHiAiUser）只能配置Host侧的证书。
  - 当证书配置在host侧时，配置的有效性与设备ID的值无关。
  - 配置Host侧的TLS证书时，需要保证hccn_tool文件的权限为555，其所在路径“/usr/local/Ascend/driver/tools”（指工具的安装路径）的权限为755。
- 若用户只替换部分证书，通常是设备证书和部分低级别（caN，N越大，级别越低）证书（低级别证书可选），需要保证低级别证书是由高级别证书签发，否则会导致证书链校验失败、配置失败。
- 配置完成后，要将密文的私钥删除，回显会提示“[warning] Please delete the private key file after updating for security considerations.”。
- 集合通信时会使用该命令配置的TLS证书套件进行TLS认证，若TLS认证失败，则会记录日志。
- 不支持回退，若当前版本已使用该命令功能替换过证书套件，当回退到24.1.RC3.2之前版本，需使用该功能重新替换证书套件。
- 设备默认信任华为CA证书，证书共6个，可使用  查询CA证书信息
命令查看到设备CA证书库中的CA证书，别名分别为2041_CA1、2041_CA2、2071_CA1、2071_CA2、2099_CA1、2099_CA2，若更换用户证书后，可使用  删除CA证书
命令删除CA证书库中的CA证书，删除的CA证书不再用于验证实体证书。
**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Host侧证书） | Y（Host侧证书） | Y（Host侧证书） |
| Atlas 800T A3 超节点 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Host侧证书） | Y（Host侧证书） | Y（Host侧证书） |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

示例1:

hccn_tool -i 0 -tls -s path /root pri pri.pem pub pub.pem ca1 ca1.pem ca2 ca2.pem crl xxx.crl

```
Cmd executed successfully!
```

样例说明：root用户配置Device 0的TLS证书套件，所有证书套件文件存放于/root目录，其中私钥文件名为pri.pem，设备证书文件名为：pub.pem，根证书文件名为：ca1.pem，二级根证书文件名为ca2.pem，吊销列表文件名为xxx.crl。执行该命令后，会提示“Please enter pass phrase for pri key”，用户需要输入加密私钥的口令（口令必须与生成私钥时的口令一致）。

示例2:

hccn_tool -i 0 -tls -s path /home/HwHiAiUser pri pri.pem pub pub.pem ca1 ca1.pem ca2 ca2.pem crl xxx.crl host

```
Cmd executed successfully!
```

样例说明：为HwHiAiUser用户配置证书套件。命令参数与示例1基本上一致，不同的是末尾带了host，表示证书套件是预置在host侧。

---

## 开启或关闭TLS

##### 命令格式

hccn_tool [-i %d] -tls -s [enable %d] [host]

##### 功能说明

开启或关闭TLS。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tls | 指定TLS相关命令。 |
| \-s | 设置属性。 |
| enable | 开关状态。0：关闭；1：开启。当enable设置为0时，TLS证书禁用，证书过期不告警。Device侧未配置时，默认为开启。 |
| host | 将配置host侧的TLS开关的标志，命令不带“host”时，配置Device侧的TLS开关。 |

##### 使用指南

- 设备出厂时预置的证书可能存在安全风险，建议用户使用  替换证书套件
命令替换成自己的数字证书。在用户启用预置的数字证书时，程序也会给出安全风险的提示。
- 该功能仅在证书套件预置完成后使用。
- TLS开关出厂时必须开启，如果使用该命令配置TLS开关关闭，那么在集群通信时，所有信息明文传输，会有被窃听、篡改、仿冒的风险。
- 不支持回退，若当前版本已使用  替换证书套件
命令替换过证书套件，当回退到24.1.RC3.2之前版本，需使用  替换证书套件
命令重新替换证书套件。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） |
| Atlas 800T A3 超节点 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -tls -s enable 1

```
Cmd executed successfully!
```

hccn_tool -i 0 -tls -s enable 1 host

```
Cmd executed successfully!
```

---

## 配置TLS证书过期告警阈值

##### 命令格式

hccn_tool [-i %d] -tls -s [alarm %d] [host]

##### 功能说明

配置TLS证书过期告警阈值。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tls | 指定TLS相关命令。 |
| \-s | 设置属性。 |
| alarm | 证书有效期阈值，取值：0、7~180，单位：天。 |
| host | 将配置host侧的TLS证书过期阈值的标志，命令不带“host”时，配置Device侧的TLS证书过期阈值。 |

##### 使用指南

- 该功能仅在证书套件预置完成后使用。
- 系统定时检测证书是否过期（检测周期为一天），当证书有效期少于此处设置的过期阈值时则在日志中记录告警信息，日志包括证书名称、证书过期日期、错误信息描述。即将过期的时长支持可配置（配置范围：7-180天），默认60天。
- 仅支持在Device侧配置alarm值为0。当配置alarm值为0时，则关闭Device侧证书告警。关闭Device侧证书告警后，TLS证书过期时不会触发告警。
- 证书即将过期时记录告警日志。
- 证书过期会导致TLS建链失败，同时记录日志。
- 不支持回退，若当前版本已使用  替换证书套件
命令替换过证书套件，当回退到24.1.RC3.2之前版本，需使用  替换证书套件
命令重新替换证书套件。
**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Host侧证书） | Y（Host侧证书） | Y（Host侧证书） |
| Atlas 800T A3 超节点 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Host侧证书） | Y（Host侧证书） | Y（Host侧证书） |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -tls -s alarm 60

```
Cmd executed successfully!
```

hccn_tool -i 0 -tls -s alarm 60 host

```
Cmd executed successfully!
```

---

## 配置RoCE的UDP源端口号为固定模式

##### 命令格式

hccn_tool [-i %d] -udp -s [port %d] [sip %s] [dip %s]

##### 功能说明

配置RoCE的UDP源端口号为固定模式。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-udp | 指定UDP。 |
| \-s | 设置属性。 |
| port | UDP源端口号。默认为4791，取值范围：4097\-65535。 |
| sip（可选） | 源IP地址，用于配置基于IP对的RoCE UDP源端口号。 |
| dip（可选） | 目的IP地址，用于配置基于IP对的RoCE UDP源端口号。 |

##### 使用指南

- 当配置RoCE的UDP源端口号仅指定port参数取值时，UDP源端口号分配模式切换为固定模式。
- 执行该命令配置RoCE的UDP源端口号为固定模式与  配置RoCE的UDP源端口号为自动模式
、  配置RoCE的UDP源端口号为code模式
互斥，执行该命令后会删除之前的UDP源端口号的配置模式。

- 基于IP对配置RoCE UDP源端口号仅在固定模式下生效。可通过  获取RoCE的UDP源端口号
命令查询，若为“custom”，即为固定模式。
- 基于IP对配置RoCE UDP源端口号最多支持配置128个。
- 服务器节点重启和NPU热复位后基于IP对配置的RoCE UDP源端口号信息会丢失。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -udp -s port 4791

```
Cmd executed successfully!
```

hccn_tool -i 0 -udp -s port 4567 sip 172.16.2.1 dip 172.16.2.2

```
Cmd executed successfully!
```

---

## 配置RoCE的UDP源端口号为自动模式

##### 命令格式

hccn_tool [-i %d] -udp -s auto

##### 功能说明

配置RoCE的UDP端口为自动模式。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-udp | 指定UDP。 |
| \-s | 设置属性。 |
| auto | UDP端口为自动模式，会在4097~65535之间浮动。 |

##### 使用指南

执行该命令配置RoCE的UDP源端口号为自动模式与配置RoCE的UDP源端口号为固定模式、配置RoCE的UDP源端口号为code模式互斥，执行该命令后会删除之前的UDP源端口号的配置模式。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -udp -s auto

```
Cmd executed successfully!
```

---

## 使用udhcpc获取IP

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -udhcpc -a [timeout %d] [quit]

- IPv6命令如下：
  hccn_tool [-i %d] -udhcpc -inet6 -a [timeout %d] [quit]

##### 功能说明

使用udhcpc命令从DHCP服务器获取IP地址、掩码和默认网关并配置到对应网卡上。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-udhcpc | 使用udhcpc。 |
| \-inet6 | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-a | 获取并配置。 |
| timeout（可选） | 超时时长，默认为3，取值范围：1~300，单位：s。 |
| quit（可选） | 是否保留后台进程标志位。 不使用quit参数时，默认为获取IP等信息成功后保留后台进程。 使用quit参数时，在获取IP等信息成功后将不会保留后台进程，不会自动续租。 |

##### 使用指南

- Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持IPv6命令。
- 使用该命令前，需连接到DHCP服务器。
- udhcpc IPv6命令不支持配置网关，使用前需在DHCPv6服务器上启用RA（Router Advertisement）功能。启用RA功能后，DHCP客户端通过RA报文中的信息自动配置IPv6地址和IPv6网关，与udhcpc工具获取的地址有差异。
- udhcpc工具首次会配置从IPv6地址池中获取到的IPv6地址；后续收到RA通告后，才会配置新的IPv6地址。因此IPv6地址的变化与RA通告的发送时间间隔强相关。
- 执行该命令会清除已有的IP地址，同时IPv4命令会清除已有的路由、网关、ARP表项、IP rule和IP route配置。
- 使用该命令后，后续配置IP、路由、网关、ARP表项、IP rule和IP route时，不支持持久化。
- 使用该命令时，不允许执行  Shut down网口
命令。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例：
  hccn_tool -i 0 -udhcpc -a timeout 3 quit

```
device:0:udhcpc: started, v1.34.1
udhcpc-script[16267]: clearing IP on eth0
udhcpc: broadcasting discover
udhcpc: broadcasting select for x.x.x.x, server x.x.x.x
udhcpc: lease of x.x.x.x obtained from x.x.x.x, lease time 86400
udhcpc-script[16272]: setting x.x.x.x on eth0
udhcpc-script[16272]: adding router x.x.x.x
udhcpc-script[16272]: regenerating /etc/resolv.conf
```

- IPv6使用示例：
  hccn_tool -i 0 -udhcpc -inet6 -a timeout 3 quit

```
device:0:udhcpc6: started, v1.34.1
udhcpc6-script[12663]: clearing global IPv6 on eth0
udhcpc6: sending discover
udhcpc6: sending discover
udhcpc6: sending select
udhcpc6: IPv6 obtained, lease time 172800
udhcpc6-script[12668]: setting x:x:x:x:x:x:x:x on eth0
udhcpc6-script[12668]: regenerating /etc/resolv.conf
udhcpc6-script[12668]: adding nameserver x:x:x:x:x:x:x:x
```

##### 输出说明

**表2 打印信息说明（IPv6命令回显）**

| 字段 | 说明 |
| --- | --- |
| device:0:udhcpc6: started, v1.34.1 | udhcpc版本号。 |
| udhcpc6\-script[12663]: clearing global IPv6 on eth0 | 清除网卡上的IP信息。 |
| udhcpc6: sending discover | DHCP客户端发送请求广播报文。 |
| udhcpc6: sending select | 选择租用IP。 |
| udhcpc6: IPv6 obtained, lease time 172800 | 租用到IPv6地址，租用时间为172800s。 |
| udhcpc6\-script[12668]: setting x:x:x:x:x:x:x:x on eth0 | 将IP地址配置到eth0网口。 |
| udhcpc6\-script[12668]: regenerating /etc/resolv.conf | 默认生成Device侧配置文件。 |
| udhcpc6\-script[12668]: adding nameserver x:x:x:x:x:x:x:x | 添加域名服务器。 |

**表3 打印信息说明（IPv4命令回显）**

| 字段 | 说明 |
| --- | --- |
| device:0:udhcpc: started, v1.34.1 | udhcpc版本号。 |
| udhcpc\-script[16267]: clearing IP on eth0 | 清除网卡上的IP信息。 |
| udhcpc: broadcasting discover | DHCP客户端发送请求广播报文。 |
| udhcpc: broadcasting select for x.x.x.x, server x.x.x.x | 客户端从DHCP服务器x.x.x.x选用x.x.x.x。 |
| udhcpc: lease of x.x.x.x obtained from x.x.x.x, lease time 86400 | 客户端从DHCP服务器x.x.x.x租用x.x.x.x，租用时间为86400s。 |
| udhcpc\-script[16272]: setting x.x.x.x on eth0 | 将IP地址配置到eth0网口。 |
| udhcpc\-script[16272]: adding router x.x.x.x | 添加默认网关。 |
| udhcpc\-script[16272]: regenerating /etc/resolv.conf | 默认生成Device侧配置文件。 |

---

## 使用udhcpc释放IP

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -udhcpc -r

- IPv6命令如下:
  hccn_tool [-i %d] -udhcpc -inet6 -r

##### 功能说明

通过udhcpc释放从DHCP服务器得到的IP地址。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-udhcpc | 使用udhcpc。 |
| \-inet6（可选） | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-r | 释放属性。 |

##### 使用指南

- Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持IPv6命令。
- 当未连接DHCP服务器等情况时，执行该命令若提示“Command execute failed!”，表示需在路径/etc/hccn.conf配置文件中删除配置项“udhcpc_enable_%d= on”（%d为参数-i值），关闭udhcpc。
- 成功执行该命令后，后续配置IP、路由、网关、ARP表项、IP rule和IP route时，支持持久化。
- 使用该命令时，不允许执行  Shut down网口
命令。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例：
  hccn_tool -i 0 -udhcpc -r

```
device:0:release success!
```

- IPv6使用示例：
  hccn_tool -i 0 -udhcpc -inet6 -r

```
device:0:release success!
```

##### 输出说明

**表2 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| device | 芯片物理ID。 |
| release success | 成功释放获取到的IP地址。 |

---

## 开启或关闭DCQCN

##### 命令格式

hccn_tool [-i %d] -dcqcn -s [enable %d] [alg_mode %d]

##### 功能说明

开启或关闭DCQCN。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-dcqcn | 指定DCQCN。 |
| \-s | 设置属性。 |
| enable | 开关状态。默认值为0，取值0、1。 0：关闭；1：开启。 |
| alg\_mode | 算法模式。默认值为0，取值0、1。 0：DCQCN；1：预留。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -dcqcn -s enable 1 alg_mode 0

```
Cmd executed successfully!
```

---

## 配置DCQCN的cnp_dscp信息

##### 命令格式

hccn_tool [-i %d] -dcqcn -s [cnp_dscp %d]

##### 功能说明

配置DCQCN的CNP的DSCP报文优先级信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-dcqcn | 指定DCQCN。 |
| \-s | 设置属性。 |
| cnp\_dscp | CNP的DSCP报文优先级。默认值为48，取值范围：0~63。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -dcqcn -s cnp_dscp 10

```
Cmd executed successfully!
```

---

## 配置DCQCN信息

##### 命令格式

hccn_tool [-i %d] -dcqcn -s [alg_mode %d] [f %d] [g_shift %d] [al %d] [tkp %d] [max_speed %d] [ai %d] [tmp %d] [alp %d] [cnp_time %d]

[alp_shift %d] [max_des_shift %d]

##### 功能说明

设置DCQCN信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-dcqcn | 指定DCQCN。 |
| \-s | 设置属性。 |
| alg\_mode | 算法模式。默认值为0，取值0、1。必选项且为配置参数第一项。 0：DCQCN；1：预留。 |
| f | Faster Recovery迭代计数，升速时Faster Recovery进行f次之后进入Additive Increase升速。默认值为5，取值范围：0~255。 |
| g\_shift | 更新α的参数g的偏移。默认值为7，取值范围：0~15。 g\_shift越大，升速过程α降得越快，降速过程α增长得越慢，降速比例减小。 一般取值为g\_shift < alp\_shift。 |
| al | alpha\_min，α的最小值。默认值为64，取值范围：0~255。 该值用来配置α的最小值，可控制降速开始时的降速比例不会太小。 |
| tkp | tkp\_shift，token桶更新周期的偏移。默认值为3，取值范围：0~15，单位：us。例如配置为8，则为2的8次方。 该参数影响速率控制粒度。tkp值越小，速率调控的精准度越高。一般在2~8之间调整即可。 需保证2tkp同时小于cnp\_time、alp和2tmp。 |
| max\_speed | DCQCN目标速率的上限值（和实际发送最大速率有一定比例关系），默认值为200000，取值为100000、200000，单位：Mbps。100000：100G；200000：200G。 该参数限制单QP的目标速率上限值，与端口速率保持一致。 |
| ai | 目标速率的固定步长。默认值为100，取值范围：0~65535，单位：Mbps。 |
| tmp | tmp\_shift，升速周期的偏移。默认值为6，取值范围：0~15，单位：us。 |
| alp | α更新周期。默认值为32，取值范围：0~65535，单位：us。 |
| cnp\_time | CNP过滤周期，即发端接收到对端响应回来的CNP报文后的过滤周期。默认值为10，取值范围：0~255，单位：us。 |
| alp\_shift | alpha\_shift，α初始值的偏移。默认值为10，取值范围：0~15。 |
| max\_des\_shift | 最大降速比例，默认值为7，取值范围：0~9。 控制每次降速可以达到的最大比例为1\-(2max\_des\_shift/1024)，例如配置为9，则对应的最大降速比例为1/2。 max\_des\_shift减小需要对应减小al值，需保证al < 2max\_des\_shift，该值不易过小，推荐配置值大于4。 |

##### 使用指南

- 配置其算法参数时，第一次需将参数全部配置。
- DCQCN具有记忆功能，可使用  配置恢复功能接口
恢复，可恢复的参数为最后一次记忆在配置文件中的参数。不支持同时恢复两套算法参数。
- 可使用  获取DCQCN的算法参数信息
命令获取当前的配置。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -dcqcn -s alg_mode 0 f 5 g_shift 7 al 64 tkp 3 max_speed 200000 ai 100 tmp 6 alp 32 cnp_time 10 alp_shift 10 max_des_shift 7

```
Cmd executed successfully!
```

---

## 配置和查询CDR相关信息

##### 命令格式

hccn_tool [-i %d] -scdr [-t %s]

##### 功能说明

配置和查询CDR相关信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-scdr | 指定SCDR属性。 |
| \-t | 指定命令类型，取值0、1、2、3、4、5、6、7、8。 0：停止配置建链 1：恢复配置建链 2：解除CDR环回 3：配置CDR环回 解除CDR环回或配置CDR环回（参数t取值2或3），若回显提示“Loopback can not be operated, because the xsfp has already been auto\-downgraded. Please retry after disable the auto\-downgrade switch.”，表示当前已触发降lane，不可配置环回。降lane状态下，需使用配置降lane信息命令关闭降lane，再进行环回配置。 若使用Shut down网口命令使网口link状态由up变为down后，此时配置CDR环回（参数t取值3时），无法使网口up。 4：获取CDR寄存器信息 5：获取CDR SNR和历史SNR信息 6：开启CDR复位自恢复（当CDR在启动阶段出现异常或故障时，能够通过复位操作使CDR自动恢复到正常工作状态。） 7：关闭CDR复位自恢复 8：获取HUYANG CDR的告警信息 执行hccn\_tool \-i 0 \-scdr \-t 8命令后提示“Cmd executed successfully!”，表示执行成功。需执行msnpureport \-f命令搜集日志，在日志路径/slog/dev\-os\-X/debug/device\-X/中查看告警信息。仅支持获取HUYANG型号的CDR告警信息，可使用获取CDR厂家、型号、固件版本号及其它信息命令查询CDR型号。 |

##### 使用指南

- 配置CDR环回需光模块在位，可使用  获取光模块信息
命令查看光模块在位情况。
- 配置CDR环回前，需停止配置建链，例如依次执行如下命令：
  hccn_tool -i 0 -scdr -t 0

  hccn_tool -i 0 -scdr -t 3

- 解除CDR环回后，需恢复配置建链，例如依次执行如下命令：
  hccn_tool -i 0 -scdr -t 2

  hccn_tool -i 0 -scdr -t 1

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

**表2 不同部署场景下的支持情况（当参数t取值为5、8时）**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | Y | Y | Y | Y | Y | Y |
| Atlas 800T A3 超节点 | Y | Y | Y | Y | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | Y | Y | Y | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | Y | Y | Y | Y | Y | Y |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -scdr -t 0

```
Cmd executed successfully!
```

hccn_tool -i 0 -scdr -t 5

获取芯片0的CDR SNR和历史SNR信息。

当CDR生产厂家为“Huawei”时，查询出的回显如下。

```
Cdr Host SNR Lane1           : 505986
Cdr Host SNR Lane2           : 527809
Cdr Host SNR Lane3           : 510633
Cdr Host SNR Lane4           : 522961
Cdr Media SNR Lane1          : 455028
Cdr Media SNR Lane2          : 474942
Cdr Media SNR Lane3          : 486695
Cdr Media SNR Lane4          : 437015
Cdr His Host SNR Lane1       : 476010
Cdr His Host SNR Lane2       : 467114
Cdr His Host SNR Lane3       : 473621
Cdr His Host SNR Lane4       : 459119
Cdr His Media SNR Lane1      : 450072
Cdr His Media SNR Lane2      : 466877
Cdr His Media SNR Lane3      : 474012
Cdr His Media SNR Lane4      : 406029
```

当CDR生产厂家为“HUYANG024”时，查询出的回显如下。

```
Cdr Host SNR Lane1         : 21.8184 dB
Cdr Host SNR Lane2         : 20.7555 dB
Cdr Host SNR Lane3         : 21.9590 dB
Cdr Host SNR Lane4         : 22.2531 dB
Cdr Media SNR Lane1        : 22.2789 dB
Cdr Media SNR Lane2        : 23.1597 dB
Cdr Media SNR Lane3        : 23.4242 dB
Cdr Media SNR Lane4        : 23.0320 dB
Cdr His Host SNR Lane1     : not supported
Cdr His Host SNR Lane2     : not supported
Cdr His Host SNR Lane3     : not supported
Cdr His Host SNR Lane4     : not supported
Cdr His Media SNR Lane1    : not supported
Cdr His Media SNR Lane2    : not supported
Cdr His Media SNR Lane3    : not supported
Cdr His Media SNR Lane4    : not supported
```

##### 输出说明

**表3 打印信息说明**

| 字段 | 说明 |
| --- | --- |
| Cdr Host SNR Lane | CDR Host侧（电侧）每个采样周期（1s）内的平均信噪比，回显中的无单位数值为非分贝值。 |
| Cdr Media SNR Lane | CDR Media侧（光侧）每个采样周期（1s）内的平均信噪比，回显中的无单位数值为非分贝值。 |
| Cdr His Host SNR Lane | CDR Host侧（电侧）每个采样周期（1s）内的最小信噪比，非分贝值。 当CDR生产厂家为“HUYANG024”时，获取CDR SNR和历史SNR信息命令hccn\_tool \-i %d \-scdr \-t 5不支持获取“Cdr His Host SNR Lane”和“Cdr His Media SNR Lane”信息。可使用获取CDR厂家、型号、固件版本号及其它信息命令获取当前CDR厂家信息。 |
| Cdr His Media SNR Lane | CDR Media侧（光侧）每个采样周期（1s）内的最小信噪比，非分贝值。 当CDR生产厂家为“HUYANG024”时，获取CDR SNR和历史SNR信息命令hccn\_tool \-i %d \-scdr \-t 5不支持获取“Cdr His Host SNR Lane”和“Cdr His Media SNR Lane”信息。可使用获取CDR厂家、型号、固件版本号及其它信息命令获取当前CDR厂家信息。 |

---

## Link up网口

##### 命令格式

hccn_tool [-i %d] -link -s up

##### 功能说明

使网口状态为up。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-link | 指定link属性。 |
| \-s | 设置属性。 |
| up | up属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -link -s up

```
Cmd executed successfully!
```

---

## 配置本端LLDP信息中Port ID类型

##### 命令格式

hccn_tool [-i %d] -local_lldp -s [subtype %s]

##### 功能说明

配置本端LLDP信息中Port ID类型。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-local\_lldp | 指定本端LLDP属性。 |
| \-s | 设置属性。 |
| subtype | 本端LLDP信息的Port ID TLV类型配置，可配置mac或ifname类型。subtype默认类型为mac。 |

##### 使用指南

- 本地信息修改，如修改MAC信息等。
- 命令执行成功后，可使用  获取本端LLDP接口
命令，在回显“Port ID TLV”字段处可看到配置情况。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -local_lldp -s subtype ifname

```
Cmd executed successfully!
```

---

## 配置降lane信息

##### 命令格式

hccn_tool [-i %d] -auto_downgrade -s [enable %d] [filter_time %d]

##### 功能说明

配置降lane信息。配置命令时，至少配置参数enable和filter_time中的其中一项。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-auto\_downgrade | 指定降lane属性。 |
| \-s | 设置属性。 |
| enable（可选） | 开关状态。0：关闭；1：开启。本端与对端设备需配置为同一状态。未配置时，默认为关闭。 如果本端与对端设备状态不一致，可能导致一端降lane成功，另一端无法降lane的异常。 如果本端与对端设备均为开启状态，则要求通过获取降lane开关与实际状态命令查询两端光模块的ability支持能力，均为support状态。否则可能导致一端降lane成功，另一端无法降lane的异常。 |
| filter\_time（可选） | 滤抖时间。24.1.RC3.3及之后默认为7s，取值范围：3~8。检测到光模块接收端光功率丢失或信号失锁（仅在未降lane且网口为down状态时检测），且持续时间达到设置的滤抖时间后，会触发降lane。 对端设备需配置为同一滤抖时间，建议两端设备的滤抖时间都配置成7s。 配置的滤抖时间值较小，可以缩短网口down到通过触发降lane重新up的时间，反之则会延长。 若滤抖时间配置值过小，可能会在网络正常波动情况下触发降lane，影响网络状态稳定性。 若滤抖时间配置值过大，可能存在网口down到通过触发降lane重新up的时间超过RDMA重传时间的情况。 |

##### 使用指南

- 若已触发降lane，可通过以下任意一种措施进行降lane恢复：

  - 拔插本端或对端光模块，拔插光模块之间的时间间隔需大于8秒。
  - 在本端和对端设备关闭降lane功能。
- 使用  配置光模块环回
、  配置和查询CDR相关信息
命令配置环回后，当光模块lane异常时，不能触发降lane。若需使降lane生效，需解除环回。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -auto_downgrade -s enable 1 filter_time 7

```
[WARNING] Please ensure that the same configuration is set on the peer end, continue?(y/n)
y
Cmd executed successfully!
```

---

## 配置BAD_THD阈值

##### 命令格式

hccn_tool [-i %d] -bad_thd -s [high_limit %d]

##### 功能说明

配置BAD_THD阈值。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-bad\_thd | 指定BAD\_THD信息。 |
| \-s | 设置属性。 |
| high\_limit | 最大阈值，默认值为3，取值范围为：3~14。 IEEE Std 802.3\-2022协议的第119.2.6.3条规定参数cw\_bad\_cnt\_thd阈值为3，不建议修改；若修改则存在协议兼容性风险，可能会影响业务性能和稳定性。 |

##### 使用指南

- 执行该命令会触发网口link状态闪断，网口link会跳变为link down后自动恢复为link up，该过程等待时间建议为5秒以上。等待过程中可使用  查询网口link状态
命令查询网口link状态，待网口link状态恢复为link up后，该配置方可生效。

- 该配置仅在NPU接收侧有效，建议本端和对端配置的参数high_limit值相同。
- 当使用  查询网口速率
命令查询到当前网口速率的值为“100000 Mb/s”时，不支持该命令功能。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -bad_thd -s high_limit 6

```
[Warning]Changing this value violates IEEE Std 802.3,
which will trigger a temporary link down and may increase bad codewords, continue?(y/n)
y
Cmd executed successfully!
```

---

## 配置风暴检测watchdog信息

##### 命令格式

hccn_tool [-i %d] -pfc_storm -s [mode %d] [close_time %d] [detect_period %d] [warn_thrd %d] [err_thrd %d]

##### 功能说明

配置PFC风暴检测watchdog的信息。必须至少选配一个参数。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-pfc\_storm | 指定pfc\_storm信息。 |
| \-s | 设置属性。 |
| mode（可选） | PFC风暴检测工作模式，默认值为0，取值0、1、2。 0：关闭PFC风暴检测。 1：开启PFC风暴检测，仅统计告警和差错的计数，不关闭PFC。 2：开启PFC风暴检测，两次检测TX方向PFC反压累计时间差与检测间隔的比达到差错门限时，关闭PFC（仅关闭出现差错的PFC优先级队列的TX方向的PFC功能，不可通过hccn\_tool [\-i %d] \-pfc \-g命令查询关闭情况）。 |
| close\_time（可选） | PFC功能关闭时间。在mode 2模式时，若某一队列反压累计时间百分比到达差错门限，该队列TX方向的PFC功能被暂时关闭的时间。 默认值为1，取值范围：0~100，单位：100ms。参数值配置时应满足：close\_time ≤ detect\_period。 |
| detect\_period（可选） | 风暴检测周期。默认值为20，取值范围：10~100，单位：100ms。参数值配置时应满足：close\_time ≤ detect\_period。 |
| warn\_thrd（可选） | 告警门限，warn级别反压累计时间百分比。默认值为50，取值范围：40~80，单位：%。参数值配置时应满足：warn\_thrd < err\_thrd。 |
| err\_thrd（可选） | 差错门限，error级别反压累计时间百分比。默认值为90，取值范围：60~100，单位：%。参数值配置时应满足：warn\_thrd < err\_thrd。 |

##### 使用指南

- 当PFC反压累计时间差与检测间隔的比大于等于warn_thrd参数值且小于err_thrd参数值时触发告警。
- 当使用该命令修改detect_period、warn_thrd、err_thrd中任意一个参数值后，回显信息会提示确认参数值修改；若设置的参数值与已配置的参数值相同则不会出现提示信息。
- 可使用  获取PFC反压持续累计时间以及检测计数
命令查看告警门限和差错门限的计数。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -pfc_storm -s mode 1

```
[Warning]mode has been changed to 1 [only warn and err counts are counted, and no closing action is performed].
Cmd executed successfully!
```

hccn_tool -i 0 -pfc_storm -s detect_period 60

```
[Warning]detect_period has been changed to 60(100ms).
Historical statistics may no longer be applicable.
You should clear the statistics count with command 'hccn_tool [-i %d] -pfc_stat -c'
Are you sure you want to continue?(y/n)
y
Cmd executed successfully!
```

---

## 配置导入CA证书

##### 命令格式

hccn_tool -i %d -tlsca -importcert alias %s path %s

##### 功能说明

导入CA证书到设备CA证书库中，适用于建立不同类型设备及不同证书之间的安全通道。当多台设备上使用了不同类型的TLS证书并需要进行集合通信时，需要使用该功能进行CA证书库中不同CA证书的配置。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tlsca | 指定CA证书库功能。 |
| \-importcert | 指定将CA证书导入CA证书库功能。 |
| alias | 指定CA证书库中CA证书别名，长度为1~63，可在大写字母、小写字母、数字、中划线、下划线字符类型中任选一种或几种或全部，例如2041\_CA1。 |
| path | 指定CA证书库中的CA证书的存放路径。建议存放在执行该命令的用户的家目录下，避免文件被非法用户篡改或删除，建议使用绝对路径。 |

##### 使用指南

- 当两台设备证书为不同CA证书签发，在进行集合通信组网时，需导入通信对端的CA证书到本设备中。
- 可使用  查询CA证书信息
命令查询当前导入CA证书库中的CA证书信息。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | N | N | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

导入CA证书到芯片0的CA证书库中。

hccn_tool -i 0 -tlsca -importcert alias 2041_CA1 path Equipment_Root_CA_2041.pem

```
Cmd executed successfully!
```

---

## 配置光模块硬复位

##### 命令格式

hccn_tool -i %d -optical -s hard_reset

##### 功能说明

硬复位光模块。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-optical | 指定光模块属性。 |
| \-s | 设置属性。 |
| hard\_reset | 光模块硬复位。 |

##### 使用指南

- 铜缆条件下，不支持该命令功能。
- 该命令需用户二次确认后才能执行成功，执行该命令后会触发网口link状态由up变为down，进行光模块硬复位，需最多等待60秒后网口link状态由down恢复为up。
- 共用一个光模块的两个NPU芯片物理ID，一个配置光模块硬复位，另一个也同步被配置。
- 执行该命令若提示“Can not operate, because the xsfp has already been auto-downgraded. Please retry after disable the auto-downgrade switch.”，表示当前已触发降lane，不可配置光模块硬复位。降lane状态下，需使用  配置降lane信息
命令关闭降lane，再进行光模块硬复位配置。
- 若使用了  配置光模块环回
命令配置环回、  配置光模块关光
命令配置关光后，执行光模块硬复位，环回、关光的配置会被解除。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -optical -s hard_reset
```
[WARNING] This optical module set mode will influence co-groups.
[WARNING]Running this command may cause errors to other programs that are using the network port. Please ensure that all other programs are stopped before proceeding with this command.
Are you sure you want to continue?(y/n)
y
Cmd executed successfully!
```

---

## 配置光模块软复位

##### 命令格式

hccn_tool -i %d -optical -s soft_reset

##### 功能说明

配置光模块软复位。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-optical | 指定光模块属性。 |
| \-s | 设置属性。 |
| soft\_reset | 光模块软复位。 |

##### 使用指南

- 铜缆条件下，不支持该命令功能。
- 该命令需用户二次确认后才能执行成功，执行该命令后会触发网口link状态由up变为down，进行光模块软复位，需最多等待60秒后网口link状态由down恢复为up。
- 共用一个光模块的两个NPU芯片物理ID，一个配置光模块软复位，另一个也同步被配置。
- 执行该命令若提示“Can not operate, because the xsfp has already been auto-downgraded. Please retry after disable the auto-downgrade switch.”，表示当前已触发降lane，不可配置光模块软复位。降lane状态下，需使用  配置降lane信息
命令关闭降lane，再进行光模块软复位配置。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -optical -s soft_reset
```
[WARNING] This optical module set mode will influence co-groups.
[WARNING]Running this command may cause errors to other programs that are using the network port. Please ensure that all other programs are stopped before proceeding with this command.
Are you sure you want to continue?(y/n)
y
Cmd executed successfully!
```

---

## 配置光模块关光

##### 命令格式

hccn_tool -i %d -optical -s tx_disable all

##### 功能说明

光模块停止发送光信号。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-optical | 指定光模块属性。 |
| \-s | 设置属性。 |
| tx\_disable | 停止发送信号。 |
| all | 指定所有lane。 |

##### 使用指南

- 铜缆条件下，不支持该命令功能。
- 执行该命令若提示“Can not operate, because the xsfp has already been auto-downgraded. Please retry after disable the auto-downgrade switch.”，表示当前已触发降lane，不可配置光模块关光。降lane状态下，需使用  配置降lane信息
命令关闭降lane，再进行光模块关光配置。
- 执行该命令若提示“The system is in optical module initializing, please try again later.”，表示当前光模块初始化未完成，不允许配置。
- 该命令需用户二次确认后才能执行成功。
- 共用一个光模块的两个NPU芯片物理ID，一个配置光模块关光，另一个也同步被配置。
- 该命令需和  配置光模块开光
命令间隔5s执行。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -optical -s tx_disable all

```
[WARNING] This optical module set mode will influence co-groups.
[WARNING]Running this command may cause errors to other programs that are using the network port. Please ensure that all other programs are stopped before proceeding with this command.
Are you sure you want to continue?(y/n)
y
Cmd executed successfully!
```

---

## 配置光模块开光

##### 命令格式

hccn_tool -i %d -optical -s tx_enable all

##### 功能说明

光模块开始发送光信号。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-optical | 指定光模块属性。 |
| \-s | 设置属性。 |
| tx\_enable | 开始发送信号。 |
| all | 指定所有lane。 |

##### 使用指南

- 铜缆条件下，不支持该命令功能。
- 执行该命令若提示“Can not operate, because the xsfp has already been auto-downgraded. Please retry after disable the auto-downgrade switch.”，表示当前已触发降lane，不可配置光模块开光。降lane状态下，需使用  配置降lane信息
命令关闭降lane，再进行光模块开光配置。
- 执行该命令若提示“The system is in optical module initializing, please try again later.”，表示当前光模块初始化未完成，不允许配置。
- 该命令需用户二次确认后才能执行成功。
- 共用一个光模块的两个NPU芯片物理ID，一个配置光模块开光，另一个也同步被配置。
- 需和  配置光模块关光
命令间隔5秒执行，执行该命令后，需最多等待60秒，可以将  配置光模块关光
命令触发的网口link状态down恢复为up。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -optical -s tx_enable all

```
[WARNING] This optical module set mode will influence co-groups.
Are you sure you want to continue?(y/n)
y
Cmd executed successfully!
```

---

## 配置光模块高功耗

##### 命令格式

hccn_tool -i %d -optical -s high_power

##### 功能说明

配置光模块高功耗。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-optical | 指定光模块属性。 |
| \-s | 设置属性。 |
| high\_power | 光模块高功耗。 |

##### 使用指南

- 铜缆条件下，不支持该命令功能。
- 该命令需用户二次确认后才能执行成功。
- 共用一个光模块的两个NPU芯片物理ID，一个配置光模块高功耗，另一个也同步被配置。
- 该命令执行后，需最多等待60秒，可以将  配置光模块低功耗
命令触发的网口link状态down恢复为up。
- 执行该命令若提示“The system is in optical module initializing, please try again later.”，表示当前光模块初始化未完成，不允许配置。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -optical -s high_power

```
[WARNING] This optical module set mode will influence co-groups.
Are you sure you want to continue?(y/n)
y
Cmd executed successfully!
```

---

## 配置光模块低功耗

##### 命令格式

hccn_tool -i %d -optical -s low_power

##### 功能说明

配置光模块低功耗。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-optical | 指定光模块属性。 |
| \-s | 设置属性。 |
| low\_power | 光模块低功耗。 |

##### 使用指南

- 铜缆条件下，不支持该命令功能。
- 该命令需用户二次确认后才能执行成功。
- 共用一个光模块的两个NPU芯片物理ID，一个配置光模块低功耗，另一个也同步被配置。
- 执行该命令若提示“Can not operate, because the xsfp has already been auto-downgraded. Please retry after disable the auto-downgrade switch.”，表示当前已触发降lane，不可配置光模块低功耗。降lane状态下，需使用  配置降lane信息
命令关闭降lane，再进行光模块低功耗配置。
- 执行该命令若提示“The system is in optical module initializing, please try again later.”，表示当前光模块初始化未完成，不允许配置。
- 执行该命令后，再执行  配置光模块高功耗
命令配置高功耗，使用  获取光模块信息
命令查询到的部分字段值为0。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -optical -s low_power

```
[WARNING] This optical module set mode will influence co-groups.
[WARNING]Running this command may cause errors to other programs that are using the network port. Please ensure that all other programs are stopped before proceeding with this command.
Are you sure you want to continue?(y/n)
y
Cmd executed successfully!
```

---

## 配置网口down滤抖时间

##### 命令格式

hccn_tool -i %d -link -s down_fault_time %d

##### 功能说明

配置网口down告警的滤抖时间。该命令支持配置持久化。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-link | 指定网口link状态。 |
| \-s | 设置属性。 |
| down\_fault\_time | 网口down告警的滤抖时间。 持续时间小于该值的网口down事件会被视为正常的网口抖动被过滤，不会在npu\-smi和iBMC页面上触发告警，但获取网口link历史状态命令仍会记录所有网口状态变化。 未配置时down\_fault\_time默认为0，0表示任何网口down事件都会上报不会过滤。取值范围：0~3，单位：s 建议配置down\_fault\_time值为1。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -link -s down_fault_time 1

```
Cmd executed successfully!
```

---

## 配置CDR重传检测滤抖时间

##### 命令格式

hccn_tool -i %d -scdr_reset -s delay_time %d

##### 功能说明

配置CDR固件重传检测滤抖时间。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-scdr\_reset | 指定CDR固件重传检测。 |
| \-s | 设置属性。 |
| delay\_time | CDR固件重传检测滤抖时间，单位为s，默认值为0，范围：0~60。 |

##### 使用指南

- 当  表1
中的支持情况为Y且使用  获取CDR厂家、型号、固件版本号及其它信息
命令查询出的“Manufacturer”字段为“HUYANG024”时，支持使用该命令功能。
- 共用一个CDR的两个NPU芯片物理ID，一个配置重传检测滤抖时间，另一个也同步被配置。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -scdr_reset -s delay_time 10

```
[WARNING] Running this command will influence another device that shares the same CDR.
Are you sure you want to continue?(y/n)
y
Cmd executed successfully!
```

---

## 配置CRL文件

##### 命令格式

hccn_tool -i %d -tls -s path %s crl %s

##### 功能说明

配置CRL（Certificate Revocation List）文件。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tls | 指定TLS相关命令。 |
| \-s | 设置属性。 |
| path | 指定证书/私钥/吊销列表的存放路径（建议放在执行该命令的用户的家目录下，避免文件被非法用户篡改或删除），建议使用绝对路径。 |
| crl | 吊销列表文件名称。 |

##### 使用指南

- 文件名长度：最多255Byte，包括后缀（如：crl.pem，文件名长度为7）。
- 吊销列表文件大小：最大20480Byte。
- 仅支持CRL类型的吊销列表。
- 支持配置TLS证书最后一级生成的CRL文件。

- 所有吊销列表必须处于有效期内，建议定期更新配置。
- 用户需确保私钥、证书、吊销列表的配套，否则可能导致替换失败。
- 使用该命令配置CRL文件之前需已存在TLS证书，可使用  获取TLS证书信息
命令查询是否已配置TLS证书。若未配置，可使用  替换证书套件
配置TLS证书。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | N | N | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -tls -s path /root crl crl.pem

```
[WARNING] Please delete the private key file after updating for security considerations
Cmd executed successfully!
```

---

## 配置RoCE的UDP源端口号为code模式

##### 命令格式

hccn_tool -i %d -udp -s code -t nslb-dp [listen_port %d]

##### 功能说明

配置RoCE的UDP源端口号为code模式。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-udp | 指定UDP。 |
| \-s | 设置属性。 |
| code | 配置UDP源端口号模式为code模式，由业务面指定UDP源端口号。 |
| \-t | code模式下可选的算法类型。 |
| nslb\-dp | 网络级负载均衡算法（Network Scale Load Balance）。 |
| listen\_port（可选） | 侦听端口号，取值范围：10000~57999，默认为16668。 |

##### 使用指南

- 可通过  获取RoCE的UDP源端口号
命令查询，若status为“code(nslb_dp)”，即为code模式下的nslb_dp算法类型。
- 执行该命令配置RoCE的UDP源端口号为code模式与  配置RoCE的UDP源端口号为固定模式
、  配置RoCE的UDP源端口号为自动模式
互斥，执行该命令后会删除之前的UDP源端口号的配置模式。
- 业务运行场景下不建议修改UDP源端口号的配置模式。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -udp -s code -t nslb-dp

```
Cmd executed successfully!
```

hccn_tool -i 0 -udp -s code -t nslb-dp listen_port 10000

```
Cmd executed successfully!
```

---

## 配置RoCE的UDP源端口号为多QP模式

##### 命令格式

hccn_tool -i %d -udp -s multi_qp count %d port %s

##### 功能说明

配置RoCE的UDP源端口号为多QP模式。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-udp | 指定UDP。 |
| \-s | 设置属性。 |
| multi\_qp | 配置UDP源端口号模式为多QP模式，由业务面指定源端口号。 |
| count | 端口数，取值范围：2~32。 |
| port | 端口号，取值范围：4097~65535。 设置格式为port1,port2,...,portn或port1\-port2两种方式。 |

##### 使用指南

- 可通过  获取RoCE的UDP源端口号
命令查询，若status为“multi_qp”，即为多QP模式。
- 执行该命令配置RoCE的UDP源端口号为多QP模式与  配置RoCE的UDP源端口号为固定模式
、  配置RoCE的UDP源端口号为自动模式
、  配置RoCE的UDP源端口号为code模式
互斥，执行该命令后会删除之前的UDP源端口号的配置模式。
- 业务运行场景下不建议修改UDP源端口号的配置模式。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -udp -s multi_qp count 3 port 4097,4098,4099

```
Cmd executed successfully!
```

hccn_tool -i 0 -udp -s multi_qp count 6 port 4097-4102

```
Cmd executed successfully!
```

---

## 配置诊断模式

##### 命令格式

hccn_tool -i %d -diagnostic -s enable on/off duration <time>

##### 功能说明

配置诊断模式。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-diagnostic | 指定诊断模式。 |
| \-s | 设置属性。 |
| enable | 诊断模式开关状态，默认为off，取值on或off。 |
| duration <time> | 诊断模式持续时间，默认为60，取值范围：5~720，单位为：min。 |

##### 使用指南

进入诊断模式后，原始光模块自愈功能（自动恢复能力，能够在特定故障条件下自动检测并尝试恢复通信连接）不生效。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -diagnostic -s enable on duration 5

```
[WARNING] Executing this command may affect basic network functionality. After performing operations on the optical module, please reset the optical module to ensure proper operation.
Are you sure you want to continue?(y/n)
y
Cmd executed successfully!
```

---

## 配置I2C进行写操作

##### 命令格式

hccn_tool -i %d -diagnostic -s i2c_mode write object <name> page <index> offset <index> size <index> value <data>

##### 功能说明

配置I2C进行写操作。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-diagnostic | 指定诊断模式。 |
| \-s | 设置属性。 |
| i2c\_mode | 指定I2C操作模式，本小节指定为write。 |
| write | 光模块写操作。 |
| object <name> | 指定从设备对象，当前仅支持xsfp。 |
| page <index> | 指定寄存器页数，取值范围：0x0~0xFF或0~255。 |
| offset <index> | 指定寄存器偏移，page0范围为0~255，其中118~125为光模块的电子标签，不允许写入；其余page页范围为128~255。 |
| size <index> | 指定操作寄存器个数，取值范围：1~4，最多允许连续操作4个寄存器。 |
| value <data> | 指定写入寄存器的值，取值范围：1Byte~4Byte。 |

##### 使用指南

- 当参数object指定从设备对象为xsfp时，不支持铜缆。
- 使用该命令前需使用  配置诊断模式
命令启用诊断模式且光模块需在位。
- 该命令功能为I2C通用的写能力操作，当前支持的从设备为xsfp，兼容情况以实际为准。
- 光模块支持的写寄存器页数和每一页具体的寄存器以实际兼容的为准。
- 不支持进行从设备寄存器跨页写操作。
- 因为实际进行写操作的寄存器为offset~offset+size-1，所以参数offset和size之间取值需满足如下约束条件：

  - page0：offset + size - 1 < 118或offset + size - 1 > 125且offset + size - 1 ≤ 255
  - 其他支持的page：offset + size - 1 ≤ 255
- 操作寄存器可能会导致网络基本功能失效，操作光模块寄存器后，需要手动复位光模块，可使用  配置光模块硬复位
或  配置光模块软复位
命令复位光模块。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -diagnostic -s i2c_mode write object xsfp page 0x10 offset 130 size 1 value 0xff

```
Cmd executed successfully!
```

---

## 配置I2C进行读操作

##### 命令格式

hccn_tool -i %d -diagnostic -s i2c_mode read object <name> page <index> offset <index> size <index>

##### 功能说明

配置I2C进行读操作。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-diagnostic | 指定诊断模式。 |
| \-s | 设置属性。 |
| i2c\_mode | 指定I2C操作模式，本小节指定为read。 |
| read | 光模块读操作。 |
| object <name> | 指定从设备对象，当前支持xsfp和cpld。 当参数object取cpld时，不支持设置page、offset、size参数。 |
| page <index> | 指定寄存器页数，取值范围：0x0~0xFF或0~255。 |
| offset <index> | 指定寄存器偏移，page0范围为0~255；其余page页范围为128~255。 |
| size <index> | 指定操作寄存器个数，取值范围：1~128。 |

##### 使用指南

- 当参数object指定从设备对象为xsfp，不支持铜缆。

- 使用该命令前需使用  配置诊断模式
命令启用诊断模式且光模块需在位。
- 该命令功能为I2C通用的读操作能力，当前支持的从设备为xsfp，兼容情况以实际为准。
- 光模块支持的读寄存器页数和每一页具体的寄存器以实际兼容的为准。
- 不支持进行从设备寄存器跨页读操作。
- 因为实际进行读操作的寄存器为offset~offset+size-1，所以参数offset和size之间取值需满足约束条件：offset + size - 1 ≤ 255

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- hccn_tool -i 0 -diagnostic -s i2c_mode read object xsfp page 0x10 offset 130 size 1

```
Page 10h Memory : 130 - 130
[130]: 00
Cmd executed successfully!
```

- hccn_tool -i 0 -diagnostic -s i2c_mode read object cpld

```
+-------------------------------------------------------------------------------+
|                                   CPLD INFO                                   |
+---------+------+------+------+------+------+------+------+------+------+------+
| address | 0x09 | 0x0a | 0x0b | 0x0c | 0x0d | 0x0e | 0x0f | 0x10 | 0x11 | 0x12 |
|  value  | 0x00 | 0x00 | 0x03 | 0x03 | 0x0f | 0x00 | 0xfe | 0x06 | 0x01 | 0x00 |
+---------+------+------+------+------+------+------+------+------+------+------+
| address | 0x13 | 0x14 |  --  |  --  |  --  |  --  |  --  |  --  |  --  |  --  |
|  value  | 0x70 | 0x00 |  --  |  --  |  --  |  --  |  --  |  --  |  --  |  --  |
+---------+------+------+------+------+------+------+------+------+------+------+
```

---

## 配置TC服务质量

##### 命令格式

hccn_tool -i %d -tc_qos -s tsa <params> tcbw <params>

##### 功能说明

配置TC服务质量。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tc\_qos | 指定TC服务质量。 |
| \-s | 设置属性。 |
| tsa <params> | 为每个TC设置调度算法，TC范围为0~3，调度算法类型为ets或strict，默认为ets，最多可为4个TC设置调度算法。例如输入格式为0:strict,1:ets,2:ets,3:ets。 ets：支持带宽分配，可为每个优先级队列分配比例带宽。 strict：调度严格按照优先级从高到低的次序，优先发送高优先级队列中的数据，当高优先级队列为空时，再发送低优先级队列中的数据。 |
| tcbw <params> | 设置的TC带宽分配（以百分比表示），默认为25。取值与tsa参数输入的格式一一对应，例如当tsa参数输入格式为0:strict,1:ets,2:ets,3:ets时，tcbw参数输入格式为0:0,1:30,2:30,3:40。 当TC设置调度算法为ets时，对应的TC带宽分配取值不能为0且各TC带宽分配值相加等于100。 当TC设置调度算法为strict时，对应取值为0。 |

##### 使用指南

- 当网口link状态为down时，不支持配置。
- 执行该命令配置TC服务质量，仅当NPU网卡作为发送端时生效配置。
- 当NPU网口link状态为down且无法通过执行  3.32 Link up网口
命令或  配置恢复功能接口
命令恢复NPU网口link状态为up时，  3.32 Link up网口
命令或  配置恢复功能接口
命令执行后提示恢复失败，查询hccn_config.log日志存在提示信息“Failed to restore the tc_qos configuration.”，属于正常现象，需根据实际情况恢复网口link状态为up，待网口link状态持续稳定为up后，可手动执行  配置恢复功能接口
命令恢复配置或再次执行当前命令重新配置TC服务质量。
- 当TC的调度算法（参数tsa）由ets修改为strict时，对应的TC带宽分配（参数tcbw）修改为0；当TC的调度算法由strict修改为ets时，对应的TC带宽分配值相加等于100。
-   配置网口队列优先级与TC的映射
命令可为8个优先级队列设置映射到4个TC序号（序号0、1、2、3），故当前命令最多可为4个TC设置调度算法和带宽分配，且设置的TC调度算法类型为ets的数量需小于等于  配置网口队列优先级与TC的映射
命令设置的队列优先级和TC的映射中使用的TC数量，若设置超出队列优先级和TC的映射中使用的TC数量，会有报错提示“Get invalid parameters, please check prio_tc config.”，可参见  执行配置TC服务质量命令出现“Get invalid parameters, please check prio_tc config.”的报错
解决报错问题。
- 可使用  查询TC服务质量
查看执行该命令配置TC服务质量后的“TC Bandwidth”、“TSA_MAP”配置值。
- 当为TC设置调度算法类型全为strict时，使用  查询TC服务质量
或  获取本端LLDP接口
命令查询到的“TC Bandwidth”回显为“0% 0% 0% 0% 0% 0% 0% 100%”，“TSA_MAP”回显为“0:strict 1:strict 2:strict 3:strict 4:strict 5:strict 6:strict 7:strict”。
- 执行服务器节点重启和NPU热复位后，TC服务质量的配置持久化功能需等待网口up后恢复配置，若持久化配置恢复失败，可手动执行  配置恢复功能接口
命令恢复配置或再次执行当前命令重新配置TC服务质量。
- 网口link状态多次闪断（网口link跳变为link down后自动恢复为link up）期间，若出现偶发的持久化配置恢复失败或手动配置TC服务质量失败，待网口link状态持续稳定为up后，可手动执行  配置恢复功能接口
命令恢复配置或再次执行当前命令重新配置TC服务质量。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -tc_qos -s tsa 0:strict,1:ets,2:ets,3:ets tcbw 0:0,1:30,2:30,3:40

```
Cmd executed successfully!
```

---

## 配置光模块SNR查询开关

##### 命令格式

hccn_tool -i %d -optical_snr -s status enable/disable

##### 功能说明

配置光模块SNR查询开关。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-optical\_snr | 指定optical\_snr属性。 |
| \-s | 设置属性。 |
| status | 光模块SNR查询开关状态，取值为enable或disable，默认为disable。 \-enable：开启非兼容性光模块SNR查询开关。 \-disable：关闭非兼容性光模块SNR查询开关。 |

##### 使用指南

- 不在兼容性列表内的光模块使用该功能开启光模块SNR查询开关，  获取光模块信息
命令或  获取光模块v2信息
命令查询SNR不进行白名单校验拦截，可对应  查询光模块SNR相关信息
查询到的光模块实际的SNR支持检测情况获取光模块SNR结果。
- 若光模块自身在兼容性列表内，则即使关闭该功能后也可以通过  获取光模块信息
命令或  获取光模块v2信息
命令获取到光模块SNR结果。
- 若光模块自身不支持SNR查询功能，则即使开启该功能后也无法通过  获取光模块信息
命令或  获取光模块v2信息
命令获取到光模块SNR结果。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -optical_snr -s status enable

```
Cmd executed successfully!
```

---

## 导出DFX维测信息

##### 命令格式

hccn_tool -i %d -dump -t adapt_info

##### 功能说明

导出DFX维测信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-dump | 指定dump属性，读取\-t指定的信息。 |
| \-t | 指定导出的具体DFX维测信息。 |
| adapt\_info | 建链状态机运行状态。 |

##### 使用指南

执行该命令后提示“Cmd executed successfully!”，表示命令执行成功。执行msnpureport -f搜集NPU侧日志，会在当前路径下生成一个以时间命名的日志文件夹。例如可在该日志文件夹的路径/slog/device-os-0/debug/device-1的NPU-IMP日志里查看建链状态机运行记录。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -dump -t adapt_info

```
Cmd executed successfully!
```

##### 输出说明

无。

---

## 配置预留内存

##### 命令格式

hccn_tool -i %d -mem_reserve -s type <type> size <value>

##### 功能说明

配置Device侧的片上内存资源预留大小。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-mem\_reserve | 指定预留内存。 |
| \-s | 设置属性。 |
| type <type> | 指定type类型，目前仅支持输入pdccl。 |
| size <value> | 配置预留的内存空间大小，单位为MB。允许输入的值为0、2、4、8、16、32、64、128、256、512。 |

##### 使用指南

- 需在业务拉起前进行内存预留，否则预留内存命令虽然下发成功，但实际并未生效。
- 预留的内存过小，可能会导致业务无法拉起，需根据业务场景评估，设置合理的预留内存大小。
- 如果需更改预留内存大小，需在设置成功后，进行设备重启生效。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- 示例1：首次配置执行成功，并下发到Device侧生效。
  hccn_tool -i 0 -mem_reserve -s type pdccl size 256

```
Cmd executed successfully!
```

- 示例2：非首次配置，仅配置到配置文件中，需下次重启生效。
  hccn_tool -i 0 -mem_reserve -s type pdccl size 512

```
[Info] The configuration takes effect only after the device is rebooted.
Cmd executed successfully!
```

##### 输出说明

无。

---

## 添加邻接表

##### 命令格式

hccn_tool [-i %d] -neigh -inet6 -a [dev %s] [ipv6_address %s] [mac %s]

##### 功能说明

添加邻接表表项。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-neigh | 指定邻接表属性。 |
| \-inet6 | 表示使用IPv6协议。 |
| \-a | 添加属性。 |
| dev | 指定邻接表应用到的网络设备，如eth0。 |
| ipv6\_address | IPv6地址。 |
| mac | 指定邻接表的MAC地址。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- 20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34需替换为实际的IPv6地址。
- xx:xx:xx:xx:xx:xx需替换为实际的MAC地址。

hccn_tool -i 0 -neigh -inet6 -a dev eth0 ipv6_address 20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34 mac xx:xx:xx:xx:xx:xx

```
Cmd executed successfully!
```

---

## 添加ARP表项

##### 命令格式

hccn_tool [-i %d] -arp -a [dev %s] [ip %s] [mac %s]

##### 功能说明

添加ARP表项。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-arp | 指定ARP属性。 |
| \-a | 添加属性。 |
| dev | 指定ARP表项应用到的网络设备，如eth0。 |
| ip | 指定ARP表项的IP地址。 |
| mac | 指定ARP表项的MAC地址。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -arp -a dev eth0 ip 172.16.100.101 mac xx:xx:xx:xx:xx:xx

```
Cmd executed successfully!
```

xx:xx:xx:xx:xx:xx需替换为实际的MAC地址。

---

## 添加路由表项

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -route -a [address %s] [netmask %s] [gateway %s]

- IPv6命令如下：
  hccn_tool [-i %d] -route -inet6 -a [ipv6_address %s] [prefix_length %d] [next_address %s]

##### 功能说明

添加路由表项。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-route | 指定路由表属性。 |
| \-inet6 | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-a | 添加属性。 |
| address | 目的网段。支持IPv4格式。 |
| netmask | 目的网段子网掩码。支持IPv4格式。 |
| gateway | IPv4协议的本端网关IP。 |
| ipv6\_address | 目的网段。支持IPv6格式。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| prefix\_length | 目的网段的前缀长度。取值范围：0~128。支持IPv6格式。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| next\_address | IPv6协议的本端网关IP。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |

##### 使用指南

- 所有设备添加总路由条数不能超过5000条，超过则返回提示“Route rows reaches max! Can not add anymore!”。
- 命令中配置的本端网关IP需与当前NPU RoCE网口IP同网段。可使用  获取IP地址和子网掩码
命令获取当前IP地址。
- 命令中目的网段的主机号需为0。
- Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持IPv6命令。
- 对于Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品，一个NPU的一个chip添加路由表项后，该NPU的另一个chip即同时添加了相同的路由表项。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例：
  hccn_tool -i 0 -route -a address 172.16.10.0 netmask 255.255.255.0 gateway 172.16.2.2

```
Cmd executed successfully!
```

- IPv6使用示例：
  命令中的20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx35需替换为实际的IPv6地址。

  hccn_tool -i 0 -route -inet6 -a ipv6_address fexx:xxxx:: prefix_length 64 next_address 20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx35

```
Cmd executed successfully!
```

---

## 添加IP rule规则

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -ip_rule -a [dir %s] [ip %s] [table %d]

- IPv6命令如下：
  hccn_tool [-i %d] -ip_rule -inet6 -a [dir %s] [ipv6_address %s] [table %d]

##### 功能说明

添加IP rule规则。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-ip\_rule | 指定IP rule。 |
| \-inet6 | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-a | 添加属性。 |
| dir | 指定规则应用的报文方向。取值范围：from、to。 |
| ip | 指定规则应用的IP地址。支持IPv4格式。 |
| ipv6\_address | 指定规则应用的IP地址。支持IPv6格式。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| table | 指定规则应用的路由表地址。取值范围为0~255，默认值为254（即main表：主路由表）。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv6使用示例：
  hccn_tool -i 0 -ip_rule -inet6 -a dir from ipv6_address ::2:300:10:0:df00:400 table 100

```
Cmd executed successfully!
```

- IPv4使用示例：
  hccn_tool -i 0 -ip_rule -a dir from ip 172.16.100.116 table 116

```
Cmd executed successfully!
```

---

## 添加IP route表项

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -ip_route -a [ip %s] [ip_mask %d] [via %s] [dev %s] [table %d]

- IPv6命令如下：
  hccn_tool [-i %d] -ip_route -inet6 -a [ipv6_address %s] [prefix_length %d] [ipv6_via %s] [dev %s] [table %d]

##### 功能说明

添加IP route表项。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-ip\_route | 指定IP route。 |
| \-inet6 | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-a | 添加属性。 |
| ip | 指定路由表的目的网段。支持IPv4。 |
| ip\_mask | 指定路由表目的网段掩码位数。取值范围：0~32。支持IPv4格式。 |
| via | 指定路由表的网关IP。支持IPv4格式。 |
| ipv6\_address | 指定路由表的目的网段。支持IPv6格式。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| prefix\_length | 指定路由表目的网段掩码位数。取值范围：0~128。支持IPv6格式。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| ipv6\_via | 指定路由表的网关IP。支持IPv6格式。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| dev | 指定路由表的网络设备。 |
| table | 指定路由表的位置。取值范围为0~255，默认值为254（即main表：主路由表）。 |

##### 使用指南

同一个NPU的两个chip不支持添加参数table、参数IP相同的IP route表项，当一个NPU的一个chip添加IP route表项后，该NPU的另一个chip即同时添加了相同的IP route表项。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPV6使用示例：
  hccn_tool -i 0 -ip_route -inet6 -a ipv6_address ::2:300:10:0:df00:400 prefix_length 64 ipv6_via ::2:300:10:0:df00:412 dev eth0 table 102

```
Cmd executed successfully!
```

- IPv4使用示例：
  hccn_tool -i 0 -ip_route -a ip 172.16.100.0 ip_mask 24 via 172.16.100.116 dev eth0 table 116

```
Cmd executed successfully!
```

---

## 删除邻接表

##### 命令格式

hccn_tool [-i %d] -neigh -inet6 -d [dev %s] [ipv6_address %s]

##### 功能说明

删除邻接表表项。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-neigh | 指定邻接表属性。 |
| \-inet6 | 表示使用IPv6协议。 |
| \-d | 删除属性。 |
| dev | 指定邻接表应用到的网络设备，如eth0。 |
| ipv6\_address | IPv6地址。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

命令中的20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34需替换为实际的IPv6地址。

hccn_tool -i 0 -neigh -inet6 -d dev eth0 ipv6_address 20xx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xx34

```
Cmd executed successfully!
```

---

## 删除ARP表项

##### 命令格式

hccn_tool [-i %d] -arp -d [dev %s] [ip %s]

##### 功能说明

删除ARP表项。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-arp | 指定ARP属性。 |
| \-d | 删除属性。 |
| dev | 指定ARP表项应用到的网络设备，如eth0。 |
| ip | 指定ARP表项的IP地址。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -arp -d dev eth0 ip 172.16.100.101

```
Cmd executed successfully!
```

---

## 删除路由表项

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -route -d [address %s] [netmask %s]

- IPv6命令如下：
  hccn_tool [-i %d] -route -inet6 -d [ipv6_address %s] [prefix_length %d]

##### 功能说明

删除路由表项。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-route | 指定路由表属性。 |
| \-inet6 | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-d | 删除属性。 |
| address | 目的网段。支持IPv4格式。 |
| netmask | 目的网段子网掩码。支持IPv6格式。 |
| ipv6\_address | 目的网段。支持IPv4格式。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| prefix\_length | 目的网段的前缀长度。取值范围：0~128。支持IPv6格式。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |

##### 使用指南

- Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持IPv6命令。
- 对于Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品，一个NPU的一个chip的路由表项被删除后，该NPU的另一个chip中的此路由表项也被删除。
- IPv6指令操作的是table 254，建议使用  获取IP route表项
命令查询main表（主路由表）table 254后，再使用当前指令删除存在的路由表项。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例：
  hccn_tool -i 0 -route -d address 172.16.10.0 netmask 255.255.255.0

```
Cmd executed successfully!
```

- IPv6使用示例：
  命令中的fexx:xxxx::需替换为实际的IPv6地址。

  hccn_tool -i 0 -route -inet6 -d ipv6_address fexx:xxxx:: prefix_length 64

```
Cmd executed successfully!
```

---

## 删除TLS证书信息

##### 命令格式

hccn_tool [-i %d] -tls -c [host]

##### 功能说明

销毁TLS证书和私钥。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tls | 指定TLS相关命令。 |
| \-c | 清理证书、私钥信息。 |
| host | 清理host侧的TLS证书信息的标志，命令不带“host”时，清理Device侧的TLS证书信息。 |

##### 使用指南

可以使用删除CRL文件命令单独删除CRL文件。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Host侧证书） | Y（Host侧证书） | Y（Host侧证书） |
| Atlas 800T A3 超节点 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Device侧、Host侧证书） | Y（Host侧证书） | Y（Host侧证书） | Y（Host侧证书） | Y（Host侧证书） |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -tls -c

```
Cmd executed successfully!
```

hccn_tool -i 0 -tls -c host

```
Cmd executed successfully!
```

---

## 删除基于IP对配置的RoCE UDP源端口号

##### 命令格式

hccn_tool [-i %d] -udp -d [port %d] [sip %s] [dip %s]

##### 功能说明

删除基于IP对配置的RoCE UDP源端口号。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-udp | 指定UDP。 |
| \-d | 删除属性。 |
| port | 指定删除的UDP源端口号。默认为4791，取值范围：4097\-65535。 |
| sip | 源IP地址，用于配置基于IP对的RoCE UDP源端口号。 |
| dip | 目的IP地址，用于配置基于IP对的RoCE UDP源端口号。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -udp -d port 4567 sip 172.16.2.1 dip 172.16.2.2

```
Cmd executed successfully!
```

---

## 删除IP rule规则

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -ip_rule -d [dir %s] [ip %s]

- IPv6命令如下：
  hccn_tool [-i %d] -ip_rule -inet6 -d [dir %s] [ipv6_address %s]

##### 功能说明

删除IP rule规则。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-ip\_rule | 指定IP rule。 |
| \-inet6 | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-d | 删除属性。 |
| dir | 指定规则应用的报文方向。取值范围：from、to。 |
| ip | 指定规则应用的IP地址。支持IPv4格式。 |
| ipv6\_address | 指定规则应用的IP地址。支持IPv6格式。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv6使用示例：
  hccn_tool -i 0 -ip_rule -inet6 -d dir from ipv6_address ::2:300:10:0:df00:400

```
Cmd executed successfully!
```

- IPv4使用示例：
  hccn_tool -i 0 -ip_rule -d dir from ip 172.16.100.116

```
Cmd executed successfully!
```

---

## 删除IP route表项

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -ip_route -d [ip %s] [ip_mask %d] [table %d]

- IPv6命令如下：
  hccn_tool [-i %d] -ip_route -inet6 -d [ipv6_address %s] [prefix_length %d] [table %d]

##### 功能说明

删除IP route表项。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-ip\_route | 指定IP route。 |
| \-inet6 | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-d | 删除属性。 |
| ip | 指定路由表的目的网段。支持IPv4格式。 |
| ip\_mask | 指定路由表目的网段掩码位数。取值范围：0~32。支持IPv4格式。 |
| ipv6\_address | 指定路由表的目的网段。支持IPv6格式。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| prefix\_length | 指定路由表目的网段掩码位数。取值范围：0~128。支持IPv6格式。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| table | 指定路由表的位置。取值范围为0~255，默认值为254（即main表：主路由表）。 |

##### 使用指南

对于Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品，一个NPU的一个chip的IP route表项被删除后，该NPU的另一个chip中的此IP route表项也被删除。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv6使用示例：
  hccn_tool -i 0 -ip_route -inet6 -d ipv6_address ::2:300:10:0:df00:400 prefix_length 64 table 102

```
Cmd executed successfully!
```

- IPv4使用示例：
  hccn_tool -i 0 -ip_route -d ip 172.16.100.0 ip_mask 24 table 116

```
Cmd executed successfully!
```

---

## 删除CA证书

##### 命令格式

hccn_tool -i %d -tlsca -deletecert { alias %s | all }

##### 功能说明

删除设备CA证书库中的CA证书。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tlsca | 指定CA证书库功能。 |
| \-deletecert | 删除CA证书库中的CA证书。 |
| alias | 指定删除CA证书库中该别名对应的CA证书，长度为1~63，可在大写字母、小写字母、数字、中划线、下划线格式中任选一种或几种或全部。 |
| all | 删除该设备上CA证书库中的所有CA证书。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | N | N | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- 删除芯片0的CA证书库中别名为2041_CA1的CA证书。
  hccn_tool -i 0 -tlsca -deletecert alias 2041_CA1

```
Cmd executed successfully!
```

- 删除芯片0的CA证书库中的所有CA证书。
  hccn_tool -i 0 -tlsca -deletecert all

```
Cmd executed successfully!
```

---

## 删除CRL文件

##### 命令格式

hccn_tool -i %d -tls -c crl

##### 功能说明

删除CRL文件。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tls | 指定TLS相关命令。 |
| \-c | 清理证书、私钥信息。 |
| crl | 证书吊销列表文件名称。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | N | N | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | N | N | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -tls -c crl

```
Cmd executed successfully!
```

---

## 清除路由表

##### 命令格式

- IPv4命令如下：
  hccn_tool [-i %d] -route -c

- IPv6命令如下：
  hccn_tool [-i %d] -route -inet6 -c

##### 功能说明

清除指定Device网口的静态路由。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-route | 指定路由表属性。 |
| \-inet6（可选） | 表示使用IPv6协议。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持该参数。 |
| \-c | 清除属性。 |

##### 使用指南

Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品支持IPv6命令。

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

- IPv4使用示例：
  hccn_tool -i 0 -route -c

```
Cmd executed successfully!
```

- IPv6使用示例：
  hccn_tool -i 0 -route -inet6 -c

```
Cmd executed successfully!
```

---

## 清零网卡报文统计信息

##### 命令格式

hccn_tool [-i %d] -stat -c

##### 功能说明

清零网卡报文统计信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-stat | 指定统计属性。 |
| \-c | 清除属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -stat -c

```
Cmd executed successfully!
```

---

## 清零网口link历史状态信息

##### 命令格式

hccn_tool [-i %d] -link_stat -c

##### 功能说明

清零网口link历史状态信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-link\_stat | 指定link历史状态属性。 |
| \-c | 清除属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -link_stat -c

```
Cmd executed successfully!
```

---

## 清除基于IP对配置的RoCE UDP源端口号

##### 命令格式

hccn_tool [-i %d] -udp -c

##### 功能说明

清除基于IP对配置的RoCE UDP源端口号

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-udp | 指定UDP。 |
| \-c | 清除属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -udp -c

```
Cmd executed successfully!
```

---

## 清零网口扩展统计信息

##### 命令格式

hccn_tool [-i %d] -stat_extra -c

##### 功能说明

清零网口扩展统计信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-stat\_extra | 指定网口扩展统计信息。 |
| \-c | 清除属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -stat_extra -c

```
Cmd executed successfully!
```

---

## 清零PFC反压持续累计时间以及检测计数

##### 命令格式

hccn_tool [-i %d] -pfc_stat -c

##### 功能说明

清零设备发送端/接收端每一个优先级队列暂停发送数据的持续累计时间，以及PFC风暴检测watchdog的告警和差错计数。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-pfc\_stat | 指定pfc\_stat。 |
| \-c | 清零属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | N | N | N | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -pfc_stat -c

```
Cmd executed successfully!
```

---

## 清零TC统计信息

##### 命令格式

hccn_tool [-i %d] -tc_stat -c

##### 功能说明

清零TC统计信息。

##### 参数说明

| 参数 | 说明 |
| --- | --- |
| \-i | 指定芯片物理ID。 Atlas 9000 A3 SuperPoD 集群算力系统的取值范围：0~7。 Atlas 900 A3 SuperPoD 超节点、Atlas 800T A3 超节点、Atlas 800I A3 系列硬件产品、A200T A3 Box8 系列硬件产品的取值范围：0~15。 |
| \-tc\_stat | 指定tc\_stat。 |
| \-c | 清零属性。 |

##### 使用指南

**表1 不同部署场景下的支持情况**

| 硬件型号/场景 | 物理机场景（裸机） | 物理机场景（裸机） | 物理机+特权容器场景 | 物理机+普通容器场景 | 直通虚拟机场景 | 直通虚拟机+特权容器场景 | 直通虚拟机+普通容器场景 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 硬件型号/场景 | root用户 | 运行用户组（非root用户） | root用户 | root用户 | root用户 | root用户 | root用户 |
| Atlas 9000 A3 SuperPoD 集群算力系统 | Y | N | Y | N | NA | NA | NA |
| Atlas 900 A3 SuperPoD 超节点 | Y | N | Y | N | Y | Y | N |
| Atlas 800T A3 超节点 | Y | N | Y | N | NA | NA | NA |
| Atlas 800I A3 系列硬件产品 | Y | N | Y | N | NA | NA | NA |
| A200T A3 Box8 系列硬件产品 | Y | N | Y | N | Y | Y | N |
| 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 | 注：Y表示支持；N表示不支持；NA表示不涉及，当前未规划此场景。 |

##### 使用示例

hccn_tool -i 0 -tc_stat -c

```
Cmd executed successfully!
```

---

## 如何区分产品超节点组网场景和非超节点组网场景

本文档中涉及的超节点组网场景主要指多台同款Atlas A3 中心推理和训练硬件产品设备通过HCCS总线网络平面互连组成的超节点集群。

使用《Atlas A3 中心推理和训练硬件 npu-smi 命令参考(https://support.huawei.com/enterprise/zh/ascend-computing/atlas-900-a3-superpod-pid-261207247?category=reference-guides&subcategory=command-reference)》中的“查询指定芯片超节点信息”章节获取“Server Index”值，当“Server Index”小于等于47时，即对应超节点组网场景；当“Server Index”大于47时，即对应非超节点组网场景。

---

## 如何查看日志记录

hccn_tool接口命令分为配置类和查询类，日志分别记录在不同的日志文件中。- 配置类命令，对于root用户，日志记录在路径“/var/log/hccn_tool”下的“hccn_config.log”日志文件中。
- 查询类命令，对于root用户，日志记录在路径“/var/log/hccn_tool”下的“hccn.log”日志文件中，对于非root用户，日志记录在路径“/home/用户名”下的“hccn.log”日志文件中。特殊的查询类命令日志记录在“hccn_config.log”日志文件中，详见具体章节说明。

- 对于root用户，若执行命令出现提示“[WARNING] "/var/log/hccn_tool" is not a directory, hccn_tool logs may be lost.”，请检查日志路径的有效性，即“/var/log/hccn_tool”目录下是否存在hccn_config.log文件或hccn.log文件。
- 对于非root用户，若执行命令出现提示“[WARNING] "/home/用户名" is not a directory, hccn_tool logs may be lost.”，请检查日志路径的有效性，即“/home/用户名”目录下是否存在hccn.log文件。“/home/用户名：例如使用用户名“HwHiAiUser”登录，路径为“/home/HwHiAiUser”。

---

## 使用NPU打流工具打流之后hccn_tool工具查询NPU网口建链状态为down

##### 问题描述

使用NPU打流工具进行打流之后，执行hccn_tool [-i %d] -link_stat -g命令查看到对应网口建链状态无法up，如图1所示。

图1 网口down

##### 可能原因

NPU打流会在打流之前关闭NPU及CDR自适应，随后PRBS码流会导致整个打流过程中网口处于down的状态；若在开启打流之后，未做关闭打流动作，则NPU及CDR自适应无法正常进行，网口无法up。

##### 解决方案

1. 通过DCMI操作日志，排查已进行过打流动作的NPU（若已知正在打流的NPU Device Id，直接跳转步骤3），执行如下命令，查询执行过打流的记录，如图2所示。
  cat /var/log/nputools_LOG_OP.log

  图2 日志记录

2. 参考24.1.RC3及之后版本对应的《DCMI API参考》的“dcmi_prbs_operate接口原型”章节，查询对应NPU打流状态是否正处于打流中，若其中存在tx-prbs或rx-prbs状态为非close状态，则表明该NPU正处于打流状态，如图3所示。
  图3 非close状态

3. 参考24.1.RC3及之后版本对应的《DCMI API参考》的“dcmi_prbs_operate接口原型”章节，关闭对应打流动作，再次查询是否已关闭打流，如图4所示，都为“close”，表示已关闭打流。
  图4 close状态

4. 执行如下命令，重新查询NPU建链状态，网口建链状态已为up，如图5所示。
  hccn_tool [-i %d] -link_stat -g 图5 回显信息

---

## RoCE带宽测试结果说明

RoCE带宽测试结果是Payload传输速率（单位：MB/s）。由于完整的RoCE报文包含报文头、校验字段、帧间隙、前导码等开销，计算有效带宽利用率时需将这些开销纳入计算。

##### 计算公式

- 完整RoCE报文传输速率公式。

  - X：RoCE带宽测试的Payload传输速率。单位：MB/s。
  - MTU：RoCE的最大传输单元（不包括报文头等开销）。单位：Byte。
  - 报文开销：非Payload开销总和，包括报文头、校验字段、帧间隙、前导码等。单位：Byte。
  - Y：实际传输的完整报文速率。单位：MB/s。
- 有效带宽利用率公式。
  - Bandwidth：网卡带宽速率。单位：Gbit/s 。
  - 有效带宽利用率：单位：%。

##### 计算示例

以msg包大小为65536Byte（RoCE带宽测试默认值）的ib_write_bw测试为例，数据会按照MTU（默认4096Byte）切分成多个报文传输。主要传输的报文类型为RDMA write middle，其完整以太网帧结构为：IFG(12Byte) + Preamble(8Byte) + ETH header(14Byte)+ IP header(20Byte)+ UDP header(8Byte)+ IB-BTH(12Byte)+ Payload(4096Byte)+ ICRC(4Byte) + FCS(4Byte)。

其中，Payload为4096Byte，其它部分总开销为82Byte。

- 若测试结果为XMB/s（指Payload传输速率），则完整以太报文的传输速率Y（单位：MB/s）为：

- 对于200Gbit/s网卡而言，有效带宽利用率（单位：%）为：

不同报文位置（First/Middle/Last）、不同操作类型（Write/Read/Send）以及不同网络类型（IPv4/IPv6）的RoCE报文头域结构不同，导致开销字节长度存在差异。上述计算仅适用于IPv4环境下的Write Middle报文场景。

---

## 如何区分光模块环回模式

在配置光模块环回章节中可配置如下4种环回模式，光模块内部具体存在差异，如图1。

- 设置host侧电信号input环回。
- 设置media侧光信号output环回。
- 设置host侧电信号output环回。
- 设置media侧光信号input环回。

图1 环回模式

---

## 执行配置网口队列优先级与TC的映射命令出现“Get invalid parameters, please check tc_qos config.”的报错

##### 问题现象描述

执行hccn_tool工具的配置网口队列优先级与TC的映射命令出现“Get invalid parameters, please check tc_qos config.”的报错，报错如下。

图1 报错信息

##### 原因分析

使用配置网口队列优先级与TC的映射命令设置的队列优先级和TC的映射中使用的TC数量不能小于配置TC服务质量命令设置的TC调度算法类型为ets的数量。

##### 解决措施

当需要使用“hccn_tool -i %d -prio_tc -s map”命令将队列优先级和TC的映射中使用的TC数量由多变少时，需先使用“hccn_tool -i %d -tc_qos -s tsa <params> tcbw <params>”命令减少设置的TC调度算法类型为ets的数量。

例如对于图1，可执行如下步骤解决：

1. 执行hccn_tool -i%d-tc_qos -s tsa<params>tcbw<params>命令，减少设置的TC调度算法类型为ets的数量，同步修改TC带宽分配，例如执行如下命令。
  hccn_tool -i 0 -tc_qos -s tsa 0:ets,1:ets,2:ets,3:strict tcbw 0:50,1:25,2:25,3:0

2. 再执行hccn_tool -i%d-prio_tc -s map命令将队列优先级和TC的映射中使用的TC数量由4设置为3。
  hccn_tool -i 0 -prio_tc -s map 0,0,0,2,2,1,0,0

“hccn_tool -i %d -prio_tc -s map”命令和“hccn_tool -i %d -tc_qos -s tsa <params> tcbw <params>”命令设置的相关说明如下：

- “hccn_tool -i%d-prio_tc -s map”命令中TC可设置为0、1、2、3，共四个TC序号，设置队列优先级和TC的映射中使用的TC数量为1~4个，例如：

  - 命令hccn_tool -i0-prio_tc -s map3 3 3 3 3 3 3 3，使用了一个TC序号，TC数量为1个。
  - 命令hccn_tool -i0-prio_tc -s map0 1 2 0 0 0 0 0，使用了三个TC序号，TC数量为3个。
- 相应的“hccn_tool -i%d-tc_qos -s tsa<params>tcbw<params>”命令中可设置TC调度算法类型为ets的数量为0~4个，例如：

  - 命令hccn_tool -i 0 -tc_qos -s tsa 0:ets,1:strict,2:strict,3:strict tcbw 0:100,1:0,2:0,3:0，有一个序号中的调度算法类型为ets，即ets的数量为1。
  - 命令hccn_tool -i 0 -tc_qos -s tsa 0:ets,1:strict,2:strict,3:ets tcbw 0:50,1:0,2:0,3:50，有两个序号中的调度算法类型为ets，即ets的数量为2。

---

## 执行配置TC服务质量命令出现“Get invalid parameters, please check prio_tc config.”的报错

##### 问题现象描述

执行hccn_tool工具的配置TC服务质量命令出现“Get invalid parameters, please check prio_tc config.”的报错，报错如下。

图1 报错信息

##### 原因分析

使用配置TC服务质量设置的TC调度算法类型为ets的数量超过了配置网口队列优先级与TC的映射设置的队列优先级和TC的映射中使用的TC数量。

##### 解决措施

修改由hccn_tool -i %d -prio_tc -s map %s命令设置的队列优先级和TC的映射中使用的TC数量大于或等于hccn_tool -i %d -tc_qos -s tsa <params> tcbw <params>命令将要设置的TC调度算法类型为ets的数量。

例如对于图1，可执行如下步骤解决：

1. 例如执行如下命令，将队列优先级和TC的映射中使用的TC数量设置为2或大于2。
  hccn_tool -i 0 -prio_tc -s map 0 1 0 0 0 0 0 0

  hccn_tool -i 0 -prio_tc -s map 0 1 2 0 0 0 0 0

2. 执行hccn_tool -i%d-tc_qos -s tsa<params>tcbw<params>命令，为TC设置调度算法类型和带宽分配，例如执行如下命令。
  hccn_tool -i 0 -tc_qos -s tsa 0:ets,1:ets,2:strict,3:strict tcbw 0:20,1:80,2:0,3:0

---

## 缩略语

| 缩略语 | 英文全称 | 中文全称 |
| --- | --- | --- |
| AEQC | Asynchronous Event Queue Context | 异步事件队列上下文 |
| ARP | Address Resolution Protocol | 地址解析协议 |
| CDR | Clock Data Recovery | 时钟数据恢复 |
| CEQC | Completion Event Queue Context | 完成事件队列上下文 |
| CQ | Completion Queue | 完成队列 |
| CQC | Completion Queue Context | CQ上下文 |
| CRL | Certificate Revocation List | 证书吊销列表 |
| DCQCN | Data Center Quantized Congestion Notification | 数据中心拥塞控制通告算法 |
| DFX | Design For X | 面向X的设计 |
| DSCP | Differentiated Services Code Point | 区分服务编码点 |
| ECN | Explicit Congestion Notification | 显式拥塞通知 |
| ETS | Enhanced Transmission Selection | 增强传输选择 |
| FEC | Forward Error Correction | 前向纠错编码 |
| IMP | Integrated Management Processor | 集成管理处理器 |
| LLDP | Link Layer Discovery Protocol | 链路层发现协议 |
| MAC | Media Access Control | 媒体接入控制 |
| MPT | Memory Protection Table | 内存分区表 |
| MR | Memory Region | 内存区域 |
| MTU | Maximum Transfer Unit | 最大传输单元 |
| NSLB | Network Scale Load Balancing | 网络服务负载均衡 |
| PCI | Peripheral Component Interconnect | 外围组件互连 |
| PCS | Physical Coding Sublayer | 物理编码子层 |
| PFC | Priority\-based Flow Control | 基于优先级的流量控制 |
| PSN | Packet Sequence Numbers | 包序列号 |
| QoS | Quality of Service | 服务质量 |
| QP | Queue Pair | 队列对 |
| QPC | Queue Pair Context | QP上下文 |
| RA | Router Advertisement | 路由器通告 |
| RoCE | Remote Direct Memory Access over Converged Ethernet | 基于融合以太的远程内存直接访问协议 |
| TC | Traffic Class | 流量类别 |
| TLS | Transport Layer Security | 传输层安全协议 |
| UDP | User Datagram Protocol | 用户数据报协议 |
