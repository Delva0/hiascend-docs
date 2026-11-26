# CC\_EN

**表 D-14**  拥塞控制启用寄存器

---

# CFG0\_CAP Bitmap

**表 D-4**  CFG0\_CAP Bitmap寄存器

---

# UCNA

**表 D-18**  UCNA寄存器

---

# DEV\_RST

**表 D-12**  设备复位寄存器

---

# EID

**表 D-7**  EID寄存器

---

# GUID

**表 D=6**  GUID寄存器

---

# Module

**表 D-11**  Module寄存器

注1：总线控制器虚拟实例无需支持配置Module信息。

注2：一个UB Controller内不同Entity的Module Vendor ID应相同，Module ID可不相同。

---

# MTU\_CFG

**表 D-13**  MTU寄存器

---

# 整体结构

![](../../figures/zh-cn_image_0000002754346122.png)

**图 D-1** CFG0\_BASIC结构

**表 D-1**  CFG0\_BASIC Slice Header

---

# Primary CNA

**表 D-9**  Primary CNA寄存器

---

# Supported Feature

**表 D-5**  支持特性寄存器

---

# Total Number of Entities

**表 D-3**  Total Number of Entities寄存器

---

# Total Number of Ports

**表 D-2**  Total Number of Ports寄存器

---

# Trust\_EN

**表 D-15**  信任UBPU启用寄存器

---

# UBFM\_CNA

**表 D-16**  UBFM\_CNA寄存器

---

# UBFM\_EID

**表 D-8**  UBFM\_EID寄存器

---

# UEID

**表 D-17**  UEID寄存器

---

# UPI

**表 D-10**  UPI寄存器

---

# Capability

**表 D-21**  SHP Capability寄存器

**表 D-22**  Slot Port寄存器

---

# Control

**表 D-23**  SHP Control寄存器

---

# 整体结构

整体结构如下，当不支持热插拔功能时，该寄存器组可不实现。下述寄存器偏移地址计算公式中的N代表Slot Index。

![](../../../figures/zh-cn_image_0000002783865073.png)

**图 D-2** SHP整体结构

**表 D-19**  SHP Slice Header

---

# Slot Number

**表 D-20**  Slot Number寄存器

---

# Status

**表 D-24**  SHP Status寄存器

---

# Device Correctable Error Mask

**表 D-30**  Device Correctable Error Mask寄存器

---

# Device Correctable Error Severity

**表 D-31**  Correctable Error Severity寄存器

---

# Device Correctable Error Status

**表 D-29**  Device Correctable Error Status寄存器

---

# Device Uncorrectable Error Mask

**表 D-27**  Device Uncorrectable Error Mask寄存器

---

# Device Uncorrectable Error Severity

**表 D-28**  Device Uncorrectable Error Severity寄存器

---

# Device Uncorrectable Error Status

**表 D-26**  Device Uncorrectable Error Status寄存器

---

# Slice Header

![](../../../figures/zh-cn_image_0000002754506012.png)

**图 D-3** DEVICE ERR RECORD Slice结构

**表 D-25**  DEVICE ERR RECORD Slice Header

发生设备级错误时，将Error状态记录在DEVICE ERR RECORD Register中。

注：DEVICE ERR RECORD 与PORT ERR RECORD的错误状态寄存器保持一致，但并非所有的错误都会在DEVICE ERR RECORD上报，具体在哪个寄存器上报详见10.6.2.2.4节C类错误的上报描述。

---

# Error Information Consumer Pointer

**表 D-34**  Error Information Consumer Pointer寄存器

---

# Error Information Control Register

**表 D-33**  Error Information Control寄存器

---

# Error Information Producer Pointer

**表 D-35**  Error Information Producer Pointer寄存器

---

# Slice Header

**表 D-32**  DEVICE\_ERR\_INFO Slice Header

发生故障时，可以将错误信息记录在DEVICE\_ERR\_INFO寄存器中。在该寄存器中，地址0x10之前的寄存器为公共寄存器，0x10~0x31的寄存器是错误信息队列记录的错误。其整体结构如下：

![](../../../figures/zh-cn_image_0000002783944905.png)

**图 D-4** DEVICE ERR INFO整体结构

---

# Spec Defined Error Information

**表 D-36**  Spec Defined Error Information寄存器

---

# Vendor Defined Error Information

**表 D-37**  Vendor Defined Error Information寄存器

---

# Correctable Error Consumer Pointer

**表 D-46**  Correctable Error Consumer Pointer寄存器

