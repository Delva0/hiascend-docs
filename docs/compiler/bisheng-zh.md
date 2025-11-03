# CANN 8.3.RC1 BiSheng Compiler Guide (ZH)

> Version: `CANN 8.3.RC1` | Sections: 5 | Source: CANN 8.3.RC1 BiSheng Compiler Guide (ZH) (CANN 8.3.RC1, official PDF)

## Table of Contents

1. 1 简介
2. 2 快速上手
3. 3 异构编译
4. 4 基本编程指导
5. 5 相关工具说明及风险分析

---

## 1 简介

1 简介

毕昇编译器是一款专为昇腾AI处理器设计的编译器，支持异构编程扩展，可以将用户编写的昇腾算子代码编译成二进制可执行文件和动态库等形式。

毕昇编译器的可执行程序命名为bisheng，支持x86、aarch64等主机系统，并且原生支持设备侧AI Core架构指令集编译。

通过使用毕昇编译器，用户可以更加高效地进行针对昇腾AI处理器的编程和开发工作。

说明

您可以通过本文档了解毕昇编译器的基础知识，如果需要进行Ascend C算子编译，详细内容请参考《Ascend C算子开发指南》。

---

## 2 快速上手

2 快速上手

本节介绍异构编程环境配置与编译器使用的简单用例，方便用户快速验证环境信息， 熟悉毕昇编译器的使用。

毕昇编译器安装和环境配置

毕昇编译器跟随CANN软件包一起发布。安装完CANN包后，毕昇编译器所在目录为： ${INSTALL_DIR}/compiler/ccec_compiler。

${INSTALL_DIR}请替换为CANN软件安装后文件存储路径。若安装的Ascend-cann-toolkit软件包，以root安装举例，则安装后文件存储路径为：/usr/local/Ascend/ascend-toolkit/latest。

编程开始前，需要配置毕昇编译器二进制程序相关环境变量，有配置CANN环境变量和设置PATH环境变量两种方式：

-  方式一：配置CANN环境变量。

CANN软件包提供进程级环境变量设置脚本，供用户在进程中引用，以自动完成环境变量设置。执行命令参考如下，以下示例为root或非root用户默认安装路径， 请以实际安装路径为准。
\# 以root用户安装toolkit包后配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh
\# 以非root用户安装toolkit包后配置环境变量 source ${HOME}/Ascend/ascend-toolkit/set_env.sh

-  方式二：设置PATH环境变量。
\# 获取CANN包中的毕昇编译器安装目录,举例如下： $ export PATH=${INSTALL_DIR}/compiler/ccec_compiler/bin/:$PATH

简单的异构程序编译示例

