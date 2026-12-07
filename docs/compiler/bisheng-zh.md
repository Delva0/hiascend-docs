# CANN 9.2.0 BiSheng Compiler Reference (ZH)

> Version: `CANN 9.2.0` | Sections: 30 | Source: https://www.hiascend.com/document/CANNCommunityEdition/llms.txt

## Table of Contents

1. 概述
2. 快速上手
3. 预定义宏和内建变量
4. 函数执行空间限定符
5. 支持C++高级特性
6. 支持自动同步
7. 配套工具说明
8. 常用编译选项
9. 异构编译步骤
10. 编译、链接、库使用方法
11. 常用编译选项
12. 异构编译步骤
13. 函数空间执行限定符
14. AI CPU Device调测
15. 编译、链接、库使用方法
16. 异构编译概述
17. 编译阶段
18. 编译模式
19. 地址空间
20. 概述
21. 目标与架构
22. 阶段控制
23. 优化
24. 精度控制
25. 同步
26. SIMD与向量化
27. SIMT
28. 链接器选项
29. 调试与诊断
30. 其他选项

---

## 概述

##### 产品说明

毕昇编译器（可执行程序名为bisheng）是CANN软件栈中的昇腾AI处理器专用编译器。它支持Host（主机）与Device（设备）混合编程，可将用户编写的昇腾算子源码编译为可执行文件、动态库或静态库等产物。编译器支持x86、aarch64等主机平台，并原生支持设备侧AI Core架构指令集编译。

通过毕昇编译器，开发者可以在同一份工程中组织Host侧运行时逻辑与Device侧Kernel函数，由编译器完成异构代码的解析、编译与链接。