---

# Correctable Error Information

**表 D-48**  Correctable Error Information寄存器

通过此寄存器维护了一组深度为Correctable Error Queue Depth的Error message记录数组，Correctable Error Producer Pointer指示当前硬件写入的位置，数组内存储的Error Message数量通过如下公式计算：

Correctable Error Producer Pointer：PI；

Correctable Error Consumer Pointer：CI；

Correctable Error Queue Depth：Depth

Error Message Num = (PI > CI) ? (PI-CI) ：(PI+Depth-CI).

此寄存器为Correctable Error Consumer Pointer指向的Error Message对应的信息。

当队列满时，上报Correctable Error Overflow状态指示。

---

# Correctable Error Producer Pointer

**表 D-47**  Correctable Error Producer Pointer寄存器

---

# EMQ Correctable Error Control

**表 D-40**  EMQ Correctable Error Control寄存器

---

# EMQ Correctable Error Status

**表 D-41**  EMQ Correctable Error Status寄存器

---

# EMQ Fatal Uncorrectable Error Control

**表 D-44**  EMQ Fatal Uncorrectable Error Control寄存器

---

# EMQ Fatal Uncorrectable Error Status

**表 D-45**  EMQ Fatal Uncorrectable Error Status寄存器

---

# EMQ Non-Fatal Uncorrectable Error Control

**表 D-42**  EMQ Non-Fatal Uncorrectable Error Control寄存器

---

# EMQ Non-Fatal Uncorrectable Error Status

**表 D-43**  EMQ Non-Fatal Uncorrectable Error Status寄存器

---

# Error Message Queue Control

**表 D-39**  Error Message Queue Control寄存器

---

# Fatal Uncorrectable Error Consumer Pointer

**表 D-52**  Fatal Uncorrectable Error Consumer Pointer寄存器

---

# Fatal Uncorrectable Error Information

**表 D-54**  Fatal Uncorrectable Error Information寄存器

通过此寄存器维护了一组深度为Fatal Uncorrectable Error Queue Depth的Error message记录数组，Fatal Uncorrectable Error Producer Pointer指示当前硬件写入的位置，数组内存储的Error Message数量通过如下公式计算：

Fatal Uncorrectable Error Producer Pointer：PI；

Fatal Uncorrectable Error Consumer Pointer：CI；

Fatal Uncorrectable Error Queue Depth：Depth

Error Message Num = (PI>CI) ? (PI-CI) : (PI+Depth-CI).

此寄存器为Fatal Uncorrectable Error Consumer Pointer指向的Error Message对应的信息。

当队列发生满时，上报Fatal Uncorrectable Error Overflow。

---

# Fatal Uncorrectable Error Producer Pointer

**表 D-53**  Fatal Uncorrectable Error Producer Pointer寄存器

---

# Non-Fatal Uncorrectable Error Consumer Pointer

**表 D-49**  Non-Fatal Uncorrectable Error Consumer Pointer寄存器

---

# Non-Fatal Uncorrectable Error Information

**表 D-51**  Non-Fatal Uncorrectable Error Information寄存器

通过此寄存器维护了一组深度为Non-Fatal Uncorrectable Error Queue Depth的Error message记录数组，Non-Fatal Uncorrectable Error Producer Pointer指示当前硬件写入的位置，数组内存储的Error Message数量通过如下公式计算：

Non-Fatal Uncorrectable Error Producer Pointer：PI；

Non-Fatal Uncorrectable Error Consumer Pointer：CI；

Non-Fatal Uncorrectable Error Queue Depth：Depth

Error Message Num = (PI>CI) ? (PI-CI) : (PI+Depth-CI).

此寄存器为Non-Fatal Uncorrectable Error Consumer Pointer指向的Error Message对应的信息。

当队列发生满时，上报Non-Fatal Uncorrectable Error Overflow。

---

# Non-Fatal Uncorrectable Error Producer Pointer

**表 D-50**  Non-Fatal Uncorrectable Error Producer Pointer寄存器

---

# Slice Header

仅总线控制器存在EMQ寄存器。

**表 D-38**  EMQ Slice Header

错误消息队列记录用于快速定位错误源，错误汇聚节点包括一组记录错误的控制寄存器和三组异常队列信息，其组成形式按照以下形式进行组织：

![](../../../figures/zh-cn_image_0000002754346124.png)

**图 D-5** EMQ寄存器结构

---

# CFG0\_CAPN

CFG0\_CAP240到CFG0\_CAP255为厂商自定义的CAP。

