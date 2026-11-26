# Class Code编码定义

Class Code标识Entity声明的功能或服务，分为Base Code和Sub Code，各8 bits。

---

# UB Controller

UB Controller作为一类实现UB协议栈的组件，被集成在UBPU SoC内，其Entity使用Class Code声明SoC可提供的功能或服务，系统软件可根据GUID的Type编码和Class Code编码进行识别。

总线控制器是UB Controller的一种具体实现，集成在UBPU SoC内，可为SoC提供同步访问远端内存和收发管理消息的能力，是UB设备进入OS的初始入口，系统软件可根据GUID的Type编码为0x2且Class Code编码为0x0000识别UB总线控制器。

虚拟化管理软件栈可基于指定的一个或多个总线控制器创建总线控制器虚拟实例，并将其分配给虚机使用。总线控制器虚拟实例是UB设备进入虚机OS的初始入口，使虚机可与物理世界中的设备互通。总线控制器虚拟实例具有一个虚拟化Entity（virtualized Entity），支持被分配EID和UPI，共享对应总线控制器的端口。总线控制器虚拟实例在被创建时应拥有一个GUID，由管理员根据GUID定义规则为其生成一个GUID，系统软件可根据GUID的Type编码为0x0识别总线控制器虚拟实例。

---

# UB Switch

UB Switch作为一种实现UB协议栈的组件，可以被集成在UBPU SoC内，也可以实现为独立的SoC，使用Class Code声明其提供的数据包路由服务。系统软件可根据GUID的Type编码为0x3或0x4识别UB Switch组件，可根据Class Code识别其具体的数据包路由服务。

---

# GUID编码定义

Globally Unique Identifier（GUID）是Entity的永久身份标识，每个Entity都具有一个GUID，在生产制造时生成，具备全局唯一性。GUID长度为128 bits，值为0时表示无效，结构如下图所示：

**图 C-1** GUID结构

1. Sequence Number：64 bits，序列号，由厂商自定义。

2. Reserved：24 bits，协议保留。

3. Device ID：16 bits，设备标识，由厂商自定义。

4. Version：4 bits，设备版本信息的编码，由厂商自定义。

5. Type：4 bits，设备类型的编码，由UB协议定义。Type域段编码定义：
   1. 0x0：Bus Instance
   2. 0x1：independent UB Controller
   3. 0x2：integrated UB Controller
   4. 0x3：independent UB Switch
   5. 0x4：integrated UB Switch
   6. 0x5~0xF: 保留

6. Vendor ID：16 bits，厂商唯一标识，由协议归属组织统一分配。

UB设备可实现为不同的物理形态，可以是独立的SoC（independent type），也可以被集成在SoC内（integrated type），也可以是虚拟化管理软件栈等软件生产的设备（如Bus Instance）。UB设备的物理类型在Type编码中描述，一个UB设备内的多个Entity应是相同的物理类型。

注：本规范保留部分GUID值作为知名GUID使用，知名GUID的高112 bits为全1。Entity不能占用知名GUID。