本文档聚焦毕昇编译器的安装、异构编译流程与语言扩展说明。如果需要进行Ascend C算子编译，请参阅《Ascend C算子开发(https://www.hiascend.com/document/detail/zh/CANNCommunityEdition/920/programug/Ascendcopdevg/docs/zh/guide/getting_started/ascend_c_overview_and_learning_path.md)》。

##### 文档导读

毕昇编译器是CANN异构编程的编译工具链入口。使用它前，您需要理解三件事：

- 编程模型：Host侧负责设备管理、内存搬运与Kernel调度；Device侧（AI Core或AI CPU）负责实际计算。
- 编译方式：根据目标设备与工程组织形式，选择一步编译或分步编译/链接。
- 语言扩展：Device侧代码使用__global__、[aicore]、__aicpu__等限定符，以及.cce、.asc、.aicpu等源文件后缀。

**表1 章节结构**

| 章节 | 内容定位 | 建议阅读场景 |
| --- | --- | --- |
| 快速上手 | 安装配置 + 可运行示例 | 首次上手，完成环境可用性验证 |
| 异构编译指南 | 常用编译选项、流程与命令 | 编写编译脚本 |
| 编程语言参考 | 宏、限定符、C++ 特性、库用法 | 编写Device侧代码 |
| 配套工具说明 | 编译器附带工具及风险 | 运维/安全评估 |
| 编译选项 | 用户可用的编译选项 | 全量了解编译选项 |
| 附录 | 架构参考信息、SoC版本到架构的映射关系 | 了解已有架构类型，查询SoC版本对应的架构 |

---

## 快速上手

本节介绍异构编程环境配置与编译器使用的简单用例，方便用户快速验证环境信息，熟悉毕昇编译器的使用。

##### 安装和环境配置

毕昇编译器跟随CANN软件包一起发布。下文中${INSTALL_DIR}统一指代CANN软件安装后文件存储路径。以root用户安装为例，安装后文件默认存储路径为：/usr/local/Ascend/cann。

编程开始前，需要配置毕昇编译器二进制程序相关环境变量，配置CANN环境变量方式如下：

CANN软件包提供进程级环境变量设置脚本，供用户在进程中引用，以自动完成环境变量设置。执行命令参考如下，以下示例为root或非root用户默认安装路径，请以实际安装路径为准。
```
# 以root用户安装toolkit包后配置环境变量
source /usr/local/Ascend/cann/set_env.sh
# 以非root用户安装toolkit包后配置环境变量
source ${HOME}/Ascend/cann/set_env.sh
```

##### 简单的异构程序编译示例

本示例演示一个异构程序，启动4个block（核）的kernel函数，每个block写一份自己的数据，host侧使用Runtime接口进行运行时管理。
```
// 文件名：QuickStartDemo.asc
#include "kernel_operator.h"
#include "acl/acl.h"
#include <stdio.h>
#include <stdlib.h>
#define BLOCKS 4
#define CACHELINE_SZ 64
// 定义Device侧代码
__global__ __vector__ __aicore__ void foo(__gm__ uint8_t *Out, int Stride) {
Out[block_idx * Stride] = block_idx;
}
// 定义Host侧代码
int main(int argc, char *argv[]) {
aclInit(nullptr);
aclrtSetDevice(0);
aclrtStream stream;
aclrtCreateStream(&stream);
uint8_t ExpectedValue[] = {0, 1, 2, 3};
uint8_t *OutputValue = nullptr;
aclrtMalloc((void **)&OutputValue, BLOCKS * CACHELINE_SZ, ACL_MEM_MALLOC_HUGE_FIRST);
uint8_t InitValue[BLOCKS * CACHELINE_SZ] = {0};
aclrtMemcpyAsync((void *)OutputValue, sizeof(InitValue), InitValue,
sizeof(InitValue), ACL_MEMCPY_HOST_TO_DEVICE, stream);
aclrtSynchronizeStream(stream);
// Invoke a kernel
foo<<<BLOCKS, nullptr, stream>>>(OutputValue, CACHELINE_SZ);
uint8_t *OutHost = nullptr;
aclrtMallocHost((void **)&OutHost, BLOCKS * CACHELINE_SZ);
aclrtMemcpyAsync(OutHost, BLOCKS * CACHELINE_SZ, OutputValue,
BLOCKS * CACHELINE_SZ, ACL_MEMCPY_DEVICE_TO_HOST, stream);
aclrtSynchronizeStream(stream);
for (int I = 0; I < sizeof(ExpectedValue) / sizeof(uint8_t); I++) {
printf("i%d\t Expect: 0x%04x\t\t\t\tResult: 0x%04x\n", I, ExpectedValue[I],
OutHost[I * CACHELINE_SZ]);
}
aclrtFreeHost(OutHost);
aclrtFree(OutputValue);
aclrtDestroyStream(stream);
aclrtResetDevice(0);
aclFinalize();
return 0;
}
```

以Ascend 950PR&950DT系列产品为例，编译命令如下，编译选项的详细配置说明请参考常用编译选项。

```
$ bisheng -O2 --npu-arch=dav-3510 QuickStartDemo.asc -o QuickStartDemo
```

运行方式与结果：

```
$ ./QuickStartDemo
i0       Expect: 0x0000                         Result: 0x0000
i1       Expect: 0x0001                         Result: 0x0001
i2       Expect: 0x0002                         Result: 0x0002
i3       Expect: 0x0003                         Result: 0x0003
```

如果没有物理机环境，可以使用模拟器进行简单运行验证，其中，${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。具体编译操作如下：

```
# CANN软件包中的runtime路径,此处以X86平台的
Ascend 950PR&950DT系列产品
为例
$ export ASC_LIB=${INSTALL_DIR}/lib64
$ export CA_RT_LIB=${INSTALL_DIR}/x86_64-linux/simulator/dav_3510/lib
$ bisheng --npu-arch=dav-3510 -L$ASC_LIB -L$CA_RT_LIB -lruntime_camodel -lnpu_drv_camodel QuickStartDemo.asc -o QuickStartDemo
```

运行方式与结果如下：

```
$ ./QuickStartDemo
[DRVSTUB_LOG] driver_api.c:2272 halGetSocVersion:halGetSocVersion soc_version:Ascend950PR_9589
[DRVSTUB_LOG] driver_api.c:2272 halGetSocVersion:halGetSocVersion soc_version:Ascend950PR_9589
[INFO] Config file is found, path is xx/config_stars.json.
[FuncCache]: size:0x20000, line_size:128, way_num:16, line_num:1024, idx_num:64
             idx_lsb:7, idx_mask:0x3f, tag_lsb:13, tag_mask:0xffffffffffffffff, ofst_mask:0x7f

[TmSim]: Run in serial mode.
[INFO] Config file [config.json] from model dynamic library path. Path: xx/config.json
[INFO] AicWrapper attach AIC 0, num_vec_core=2, num_subcore=3
...
[INFO] AicWrapper attach AIC 31, num_vec_core=2, num_subcore=3
[INFO] Chip 0 AIC / Scheduler / Soc periods: 200.0000 / 200.0000 / 105.0000
[INFO] chip 0 die 0 device created
================================================================================
>>>>
>>>>                             " PEM MODEL "
>>>>             Total no. of 1 chip(s) Model Init Success!
>>>>
================================================================================
[INFO] Model Start Time: 2026-09-02 11:07:33
[DRVSTUB_LOG] driver_api.c:521 sendSwapBuf:swapbuf_base_addr:10000000
[DRVSTUB_LOG] driver_api.c:522 sendSwapBuf:sq:0 swapbuf_addr:10000000
[DRVSTUB_LOG] driver_api.c:521 sendSwapBuf:swapbuf_base_addr:10000000
[DRVSTUB_LOG] driver_api.c:522 sendSwapBuf:sq:1 swapbuf_addr:10000040
[DRVSTUB_LOG] driver_api.c:2272 halGetSocVersion:halGetSocVersion soc_version:Ascend950PR_9589
[DRVSTUB_LOG] driver_api.c:2272 halGetSocVersion:halGetSocVersion soc_version:Ascend950PR_9589
[DRVSTUB_LOG] driver_api.c:521 sendSwapBuf:swapbuf_base_addr:10000000
[DRVSTUB_LOG] driver_api.c:522 sendSwapBuf:sq:2 swapbuf_addr:10000080
[DRVSTUB_LOG] driver_api.c:2272 halGetSocVersion:halGetSocVersion soc_version:Ascend950PR_9589
i0       Expect: 0x0000                         Result: 0x0089
i1       Expect: 0x0001                         Result: 0x0066
i2       Expect: 0x0002                         Result: 0x0032
i3       Expect: 0x0003                         Result: 0x002c
[INFO] Model Stop Time: 2026-09-04 16:57:02
Model RUN TIME: 8615.19 ms
[INFO] Total tick: 2312
[INFO] Model stopped successfully.
```

##### Ascend C算子编译示例

本示例代码基于Ascend C实现了一个Add矢量算子。

```
// 文件名：QuickStartDemoVecAdd.asc
#include "kernel_operator.h"
#include "acl/acl.h"
#include <stdio.h>
#include <stdlib.h>
constexpr int32_t TOTAL_LENGTH = 8 * 2048;                            // 数据总长度
constexpr int32_t USE_CORE_NUM = 8;                                   // 已使用的核数
constexpr int32_t BLOCK_LENGTH = TOTAL_LENGTH / USE_CORE_NUM;         // 各核心的长度计算结果
constexpr int32_t TILE_NUM = 8;                                       // 将每个核心的数据分为8个块
constexpr int32_t BUFFER_NUM = 2;                                     // 每个队列的张量编号
constexpr int32_t TILE_LENGTH = BLOCK_LENGTH / TILE_NUM / BUFFER_NUM; // 由于双缓冲机制，分割为两部分
// 定义Device侧代码
__global__ __vector__ __aicore__ void VecAdd(__gm__ float *x, __gm__ float *y, __gm__ float *z) {
using namespace AscendC;
TPipe pipe;
TQue<QuePosition::VECIN, BUFFER_NUM> inQueueX, inQueueY;
TQue<QuePosition::VECOUT, BUFFER_NUM> outQueueZ;
GlobalTensor<float> xGm;
GlobalTensor<float> yGm;
GlobalTensor<float> zGm;
xGm.SetGlobalBuffer(x + BLOCK_LENGTH * GetBlockIdx(), BLOCK_LENGTH);
yGm.SetGlobalBuffer(y + BLOCK_LENGTH * GetBlockIdx(), BLOCK_LENGTH);
zGm.SetGlobalBuffer(z + BLOCK_LENGTH * GetBlockIdx(), BLOCK_LENGTH);
pipe.InitBuffer(inQueueX, BUFFER_NUM, TILE_LENGTH * sizeof(float));
pipe.InitBuffer(inQueueY, BUFFER_NUM, TILE_LENGTH * sizeof(float));
pipe.InitBuffer(outQueueZ, BUFFER_NUM, TILE_LENGTH * sizeof(float));
LocalTensor<float> xLocal = inQueueX.AllocTensor<float>();
LocalTensor<float> yLocal = inQueueY.AllocTensor<float>();
LocalTensor<float> zLocal = outQueueZ.AllocTensor<float>();
uint32_t loopCount = TILE_NUM * BUFFER_NUM;
for (uint32_t i = 0; i < loopCount; i++) {
DataCopy(xLocal, xGm[i * TILE_LENGTH], TILE_LENGTH);
DataCopy(yLocal, yGm[i * TILE_LENGTH], TILE_LENGTH);
inQueueX.EnQue(xLocal);
inQueueY.EnQue(yLocal);
xLocal = inQueueX.DeQue<float>();
yLocal = inQueueY.DeQue<float>();
Add(zLocal, xLocal, yLocal, TILE_LENGTH);
outQueueZ.EnQue<float>(zLocal);
zLocal = outQueueZ.DeQue<float>();
DataCopy(zGm[i * TILE_LENGTH], zLocal, TILE_LENGTH);
}
inQueueX.FreeTensor(xLocal);
inQueueY.FreeTensor(yLocal);
outQueueZ.FreeTensor(zLocal);
}
// 定义Host侧代码
int main(int argc, char *argv[]) {
size_t inputByteSize = TOTAL_LENGTH * sizeof(float);
size_t outputByteSize = TOTAL_LENGTH * sizeof(float);
uint32_t blockDim = 8;
// 初始化
aclInit(nullptr);
// 运行管理资源申请
aclrtContext context;
int32_t deviceId = 0;
aclrtSetDevice(deviceId);
aclrtCreateContext(&context, deviceId);
aclrtStream stream = nullptr;
aclrtCreateStream(&stream);
// 分配Host内存
float *xHost, *yHost, *zHost;
float *xDevice, *yDevice, *zDevice;
aclrtMallocHost((void**)(&xHost), inputByteSize);
aclrtMallocHost((void**)(&yHost), inputByteSize);
aclrtMallocHost((void**)(&zHost), outputByteSize);
// 分配Device内存
aclrtMalloc((void**)&(xDevice), inputByteSize, ACL_MEM_MALLOC_HUGE_FIRST);
aclrtMalloc((void**)&(yDevice), inputByteSize, ACL_MEM_MALLOC_HUGE_FIRST);
aclrtMalloc((void**)&(zDevice), outputByteSize, ACL_MEM_MALLOC_HUGE_FIRST);
// Host内存初始化
for (int i = 0; i < TOTAL_LENGTH; ++i) {
xHost[i] = 1.0f;
yHost[i] = 2.0f;
}
aclrtMemcpy(xDevice, inputByteSize, xHost, inputByteSize, ACL_MEMCPY_HOST_TO_DEVICE);
aclrtMemcpy(yDevice, inputByteSize, yHost, inputByteSize, ACL_MEMCPY_HOST_TO_DEVICE);
// 用内核调用符<<<>>>调用Kernel函数完成指定的运算
VecAdd<<<USE_CORE_NUM, nullptr, stream>>>(xDevice, yDevice, zDevice);
aclrtSynchronizeStream(stream);
// 将Device上的运算结果拷贝回Host
aclrtMemcpy(zHost, outputByteSize, zDevice, outputByteSize, ACL_MEMCPY_DEVICE_TO_HOST);
#undef printf
for (int i = 0; i < TOTAL_LENGTH; i++) {
printf("i%d\t Expect: %f\t\t\t\tResult: %f\n", i, 3.0f,
zHost[i]);
}
// 释放申请的资源
aclrtFree(xDevice);
aclrtFree(yDevice);
aclrtFree(zDevice);
aclrtFreeHost(xHost);
aclrtFreeHost(yHost);
aclrtFreeHost(zHost);
// 去初始化
aclrtDestroyStream(stream);
aclrtDestroyContext(context);
aclrtResetDevice(deviceId);
aclFinalize();
return 0;
}
```

编译命令如下，编译选项的详细配置说明请参考常用编译选项。

```
$ bisheng -O2 --npu-arch=dav-3510 QuickStartDemoVecAdd.asc -o QuickStartDemoVecAdd
```

运行结果如下：

```
$ ./QuickStartDemoVecAdd
i0       Expect: 3.000000                               Result: 3.000000
i1       Expect: 3.000000                               Result: 3.000000
i2       Expect: 3.000000                               Result: 3.000000
i3       Expect: 3.000000                               Result: 3.000000
i4       Expect: 3.000000                               Result: 3.000000
i5       Expect: 3.000000                               Result: 3.000000
i6       Expect: 3.000000                               Result: 3.000000
i7       Expect: 3.000000                               Result: 3.000000
i8       Expect: 3.000000                               Result: 3.000000
i9       Expect: 3.000000                               Result: 3.000000
i10      Expect: 3.000000                               Result: 3.000000
...
i16383      Expect: 3.000000                               Result: 3.000000
```

如果没有物理机环境，可以使用模拟器进行简单运行验证，其中，${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。具体编译操作如下：

```
# CANN软件包中的runtime路径,此处以X86平台的
Ascend 950PR&950DT系列产品
为例
$ export ASC_LIB=${INSTALL_DIR}/lib64
$ export CA_RT_LIB=${INSTALL_DIR}/x86_64-linux/simulator/dav_3510/lib
$ bisheng --npu-arch=dav-3510 -L$ASC_LIB -L$CA_RT_LIB -lruntime_camodel -lnpu_drv_camodel QuickStartDemoVecAdd.asc -o QuickStartDemoVecAdd
```

运行方式与结果如下：

```
$ ./QuickStartDemoVecAdd
[DRVSTUB_LOG] driver_api.c:2272 halGetSocVersion:halGetSocVersion soc_version:Ascend950PR_9589
[DRVSTUB_LOG] driver_api.c:2272 halGetSocVersion:halGetSocVersion soc_version:Ascend950PR_9589
[INFO] Config file is found, path is /home/bule/zzn-test/Ascend/cann-9.1.0/x86_64-linux/simulator/dav_3510/lib/config_stars.json.
[FuncCache]: size:0x20000, line_size:128, way_num:16, line_num:1024, idx_num:64
             idx_lsb:7, idx_mask:0x3f, tag_lsb:13, tag_mask:0xffffffffffffffff, ofst_mask:0x7f
[TmSim]: Run in serial mode.
[INFO] Config file [config.json] from model dynamic library path. Path: /home/bule/zzn-test/Ascend/cann-9.1.0/x86_64-linux/simulator/dav_3510/lib/config.json
[INFO] AicWrapper attach AIC 0, num_vec_core=2, num_subcore=3
...
[INFO] AicWrapper attach AIC 31, num_vec_core=2, num_subcore=3
[INFO] Chip 0 AIC / Scheduler / Soc periods: 200.0000 / 200.0000 / 105.0000
[INFO] chip 0 die 0 device created
================================================================================
>>>>
>>>>                             " PEM MODEL "
>>>>             Total no. of 1 chip(s) Model Init Success!
>>>>
================================================================================
[INFO] Model Start Time: 2026-09-04 16:51:38
[DRVSTUB_LOG] driver_api.c:521 sendSwapBuf:swapbuf_base_addr:10000000
[DRVSTUB_LOG] driver_api.c:522 sendSwapBuf:sq:0 swapbuf_addr:10000000
[DRVSTUB_LOG] driver_api.c:521 sendSwapBuf:swapbuf_base_addr:10000000
[DRVSTUB_LOG] driver_api.c:522 sendSwapBuf:sq:1 swapbuf_addr:10000040
[DRVSTUB_LOG] driver_api.c:2272 halGetSocVersion:halGetSocVersion soc_version:Ascend950PR_9589
[DRVSTUB_LOG] driver_api.c:2272 halGetSocVersion:halGetSocVersion soc_version:Ascend950PR_9589
[DRVSTUB_LOG] driver_api.c:521 sendSwapBuf:swapbuf_base_addr:10000000
[DRVSTUB_LOG] driver_api.c:522 sendSwapBuf:sq:2 swapbuf_addr:10000080
[DRVSTUB_LOG] driver_api.c:521 sendSwapBuf:swapbuf_base_addr:10000000
[DRVSTUB_LOG] driver_api.c:522 sendSwapBuf:sq:3 swapbuf_addr:100000c0
[DRVSTUB_LOG] driver_api.c:2272 halGetSocVersion:halGetSocVersion soc_version:Ascend950PR_9589
i0       Expect: 3.000000                               Result: 3.000000
i1       Expect: 3.000000                               Result: 3.000000
i2       Expect: 3.000000                               Result: 3.000000
i3       Expect: 3.000000                               Result: 3.000000
i4       Expect: 3.000000                               Result: 3.000000
...
i16383      Expect: 3.000000                               Result: 3.000000
[INFO] Model Stop Time: 2026-09-04 16:52:07
Model RUN TIME: 28452.2 ms
[INFO] Total tick: 7020
[INFO] Model stopped successfully.
```

---

## 预定义宏和内建变量

##### 预定义宏

毕昇编译器同其他语言的编译器一样，会有一些预定义宏方便开发者编写程序。

| 预定义宏 | 含义 |
| --- | --- |
| \_\_CCE\_IS\_AICORE\_\_ | device侧为1，可用于区分device侧代码还是host侧代码。默认值为1。 |
| \_\_DAV\_CUBE\_\_ | 隔离cube侧代码。 |
| \_\_DAV\_VEC\_\_ | 隔离vec侧代码。 |
| \_\_NPU\_ARCH\_\_ | 可用于区分device侧代码还是host侧代码，同时隔离device侧不同架构的代码。 |

**表1 AI处理器型号和__NPU_ARCH__的对应关系**

| AI处理器型号 | \_\_NPU\_ARCH\_\_ |
| --- | --- |
| Ascend 950PR&950DT系列产品 | 3510 |
| Atlas A3系列产品 | 2201 |
| Atlas A2系列产品 | 2201 |
| Atlas 200I/500 A2推理产品 | 3002 |
| Atlas推理系列产品 | 2002 |
| Atlas训练系列产品 | 1001 |

注意事项：

- 紧耦合的核（CUBE、VEC不分离），编译器同时定义__DAV_CUBE__和__DAV_VEC__。
- 松耦合的核（CUBE、VEC分离），编译CUBE时，编译器定义__DAV_CUBE__；编译VEC时，编译器定义__DAV_VEC__。
- CUBE Only的核，只定义__DAV_CUBE__。
- VECTOR Only的核，只定义__DAV_VEC__。

##### 内建变量

以下变量为毕昇编译器内建变量，开发者程序中定义的变量名不能和内建变量名相同。同时，内建变量通常提供给框架使用，开发者不直接感知，如需获取核id或者核数需要使用对应的Ascend C API获取。

**表2 内建变量列表**

| 内建变量 | 含义 |
| --- | --- |
| block\_idx | 当前核id，核内逻辑值，开发者不直接感知。编程时使用的核id需要使用《Ascend C算子开发(https://www.hiascend.com/document/detail/zh/CANNCommunityEdition/920/programug/Ascendcopdevg/docs/zh/guide/getting\_started/ascend\_c\_overview\_and\_learning\_path.md)》的“SIMD API > 基础API > 系统变量访问 > GetBlockIdx”接口获取。 |
| block\_num | 使用核数，核内逻辑值，开发者不直接感知。编程时使用的核数需要使用《Ascend C算子开发(https://www.hiascend.com/document/detail/zh/CANNCommunityEdition/920/programug/Ascendcopdevg/docs/zh/guide/getting\_started/ascend\_c\_overview\_and\_learning\_path.md)》的“SIMD API > 基础API > 系统变量访问 > GetBlockNum”接口获取。 |

---

## 函数执行空间限定符

函数执行空间限定符（Function Execution Space Qualifier）指示函数是在host侧执行还是在device侧执行，以及它是否可从host侧或device侧调用。

- __global__
__global__执行空间限定符声明一个kernel函数。kernel函数有如下性质：在device侧执行；只能被host侧函数调用。__global__只是表示这是device侧函数的入口，并不表示具体的设备类型，具体的设备类型由[aicore]标记。具有如下使用约束：

  - 一个[aicore] __global__函数必须返回void类型，并且不能是class的成员函数。
  - 主机侧调用[aicore] __global__函数必须使用<<<>>>异构调用语法。
  - [aicore] __global__的调用是异步的，意味着函数返回，并不表示kernel函数在device侧已经执行完成，如果需要同步，需要使用Runtime同步接口显式同步，如《Runtime运行时API(https://www.hiascend.com/document/detail/zh/CANNCommunityEdition/920/API/runtimeapi/docs/zh/api_ref/01_overview.md)》的aclrtSynchronizeStream接口。
- [aicore]
aicore执行空间限定符声明一个函数，它具有如下属性：

  - 在device侧执行。
  - 只能被__global__函数，或者其他aicore函数调用。
  - 该限定符与Ascend C中限定符__aicore__含义一致。适用于开发自定义算子，但未使用Ascend C头文件场景。

```
// 仅支持相同执行空间的设备函数调用
[aicore] void bar() {}
// 在AICore设备上定义一个kernel函数
__global__ [aicore] void foo() {
bar(); // OK.
}
```

---

## 支持C++高级特性

下文对设备侧支持的C++高级特性（template模板和constexpr表达式）进行介绍。

##### template模板

template模板分为函数模板和类模板两种。- 函数模板
  将模板作用在函数上，主要分为无类型模板参数、类型模板参数和变长模板参数，对于无类型和类型模板参数，又有有无默认值的区分。
  - 无类型模板参数

```
template<bool flag1, bool flag2 = true>
uint32_t inline __aicore__ func() {
return flag1 ? 10 : (flag2 ? 20 : 30);
}
void inline __aicore__ foo(__gm__ uint32_t * out) {
*out = func();                // 错误：第一个模板参数没有默认实参
*out = func<true>();          // OK，flag1 == true，flag2 == true，值为10
*out = func<false, false>();  // OK，flag1 == false，flag2 == false，值为30
}
```

  - 类型模板参数

```
template<typename T1, typename T2 = uint8_t>
T1 inline __aicore__ func(T2 right) {
return 10 + right;
}
void inline __aicore__ foo(__gm__ uint32_t * out) {
*out = func(10);                     // 错误：第一个模板参数没有默认实参
*out = func<uint32_t>(10);           // OK，T1：uint32_t，T2：uint8_t
*out = func<uint32_t, uint16_t>(10); // OK，T1：uint32_t，T2：uint16_t
}
```

  - 变长模板参数

```
uint32_t inline __aicore__ func() {
return 10;
}
template<typename T, typename ...Ts>
uint32_t inline __aicore__ func(T first, Ts... last) {
return first + func(last...);
}
void inline __aicore__ foo(__gm__ uint32_t * out) {
*out = func((int)10, (short)20, (long)30);   // OK，参数列表分别为int、short、long，值为70
}
```

- 类模板
  将模板作用在类上，主要分为无类型模板参数、类型模板参数和变长模板参数，针对无类型和类型模板参数，又有有无默认值的区分。
  - 无类型模板参数

```
template<bool flag1, bool flag2 = true>
class A {
public:
uint8_t inline __aicore__ func() {
return flag1 ? 10 : (flag2 ? 20 : 30);
}
};
void inline __aicore__ foo(__gm__ uint8_t * out) {
A a1;                      // 错误：第一个模板参数没有默认实参
A<true> a2;                // OK，flag1 == true，flag2 == true
A<false, false> a3;        // OK，flag1 == false，flag2 == false
*out = a2.func();          // 值为10
*(out + 1) = a3.func();    // 值为30
}
```

  - 类型模板参数

```
template<typename T1, typename T2 = uint8_t>
class A {
public:
T1 inline __aicore__ func(T2 right) {
return 10 + right;
}
};
void inline __aicore__ foo(__gm__ uint8_t * out) {
A a1;                         // 错误：第一个模板参数没有默认实参
A<uint32_t> a2;               // OK，T1：uint32_t，T2：uint8_t
A<uint32_t, uint16_t> a3;     // OK，T1：uint32_t，T2：uint16_t
*out = a2.func(20);
*(out+1) = a3.func(20);
}
```

  - 变长模板参数

```
template<typename ...Ts>
class A {
public:
uint32_t inline __aicore__ func() {
return 100;
}
template<typename T, typename ...TTs>
uint32_t inline __aicore__ func(T first, TTs... last) {
return first + func(last...);
}
uint32_t inline __aicore__ func_entry(Ts... ts) {
return func(ts...);
}
};
void inline __aicore__ foo(__gm__ uint8_t * out) {
A<int, long, short> a;              // OK，func_entry参数列表为3个
*out = a.func_entry(200, 300);      // 错误：参数数量不匹配
*out = a.func_entry(200, 300, 400); // 值为1000
*out = a.func_entry(200, 300, 400, 500); // 错误：参数数量不匹配
}
```

##### constexpr表达式

constexpr表达式是指值不会改变并且在编译过程就能得到计算结果的表达式。声明为constexpr的变量一定是一个const变量，而且必须用常量表达式初始化。

```
constexpr int mf = 20; // 20是常量表达式
constexpr int limit = mf + 1; // mf + 1是常量表达式
constexpr int sz = size(); // 只有当size是一个constexpr函数时才是一条正确的声明语句
```

在if条件语句中，条件的值必须是按语境可以转换到bool类型的常量表达式，有如下表达和约束：

- 修饰表达式

```
template<typename T>
auto inline __aicore__ get_value(T t)
{
if constexpr (std::is_pointer_v<T>)
return *t; // T是指针类型时，解引用，例如对T = int*推导返回类型为int
else
return t;  // T是值类型时，直接返回T，例如对T = int推导返回类型为int
}
void inline __aicore__ f(__gm__ int* Out)
{
if constexpr (sizeof(int) == 3)
*Out = 1;      // 由于sizeof(int)结果为4，该分支条件恒为false，会在编译期被舍去
else
*Out = 2;
}
```

- 修饰bool值

```
void inline __aicore__ f(__gm__ int* Out)
{
if constexpr (true)
*Out = 1;
else
*Out = 2;      // 由于上一分支条件恒成立，该分支编译期被舍去
}
```

- 类中实现

```
class ConstClass
{
public:
int a = 2;
int b = 3;
int c = a * b;
};
int inline __aicore__ f()
{
int res = 0;
constexpr ConstClass t1;
if constexpr (t1.c > 0) // t1是编译期常量，可以正常编译
res = 100;
else res = 200;
ConstClass t2;
if constexpr (t2.c > 0) // t2不是编译期常量，编译失败
res = 100;
else res = 200;
return res;
}
```

- 舍去分支语法检查
  被舍去的语句同样会经过完整的代码检查，语法错误的代码并不会因为被舍弃而被忽略。

```
void inline __aicore__ f()
{
if constexpr (false) // 这段代码不会被编译
{
int i = 0;
int *p = i;   // 语法错误，导致编译失败
}
}
```

---

## 支持自动同步

使用Ascend C编写算子时，通过设置毕昇编译器自动同步编译选项“--cce-auto-sync”（kernel直调算子工程和自定义算子开发工程已默认开启，无需开发者设置），能够自动插入如下AI Core内部执行单元间的同步指令：

- MTE2与Scalar之间
- MTE3与Scalar之间
- Vector与Scalar之间
- Vector与Vector之间

Ascend C编程框架和编译器为开发者提供以下自动同步功能，详细内容请参考《Ascend C算子开发接口(https://www.hiascend.com/document/detail/zh/CANNCommunityEdition/920/API/ascendcopapi/docs/zh/api/api_list.md)》的“SIMD API > 基础API > 同步控制 > 核内同步 > 同步控制简介”。

- 单流水同步：PIPE_V由编译器自动完成同步插入，PIPE_MTE2、PIPE_MTE3在搬运地址有重叠的情况下需要开发者同步插入。
- 多流水同步：PIPE_V、PIPE_MTE2、PIPE_MTE3、PIPE_S之间的多流水同步，都是双向的，如下图所示，黄色线条表示的同步由编译器自动完成同步插入，剩余的同步由Ascend C框架完成。

##### 自动同步使用约束

使用自动同步功能需要满足以下约束：Kernel函数中调用的所有函数都需要为inline函数；需规范使用Ascend C编程模型。

- Kernel函数中调用的所有函数都需要为inline函数。
  下面的样例中，非inline函数不支持自动同步功能。

```
...
// 算子类的实现中Process函数
__aicore__ void Process()
{
CopyIn();
Compute();
CopyOut();
}
__aicore__ void CopyIn()
{
LocalTensor<int32_t> srcLocal = inQueueSrc.AllocTensor<int32_t>();
DataCopy(srcLocal, srcGlobal, 512);
inQueueSrc.EnQue(srcLocal);
}
__aicore__ void Compute()
{
LocalTensor<int32_t> srcLocal = inQueueSrc.DeQue<int32_t>();
LocalTensor<int32_t> dstLocal = outQueueDst.AllocTensor<int32_t>();
uint64_t mask = 64;
Copy(dstLocal, srcLocal, mask, 4, { 1, 1, 8, 8 });
outQueueDst.EnQue<int32_t>(dstLocal);
inQueueSrc.FreeTensor(srcLocal);
}
__aicore__ void CopyOut()
{
LocalTensor<int32_t> dstLocal = outQueueDst.DeQue<int32_t>();
DataCopy(dstGlobal, dstLocal, 512);
outQueueDst.FreeTensor(dstLocal);
}
...
```

  上述样例需要改写为如下形式才可以支持自动同步。

```
...
// 算子类的实现中Process函数
__aicore__ inline void Process()
{
CopyIn();
Compute();
CopyOut();
}
__aicore__ inline void CopyIn()
{
LocalTensor<int32_t> srcLocal = inQueueSrc.AllocTensor<int32_t>();
DataCopy(srcLocal, srcGlobal, 512);
inQueueSrc.EnQue(srcLocal);
}
__aicore__ inline void Compute()
{
LocalTensor<int32_t> srcLocal = inQueueSrc.DeQue<int32_t>();
LocalTensor<int32_t> dstLocal = outQueueDst.AllocTensor<int32_t>();
uint64_t mask = 64;
Copy(dstLocal, srcLocal, mask, 4, { 1, 1, 8, 8 });
outQueueDst.EnQue<int32_t>(dstLocal);
inQueueSrc.FreeTensor(srcLocal);
}
__aicore__ inline void CopyOut()
{
LocalTensor<int32_t> dstLocal = outQueueDst.DeQue<int32_t>();
DataCopy(dstGlobal, dstLocal, 512);
outQueueDst.FreeTensor(dstLocal);
}
...
```

- 需规范使用Ascend C编程模型。
  下面的样例中，没有使用Ascend C编程模型（EnQue()、DeQue()、AllocTensor()、FreeTensor()接口），不支持自动同步。

```
...
// 不使用Ascend C编程模型
__aicore__ inline void CopyIn()
{
DataCopy(srcLocal, srcGlobal, 512);
}
__aicore__ inline void Compute()
{
for(int i = 0;i<dstDataSize; i++) {
dstLocal.SetValue(i,srcLocal.GetValue(i));
}
}
__aicore__ inline void CopyOut()
{
DataCopy(dstGlobal, dstLocal, 512);
}
private:
TPipe pipe;
LocalTensor<int32_t> srcLocal, dstLocal;
GlobalTensor<int32_t> srcGlobal, dstGlobal;
int dstDataSize = 512;
...
```

  需要改写为如下形式才可以支持自动同步。

```
...
// 合理按照编程范式写法使用EnQue()、DeQue()、AllocTensor()以及FreeTensor()等内存管理与同步控制API接口
__aicore__ inline void CopyIn()
{
LocalTensor<int32_t> srcLocal = inQueueSrc.AllocTensor<int32_t>();
DataCopy(srcLocal, srcGlobal, 512);
inQueueSrc.EnQue(srcLocal);
}
__aicore__ inline void Compute()
{
LocalTensor<int32_t> srcLocal = inQueueSrc.DeQue<int32_t>();
LocalTensor<int32_t> dstLocal = outQueueDst.AllocTensor<int32_t>();
for(int i = 0;i<dstDataSize; i++) {
dstLocal.SetValue(i,srcLocal.GetValue(i));
}
outQueueDst.EnQue<int32_t>(dstLocal);
inQueueSrc.FreeTensor(srcLocal);
}
__aicore__ inline void CopyOut()
{
LocalTensor<int32_t> dstLocal = outQueueDst.DeQue<int32_t>();
DataCopy(dstGlobal, dstLocal, 512);
outQueueDst.FreeTensor(dstLocal);
}
private:
TPipe pipe;
TQue<QuePosition::VECIN, 1> inQueueSrc;
TQue<QuePosition::VECOUT, 1> outQueueDst;
GlobalTensor<int32_t> srcGlobal, dstGlobal;
int dstDataSize = 512;
...
```

##### 自动同步debug日志功能

毕昇编译器提供“--cce-auto-sync-log=<file>”编译选项，可开启自动同步日志功能，将同步插入信息输出到<file>文件中，帮助开发者显式识别编译器在算子文件中插入的同步指令信息。需使用debug模式（添加-g编译选项）编译算子，以获取算子代码文件行号。

- 直接使用毕昇编译器的场景，可直接在编译命令中添加该编译选项。
- 使用Ascend C kernel直调算子工程，可以通过ascendc_compile_options添加该编译选项，详情可参考《Ascend C算子开发(https://www.hiascend.com/document/detail/zh/CANNCommunityEdition/920/programug/Ascendcopdevg/docs/zh/guide/getting_started/ascend_c_overview_and_learning_path.md)》中“编程指南 > 附录 > 基于样例工程完成Kernel直调”章节的“CMake编译配置文件编写 > 表2 Cmake命令语法说明 > ascendc_compile_options”。
- 使用Ascend C自定义算子开发工程，可以通过add_ops_compile_options添加该编译选项，详情可参考《Ascend C算子开发(https://www.hiascend.com/document/detail/zh/CANNCommunityEdition/920/programug/Ascendcopdevg/docs/zh/guide/getting_started/ascend_c_overview_and_learning_path.md)》中“编程指南 > 高级编程 > Aclnn算子工程化开发 > 算子包编译 > 算子工程编译”章节的“支持自定义编译选项”。

如以下代码文件sync_log_test.h所示：

```
LocalTensor<T> dstLocal;
T ave_tmp = 0;
Vector_OP1(dstLocal, params);
ave_tmp = dstLocal.GetValue(0);
Vector_OP2(dstLocal, params);
for (int i = 0; i < ave_tmp; ++i) {
dstLocal.SetValue(i,0);
}
```

开启自动同步后，同步指令的插入位置如下：

```
LocalTensor<T> dstLocal;
T ave_tmp = 0;
Vector_OP1(dstLocal, params);
SetFlag<HardEvent::V_S>(EVENT_ID0);
WaitFlag<HardEvent::V_S>(EVENT_ID0);
ave_tmp = dstLocal.GetValue(0);
PipeBarrier<PIPE_V>();
SetFlag<HardEvent::S_V>(EVENT_ID0);
WaitFlag<HardEvent::S_V>(EVENT_ID0);
Vector_OP2(dstLocal, params);
SetFlag<HardEvent::V_S>(EVENT_ID0);
WaitFlag<HardEvent::V_S>(EVENT_ID0);
for (int i = 0; i < ave_tmp; ++i) {
dstLocal.SetValue(i,0);
}
```

开启自动同步debug日志功能后，输出日志如下：

```
The BiSheng Auto Sync log of sync_log_test :
Position: absolute-path/sync_log_test.h:4 : line before insert sync : SetFlag<HardEvent::V_S>(EVENT_ID0);
Position: absolute-path/sync_log_test.h:4 : line before insert sync : WaitFlag<HardEvent::V_S>(EVENT_ID0);
Position: absolute-path/sync_log_test.h:5 : line before insert sync : PipeBarrier<PIPE_V>();
Position: absolute-path/sync_log_test.h:5 : line before insert sync : SetFlag<HardEvent::S_V>(EVENT_ID0);
Position: absolute-path/sync_log_test.h:5 : line before insert sync : WaitFlag<HardEvent::S_V>(EVENT_ID0);
Position: absolute-path/sync_log_test.h:6 : line before insert sync : SetFlag<HardEvent::V_S>(EVENT_ID0);
Position: absolute-path/sync_log_test.h:6 : line before insert sync : WaitFlag<HardEvent::V_S>(EVENT_ID0);
```

其中，line before表示紧接着当前行前面插入的同步指令。

---

## 配套工具说明

本章节介绍毕昇编译器发布包中附带的主要二进制工具及其安全风险。

**表1 配套工具说明**

| 工具名称 | 存储相对路径 | 功能说明及使用场景 | 风险分析 |
| --- | --- | --- | --- |
| bisheng | bin/bisheng | 毕昇编译器。 编译算子源码生成对应二进制。 | 用户只能使用此工具编译源码生成可执行的二进制文件，无法获取其他运行态信息，实际风险小。 |
| llvm\-objdump | bin/llvm\-objdump | 调试工具，可打印算子函数名和地址偏移，用于辅助定位问题。 使用AI Core Error分析工具解析AI Core错误信息时会自动使用此工具，定位算子出错时函数位置信息。 | 用户定位算子出错位置信息时不会打印汇编信息，仅打印符号表和偏移量，无法获取其他运行态信息，实际风险小。 |
| lld | bin/lld | 单架构算子链接器。 编译算子过程中会自动使用此工具链接算子组成完整的可执行程序。 | 攻击者可以通过改变库文件链接顺序来控制程序行为，存在中等安全风险，应在受信任的环境中使用。 |
| llvm\-ar | bin/llvm\-ar | 打包归档二进制文件。 算子静态库打包时使用。 | 用户只能使用此工具将目标文件打包成库文件，无法获取其他运行态信息，实际风险小。 |
| llvm\-objcopy | bin/llvm\-objcopy | 复制和改变目标文件的工具。主要作用为将目标文件转换为二进制文件。 | 用户只能使用此工具转换二进制文件格式，无法获取其他运行态信息，实际风险小。 |
| llvm\-strip | bin/llvm\-strip | 去掉目标文件中的调试信息。 剥离调试信息，去除部分段内容时使用。 | 用户只能使用此工具去除调试信息，无法获取其他运行态信息，实际风险小。 |
| bisheng\-tune | bin/bisheng\-tune | 调试工具，用于统计覆盖率。 此工具通常由MindStudio调用，如需统计覆盖率，建议直接使用MindStudio，详情请参见《MindStudio文档》(https://www.hiascend.com/document/detail/zh/mindstudio/latest/index/index.html)。 | 用户只能使用此工具获得覆盖率等数据，无法获得其他运行态信息，风险小。 |

---

## 常用编译选项

AI Core常用的编译选项说明如下：

**表1 常用编译选项列表**

- **\-\-help**
  - **是否必需**: 否
  - **说明**: 查看帮助。
- **\-\-npu\-arch=<value>**
  - **是否必需**: 否
  - **说明**: 编译时指定的AI处理器架构，取值为dav\-<arch\-version>，其中<arch\-version>为NPU架构版本号，各产品型号对应的架构版本号请通过表1 AI处理器型号和\_\_NPU\_ARCH\_\_的对应关系进行查询。 说明： \-\-npu\-arch和\-\-npu\-soc选项至少需要指定一个。同时使用时，两个选项对应的AI处理器型号必须保持一致，否则将会报错。
- **\-\-npu\-soc=<value>**
  - **是否必需**: 否
  - **说明**: 编译时指定的AI处理器型号。 AI处理器的型号请通过如下方式获取： 针对如下产品：在安装AI处理器的服务器执行npu\-smi info命令进行查询，获取Name信息。实际配置值为AscendName，例如Name取值为xxxyy，实际配置值为Ascendxxxyy。 Atlas A2系列产品 Atlas 200I/500 A2推理产品 Atlas推理系列产品 Atlas训练系列产品 针对Atlas A3系列产品，在安装AI处理器的服务器执行npu\-smi info \-t board \-i id \-c chip\_id命令进行查询，获取Chip Name和NPU Name信息，实际配置值为Chip Name\_NPU Name。例如Chip Name取值为Ascendxxx，NPU Name取值为1234，实际配置值为Ascendxxx\_1234。其中： id：设备id，通过npu\-smi info \-l命令查出的NPU ID即为设备id。 chip\_id：芯片id，通过npu\-smi info \-m命令查出的Chip ID即为芯片id。 针对Ascend 950PR&950DT系列产品，在安装AI处理器的服务器执行npu\-smi info \-t board \-i id命令进行查询，获取Chip Name和NPU Name信息，实际配置值为Chip Name\_NPU Name。例如Chip Name取值为Ascendxxx，NPU Name取值为1234，实际配置值为Ascendxxx\_1234。 其中，id为设备id，通过npu\-smi info \-l命令查出的NPU ID即为设备id。 说明：
  \-\-npu\-arch和\-\-npu\-soc选项至少需要指定一个。同时使用时，两个选项对应的AI处理器型号必须保持一致，否则将会报错。
- **\-o <file>**
  - **是否必需**: 否
  - **说明**: 指定输出文件的名称和位置。
- **\-c**
  - **是否必需**: 否
  - **说明**: 编译生成目标文件,。不生产可执行文件，不进行链接，在链接阶段前终止编译。
- **\-dc**
  - **是否必需**: 否
  - **说明**: 编译生成relocatable目标文件。
- **\-O**
  - **是否必需**: 否
  - **说明**: 用于指定编译器的优化级别，当前支持\-Os、\-O3、\-O2、\-O1、\-O0。
- **\-fPIC**
  - **是否必需**: 否
  - **说明**: 告知编译器产生位置无关代码。
- **\-shared，\-\-shared**
  - **是否必需**: 否
  - **说明**: 编译生成动态链接库。详见编译、链接、库使用方法。
- **\-lib，\-\-cce\-build\-static\-lib**
  - **是否必需**: 否
  - **说明**: 用于编译生成静态链接库。编译器会将Device侧的代码进行编译链接，生成Device侧二进制文件，随后将该文件作为Host侧编译的输入进行编译，最后链接生成静态链接库。详见编译、链接、库使用方法。
- **\-\-cce\-auto\-sync**
  - **是否必需**: 否
  - **说明**: 开启自动同步。AI Core内部的执行单元是异步并行的，LocalTensor的读写可能存在数据依赖，可以通过该选项进行自动同步，无需用户通过接口手动插入同步。详细内容请参考支持自动同步。
- **\-\-cce\-auto\-sync\-log=<file>**
  - **是否必需**: 否
  - **说明**: 开启自动同步日志，可以将同步插入信息输出到<file>文件中。
- **\-\-std=c++17**
  - **是否必需**: 否
  - **说明**: 用于配置使用的C++标准。当编译Ascend C算子时，需要使用C++17标准，该选项为必选项，使用asc作为文件后缀时，std默认为c++17。
- **\-x <language>**
  - **是否必需**: 否
  - **说明**: 将该选项后的输入文件按照特定语法接口进行解析编译，支持cce、asc、aicpu后缀。不支持ccache编译缓存加速，若需使用ccache，请使用\-\-cce\-aicore\-lang替代选项。
- **\-\-cce\-aicore\-lang**
  - **是否必需**: 否
  - **说明**: 将该选项后的输入文件按照cce异构语言模式编译。支持ccache编译缓存加速（不可与\-xcce同时使用）。缓存加速效果请参考ccache官网介绍。
- **\-g**
  - **是否必需**: 否
  - **说明**: 编译时增加调试信息。
- **\-\-sanitizer，\-\-cce\-enable\-sanitizer**
  - **是否必需**: 否
  - **说明**: 编译时增加代码正确性校验信息。使用sanitizer选项时，需要同步添加\-g选项，且不能在\-O0场景下使用。
- **\-\-run\-mode=<value>**
  - **是否必需**: 否
  - **说明**: 控制编译运行模式，取值为cpu、sim。 cpu模式：编译时会将device代码也编译成可在host侧运行的可执行文件，可以利用CPU仿真环境进行算子开发和测试。 sim模式：链接时用户添加仿真模式对应的实现库，实现代码在仿真下运行，可以查看仿真相关日志，方便用户性能调试。
- **\-\-cce\-long\-call=<value>**
  - **是否必需**: 否
  - **说明**: 用于开启长跳转功能，解决call/jump距离太远，甚至lld生成的thunk都无法达到的问题，取值为true、false。典型报错为InputSection too large for range extension thunk。

**表2 待废弃编译选项列表**

| 选项 | 是否必需 | 说明 |
| --- | --- | --- |
| \-\-cce\-soc\-version=<value> | 否 | 该选项将在后续的版本中废弃，请不要使用该编译选项，使用\-\-npu\-arch或者\-\-npu\-soc替换。 昇腾AI处理器的型号，配置后生成对应AI处理器型号的二进制。 如果无法确定具体的AI处理器型号，则在安装AI处理器的服务器执行npu\-smi info命令进行查询，在查询到的“Name”前增加Ascend信息，例如“Name”对应取值为xxxyy，应配置为\-\-cce\-soc\-version=Ascendxxxyy。 |
| \-\-cce\-soc\-core\-type=<value> | 否 | 该选项将在后续的版本中废弃，请不要使用该编译选项，使用\-\-npu\-arch或者\-\-npu\-soc替换。 生成对应核的二进制，参数取值为VecCore、CubeCore、AICore。 VecCore：编写的代码，仅包含Vector侧代码； CubeCore：编写的代码，仅包含Cube侧代码； AICore：编写的代码，同时包含Vector和Cube侧代码。 |

---

## 异构编译步骤

毕昇编译器支持AI Core异构编译，当需要编写包含AI Core的异构程序时，可按如下步骤进行：

1. 从CANN发布包中获取毕昇编译器程序(bisheng)的路径，并设置环境变量。${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。以root用户安装为例，安装后文件默认存储路径为：/usr/local/Ascend/cann。

```
# 设置编译器环境变量，如：
source ${INSTALL_DIR}/cann/set_env.sh
```

2. 代码开发。编写AI Core异构程序的基本流程如下：

  a. include必需的Runtime（运行时管理）头文件。
  b. 通过Runtime API创建device和stream。
  c. 申请设备内存，按需将输入数据拷贝至设备内存。
  d. 编写设备kernel函数。
  e. 通过<<<>>>内核调用符运行设备kernel函数。
  f. 按需将输出数据拷贝至主机内存，并释放设备内存。
3. 编写并执行编译命令，一步编译生成可执行文件。下文场景示例为开发环境和运行环境一致的情况。

```
//demo.asc
// 简化写法，无意义场景不可运行，仅演示编译使用方法
#define BLOCKS 5
__global__ __aicore__ void foo(__gm__ int* buf)
{
*buf = 1;
}
int main(int argc, char* argv[])
{
aclrtStream stream;
aclrtCreateStream(&stream);
int a[100];
// nullptr - No L2 usage here
foo<<<BLOCKS, nullptr, stream>>>(a);
return 0;
}
```

  编译命令如下：

```
# 功能：Host & Device代码混合编译，生成可执行文件demo
$ bisheng -O2 --npu-arch=dav-3510 demo.asc -o demo
```

4. 运行可执行文件。

```
$ ./demo
```

---

## 编译、链接、库使用方法

##### 代码示例

实际可运行用例，本章节编译指导均以此组用例代码为示例。使用前需要先配置环境，详见异构编译步骤。

```
// 一个Device侧文件，包含Kernel函数代码
// test.asc
__global__ __vector__ [aicore] void foo(__gm__ uint8_t *Out, int Stride) {
Out[block_idx * Stride] = block_idx;
}
```

```
// 一个Host侧文件，通过<<<>>>异构调用Kernel代码
// test_main.asc
#include "kernel_operator.h"
#include "acl/acl.h"
#include <stdio.h>
#include <stdlib.h>
#define BLOCKS 4
#define CACHELINE_SZ 64
extern void __global__ __vector__ [aicore] foo(__gm__ uint8_t *Out, int Stride);
int main(int argc, char *argv[]) {
aclInit(nullptr);
aclrtSetDevice(0);
aclrtStream stream;
aclrtCreateStream(&stream);
uint8_t ExpectedValue[] = {0, 1, 2, 3};
uint8_t *OutputValue = nullptr;
aclrtMalloc((void **)&OutputValue, BLOCKS * CACHELINE_SZ, ACL_MEM_MALLOC_NORMAL_ONLY);
uint8_t InitValue[BLOCKS * CACHELINE_SZ] = {0};
aclrtMemcpyAsync((void *)OutputValue, sizeof(InitValue), InitValue,
sizeof(InitValue), ACL_MEMCPY_HOST_TO_DEVICE, stream);
aclrtSynchronizeStream(stream);
// Invoke a kernel
foo<<<BLOCKS, nullptr, stream>>>(OutputValue, CACHELINE_SZ);
uint8_t *OutHost = nullptr;
aclrtMallocHost((void **)&OutHost, BLOCKS * CACHELINE_SZ);
aclrtMemcpyAsync(OutHost, BLOCKS * CACHELINE_SZ, OutputValue,
BLOCKS * CACHELINE_SZ, ACL_MEMCPY_DEVICE_TO_HOST, stream);
aclrtSynchronizeStream(stream);
for (int I = 0; I < sizeof(ExpectedValue) / sizeof(uint8_t); I++) {
printf("i%d\t Expect: 0x%04x\t\t\t\tResult: 0x%04x\n", I, ExpectedValue[I],
OutHost[I * CACHELINE_SZ]);
}
aclrtFreeHost(OutHost);
aclrtFree(OutputValue);
aclrtDestroyStream(stream);
aclrtResetDevice(0);
aclFinalize();
return 0;
}
```

本示例一共2个文件，其中，test.asc是纯Device侧代码，test_main.asc是Host异构代码。这是一组比较典型，且能覆盖大部分场景的例子。为了不影响篇幅，本示例未使用单独头文件，使用头文件的场景跟其他类C语言相同。

此用例的开发环境和运行环境相同，即本地构建和运行。

##### 生成动态链接库并使用

一步直接将Device文件编译链接成动态链接库后，使用bisheng链接该动态库并把Host文件编译成可执行文件。
```
# 编译命令：
# 将Device文件编译链接成动态链接库，libabcd.so亦为host侧动态库，内嵌Device代码
$ bisheng -O2 -fPIC --npu-arch=dav-3510 --shared test.asc -o libabcd.so
# 将host文件编译成可执行文件，编译中链接动态链接库
# 需注意，编译过程中可通过-L ./找到-labcd指定的libabcd.so依赖文件，但运行时无法搜索到该依赖文件，需要将文件拷贝到环境变量LD_LIBRARY_PATH的路径当中
$ bisheng --npu-arch=dav-3510 -L ./ -labcd test_main.asc -o test
```

##### 生成静态链接库并使用

将Device文件编译成静态链接库后，使用bisheng链接该静态库并把Host文件编译成可执行文件。
```
# 编译命令：
# 将Device文件编译链接成libstaticabcd.a静态链接库
$ bisheng -O2 -fPIC --npu-arch=dav-3510 --cce-build-static-lib test.asc -o libstaticabcd.a
# 将host文件编译成可执行文件，编译中链接静态链接库
# 静态链接方式不需要将依赖文件拷贝到环境变量LD_LIBRARY_PATH的路径当中，也可以正常运行
$ bisheng --npu-arch=dav-3510 -L ./ -lstaticabcd test_main.asc -o test
```

使用--cce-build-static-lib可以直接将多文件编译并打包成Host侧静态库，内嵌已链接的Device代码。请特别注意，因为这个编译模式下的Device代码已经经过链接，不适合再与其他内嵌可重定位device obj的目标文件链接。

##### 用例运行

以上场景运行结果都为：

```
$ ./test
i0  Expect: 0x0000    Result: 0x0000
i1  Expect: 0x0001    Result: 0x0001
i2  Expect: 0x0002    Result: 0x0002
i3  Expect: 0x0003    Result: 0x0003
```

---

## 常用编译选项

AI CPU常用的编译选项如下：

**表1 常用编译选项列表**

| 选项 | 是否必需 | 说明 |
| --- | --- | --- |
| \-\-help | 否 | 查看帮助。 |
| \-\-npu\-arch=<value> | 否 | 编译时指定的AI处理器架构，取值为dav\-<arch\-version>，其中<arch\-version>为NPU架构版本号，各产品型号对应的架构版本号请通过表1 AI处理器型号和\_\_NPU\_ARCH\_\_的对应关系进行查询。 |
| \-o <file> | 否 | 指定输出文件的名称和位置。 |
| \-c | 是 | 编译生成目标文件，由于AICPU kernel需要单独编译，因此必选。 |
| \-O | 否 | 用于指定编译器的优化级别，当前支持\-Os、\-O3、\-O2、\-O1、\-O0。 |
| \-fPIC | 否 | 告知编译器产生位置无关代码。 |
| \-\-std=c++17 | 否 | 用于配置使用的C++标准。当编译Ascend C算子时，需要使用C++17标准，该选项为必选项，使用asc作为文件后缀时，std默认为c++17。 |
| \-x <language> | 否 | 将该选项后的输入文件按照特定语法接口进行解析编译，支持cce、asc、aicpu后缀。不支持ccache编译缓存加速。 |
| \-\-cce\-aicpu\-L <value> | 否 | 指定AI CPU Device依赖的库路径。 |
| \-\-cce\-aicpu\-l<value> | 否 | 指定AI CPU Device依赖的库。 |
| \-\-cce\-aicpu\-sysroot=<value> | 否 | 指定AI CPU Device编译时的sysroot。 AI CPU异构编译时，Host和Device CPU两者的架构可能不同，类似交叉编译，可以通过该选项为Device编译单独指定sysroot，避免缺少部分头文件。 |
| \-\-cce\-aicpu\-toolkit\-path=<value> | 否 | 指定AI CPU Device链接器路径。 HCC链接器（CANN软件包中HCC编译器携带的链接器）为AI CPU进行了适配优化，会在Device链接时自动链接crt\*.o等辅助运行库对象文件，建议使用。 HCC编译器路径为${INSTALL\_DIR}/toolkit/toolchain/hcc/bin，通过该选项指定HCC的bin路径即可启用HCC链接器。${INSTALL\_DIR}请替换为CANN软件安装后文件存储路径。以root用户安装为例，安装后文件默认存储路径为：/usr/local/Ascend/cann。 |

---

## 异构编译步骤

毕昇编译器支持AI CPU异构编译，规范如下：

- AI CPU Device函数定义：需定义在.aicpu文件中或通过-x aicpu指定语法。
- AI CPU Kernel异构调用：需要在.cce/.asc文件中完成或通过-x cce/asc指定语法。

也就是说，.cce/.asc文件不可包含AI CPU Device函数定义，仅允许AI Core Device函数的定义以及AI Core/AI CPU Kernel的<<<>>>异构调用。

在.aicpu文件和.cce/.asc文件中编程完毕后，对两类文件分别编译后再进行链接。示意图如下：

当需要编写包含异构程序时，可按如下步骤进行：

1. 从CANN发布包中获取毕昇编译器程序（bisheng）的路径，并设置环境变量。${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。以root用户安装为例，安装后文件默认存储路径为：/usr/local/Ascend/cann。

```
# 设置编译器环境变量，如：
source ${INSTALL_DIR}/set_env.sh
```

2. 代码开发。编写AI CPU异构程序的基本流程如下：

  a. 创建.aicpu文件（或者在编译时通过-x aicpu指定语法）。
  b. 在.aicpu文件中编写设备kernel函数。
  c. 创建.cce/.asc文件（或者在编译时通过-x cce/asc指定语法）。
  d. 在.cce/.asc文件中include必需的Runtime（运行时管理）头文件。
  e. 在.cce/.asc文件中通过extern声明需要调用的AI CPU kernel函数。
  f. 通过Runtime API创建device和stream。
  g. 申请设备内存，按需将输入数据拷贝至设备内存。
  h. 通过<<<>>>内核调用符运行AI CPU kernel函数。
  i. 按需将输出数据拷贝至主机内存，并释放设备内存。
3. 编写并执行编译命令，通过分步编译生成可执行文件。下文场景示例为开发环境和运行环境一致的情况。本节仅展示整体编译流程，代码为无意义场景不可运行，可运行样例请参考编译、链接、库使用方法。
  foo.aicpu：包含AI CPU Device代码

```
// 简化写法，无意义场景不可运行，仅演示编译使用方法
__global__ __aicpu__ int foo_aicpu(void* buf)
{
return 0;
}
```

  foo.asc：包含AI CPU <<<>>>调用

```
// 简化写法，无意义场景不可运行，仅演示编译使用方法
#include "acl/acl.h"
extern __global__ __aicpu__ int foo_aicpu(void* buf);
//支持asc文件中存在aicore函数定义及调用
__global__ __vector__ __aicore__ void foo_aicore(__gm__ int* buf)
{
*buf = 1;
}
int main(int argc, char* argv[])
{
aclrtStream stream;
aclrtCreateStream：q(&stream);
int a[100];
foo_aicpu<<<1, nullptr, stream>>>((void*)a， sizeof(a));
foo_aicore<<<5, nullptr, stream>>>(a);
return 0;
}
```

  编译命令如下：

```
# 功能：aicpu和asc文件分步编译，链接生成可执行文件foo
$ bisheng -O2 foo.aicpu -c -o foo.aicpu.o
$ bisheng -O2 --npu-arch=dav-3510 foo.asc -c -o foo.asc.o
$ bisheng foo.aicpu.o foo.asc.o -o foo
```

---

## 函数空间执行限定符

AI CPU函数执行空间限定符（Function Execution Space Qualifier）指示函数是否为AI CPU Kernel函数。

以__aicpu__执行空间限定符声明的函数，其具有以下属性：

- 在Device侧执行且只能被Host侧函数调用，因此必须与__global__同时声明。
- __global__ __aicpu__函数不能是void返回类型，并且入参只能是一个指针。
- __global__ __aicpu__函数不能是class的成员函数，不能存在于匿名空间下。
- __global__ __aicpu__函数不能在.cce/.asc文件中进行定义，只能声明，且需要使用extern。
- Host侧调用__global__ __aicpu__函数时，必须使用<<<>>>异构调用语法，函数入参需要在入参指针的基础上输入从指针中读取的数据大小。
- __global__的调用是异步的，函数返回不表示kernel函数在Device侧已经执行完成，如需同步，请使用Runtime同步接口显式同步，如《Runtime运行时API(https://www.hiascend.com/document/detail/zh/CANNCommunityEdition/920/API/runtimeapi/docs/zh/api_ref/01_overview.md)》的aclrtSynchronizeStream接口。

```
// foo.aicpu
// 在AI CPU设备文件中定义一个AI CPU Kernel函数
__aicpu__ void foo() {} // 错误，__aicpu__标识符未搭配__global__使用
__global__ void foo() {} // 错误，__global__标识符未搭配__aicpu__使用
__global__ __aicpu__ void foo() {} // 错误，返回类型为空
__global__ __aicpu__ int foo(void *a) {} // 正确
__global__ __aicpu__ int foo(int a) {} // 错误，入参不是指针类型
__global__ __aicpu__ int foo(void *a, void *b) {} // 错误，入参超过一个
int bar() {} // 正确，在AI CPU设备文件中定义普通函数
__global__ __aicpu__ int test() {
bar(); // OK.
foo(); // Error
}
```

```
// foo.asc
// 在AI CPU的host文件中定义一个AI CPU Kernel函数
// foo函数已在foo.aicpu文件中定义
__global__ __aicpu__ int foo(void *a); // 错误，在host文件中调用AI CPU Kernel函数时未使用extern标识符
extern __global__ __aicpu__ int foo(void * a) {} // 错误，在host文件中定义了AI CPU Kernel函数
extern __global__ __aicpu__ int foo(void *a); // 正确
int test() {
aclrtStream stream;
aclrtCreateStream(&stream);
int a[100];
foo<<<1, nullptr, stream>>>(a, sizeof(a)); // 正确
foo<<<1, nullptr, stream>>>(a); // 错误，入参数量不一致
foo<<<5, nullptr, stream>>>(a, sizeof(a)); // 编译器可以编译并运行，但仅运行foo五次，可能会出现未定义行为
}
```

- .aicpu文件（或者-x aicpu编译）中只能包含AICPU Device代码，包括AICPU Kernel函数以及AICPU普通函数定义，AI CPU普通函数无需添加执行空间标识符。.aicpu文件不支持AICore地址空间标识符，也不支持AICore函数声明定义以及调用。
- AICPU Device暂不支持分核逻辑，因此调用多核无实际意义。
- 尽管AICPU Kernel函数有返回值，但该返回值仅用于Runtime组件报告运行状态，开发者无需编写返回逻辑，也无法使用该返回值。因此，对于用户而言，AICPU Kernel函数等同于void类型，不能作为右值使用。

---

## AI CPU Device调测

##### printf

AI CPU支持通过《Ascend C算子开发接口(https://www.hiascend.com/document/detail/zh/CANNCommunityEdition/920/API/ascendcopapi/docs/zh/api/api_list.md)》的AscendC::printf接口实现Device运行时内容的格式化输出，调试信息可直接打印至Host终端。

调用示例如下：
```
// foo.aicpu
// 简化写法，无意义场景不可运行，仅演示编程编译使用方法
// 使用时需在.aicpu文件中包含aicpu_api.h
#include "aicpu_api.h"
__global__ __aicpu__ int test(void *arg) {
AscendC::printf("fmt string %d\n", 0x123);
return 0;
}
```

编译时需要指定头文件对应路径；通过--cce-aicpu-laicpu_api为Device链接libaicpu_api.a，通过--cce-aicpu-L指定libaicpu_api.a的库路径。编译命令如下：
```
$ bisheng -O2 --cce-aicpu-L${INSTALL_DIR}/lib64/device/lib64 --cce-aicpu-laicpu_api -I${INSTALL_DIR}/include/ascendc/aicpu_api foo.aicpu -c -o foo.aicpu.o
```

${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。以root用户安装为例，安装后文件默认存储路径为：/usr/local/Ascend/cann。

该编译结果与Host调用文件的编译结果链接成可执行文件后，期望运行结果如下：

```
fmt string 0x123
```

##### assert

AI CPU支持算子调试过程中的断言功能。该功能通过在Device函数中调用《Ascend C算子开发接口(https://www.hiascend.com/document/detail/zh/CANNCommunityEdition/920/API/ascendcopapi/docs/zh/api/api_list.md)》的assert实现，如果assert内部条件判断不为真，则在Host屏幕上输出assert条件、触发文件名、行号等信息。assert使用时需要包含头文件aicpu_api.h，且不可包含系统的assert.h，避免宏定义冲突。调用示例如下：
```
// foo.aicpu
// 简化写法，无意义场景不可运行，仅演示编程编译使用方法
// 使用时需在.aicpu文件中包含aicpu_api.h
#include "aicpu_api.h"
__global__ __aicpu__ int test(void *arg) {
int assertFlag = 10;
// 断言条件
assert(assertFlag == 12);
return 0;
}
```

编译时需要指定头文件对应路径；通过--cce-aicpu-laicpu_api为Device链接libaicpu_api.a，通过--cce-aicpu-L指定libaicpu_api.a的库路径。编译命令如下：

```
$bisheng -O2 --cce-aicpu-L${INSTALL_DIR}/lib64/device/lib64 --cce-aicpu-laicpu_api -I${INSTALL_DIR}/include/ascendc/aicpu_api foo.aicpu -c -o foo.aicpu.o
```

${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。以root用户安装为例，安装后文件默认存储路径为：/usr/local/Ascend/cann。

该编译结果与Host调用文件的编译结果链接成可执行文件后，期望运行结果如下：

```
[ASSERT]` assertFlag == 12 ' at ...
```

---

## 编译、链接、库使用方法

##### 代码示例

本章节编译指导均以此组实际可运行样例为示例。使用前需要先配置环境，详见4.2.2 异构编译步骤。

```
// aicpu文件，包含AI CPU Kernel函数代码
// test.aicpu
#include "aicpu_api.h"
struct KernelArgs {
unsigned int a;
unsigned int b;
unsigned int *Device;
};
unsigned int NormalFunc(unsigned int a, unsigned int b) {
return a + b;
}
__global__ __aicpu__ unsigned int KernelAicpu(void* args) {
KernelArgs* cfg = (KernelArgs*)args;
*(cfg->Device) = NormalFunc(cfg->a, cfg->b);
AscendC::printf("Device result %d\n", *(cfg->Device));
return 0;
}
```

```
// 以asc文件为例，通过<<<>>>异构调用AI CPU Kernel函数
// test_main.asc
#include "kernel_operator.h"
#include "acl/acl.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
struct KernelArgs {
unsigned int a;
unsigned int b;
unsigned int *Device;
};
#define SPACESIZE 4096
extern __global__ __aicpu__ unsigned int KernelAicpu(void* args);
int main(int argc, char *argv[]) {
aclInit(nullptr);
aclrtSetDevice(0);
aclrtStream stream;
aclrtCreateStream(&stream);
// 开辟GM空间,并将GM指针当做入参传给aicpu
void* OutputDevice = nullptr;
aclrtMalloc((void **)&OutputDevice, SPACESIZE, ACL_MEM_MALLOC_HUGE_FIRST);
void* InputHost= malloc(SPACESIZE);
memset(InputHost, 0, SPACESIZE);
aclrtMemcpy(OutputDevice, SPACESIZE, InputHost, 4096, ACL_MEMCPY_HOST_TO_DEVICE);
KernelArgs args;
args.Device = (unsigned int*) OutputDevice ;
args.a = 1;
args.b = 2;
// Invoke a kernel
KernelAicpu<<<1, nullptr, stream>>>(&args, sizeof(KernelArgs));
aclrtSynchronizeStream(stream);
uint8_t *OutputHost = nullptr;
aclrtMallocHost((void **)&OutputHost, SPACESIZE );
aclrtMemcpy(OutputHost, SPACESIZE, OutputDevice,
SPACESIZE, ACL_MEMCPY_DEVICE_TO_HOST);
aclrtSynchronizeStream(stream);
printf("Result: 0x%08x\n", *OutputHost);
aclrtFreeHost(OutputHost);
aclrtFree(OutputDevice);
aclrtDestroyStream(stream);
aclrtResetDevice(0);
aclFinalize();
return 0;
}
```

本示例共包含2个文件：- test.aicpu：纯AI CPU Device侧代码，调用AscendC::printf接口演示格式化输出功能。
- test_main.asc：异构代码，通过<<<>>>调用test.aicpu中定义的AI CPU Kernel。

为精简示例，本示例未实现AI Core Kernel的异构调用。

##### AI CPU文件生成动态链接库并使用

编译链接命令如下，${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。

```
# 编译命令：
# 将Device文件编译生成AI CPU二进制，内嵌AI CPU Device代码，编译命令中test_aicpu.o之后为支持AscendC::printf所需选项
$ bisheng -O2 --cce-aicpu-L${INSTALL_DIR}/lib64/device/lib64 --cce-aicpu-sysroot=${INSTALL_DIR}/toolkit/toolchain/hcc/sysroot --cce-aicpu-laicpu_api --cce-aicpu-toolkit-path=${INSTALL_DIR}/toolkit/toolchain/hcc/bin -I${INSTALL_DIR}/include/ascendc/aicpu_api -D__AICPU_DEVICE__ test.aicpu -c -o test_aicpu.o
# 将AI CPU二进制编译链接成动态链接库，libtest_aicpu.so亦为Host侧动态库，内嵌Device代码（与上一步必须分步进行）
$ bisheng -L${INSTALL_DIR}/lib64 -lascendc_runtime --shared test_aicpu.o -o libtest_aicpu.so
# 将Host文件编译成可执行文件，编译中链接动态链接库，libpthread.so、libstdc++.so、libdl.so为所需标准库
# 需注意，编译过程中可通过-L ./找到-labcd指定的libtest_aicpu.so依赖文件，但运行时无法搜索到该依赖文件，需要将文件拷贝到环境变量LD_LIBRARY_PATH的路径当中
$ bisheng --npu-arch=dav-3510 -L ./ -ltest_aicpu -lprofapi -lunified_dlog -lc_sec -lmmpa -lerror_manager -lascend_dump -lpthread -lstdc++ -ldl test_main.asc -o test
```

##### AI CPU文件生成静态链接库并使用

编译链接命令如下，${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。
```
# 编译命令：
# 将Device文件编译生成AI CPU二进制，内嵌AI CPU Device代码，编译命令中test_aicpu.o之后为支持AscendC::printf所需选项
$ bisheng -O2 --cce-aicpu-L${INSTALL_DIR}/lib64/device/lib64 --cce-aicpu-sysroot=${INSTALL_DIR}/toolkit/toolchain/hcc/sysroot --cce-aicpu-laicpu_api --cce-aicpu-toolkit-path=${INSTALL_DIR}/toolkit/toolchain/hcc/bin -I${INSTALL_DIR}/include/ascendc/aicpu_api -D__AICPU_DEVICE__ test.aicpu -c -o test_aicpu.o
# 将AI CPU二进制编译链接成静态链接库，libtest_aicpu.a亦为Host侧静态库，内嵌Device代码（与上一步必须分步进行）
$ ar x ${INSTALL_DIR}/lib64/libascendc_runtime.a
$ ar rcs libtest_aicpu.a test_aicpu.o *.o
# 将Host文件编译成可执行文件，编译中链接静态链接库，libpthread.so、libstdc++.so、libdl.so为所需标准库
$ bisheng --npu-arch=dav-3510 -L ./ -lprofapi -lunified_dlog -lc_sec -lmmpa -lerror_manager -lascend_dump -ltest_aicpu -lpthread -lstdc++ -ldl test_main.asc -o test
```

生成静态链接库时，请注意以下事项：

- AI CPU的Device代码在编译当前文件时已经经过链接，因此多个AI CPU二进制文件下的Device内容不会再链接，需要保证当前AI CPU Device文件里的内容不依赖其他AI CPU Device文件。
- 为了开启profiling和调测等功能，需要在AI CPU算子编译链接时链接部分库：

  - libascendc_runtime.a：Ascend C算子参数等组装库，需要与AI CPU Device文件编译生成二进制进行链接。
  - libruntime.so：Runtime运行库。
  - libprofapi.so：Ascend C算子运行性能数据采集库。
  - libunified_dlog.so：CANN日志收集库。
  - libmmpa.so：CANN系统接口库。
  - libascend_dump.so：CANN维测信息库。
  - libc_sec.so：CANN安全函数库。
  - liberror_manager.so：CANN错误信息管理库。
  - libascendcl.so：acl相关接口库。

##### 用例运行

以上场景运行结果都为：

```
$ ./test
Result: 0x00000003
Device result 3
```

---

## 异构编译概述

昇腾AI处理器采用Host + Device的异构架构：

- Host侧：运行在通用CPU（x86或aarch64）上，负责设备初始化、内存申请与数据搬运、Kernel调度，以及结果回收。Host侧代码通过CANN Runtime API（如aclInit、aclrtMalloc、aclrtMemcpy等）与设备交互。
- Device侧：运行在昇腾AI处理器上，负责实际计算。Device侧代码以Kernel函数形式存在，由Host侧通过<<<>>>语法异步启动。

  - AICore：AI Core设备代码，AI Core是AI处理器的计算核心，提供Cube、Vector计算能力。
  - AICPU：AI CPU设备代码，AI CPU是AArch64架构的处理器，通常作为AI Core的补充，主要承担非矩阵类、逻辑比较复杂的分支密集型计算。

毕昇编译器的核心能力，就是将Host与Device代码识别、编译并链接为可在目标环境运行的二进制产物。

---

## 编译阶段

毕昇编译器的编译阶段如表1所示。

**表1 毕昇编译器各编译阶段**

| 阶段 | 说明 | 输出 |
| --- | --- | --- |
| 预处理 | C/C++预处理，展开算子专用宏。 | .i / .ii |
| 解析/语义分析 | 算子Kernel属性、地址空间限定符、内建函数校验。 | AST |
| LLVM IR生成 | 生成包含HiIPU内建函数的目标相关LLVM IR。 | .ll / .bc |
| 优化 | 算子专用Pass：PTO、VF、自动同步、硬件循环等。 | 优化后IR |
| 代码生成 | HiIPU指令选择与寄存器分配。 | Machine IR |
| 汇编 | 用集成汇编器进行HiIPU汇编发射。 | .s |
| 链接 | 通过cce\-ld（lld）链接，生成HiIPU ELF格式。 | .o / .bin |
| BOLT（可选） | 链接后优化，用于AICore二进制。 | 优化后二进制文件 |

阶段控制选项请参考阶段控制。

---

## 编译模式

毕昇编译器支持多种编译模式，决定哪些代码被编译以及如何组合，如表1所示。

**表1 毕昇编译器编译模式**

| 模式 | 选项 | 说明 |
| --- | --- | --- |
| 仅AICore | \-\-aicore\-only | 仅编译AICore Device代码。 |
| Host + Device | 默认，无特殊标志 | 同时编译Host和Device代码。 |

---

## 地址空间

AI Core具有分层内存系统，不同内存类型对应专用地址空间。

**表1 地址空间说明**

| 限定符 | 地址空间 | 说明 |
| --- | --- | --- |
| \_\_gm\_\_ | cce\_global | 全局内存（GM），大容量、高延迟片外存储。 |
| \_\_cbuf\_\_ | cce\_cube\_buff | Cube缓冲区（CBUF），Cube单元本地缓冲。 |
| \_\_ca\_\_ | cce\_cube\_a | Cube A缓冲区，矩阵A输入缓冲。 |
| \_\_cb\_\_ | cce\_cube\_b | Cube B缓冲区，矩阵B输入缓冲。 |
| \_\_cc\_\_ | cce\_cube\_c | Cube C缓冲区，矩阵结果输出缓冲。 |
| \_\_ubuf\_\_ | cce\_unif\_buff | 统一缓冲区（UBUF），Vector单元本地缓冲。 |
| \_\_fbuf\_\_ | cce\_fixpipe\_buff | Fixpipe缓冲区（FBUF），Fixpipe输出缓冲。 |

---

## 概述

CCEC选项可分为多个类别，如下文所示。其中--cce-前缀为驱动级选项。

---

## 目标与架构

**表1 目标与架构选项**

| 选项 | 类型 | 说明 |
| --- | --- | --- |
| \-\-npu\-arch=<value> | 字符串 | 编译时指定的AI处理器架构，取值为dav\-<arch\-version>，其中<arch\-version>为NPU架构版本号，各产品型号对应的架构版本号请通过表1 AI处理器型号和\_\_NPU\_ARCH\_\_的对应关系进行查询。 |
| \-\-npu\-soc=<value> | 字符串 | 编译时指定的AI处理器型号，npu\-soc和npu\-arch同时配置时，优先启用npu\-arch。 AI处理器的型号请通过如下方式获取： 针对如下产品：在安装AI处理器的服务器执行npu\-smi info命令进行查询，获取Name信息。实际配置值为AscendName，例如Name取值为xxxyy，实际配置值为Ascendxxxyy。 Atlas A2系列产品 Atlas 200I/500 A2推理产品 Atlas推理系列产品 Atlas训练系列产品 针对Atlas A3系列产品，在安装AI处理器的服务器执行npu\-smi info \-t board \-i id \-c chip\_id命令进行查询，获取Chip Name和NPU Name信息，实际配置值为Chip Name\_NPU Name。例如Chip Name取值为Ascendxxx，NPU Name取值为1234，实际配置值为Ascendxxx\_1234。其中： id：设备id，通过npu\-smi info \-l命令查出的NPU ID即为设备id。 chip\_id：芯片id，通过npu\-smi info \-m命令查出的Chip ID即为芯片id。 针对Ascend 950PR&950DT系列产品，在安装AI处理器的服务器执行npu\-smi info \-t board \-i id命令进行查询，获取Chip Name和NPU Name信息，实际配置值为Chip Name\_NPU Name。例如Chip Name取值为Ascendxxx，NPU Name取值为1234，实际配置值为Ascendxxx\_1234。 其中，id为设备id，通过npu\-smi info \-l命令查出的NPU ID即为设备id。 |
| \-\-cce\-aiv | 标志 | 切换到AIV（AI Vector）模式，以支持Kirin的紧耦合cube\-vector结构。 |
| \-\-run\-mode=<value> | 枚举类型 | 控制编译运行模式，取值为cpu、sim。 cpu模式：编译时会将device代码也编译成可在host侧运行的可执行文件，可以利用CPU仿真环境进行算子开发和测试。 sim模式：链接时用户添加仿真模式对应的实现库，实现代码在仿真下运行，可以查看仿真相关日志，方便用户性能调试。 |

---

## 阶段控制

**表1 阶段控制选项**

| 选项 | 类型 | 说明 |
| --- | --- | --- |
| \-E | 标志 | 仅进行预处理。 |
| \-S | 标志 | 仅进行预处理和编译。 |
| \-c | 标志 | 仅进行预处理、编译和汇编。 |
| \-dc | 标志 | 仅运行预处理、编译和汇编，设备代码可重定位。 |
| \-\-aicore\-only | 标志 | 仅编译AICore Device代码。 |
| \-\-cce\-aicore\-lang | 标志 | 将后续输入文件视为CCE语言。 |
| \-\-asc\-aicore\-lang | 标志 | 将后续输入文件视为ASC语言。 |

---

## 优化

**表1 优化选项**

| 选项 | 类型 | 说明 |
| --- | --- | --- |
| \-O | 标志 | 指定标准LLVM优化级别，当前支持\-Os、\-O3、\-O2、\-O1、\-O0。 |
| \-\-cce\-res\-usage | 标志 | 打印资源使用情况。 |
| \-\-cce\-branch\-relaxation=<value> | 布尔型 | 控制是否启用分支松弛功能，取值为true、false。 |

---

## 精度控制

**表1 精度控制选项**

| 选项 | 类型 | 说明 |
| --- | --- | --- |
| \-\-cce\-prec\-div=<value> | 布尔型 | 控制除法运算的精确度，取值为true、false。 true：采用IEEE四舍五入模式。 false：采用快速近似模式。 |
| \-\-cce\-ftz=<value> | 布尔型 | 控制非规格化值是否刷新为0，取值为true、false。 true：将非规格化值刷新为零。 false：保留非规格化值。 |

--cce-prec-div=false、--cce-ftz=true可显著提升性能，但可能降低数值精度。

---

## 同步

**表1 同步选项**

| 选项 | 类型 | 说明 |
| --- | --- | --- |
| \-\-cce\-auto\-sync=<value> | 枚举类型 | 控制是否启用基于内存操作的自动同步，取值为on、off。 |
| \-\-cce\-auto\-sync | 标志 | 启用自动同步，\-\-cce\-auto\-sync=on的别名。 |
| \-\-cce\-auto\-sync\-log=<value> | 字符串 | 将自动同步决策记录到指定文件。 |

---

## SIMD与向量化

**表1 SIMD与向量化选项**

| 选项 | 类型 | 说明 |
| --- | --- | --- |
| \-\-cce\-auto\-set\-ffts=<value> | 布尔型 | 控制是否根据目标自动设置FFTS，取值为true、false。 |

---

## SIMT

**表1 SIMT选项**

| 选项 | 类型 | 说明 |
| --- | --- | --- |
| \-\-enable\-simt，\-cce\-enable\-puresimt | 标志 | 建议使用\-x dpp进行替代。 启用Pure SIMT模式，并链接所需的库文件。需要设置ASCEND\_HOME\_PATH环境变量，按照安装和环境配置进行设置即可。 |
| \-\-cce\-simt\-maxrregcount=<value> | 整数 | 指定SIMT模式下每个kernel线程的最大寄存器数量。 |

---

## 链接器选项

**表1 AICore链接器选项**

| 选项 | 类型 | 说明 |
| --- | --- | --- |
| \-Xaicore | 标志 | 将aicore选项传递给AICore工具链。 |
| \-Xaicore\-start | 标志 | 将aicore\-start选项传递给AICore工具链。 |
| \-Xaicore\-end | 标志 | 将aicore\-end选项传递给AICore工具链。 |

**表2 AICPU链接器选项**

| 选项 | 类型 | 说明 |
| --- | --- | --- |
| \-\-cce\-aicpu\-L <value> | 字符串 | 添加AICPU库搜索路径。 |
| \-\-cce\-aicpu\-l<value> | 字符串 | 将AICPU库与逗号分隔的属性链接，例如“\-\-cce\-aicpu\-lxxx,{shared\|exclusive}”，默认为exclusive。 |
| \-\-cce\-aicpu\-sysroot=<value> | 字符串 | 添加AICPU设备的sysroot路径。 |
| \-\-cce\-aicpu\-toolkit\-path=<value> | 字符串 | 指定AICPU工具包路径（包含交叉编译器）。 |
| \-\-cce\-aicpu\-I <value> | 字符串 | 添加AICPU头文件搜索路径。 |

**表3 其他链接器选项**

| 选项 | 类型 | 说明 |
| --- | --- | --- |
| \-Xhost | 标志 | 将host选项传递给Host工具链。 |
| \-Xhost\-start | 标志 | 将host\-start选项传递给Host工具链。 |
| \-Xhost\-end | 标志 | 将host\-end选项传递给Host工具链。 |

---

## 调试与诊断

**表1 调试与诊断选项**

| 选项 | 类型 | 说明 |
| --- | --- | --- |
| \-lineinfo，\-gline\-tables\-only | 标志 | 只生成用于获取文件名和行号的最低限度调试信息。 |
| \-\-sanitizer，\-\-cce\-enable\-sanitizer | 标志 | 为AICore设备启用CCE内存Sanitizer插桩。 |

---

## 其他选项

**表1 其他选项**

| 选项 | 类型 | 说明 |
| --- | --- | --- |
| \-D <macro>=<value> | 字符串 | 在编译时定义宏macro，value省略时默认为1。 |
| \-x <language> | 字符串 | 将该选项后的输入文件按照特定语法接口进行解析编译，支持cce、asc、aicpu、dpp后缀。不支持ccache编译缓存加速，若需使用ccache，请使用\-\-cce\-aicore\-lang替代选项。 |
| \-\-cce\-clone\-function | 标志 | 启用函数克隆。 |
| \-\-cce\-disable\-asc\-reserved\-ubuf | 标志 | 禁用AscendC预留的UB内存。 |
| \-\-cce\-disable\-vf\-stack\-reserved\-ubuf | 标志 | 禁用VF堆栈预留的UB内存。 |
| \-\-cce\-long\-call=<value> | 布尔型 | 用于开启长跳转功能，解决call/jump距离太远，甚至lld生成的thunk都无法达到的问题，取值为true、false。典型报错为InputSection too large for range extension thunk。 |
| \-\-cce\-auto\-infer\-kernel\-type=<value> | 布尔型 | 控制是否启用自动推导Kernel类型，取值为true、false。 |
| \-lib，\-\-cce\-build\-static\-lib | 标志 | 构建静态库而非可执行文件。 |