---

# Neighbor Port Info

**表 D-105**  Neighbor Port Info寄存器

---

# PORT\_CAP Bitmap

**表 D-103**  PORT\_CAP Bitmap寄存器

---

# Port CNA

UB Controller的每个Port都有一个CNA地址。UB Switch不存在本寄存器。

**表 D-106**  Port CNA寄存器

---

# Port Info

**表 D-104**  Port Info寄存器

注：仅UB Switch和总线控制器拥有枚举边界寄存器，其它UB Controller都是天然的枚举边界。UBFM实例和系统软件都会发起枚举，但两个管理角色可枚举的范围不同。

1. 系统软件枚举范围：系统软件在总线控制器端口的Enumeration Boundary属性为1时，结束在该路径上的枚举；若Enumeration Boundary属性为0，则表示未到边界，可以继续进行下一级枚举，发现私有设备。
2. UBFM实例枚举范围：UBFM实例在枚举到UB Switch后，若其某个端口的Enumeration Boundary属性为0且链路邻居是总线控制器，虽然总线控制器端口的Enumeration Boundary属性为1，UBFM实例不受该端口边界属性限制，继续枚举到该总线控制器为止。

---

# Port Rst

**表 D-107**  Port Rst寄存器

---

# Slice Header

所有Port的PORT\_BASIC的寄存器偏移和含义相同，只有访问基地址不同。

**表 D-102**  CFG0\_PORT\_BASIC Slice Header

整体结构如下：

![](../../figures/zh-cn_image_0000002754506014.png)

**图 D-8** CFG0\_PORT\_BASIC整体结构

---

# Link\_Capability

1. Data Link Capability 1

   **表 D-109**  Data Link Capability 1寄存器

2. PHY Link Capability 1

   Start Offset Address:0x20

   **表 D-110**  PHY Link Capability 1寄存器

3. PHY Link Capability 2

   Start Offset Address:0x21

   **表 D-111**  PHY Link Capability 2寄存器

4. PHY Link Capability 3

   Start Offset Address:0x22

   **表 D-112**  PHY Link Capability 3寄存器

5. PHY Link Capability 4

   Start Offset Address:0x23

   **表 D-113**  PHY Link Capability 4寄存器

6. PHY Link Capability 5

   Start Offset Address:0x24

   **表 D-114**  PHY Link Capability 5寄存器

---

# Link Configuration

1. Data Link Configuration

   **表 D-115**  Data Link Configuration寄存器

2. Data Link Remote Init Credit Cfg

   **表 D-116**  Data Link Remote Init Credit Cfg寄存器

3. Data Link Retry Cfg

   **表 D-117**  Data Link Retry Cfg寄存器

4. Data Link Performance Optimization Cfg

   **表 D-118**  Data Link Performance Optimization Cfg寄存器

5. Data Link MarkErr Cfg

   **表 D-119**  Data Link MarkErr Cfg寄存器

6. Data Link Control Reserve 1

   **表 D-120**  Data Link Control Reserve 1寄存器

7. PHY Link Control 1

   Start Offset Address:0x90

   **表 D-121**  PHY Link Control 1寄存器

8. PHY Link Control 2

   Start Offset Address:0x91

   **表 D-122**  PHY Link Control 2 寄存器

9. PHY Link Control 3

   Start Offset Address:0x92

   **表 D-123**  PHY Link Control 3寄存器

10. PHY Link Control 4

    Start Offset Address:0x93

    **表 D-124**  PHY Link Control 4寄存器

11. PHY Link Control 5

    Start Offset Address:0x94

    **表 D-125**  PHY Link Control 5 寄存器

12. PHY Link Control 6

    Start Offset Address:0x95

    **表 D-126**  PHY Link Control 6 寄存器

13. PHY Link Control 7

    Start Offset Address:0x96

    **表 D-127**  PHY Link Control 7 寄存器

14. PHY Link Control 8

    Start Offset Address:0x97

    **表 D-128**  PHY Link Control 8 寄存器

15. PHY Link Control 9

    Start Offset Address:0x98

    **表 D-129**  PHY Link Control 9 寄存器

16. PHY Link Control 10

    Start Offset Address:0x99

    **表 D-130**  PHY Link Control 10 寄存器

17. PHY Link Control 11

    Start Offset Address:0x9a

    **表 D-131**  PHY Link Control 11寄存器

---

# Link Status

1. Data Link Status

   **表 D-132**  Data Link Status寄存器