```
本示例简单演示一个异构程序，启动4个block（核）的kernel函数，每个block写一份
自己的数据，host侧使用Runtime接口进行运行时管理。
// 文件名QuickStartDemo.cce
#include "acl/acl.h"
#include <stdio.h>
#include <stdlib.h>
#ifdef ASCENDC_CPU_DEBUG
#define __aicore__
#else
#define __aicore__ [aicore]
#endif
#define BLOCKS 4
#define CACHELINE_SZ 64
// Define a kernel
__global__ __aicore__ void foo(__gm__ uint8_t *Out, int Stride) {
    Out[block_idx * Stride] = block_idx;
}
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

编译命令如下，编译选项的详细配置说明请参考3.1 编译选项。

```
# CANN软件包中的runtime路径
export RT_INC=${INSTALL_DIR}/runtime/include
export RT_LIB=${INSTALL_DIR}/runtime/lib64
# 功能：Host & Device代码混合编译，生成可执行文件,需链接libascendcl.so 和 libruntime.so
# 编译选项--npu-arch用于指定昇腾AI处理器架构版本号
$bisheng -O2 --npu-arch=dav-2201  -I$RT_INC -L$RT_LIB -lascendcl -lruntime QuickStartDemo.cce  -o
QuickStartDemo
```

运行结果如下：

```
$ ./QuickStartDemo
i0       Expect: 0x0000                         Result: 0x0000
i1       Expect: 0x0001                         Result: 0x0001
i2       Expect: 0x0002                         Result: 0x0002
i3       Expect: 0x0003                         Result: 0x0003
```

Ascend C 算子编译样例

本示例代码基于Ascend C实现了一个Add矢量算子。

```
// 文件名为QuickStartDemoVecAdd.cce
#include "acl/acl.h"
#include <stdio.h>
#include <stdlib.h>
#ifdef ASCENDC_CPU_DEBUG
#define __aicore__
#else
#define __aicore__ [aicore]
#endif
constexpr int32_t TOTAL_LENGTH = 8 * 2048;                            // total length of data
constexpr int32_t USE_CORE_NUM = 8;                                   // num of core used
constexpr int32_t BLOCK_LENGTH = TOTAL_LENGTH / USE_CORE_NUM;         // length computed of each
core
constexpr int32_t TILE_NUM = 8;                                       // split data into 8 tiles for each core
constexpr int32_t BUFFER_NUM = 2;                                     // tensor num for each queue
constexpr int32_t TILE_LENGTH = BLOCK_LENGTH / TILE_NUM / BUFFER_NUM; // seperate to 2 parts, due
to double buffer
// ---------- Device side code ------------------------------
#include "kernel_operator.h"
__global__ __aicore__ void VecAdd(__gm__ float *x, __gm__ float *y, __gm__ float *z) {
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
// 用内核调用符<<<>>>调用核函数完成指定的运算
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

编译命令如下，编译选项的详细配置说明请参考3 异构编译。

```
export RT_INC=${INSTALL_DIR}/runtime/include
export RT_LIB=${INSTALL_DIR}/runtime/lib64
# 功能：Host & Device代码混合编译，生成可执行文件，仅需链接libruntime.so
# 编译选项--npu-arch用于指定昇腾AI处理器架构版本号
$bisheng -O2 --npu-arch=dav-2201  -I$RT_INC -L$RT_LIB -lascendcl -lruntime QuickStartDemoVecAdd.cce  -
o QuickStartDemoVecAdd -I${INSTALL_DIR}/compiler/tikcpp/tikcfw/ -I${INSTALL_DIR}/compiler/tikcpp/
tikcfw/impl -I${INSTALL_DIR}/compiler/tikcpp/tikcfw/interface --std=c++17
```

运行结果如下：

```
$export LD_LIBRARY_PATH=$RT_LIB:$LD_LIBRARY_PATH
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

---

## 3 异构编译

3 异构编译

编译选项

异构编译步骤

3.1 编译选项

常用的编译选项说明如下：

表3-1 常用编译选项列表

| 选项 | 是否必需 | 说明 |
| --- | --- | --- |
| -help | 否 | 查看帮助。 |
| --npu-arch | 是 | 编译时指定的昇腾AI处理器架构，取值为dav-<arch-version>，其中<arch-version>为NPU架构版本号，各产品型号对应的架构版本号请通过表3-3进行查询。 当前只支持--npu-arch=dav-2201。 |

| 选项 | 是否必需 | 说明 |
| --- | --- | --- |
| --npu-soc | 否 | 编译时指定的昇腾AI处理器型号，npu-soc和 npu-arch同时配置时，优先使能npu-arch。 昇腾AI处理器的型号请通过如下方式获取：; • 针对如下产品型号：在安装昇腾AI处理器的服务器执行npu-smi info命令进行查询，获取Name信息。实际配置值为AscendName， 例如Name取值为xxxyy，实际配置值为 Ascendxxxyy。 Atlas A2 训练系列产品/Atlas A2 推理系列产品 Atlas 200I/500 A2 推理产品 Atlas 推理系列产品 Atlas 训练系列产品; • 针对如下产品型号，在安装昇腾AI处理器的服务器执行npu-smi info -t board -i id -c chip_id命令进行查询，获取Chip Name和 NPU Name信息，实际配置值为Chip Name_NPU Name。例如Chip Name取值为 Ascendxxx，NPU Name取值为1234，实际配置值为Ascendxxx_1234。其中： – id：设备id，通过npu-smi info -l命令查出的NPU ID即为设备id。 – chip_id：芯片id，通过npu-smi info -m 命令查出的Chip ID即为芯片id。 Atlas A3 训练系列产品/Atlas A3 推理系列产品 |
| -o <file> | 否 | 指定输出文件的名称和位置。 |
| -O | 否 | 用于指定编译器的优化级别，当前支持-O3，-O2，-O0。 |
| -fPIC | 否 | 告知编译器产生位置无关代码。 |
| -shared，--shared | 否 | 编译生成动态链接库。详见4.5 编译、链接、库使用方法。 |
| -lib，--cce-build-static-lib | 否 | 用于编译生成静态链接库。编译器会将Device侧的代码进行编译链接，生成Device侧二进制文件，随后将该文件作为Host侧编译的输入进行编译，最后链接生成静态链接库。详见4.5 编译、 链接、库使用方法。 |
| --cce-auto-sync | 否 | 开启自动同步。AI Core内部的执行单元是异步并行的，LocalTensor的读写可能存在数据依赖，可以通过该选项进行自动同步，无需用户通过接口手动插入同步。详细内容请参考4.4 支持自动同步。 |
| --cce-auto-sync-log | 否 | “--cce-auto-sync-log=<file>”编译选项可以输出同步插入信息到<flie>文件中。 |
| --std=c++17 | 否 | 用于配置使用的C++标准。当编译Ascend C算子时，需要使用C++17标准，该选项为必选项，使用asc作为文件后缀时，std默认为c++17。 |
| -x | 否 | 将该选项后的输入文件按照特定语法接口进行解析编译，支持cce、asc后缀。不支持ccache编译缓存加速，若需使用ccache，请使用--cce-aicore-lang替代选项。 |
| --cce-aicore-lang | 否 | 将该选项后的输入文件按照cce异构语言模式编译。支持ccache编译缓存加速（不可与-xcce同时使用）。缓存加速效果请参考ccache官网介绍。 |
| -g | 否 | 编译时增加调试信息。 |
| --sanitizer，--cce-enable-sanitizer | 否 | 编译时增加代码正确性校验信息。使用sanitizer 选项时，需要同步添加-g选项。 |

表3-2 待废弃编译选项列表

| 选项 | 是否必需 | 说明 |
| --- | --- | --- |
| --cce-soc-version | 否 | 该选项将在后续的版本中废弃，请不要使用该编译选项，使用--npu-arch或者--npu-soc替换。 昇腾AI处理器的型号，配置后生成对应AI处理器型号的二进制。 如果无法确定具体的AI处理器型号，则在安装AI 处理器的服务器执行npu-smi info命令进行查询，在查询到的“Name”前增加Ascend信息， 例如“Name”对应取值为xxxyy，应配置为 --cce-soc-version=Ascendxxxyy。 |
| --cce-soc-core-type | 否 | 该选项将在后续的版本中废弃，请不要使用该编译选项，使用--npu-arch或者--npu-soc替换。 生成对应核的二进制，参数取值为VecCore、 CubeCore、AICore。; • VecCore：编写的代码，仅包含Vector侧代码；; • CubeCore：编写的代码，仅包含Cube侧代码；; • AICore：编写的代码，同时包含Vector和 Cube侧代码。 |

表3-3 产品型号和__NPU_ARCH__的对应关系

| 产品型号 | __NPU_ARCH__ |
| --- | --- |
| Atlas A3 训练系列产品/Atlas A3 推理系列产品 | 2201 |
| Atlas A2 训练系列产品/Atlas A2 推理系列产品 | 2201 |
| Atlas 200I/500 A2 推理产品 | 3002 |
| Atlas 推理系列产品 | 2002 |
| Atlas 训练系列产品 | 1001 |

3.2 异构编译步骤

毕昇编译器支持异构编译，当需要编写包含异构程序时，可按如下步骤进行：

步骤1 从CANN发布包中获取毕昇编译器程序(bisheng)的路径，并设置环境变量。$

{INSTALL_DIR}请替换为CANN软件安装后文件存储路径。若安装的Ascend-cann-toolkit软件包，以root安装举例，则安装后文件存储路径为：/usr/local/Ascend/ascend-toolkit/latest。

```
# 设置编译器环境变量，如：
$export PATH=${INSTALL_DIR}/compiler/ccec_compiler/bin:$PATH
```

步骤2 代码开发。编写异构程序的基本流程如下：

1. include必需的Runtime（运行时管理）头文件。

2. 通过Runtime API创建device和stream。

3. 申请设备内存，按需将输入数据拷贝至设备内存。

4. 编写设备kernel函数。

5. 通过<<<>>>内核调用符运行设备kernel函数。

6. 按需将输出数据拷贝至主机内存，并释放设备内存。

步骤3 获取runtime的动态链接库以及头文件的位置。在本示例中，编译依赖和所在位置如

下：

| 编译依赖 | 位置 | 以下简称 |
| --- | --- | --- |
| runtime动态链接库 | ${INSTALL_DIR}/lib64/ | $RT_LIB |
| runtime头文件 | ${INSTALL_DIR}/include | $RT_INC |

步骤4 编写并执行编译命令，一步编译生成可执行文件。下文场景示例为开发环境和运行环

境一致的情况。

```
// 简化写法，无意义场景不可运行，仅演示编译使用方法
#ifdef ASCENDC_CPU_DEBUG
#define __aicore__
#else
#define __aicore__ [aicore]
#endif
__global__ __aicore__ void foo(__gm__ int* buf)
{
    *buf = 1;
}
int main(int argc, char* argv[])
{
  int a[100];
  // nullptr - No L2 usage here
  foo<<<5, nullptr, nullptr>>>(a);
return 0;
}
```

编译命令如下：

```
# 功能：Host & Device代码混合编译，生成可执行文件 axpy
# 编译命令：
$bisheng --npu-arch=dav-2201 -O2 axpy.cce -o axpy -I$RT_INC -L$RT_LIB
```

步骤5 运行可执行文件。

```
# 运行：
 $export LD_LIBRARY_PATH=$RT_LIB:$LD_LIBRARY_PATH
 $./axpy
```

----结束

---

## 4 基本编程指导

4 基本编程指导

预定义宏和内建变量

函数执行空间限定符

支持C++高级特性

支持自动同步

编译、链接、库使用方法

4.1 预定义宏和内建变量

预定义宏

毕昇编译器同其他语言的编译器一样，会有一些预定义宏方便开发者编写程序。

| 预定义宏 | 默认值 | 含义 |
| --- | --- | --- |
| __CCE_IS_AICORE__ | 1 | 设备侧为1，可用于区分 device侧代码还是host侧代码 |

内建变量

以下变量为毕昇编译器内建变量，开发者程序中定义的变量名不能和内建变量名相同；同时内建变量通常提供给框架使用，开发者不直接感知，如需获取核id或者核数需要使用对应的Ascend C API获取。

表4-1 内建变量列表

| 内建变量 | 含义 |
| --- | --- |
| block_idx | 当前核id，核内逻辑值。开发者不直接感知。编程时使用的核id需要使用 GetBlockIdx接口获取。 |
| block_num | 使用核数，核内逻辑值，开发者不直接感知。编程时使用的核数需要使用 GetBlockNum接口获取。 |

4.2 函数执行空间限定符

函数执行空间限定符（Function Execution Space Qualifier）指示函数是在host侧执行还是在device侧执行，以及它是否可从host侧或device侧调用。

- __global__

__global__执行空间限定符声明一个kernel函数。kernel函数有如下性质：在 device上执行；只能被host侧函数调用；__global__只是表示这是device侧函数的入口，并不表示具体的设备类型，具体的设备类型由[aicore]标记。具有如下使用约束：

– 一个__global__函数必须返回void类型，并且不能是class的成员函数。

– 主机侧调用__global__函数必须使用<<<>>>异构调用语法。

–__global__的调用是异步的，意味着函数返回，并不表示kernel函数在device 侧已经执行完成，如果需要同步，需要使用Runtime同步接口显式同步，如 aclrtSynchronizeStream接口。

-  [aicore]

aicore执行空间限定符声明一个函数，它具有如下属性：

– 在device侧执行

– 只能被__global__函数，或者其他aicore函数调用

– 该限定符与Ascend C中限定符 __aicore__ 含义一致。适用于开发自定义算子，但未使用Ascend C头文件场景。

```
// Only callable from device functions with same kind
// of execution space
[aicore] void bar() {}
// Define a kernel function execute on AICore device
__global__ [aicore] void foo() {
  bar(); // OK.
}
```

4.3 支持C++高级特性

下文对设备侧支持的C++高级特性（template模板和constexpr表达式）进行介绍。

template 模板

template模板特性分为函数模板和类模板两种。

-  函数模板

将模板特性作用在函数上，主要分为无类型模板参数、类型模板参数和变长模板参数，对于无类型和类型模板参数，又有有无默认值的区分。

– 无类型模板参数

```
template<bool flag1, bool flag2 = true>
uint32_t inline __aicore__ func() {
    return flag1 ? 10 : (flag2 ? 20 : 30);
}
void inline __aicore__ foo(__gm__ uint32_t * out) {
    *out = func();                // 错误：第一个模板参数没有默认实参
    *out = func<true>();          // OK， flag1 == true， flag2 == true，值为10
    *out = func<false, false>();  // OK， flag1 == false， flag2 == false，值为30
}
–
类型模板参数
template<typename T1, typename T2 = uint8_t>
T1 inline __aicore__ func(T2 right) {
    return 10 + right;
}
void inline __aicore__ foo(__gm__ uint32_t * out) {
    *out = func(10);                     // 错误：第一个模板参数没有默认实参
    *out = func<uint32_t>(10);           // OK，T1：uint32_t， T2：uint8_t
    *out = func<uint32_t, uint16_t>(10); // OK，T1：uint32_t， T2：uint16_t
}
–
变长模板参数
uint32_t inline __aicore__ func() {
    return 10;
}
template<typename T, typename ...Ts>
uint32_t inline __aicore__ func(T first, Ts... last) {
    return first + func(last...);
}
void inline __aicore__ foo(__gm__ uint32_t * out) {
    *out = func((int)10, (short)20, (long)30);   // OK，参数列表分别为int，short，long， 值为70
}
```

-  类模板

将模板特性作用在类上，主要分为无类型模板参数、类型模板参数和变长模板参数，针对于无类型和类型模板参数，又有有无默认值的区分。

```
–
无类型模板参数
template<bool flag1, bool flag2 = true>
class A {
public:
    uint8_t inline __aicore__ func() {
        return flag1 ? 10 : (flag2 ? 20 : 30);
    }
};
void inline __aicore__ foo(__gm__ uint8_t * out) {
    A a1;                      // 错误：第一个模板参数没有默认实参
    A<true> a2;                // OK， flag1 == true， flag2 == true
    A<false, false> a3;        // OK， flag1 == false，flag2 == false
    *out = a2.func();          // 值为10
    *(out + 1) = a3.func();    // 值为30
}
–
类型模板参数
template<typename T1, typename T2 = uint8_t>
class A {
public:
    T1 inline __aicore__ func(T2 right) {
        return 10 + right;
    }
};
void inline __aicore__ foo(__gm__ uint8_t * out) {
    A a1;                         // 错误：第一个模板参数没有默认实参
    A<uint32_t> a2;               // OK， T1：uint32_t， T2：uint8_t
    A<uint32_t, uint16_t> a3;     // OK， T1：uint32_t， T2：uint16_t
    *out = a2.func(20);
    *(out+1) = a3.func(20);
}
```

– 变长模板参数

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
    A<int, long, short> a;              // OK， func_entry参数列表为3个
    *out = a.func_entry(200, 300);      // 错误：参数不匹配
    *out = a.func_entry(200, 300, 400); // 值为1000
    *out = a.func_entry(200, 300, 400, 500); // 错误：参数不匹配
}
```

constexpr 表达式

constexpr表达式是指值不会改变并且在编译过程就能得到计算结果的表达式。声明为 constexpr的变量一定是一个const变量，而且必须用常量表达式初始化。

```
constexpr int mf = 20;  //20是常量表达式
constexpr int limit = mf + 1; // mf + 1是常量表达式
constexpr int sz = size(); //之后当size是一个constexpr函数时才是一条正确的声明语句
```

在if条件语句中，条件的值必须是按语境可以转换到bool类型的常量表达式，有如下表达和约束：

```
●
修饰表达式
template<typename T>
auto inline __aicore__ get_value(T t)
{
    if constexpr (std::is_pointer_v<T>)
        return *t; // 对 T = int* 推导返回类型为 int
    else
        return t;  // 对 T = int 推导返回类型为 int
}
void inline __aicore__  f(__gm__ int* Out)
{
    if constexpr (sizeof(int) == 3)
        *Out = 1;      // 该代码编译期被舍去
    else
        *Out = 2;}
●
修饰bool值
void inline __aicore__  f(__gm__ int* Out)
{
    if constexpr (true)
        *Out = 1;
    else
        *Out = 2;      // 该代码编译期被舍去
}
●
类中实现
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
    if constexpr (t1.c > 0) // t1 是编译期常量，可以正常编译
           res = 100;
    else res = 200;
ConstClass t2;
    if constexpr (t2.c > 0) // t2 不是编译期常量，编译失败
           res = 100;
    else res = 200;
return res;
}
```

-  舍去分支语法检查

被舍去的语句同样会经过完整的代码检查，语法错误的代码并不会因为被舍弃而被忽略。

```
void inline __aicore__  f()
{
    if constexpr (false) // 该段代码不会被编译
    {
       int i = 0;
       int *p = i;   // 语法错误，导致编译失败
    }
}
```

4.4 支持自动同步

使用Ascend C编写算子时，通过设置毕昇编译器自动同步编译选项 “--cce-auto-sync”（kernel直调算子工程和自定义算子开发工程已默认开启，无需开发者设置）， 能够自动插入如下AI Core内部执行单元间的同步指令：

-  MTE2与Scalar之间

-  MTE3与Scalar之间

-  Vector与Scalar之间

-  Vector与Vector之间

Ascend C编程框架和编译器为开发者提供以下自动同步功能，详细内容请参考 《Ascend C算子开发指南》。

-  单流水同步：PIPE_V由编译器自动完成同步插入, PIPE_MTE2/PIPE_MTE3在搬运地址有重叠的情况下需要开发者插入同步。

-  多流水同步：PIPE_V、PIPE_MTE2、PIPE_MTE3、PIPE_S之间的多流水同步，都是双向的，如下图所示，黄色线条表示的同步由编译器自动完成同步插入，剩余的同步由Ascend C框架完成。

自动同步使用约束

使用自动同步功能需要满足以下约束：核函数中调用的所有函数需要为inline函数；规范使用Ascend C编程模型。

-  核函数中调用的所有函数需要为inline函数

```
下面的样例中，非inline函数不支持自动同步功能。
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
    LocalTensor<int32_t> dstLocal = outQueueDst.AllocTensor<int32_t>()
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
上述样例需要改写为如下形式才可以支持自动同步。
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
    LocalTensor<int32_t> dstLocal = outQueueDst.AllocTensor<int32_t>()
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

-  规范使用Ascend C编程模型

下面的样例中，没有使用Ascend C编程模型（EnQue()、DeQue()、 AllocTensor()、FreeTensor()接口），不支持自动同步。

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
// 合理按照编程范式写法使用EnQue()、DeQue()、AllocTensor()以及FreeTensor()等内存管理与同步控制
API接口
...
__aicore__ inline void CopyIn()
{
    LocalTensor<int32_t> srcLocal = inQueueSrc.AllocTensor<int32_t>();
    DataCopy(srcLocal, srcGlobal, 512);
    inQueueSrc.EnQue(srcLocal);
}
__aicore__ inline void Compute()
{
    LocalTensor<int32_t> srcLocal = inQueueSrc.DeQue<int32_t>();
    LocalTensor<int32_t> dstLocal = outQueueDst.AllocTensor<int32_t>()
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

自动同步debug 日志功能

毕昇编译器提供“--cce-auto-sync-log=<file>”编译选项可以输出同步插入信息到 <file>文件中，帮助开发者显式地识别编译器在算子文件中插入的同步指令信息。需 debug模式（添加-g编译选项）编译算子，用于获取算子代码文件行号。

-  直接使用毕昇编译器的场景，可以直接在编译命令中添加该编译选项

-  使用Ascend C kernel直调算子工程，可以通过ascendc_compile_options添加该编译选项

-  使用Ascend C自定义算子开发工程，可以通过add_ops_compile_options添加该编译选项

如下的代码文件sync_log_test.h：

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

4.5 编译、链接、库使用方法

代码示例

实际可运行用例，本章节编译指导均以此组用例代码为示例。使用前需要先配置环境，详见3.2 异构编译步骤。

```
// 一个Device侧文件，包含Kernel函数代码
// test.cce
__global__ [aicore] void foo(__gm__ uint8_t *Out, int Stride) {
  Out[block_idx * Stride] = block_idx;
}
// 一个Host侧文件，通过<<<>>>异构调用Kernel代码
// test_main.cce
#include "acl/acl.h"
#include <stdio.h>
#include <stdlib.h>
#define BLOCKS 4
#define CACHELINE_SZ 64
extern void __global__ [aicore] foo(__gm__ uint8_t *Out, int Stride);
int main(int argc, char *argv[]) {
  aclInit(nullptr);
  aclrtSetDevice(0);
  aclrtStream stream;
  aclrtCreateStream(&stream);
uint8_t ExpectedValue[] = {0, 1, 2, 3};
  uint8_t *OutputValue = nullptr;
  aclrtMalloc((void **)&OutputValue, BLOCKS, ACL_MEM_MALLOC_NORMAL_ONLY);
uint8_t InitValue[BLOCKS] = {0};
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

说明

本示例一共2个文件，其中，test.cce是纯Device侧代码，test_main.cce是Host异构代码。这是一组比较典型，且能覆盖大部分场景的例子。为了不影响篇幅，本示例未使用单独头文件，使用头文件的场景跟其他类C语言相同。

此用例的开发环境和运行环境相同，即本地构建和运行。

生成动态链接库并使用

```
一步直接将Device文件编译链接成动态链接库后，使用bisheng链接该动态库并把Host
文件编译成可执行文件。
# 编译命令：
# 将device文件编译链接成动态链接库，libabcd.so亦为host侧动态库，内嵌device代码
$bisheng -O2 -fPIC --npu-arch=dav-2201 test.cce --shared -o libabcd.so
# 将host文件编译成可执行文件，编译中链接动态链接库
$bisheng test_main.cce -I$RT_INC -L$RT_LIB -lascendcl -L ./ -labcd -lruntime -o test
```

生成静态链接库并使用

```
将Device文件编译成静态链接库后，使用bisheng链接该静态库并把Host文件编译成可
执行文件。
# 编译命令：
# 将device文件编译链接成libstaticabcd.a静态链接库
$bisheng -O2 -fPIC --npu-arch=dav-2201 -I$RT_INC test.cce --cce-build-static-lib  -o libstaticabcd.a
# 将host文件编译成可执行文件，编译中链接静态链接库
$bisheng test_main.cce -I$RT_INC -L$RT_LIB -L ./ -lstaticabcd  -lruntime -lascendcl -lstdc++ -o test
```

说明

使用--cce-build-static-lib可以直接将多文件编译并打包成Host侧静态库，内嵌已链接的Device 代码。请特别注意，因为这个编译模式下的Device代码已经经过链接，不适合再与其他内嵌可重定位device obj的目标文件链接。

用例运行

以上场景运行结果都为：

```
$./test
i0     Expect: 0x0000                Result: 0x0000
i1     Expect: 0x0001                Result: 0x0001
i2     Expect: 0x0002                Result: 0x0002
i3     Expect: 0x0003                Result: 0x0003
```

---

## 5 相关工具说明及风险分析

5 相关工具说明及风险分析

毕昇编译器包含的主要二进制工具如下所示：

表5-1 毕昇编译器说明

| 工具名称 | 存储相对路径 | 功能说明及使用场景 | 风险分析 | 保留原因 |
| --- | --- | --- | --- | --- |
| bisheng | ccec_comp iler/bin/bisheng | 毕昇编译器。 编译算子源码生成对应二进制。 | 用户只能使用此工具编译源码生成可执行的二进制文件，无法获取其他运行态信息，实际风险小。 | 属于编译器配套基础二进制工具集。 |
| llvm-objdu mp | ccec_comp iler/bin/llvm-objdump | 调试工具，可打印算子函数名和地址偏移，用于辅助定位问题。 使用AI Core Error分析工具解析AI Core错误信息时会自动使用此工具，定位算子出错时函数位置信息，不建议用户单独调用。 | 用户定位算子出错位置信息时不会打印汇编信息，仅打印符号表和偏移量，无法获取其他运行态信息，实际风险小。 |  |
| lld | ccec_comp iler/bin/lld | 单架构算子链接器。 编译算子过程中会自动使用此工具链接算子组成完整的可执行程序， 不建议用户单独调用。 | 恶意攻击者只能改变自身权限下的库文件链接顺序，当然攻击者也可以通过操作系统的其他的工具实现该攻击。 工具自身实际风险小。 |  |
| llvm-ar | ccec_comp iler/bin/llvm-ar | 打包归档二进制文件。 算子静态库打包时使用，不建议用户单独使用。 | 用户只能使用此工具将目标文件打包成库文件，无法获取其他运行态信息，实际风险小。 |  |
| cce-ld | ccec_comp iler/bin/cce-ld | 算子异构链接器。 Runtime的HLT（HIGH LEVEL TEST）会使用此工具，不建议用户单独使用。 | 用户只能使用此工具链接中间文件生成可执行程序，无法获取其他运行态信息，工具实际风险小。 |  |
| llvm-objcop y | ccec_comp iler/bin/llvm-objcopy | 复制和改变目标文件的工具。主要作用为将目标文件转换为二进制文件。 | 用户只能使用此工具转换二进制文件格式，无法获取其他运行态信息，实际风险小。 |  |
| llvm-strip | ccec_comp iler/bin/llvm-strip | 去掉目标文件中的调试信息。 剥离调试信息，去除部分段内容时使用。 | 用户只能使用此工具去除调试信息，无法获取其他运行态信息，实际风险小。 |  |
| bishen g-tune | ccec_comp iler/bin/bisheng-tune | 调试工具，用于统计覆盖率。 MindStudio会使用此工具，不建议用户单独使用。 | 用户只能使用此工具获得覆盖率等数据，无法获得其他运行态信息， 风险小。 |  |
