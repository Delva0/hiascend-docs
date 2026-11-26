# 适用场景

![](../figures/zh-cn_image_0000002783865079.png)

**图 F-1** UB支持传统服务器集群组网

在传统服务器集群组网场景，服务器通过UB网卡接入到交换机网络，若需要兼容以太/IP网络的主流管理方式，可使用基于UB链路的网络管理协议进行管理。

UB网卡的网络侧端口使用UB链路，UB链路可直接对接IP网络层（硬件类型编号38，UnifiedBus (UB)，IANA Address Resolution Protocol Parameters）。UB网卡为软件栈提供网络接口设备，网络接口设备使用GUID作为硬件地址。

---

# 动态主机配置协议

![](../../figures/zh-cn_image_0000002754506018.png)

**图 F-3** IP地址动态管理

网络地址动态管理采用UB DHCPv4/DHCPv6协议实现，涉及UB DHCP Client、UB DHCP Relay（可选）和DHCP Server三个组件。如上图所示，服务器通过UB网卡连接到交换机，服务器侧部署UB DHCP Client，接入交换机上部署UB DHCP Relay。主机动态申请IP地址时，通过UB DHCP client发起请求。UB DHCP Relay协助完成Client与DHCP Server之间的协商。UB DHCP Relay与DHCP Server之间可以使用UB网络或以太网络连接。

UB DHCP基于DHCP协议（IETF RFC2131, IETF RFC8415），将IP数据包基于UB链路承载且明确了DHCP PDU部分域段的使用规则，具体如下：

UB DHCP client与直连的relay/server之间交互消息采用如下格式：

**图 F-4** UB DHCP封装格式

其中，域段填充信息如下：

1. LPH.CFG = 5；
2. Protocol = 0x0100标识DHCPv4; Protocol = 0x0101标识DHCPv6；
3. DGUID：目的网络设备GUID或知名GUID，长度为128 bits，使用知名GUID时其低16 bits为0x0100（DHCPv4）或0x0101（DHCPv6）；
4. SGUID：为发出DHCP的网络设备GUID，长度为128 bits。

DHCP PDU域段遵循以下规则：

1. htype：应是38（UB hardware type）；
2. hlen：应是 16；
3. chaddr：应是申请IP的网络设备的GUID；
4. client-identifier option：可选使用，内容应填入网络设备的GUID。

---

# IP地址通告协议

IP地址通告协议（IP notify）在配置网络设备的IP地址时触发，将该网络设备的IP地址通告给直连的邻居节点，邻居对收到的IP notify解析后可以在本地生成或刷新指向该IP的路由，可将该路由信息发布到全网。

![](../../figures/zh-cn_image_0000002783944911.png)

**图 F-5** IP通告示意图

IP notify封装格式如下：

**图 F-6** IP notify封装格式

1. LPH.CFG = 5；
2. Protocol = 0x0102来标识IP notify；
3. DGUID长度为128 bits，知名GUID，其低16 bits为0x0102。

IP notify的PDU格式如下：

**图 F-7** IP notify的PDU格式

1. Version：指示IP地址类型，长度为4 bits；1：IPv4地址; 2：IPv6地址; Others：保留；
2. Mask：长度为8 bits,子网掩码bit位数；
3. IP Address：指示发出该数据包的网络设备已配置的IP地址，其长度与Version对应：IPv4地址长度为4 Bytes，IPv6地址长度为16 Bytes。

---

# 基于UB链路的管理协议包格式

**图 F-2** 基于UB链路的管理协议包格式

**表 F-1**  管理协议包头域段

承载在UB链路上的管理协议，链路层包头中应将LPH.CFG设置为5，不同管理协议的数据包采用Protocol域段区分，支持的管理协议如[表F-2](#_Ref31418)所示。

**表 F-2**  管理协议

---

# 网络分区配置协议

NPI作为网络分区的标识，应保证配置过程的可信。服务器软件无法保证配置可信时，可以从网络侧配置UB网卡的NPI。NPIC(NPI Configuration Protocol)支持带内配置NPI，通过直连交换机实现配置下发。

![](../../figures/zh-cn_image_0000002783865083.png)

**图 F-11** NPI配置过程

如上图所示，管理系统负责分配UB网卡的NPI：

步骤1：管理系统通过可信的带内或带外通道将NPI配置信息下发到对应的交换机，NPI配置信息可选包含交换机端口NPI配置信息。

步骤2：交换机将接收到的UB网卡的NPI配置信息通过NPIC下发到对应的UB网卡。由UB网卡执行配置，不经过任何服务器软件。

NPIC封装格式如下：

**图 F-12** NPIC封装格式

其中，域段填充信息如下：

1. LPH.CFG = 5；
2. Protocol = 0x0106标识NPIC；
3. DGUID长度为128 bits，知名GUID，其低16 bits为0x0106。

NPIC的PDU格式如下：

**图 F-13** NPIC封装格式

1. Opcode：长度为8 bits,指示操作类型，值为1：配置下发；值为2：配置清除（NPI=0）；其它值：保留；
2. Sum：长度为16 bits,指示数据包中\<GUID，NPI>对的数量；
3. GUID：长度为128 bits,用于指示UB网卡；
4. NPI：域段长度为32 bits，指示NPI值，低25 bits有效。

---

# UB链路聚合协议

ULAP(UB Link Aggregation Protocol)是UB链路动态聚合与解聚合的协议，使得网络设备能够根据自身配置自动形成聚合链路并使用聚合链路收发数据。ULAP基于LACP协议（IEEE 802.1AX），将LACP PDU基于UB链路承载，封装格式如下：

**图 F-9** ULAP封装格式

其中，域段填充信息如下：

1. LPH.CFG = 5；
2. Protocol = 0x0104标识ULAP；
3. DGUID长度为128 bits，知名GUID，其低16 bits为0x0104。

当服务器与交换机1和2协商成功后，服务器将bond（mode = 4）的多个网口配置成相同的IP（即bond\_IP），并通过IP notify消息将其通告给交换机1和2，交换机1和2生成对应的bond路由，再将路由发布到交换机3。当bond链路发生故障时，再以相同的方式刷新交换机的bond路由。

![](../../figures/zh-cn_image_0000002754346130.png)

**图 F-10** ULAP工作机制

---

# UB链路发现协议

ULDP（UB Link Discovery Protocol）是UB链路链路层发现协议，可以将本端设备的管理标识信息组织起来，并发布给自己的邻居设备。ULDP基于链路层发现协议（IEEE Std802.1ABTM  - 2016），将LLDPDU（Link Layer Discovery Protocol Data Unit）基于UB链路承载，封装格式如下：

**图 F-8** ULDP封装格式

其中，域段填充信息如下：

1. LPH.CFG = 5；
2. Protocol = 0x0103标识ULDP；
3. DGUID长度为128 bits，知名GUID，其低16 bits为0x0103；
4. LLDPDU中Chassis ID TLV的TLV Value域段填写SGUID。

---

# User Defined Protocol

**图 F-14** 用户自定义的封装格式

管理协议预留一段Protocol区间给用户自定义使用，域段填充信息如下：

1. LPH.CFG = 5；
2. Protocol用户自定义的范围为0x010A-0x0118。