2. Data Link State Machine Status

   **表 D-133**  Data Link State Machine Status寄存器

3. Data Link status Reserve 1

   **表 D-134**  Data Link status Reserve 1寄存器

4. Data Link status Reserve 2

   **表 D-135**  Data Link status Reserve 2寄存器

5. Data Link status Reserve 3

   **表 D-136**  Data Link status Reserve 3寄存器

6. Data Link status Reserve 4

   **表 D-137**  Data Link status Reserve 4寄存器

7. Port Link Status 0

   **表 D-138**  Port Link Status 0寄存器

8. PHY Link Status 1

   Start Offset Address:0xc1

   **表 D-139**  PHY Link Status 1 寄存器

9. PHY Link Status 2

   Start Offset Address:0xc2

   **表 D-140**  PHY Link Status 2 寄存器

10. PHY Link Status 3

    Start Offset Address:0xc3

    **表 D-141**  PHY Link Status 3寄存器

11. PHY Link Status 4

    Start Offset Address:0xc4

    **表 D-142**  PHY Link Status4寄存器

12. Data Link Error status

    **表 D-143**  Data Link Error Status寄存器

13. PHY Link Error status

    **表 D-144**  PHY Link Error status寄存器

---

# PORT\_CAP1\_LINK

**表 D-108**  LINK Slice Header

注：PORT\_CAP1\_LINK内Link\_Configuration寄存器域段若有Link\_Capability寄存器对应域段，当Link\_Capability寄存器域段不支持相关能力时，则配置Link\_Configuration寄存器对应域段时不生效。

---

# Control 1

Start Offset Address:0x1

**表 D-163**  DATA\_RATE1 Control 1寄存器

---

# Control 2

Start Offset Address:0x2

**表 D-164**  DATA\_RATE1 Control 2寄存器

---

# Control 3

Start Offset Address:0x3

Reserved

---

# Control 4

Start Offset Address:0x4

Reserved

---

# Control 5

Start Offset Address:0x5

Reserved

---

# PORT\_CAP4\_DATA\_RATE1

**表 D-162**  DATA\_RATE1 Slice Header

---

# State 1

Start Offset Address:0x6

**表 D-165**  DATA\_RATE1 State 1寄存器

---

# State 2

Start Offset Address:0x7

**表 D-166**  DATA\_RATE1 State 2寄存器

---

# State 3

Start Offset Address:0x8

Reserved

---

# State 4

Start Offset Address:0x9

Reserved

---

# 一般要求

所有Port的PORT\_CAP内规范定义的寄存器偏移和含义相同，只有访问基地址不同。

---

# BER Measurement Control

Start Offset Address:0xc

**表 D-157**  BER Measurement Control寄存器

---

# BER Measurement Status 1

Start Offset Address:0xd

**表 D-158**  BER Measurement Status 1寄存器

---

# BER Measurement Status 2

Start Offset Address: 0xe

**表 D-159**  BER Measurement Status 2寄存器

---

# BER Measurement Status 3

Start Offset Address:0xf

**表 D-160**  BER Measurement Status 3寄存器

---

# BER Measurement Status 4

Start Offset Address:0x10

**表 D-161**  BER Measurement Status 4寄存器

---

# Flit Error Counter Control

Start Offset Address:0x3

**表 D-148**  Flit Error Counter Control寄存器

---

# Flit Error Counter Status

Start Offset Address:0x4

**表 D-149**  Flit Error Counter Status寄存器

---

# Flit Error Log 1

Start Offset Address:0x1

**表 D-146**  Flit Error Log 1寄存器

---

# Flit Error Log 2

Start Offset Address:0x2

**表 D-147**  Flit Error Log 2寄存器

---

# LTB Error Counter Control

Start Offset Address:0xa

**表 D-155**  LTB Error Counter Control寄存器

---

# LTB Error Counter Status

Start Offset Address:0xb

**表 D-156**  LTB Error Counter Status寄存器

---

# LTB Error Log 1

Start Offset Address:0x5

**表 D-150**  LTB Error Log1寄存器

---

# LTB Error Log 2

Start Offset Address:0x6

**表 D-151**  LTB Error Log2寄存器

---

# LTB Error Log 3

Start Offset Address:0x7

**表 D-152**  LTB Error Log 3寄存器

---

# LTB Error Log 4

Start Offset Address:0x8

**表 D-153**  LTB Error Log 4寄存器

---

# LTB Error Log 5

Start Offset Address:0x9

**表 D-154**  LTB Error Log 5寄存器

---

# Slice Header

**表 D-145**  LINK\_LOG寄存器

---

# PORT\_CAP3\_RSVD

Reserved

---

# Control 1

Start Offset Address:0x1

**表 D-168**  DATA\_RATE2 Control 1寄存器

---

# Control 2

Start Offset Address:0x2

**表 D-169**  DATA\_RATE2 Control 2寄存器

---

# Control 3

Start Offset Address:0x3

Reserved

---

# Control 4

Start Offset Address:0x4

Reserved

---

# Control 5

Start Offset Address:0x5

Reserved

---

# Slice Header

**表 D-167**  DATA\_RATE2 Slice Header

---

# State 1

Start Offset Address:0x6

**表 D-170**  DATA\_RATE2 State 1寄存器

---

# State 2

Start Offset Address:0x7

**表 D-171**  DATA\_RATE2 State 2寄存器

---

# State 3

Start Offset Address:0x8

Reserved

---

# State 4

Start Offset Address:0x9

**表 D-172**  DATA\_RATE2 State 4寄存器

---

# Control 1

Start Offset Address:0x1

**表 D-174**  DATA\_RATE3 Control 1寄存器

---

# Control 2

Start Offset Address:0x2

**表 D-175**  DATA\_RATE3 Control 2寄存器

---

# Control 3

Start Offset Address:0x3

Reserved

---

# Control 4

Start Offset Address:0x4

Reserved

---

# Control 5

Start Offset Address:0x5

Reserved

---

# Slice Header

**表 D-173**  DATA\_RATE3 Slice Header

---

# State 1

Start Offset Address:0x6

**表 D-176**  DATA\_RATE3 State 1寄存器

---

# State 2

Start Offset Address:0x7

**表 D-177**  DATA\_RATE3 State 2寄存器

---

# State 3

Start Offset Address:0x8

Reserved

---

# State 4

Start Offset Address:0x9

Reserved

---

# Control 1

Start Offset Address:0x1

**表 D-179**  DATA\_RATE4 Control 1寄存器

---

# Control 2

Start Offset Address:0x2

**表 D-180**  DATA\_RATE4 Control 2寄存器

---

# Control 3

Start Offset Address:0x3

Reserved

---

# Control 4

Start Offset Address:0x4

Reserved

---

# Control 5

Start Offset Address:0x5

Reserved

---

# Slice Header

**表 D-178**  DATA\_RATE4 Slice Header

---

# State 1

Start Offset Address:0x6

**表 D-181**  DATA\_RATE4 State 1寄存器

---

# State 2

Start Offset Address:0x7

**表 D-182**  DATA\_RATE4 State 2寄存器

---

# State 3

Start Offset Address:0x8

Reserved

---

# State 4

Start Offset Address:0x9

Reserved

---

# Control 1

Start Offset Address:0x1

**表 D-184**  DATA\_RATE5 Control 1寄存器

---

# Control 2

Start Offset Address:0x2

**表 D-185**  DATA\_RATE5 Control 2寄存器

---

# Control 3

Start Offset Address:0x3

Reserved

---

# Control 4

Start Offset Address:0x4

Reserved

---

# Control 5

Start Offset Address:0x5

Reserved

---

# Slice Header

**表 D-183**  DATA\_RATE5 Slice Header

---

# State 1

Start Offset Address:0x6

**表 D-186**  DATA\_RATE5 State 1寄存器

---

# State 2

Start Offset Address:0x7

**表 D-187**  DATA\_RATE5 State 2寄存器

---

# State 3

Start Offset Address:0x8

Reserved

---

# State 4

Start Offset Address:0x9

Reserved

---

# Control 1

Start Offset Address:0x1

**表 D-189**  DATA\_RATE6 Control 1寄存器

---

# Control 2

Start Offset Address:0x2

**表 D-190**  DATA\_RATE6 Control 2寄存器

---

# Control 3

Start Offset Address:0x3

Reserved

---

# Control 4

Start Offset Address:0x4

Reserved

---

# Control 5

Start Offset Address:0x5

Reserved

---

# Slice Header

**表 D-188**  DATA\_RATE6 Slice Header

---

# State 1

Start Offset Address:0x6

**表 D-191**  DATA\_RATE6 State 1寄存器

---

# State 2

Start Offset Address:0x7

**表 D-192**  DATA\_RATE6 State 2寄存器

---

# State 3

Start Offset Address:0x8

Reserved

---

# State 4

Start Offset Address:0x9

Reserved

---

# Control 1

Start Offset Address:0x1

**表 D-194**  DATA\_RATE7 Control 1寄存器

---

# Control 2

Start Offset Address:0x2

**表 D-195**  DATA\_RATE7 Control 2寄存器

---

# Control 3

Start Offset Address:0x3

Reserved

---

# Control 4

Start Offset Address:0x4

Reserved

---

# Control 5

Start Offset Address:0x5

Reserved

---

# Slice Header

**表 D-193**  DATA\_RATE7 Slice Header

---

# State 1

Start Offset Address:0x6

**表 D-196**  DATA\_RATE7 State 1寄存器

---

# State 2

Start Offset Address:0x7

**表 D-197**  DATA\_RATE7 State 2寄存器

---

# State 3

Start Offset Address:0x8

Reserved

---

# State 4

Start Offset Address:0x9

Reserved

---

# Control 1

Start Offset Address:0x1

**表 D-199**  DATA\_RATE8 Control 1寄存器

---

# Control 2

Start Offset Address:0x2

**表 D-200**  DATA\_RATE8 Control 2寄存器

---

# Control 3

Start Offset Address:0x3

Reserved

---

# Control 4

Start Offset Address:0x4

Reserved

---

# Control 5

Start Offset Address:0x5

Reserved

---

# Slice Header

**表 D-198**  DATA\_RATE8 Slice Header

---

# State 1

Start Offset Address:0x6

**表 D-201**  DATA\_RATE8 State 1寄存器

---

# State 2

Start Offset Address:0x7

**表 D-202**  DATA\_RATE8 State 2寄存器

---

# State 3

Start Offset Address:0x8

Reserved

---

# State 4

Start Offset Address:0x9

Reserved

---

# Control 1

Start Offset Address:0x1

**表 D-204**  DATA\_RATE9 Control 1寄存器

---

# Control 2

Start Offset Address:0x2

**表 D-205**  DATA\_RATE9 Control 2寄存器

---

# Control 3

Start Offset Address:0x3

Reserved

---

# Control 4

Start Offset Address:0x4

Reserved

---

# Control 5

Start Offset Address:0x5

Reserved

---

# Slice Header

**表 D-203**  DATA\_RATE9 Slice Header

---

# State 1

Start Offset Address:0x6

**表 D-206**  DATA\_RATE9 State 1寄存器

---

# State 2

Start Offset Address:0x7

**表 D-207**  DATA\_RATE9 State 2寄存器

---

# State 3

Start Offset Address:0x8

Reserved

---

# State 4

Start Offset Address:0x9

Reserved

---

# PORT\_CAP13\_RSVD

Reserved

---

# Capability

Start Offset Address:0x1

**表 D-209**  EYE MONITOR Capability寄存器

---

# Control 1

Start Offset Address:0x2

**表 D-210**  EYE MONITOR Control 1寄存器

---

# Control 2

Start Offset Address:0x3

**表 D-211**  EYE MONITOR Control 2寄存器

---

# LaneN State

Start Offset Address:0x4+Lane number (0<=Lane number<8)

**表 D-212**  EYE MONITOR Control 1寄存器

---

# Slice Header

**表 D-208**  EYE MONITOR Slice Header

---

# Capability

Start Offset Address:0x1

**表 D-214**  QDLWS Capability寄存器

---

# Control

Start Offset Address:0x2

**表 D-215**  QDLWS Control寄存器

---

# Slice Header

**表 D-213**  QDLWS Slice Header

---

# State

Start Offset Address:0x3

**表 D-216**  QDLWS State寄存器

---

# PORT\_CAP16\_RSVD

Reserved

---

# PORT\_CAP17\_RSVD

Reserved

---

# PORT\_CAP18\_RSVD

Reserved

---

# PORT\_CAP19\_RSVD

Reserved

---

# Capability

Start Offset Address:0x1

**表 D-218**  LMSM\_ST Capability寄存器

---

# Control 1

Start Offset Address:0x2

**表 D-219**  LMSM\_ST Control 1寄存器

---

# Slice Header

**表 D-217**  LMSM\_ST Slice Header

---

# State 1

Start Offset Address:0x3

**表 D-220**  LMSM\_ST State 1寄存器

---

# State 2

Start Offset Address:0x4

**表 D-221**  LMSM\_ST State 2寄存器

---

# Port Correctable Error Mask

**表 D-227**  Port Correctable Error Mask Register

---

# Port Correctable Error Severity

**表 D-228**  Port Correctable Error Severity Register

---

# Port Correctable Error Status

**表 D-226**  Port Correctable Error Status Register

---

# Port Uncorrectable Error Mask

**表 D-224**  Port Uncorrectable Error Mask Register

---

# Port Uncorrectable Error Severity

**表 D-225**  Port Uncorrectable Error Severity Register

---

# Port Uncorrectable Error Status

**表 D-223**  Port Uncorrectable Error Status Register

---

# Slice Header

**表 D-222**  PORT\_ERR\_RECORD Slice Header

设备发生Port级错误时，将Error状态记录在PORT\_ERR\_RECORD寄存器中。每个Port存在一份该寄存器组。在该寄存器组中，地址0x10之前的寄存器为公共寄存器，0x10~0x1F的寄存器是Port级错误。其整体结构如下：

注1：此处描述的地址的单位是4 Byte，不是1 Byte。与配置空间整体一致。

注2：PORT ERR RECORD与DEVICE ERR RECORD的错误状态寄存器保持一致，但并非所有的错误都会在PORT ERR RECORD上报，具体在哪个寄存器组上报详见10.6.2.2.4节  C类错误的上报描述。

![](../../../figures/zh-cn_image_0000002783944907.png)

**图 D-9** PORT\_ERR\_RECORD结构示意图

---

# Control 1

Start Offset Address:0x1

**表 D-230**  DATA\_RATE10 Control 1寄存器

---

# Control 2

Start Offset Address:0x2

**表 D-231**  DATA\_RATE10 Control 2寄存器

---

# Control 3

Start Offset Address:0x3

Reserved

---

# Control 4

Start Offset Address:0x4

Reserved

---

# Control 5

Start Offset Address:0x5

Reserved

---

# Slice Header

**表 D-229**  DATA\_RATE10 Slice Header

---

# State 1

Start Offset Address:0x6

**表 D-232**  DATA\_RATE10 State 1寄存器

---

# State 2

Start Offset Address:0x7

**表 D-233**  DATA\_RATE10 State 2寄存器

---

# State 3

Start Offset Address:0x8

Reserved

---

# State 4

Start Offset Address:0x9

Reserved

---

# PORT\_CAP240\_VD

**表 D-234**  PORT\_CAP240\_VD Slice Header

预留PORT\_CAP240\_XX到PORT\_CAP255\_XX为Vendor defined的CAP。

---

# Default Routing Table

**表 D-238**  Default Routing Table

---

# Exact Route Enable

**表 D-237**  Exact Route Enable

---

# 一般要求

每个Routing Table Entry占用Y个4字节，其计算公式为Y=\[(X-1)>>5 +1]， X为CFG0\_BASIC.Total Number of Ports寄存器的值。Routing Table EntryZ描述的是Destination Network Address等于Z时可以从哪些端口发出的信息，0≤Z≤N，N为Max Index of Route Table Entry寄存器值。

![](../../figures/zh-cn_image_0000002754346126.png)

**图 D-10** CFG0\_ROUTE\_TABLE整体结构

**表 D-235**  CFG0 ROUTE TABLE Slice Header

---

# ROUTE\_TABLE\_CAP

超出声明数量范围外的Routing Table Entry，其寄存器属性将变成RO属性。

**表 D-236**  ROUTE\_TABLE\_CAP

---

# Routing Table Entry

**表 D-239**  Routing Table Entry

注：超出Total Number of Ports寄存器值对应范围的bit，寄存器属性为RO。

---

# BUS\_EN

**表 D-74**  BUS\_EN寄存器

---

# CFG1\_CAP Bitmap

**表 D-56**  CFG1\_CAP Bitmap寄存器

---

# Class Code

**表 D-72**  Class Code寄存器

---

# DEV\_TOKEN\_ID

**表 D-73**  DEV\_TOKEN\_ID寄存器

---

# EID\_UPI\_TAB

**表 D-70**  EID\_UPI\_TAB寄存器

在具体实现上，EID\_UPI表可以保存在UBPU内存或总线控制器片上RAM内。当保存在UBPU内存时，UBPU应根据EID\_UPI TEN寄存器的指示分配一段虚拟地址连续的内存，并将内存首地址设置到EID\_UPI TBA寄存器中。当保存在片上RAM时，可提供更高的安全级别，具体实现不在本规范定义。启动虚机后应将此虚机对应的(EID,UPI)写入到EID\_UPI表中。

---

# EID\_UPI\_TEN

**表 D-71**  EID\_UPI\_TEN寄存器

---

# ELR

**表 D-67**  ELR寄存器

---

# ELR done

**表 D-68**  ELR done寄存器

---

# ERS\_ACCESS\_EN

**表 D-75**  ERS\_ACCESS\_EN寄存器

---

# ERS0\_SA

**表 D-61**  ERS0\_SA寄存器

---

# ERS0\_SS

**表 D-58**  ERS0\_SS寄存器

---

# ERS0\_UBA

**表 D-64**  ERS0\_UBA寄存器

---

# ERS1\_SA

**表 D-62**  ERS1\_SA寄存器

---

# ERS1\_SS

**表 D-59**  ERS1\_SS寄存器

---

# ERS1\_UBA

**表 D-65**  ERS1\_UBA寄存器

---

# ERS2\_SA

**表 D-63**  ERS2\_SA寄存器

---

# ERS2\_SS

**表 D-60**  ERS2\_SS寄存器

---

# ERS2\_UBA

**表 D-66**  ERS2\_UBA寄存器

---

# 整体结构

CFG1\_BASIC只有一个Slice，整体结构如下图所示：

![](../../figures/zh-cn_image_0000002783865075.png)

**图 D-6** CFG1\_BASIC整体结构

**表 D-55**  CFG1\_BASIC Slice Header

---

# Supported Feature

**表 D-57**  支持特性

---

# SYS\_PGS

**表 D-69**  SYS\_PGS寄存器

---

# DECODER

**表 D-77**  DECODER寄存器

---

# DECODER\_CMDQ\_BASE\_ADDR

**表 D-85**  DECODER\_CMDQ\_BASE\_ADDR寄存器

---

# DECODER\_CMDQ\_CFG

**表 D-82**  DECODER\_CMDQ\_CFG寄存器

---

# DECODER\_CMDQ\_CONS

**表 D-84**  DECODER\_CMDQ\_CONS寄存器

---

# DECODER\_CMDQ\_PROD

**表 D-83**  DECODER\_CMDQ\_PROD寄存器

---

# DECODER\_CTRL

**表 D-78**  DECODER\_CTRL寄存器

---

# DECODER\_EVENTQ\_BASE\_ADDR

**表 D-89**  DECODER\_EVENTQ\_BASE\_ADDR寄存器

---

# DECODER\_EVENTQ\_CFG

**表 D-86**  DECODER\_EVENTQ\_CFG寄存器

---

# DECODER\_EVENTQ\_CONS

**表 D-88**  DECODER\_EVENTQ\_CONS寄存器

---

# DECODER\_EVENTQ\_PROD

**表 D-87**  DECODER\_EVENTQ\_PROD寄存器

---

# DECODER\_MATT\_BA

**表 D-79**  DECODER\_MATT\_BA寄存器

---

# DECODER\_MMIO\_BA

**表 D-80**  DECODER\_MMIO\_BA寄存器

---

# DECODER\_USI\_IDX

**表 D-81**  DECODER\_USI\_IDX寄存器

---

# Slice Header

**表 D-76**  CFG1\_CAP1\_DECODER Slice Header

---

# CFG1\_CAP2\_JETTY

**表 D-90**  Jetty Slice Header

**表 D-91**  Jetty寄存器

---

# CFG1\_CAP3\_INT\_TYPE1

实现Type1中断时，应支持该寄存器组。总线控制器应使用这种方式。

**表 D-92**  INT\_TYPE1 Slice Header

**表 D-93**  INT\_TYPE1寄存器组

---

# CFG1\_CAP4\_INT\_TYPE2

支持Type2中断时，应实现该寄存器组。

**表 D-94**  INT\_TYPE2 Slice Header

**表 D-95**  INT\_TYPE2寄存器组

---

# CFG1\_CAP6\_UB\_MEM

仅总线控制器需实现该寄存器组。

**表 D-96**  UB\_MEM Slice Header

**表 D-97**  UB\_MEM寄存器

---

# Extended Resource CAP

**表 D-99**  Extended Resource CAP寄存器

---

# Extern Resource ADDR

**表 D-100**  Extended Resource ADR寄存器

---

# Extern Resource SS

**表 D-101**  Extended Resource SS寄存器

---

# Slice Header

Slice Header中各域段值基于下表填写：

**表 D-98**  UB\_EXT\_RS Slice Header

整体结构如下：

**图 D-7** UB\_EXT\_RS整体结构

---

# CFG1\_CAPN

CFG1\_CAP240到CFG1\_CAP255为厂商自定义的CAP。
