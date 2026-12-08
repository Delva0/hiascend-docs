# CANN 9.3.0-beta.2 Software Installation Guide (ZH)

> Version: `CANN 9.3.0-beta.2` | Sections: 19 | Source: Huawei CANN 9.3.0-beta.2 Software Installation Guide (Official PDF)

## Table of Contents

1. 1 准备软件包
2. 2 安装CANN（离线安装合一包）
3. 3 安装NPU驱动和固件（离线安装）
4. 4 安装CANN（离线安装）
5. 5 安装NPU驱动（Yum在线安装）
6. 6 安装CANN（Yum在线安装）
7. 7 安装NPU驱动（Apt-get在线安装）
8. 8 安装CANN（Apt-get在线安装）
9. 9 安装CANN（Conda在线安装）
10. 10 安装CANN（Pip在线安装）
11. 11 安装CANN（容器镜像安装）
12. 12 安装后配置
13. 13 升级
14. 14 卸载
15. 15 高性能配置
16. 16 安全加固
17. 17 附录A：参考信息
18. 18 附录B：常用操作
19. 19 附录C：安装故障处理

---

## 1 准备软件包

1 准备软件包

软件包下载

当前CANN软件支持离线安装和在线安装（Conda、Yum、Apt-get和Pip等）方式，不同的安装类型获取软件包的方式不同，请参考本节内容进行获取。

下载下表所示软件即表示您同意《CANN软件用户许可协议2.0》的条款和条件。

表1-1 合一包软件清单

| 软件类型 | 软件包说明 | 软件包名称 | 获取方式 |
| --- | --- | --- | --- |
| 驱动&Toolkit合一包 | 由昇腾NPU驱动和 Toolkit组成，支持一键式全量安装或通过指定参数独立安装。 | Ascend-cann_<version>_linux-<arch>.run | 通过wget 一键式获取，详见安装步骤。 |
| ops | CANN算子包集成一系列库文件，包括算子基础框架、算子库（包含 math、nn、cv、 transformer和ras）、 TBE算子、HCCL集合通信库、HIXL单边通信库和DVPP库，具体文件包括单算子API执行（如 aclnn类API）动态库/静态库文件、算子源码以及kernel二进制文件，优化高性能计算场景下的整体运行能力。 安装ops前，需已安装兼容版本的Toolkit软件包，请选择运行设备对应的ops软件包。 | Ascend-cann-<chip_type>-ops_<version>_linux-<arch>.run | • 通过 wget方式一键下载， 详见安装步骤; • 单击获取链接，确认产品和版本信息后获取， 并上传至安装环境的任意目录 |
| NNAL （Ascend Neural Network Acceleration Library） | CANN神经网络加速库，包含ATB（Ascend Transformer Boost）加速库和SiP （AscendSiPBoost）信号处理加速库。; • ATB加速库：面向大模型领域，可以提升大模型训练和推理性能。; • SiP加速库：面向AI模型场景（Python）、 TorchNPU和信号处理场景（C++），提供一系列信号处理领域相关的高性能算子。 安装时需已安装同一版本的Toolkit软件包。 | Ascend-cann-nnal_<version>_linux-<arch>.run |  |

表1-2 独立软件包清单

| 软件类型 | 软件包说明 | 软件包名称 | 获取链接 |
| --- | --- | --- | --- |
| 昇腾NPU驱动 | 部署在昇腾AI处理器， 用于管理和查询昇腾AI 处理器，同时为上层 CANN软件提供处理器控制、资源分配等接口。 | Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run | 单击获取链接，确认产品和版本信息后获取， 并上传至安装环境的任意目录如“/home” 包管理器在线安装时，支持在线一键下载和安装，无需获取软件包 |
| 昇腾NPU固件 | 固件包含昇腾AI处理器自带的OS 、电源器件和功耗管理器件控制软件，分别用于后续加载到AI处理器的模型计算、处理器启动控制和功耗控制。 | Ascend-hdk-<chip_type>-npu-firmware_<version>.run | 单击获取链接，确认产品和版本信息后获取， 并上传至安装环境的任意目录如“/home” |
| Toolkit | CANN开发套件包，主要用于训练和推理业务、模型转换、算子/应用/模型的开发和编译。 CANN部署时，必须同时部署Toolkit和ops软件包。 | Ascend-cann-toolkit_<version>_linux-<arch>.run | 离线安装支持两种方式获取软件包：; • 通过 wget方式一键下载， 详见安装步骤; • 单击获取链接，确认产品和版本信息后获取， 并上传至安装环境的任意目录如 “/home ” 包管理器在线安装时，支持在线一键下载和安装，无需获取软件包容器镜像已包含 CANN软件包，无需单独获取。 |
| ops | CANN算子包集成一系列库文件，包括算子基础框架、算子库（包含 math、nn、cv、 transformer和ras）、 TBE算子、HCCL集合通信库、HIXL单边通信库和 DVPP库，具体文件包括单算子API执行（如 aclnn类API）动态库/静态库文件、算子源码以及kernel二进制文件，优化高性能计算场景下的整体运行能力。 安装ops前，需已安装兼容版本的Toolkit软件包，请选择运行设备对应的ops软件包。 | Ascend-cann-<chip_type>-ops_<version>_linux-<arch>.run |  |
| NNAL （Ascend Neural Network Acceleration Library） | CANN神经网络加速库，包含ATB（Ascend Transformer Boost）加速库和SiP （AscendSiPBoost）信号处理加速库。; • ATB加速库：面向大模型领域，可以提升大模型训练和推理性能。; • SiP加速库：面向AI模型场景（Python）、 TorchNPU和信号处理场景（C++），提供一系列信号处理领域相关的高性能算子。 安装时需已安装同一版本的Toolkit软件包。 | Ascend-cann-nnal_<version>_linux-<arch>.run |  |

表1-3 pip 方式软件包清单

| 软件类型 | 软件包说明 | 软件包名称 | 获取方式 |
| --- | --- | --- | --- |
| 昇腾NPU驱动 | 部署在昇腾AI处理器， 用于管理查询昇腾AI处理器，同时为上层CANN 软件提供处理器控制、 资源分配等接口。 | Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run | 单击获取链接，确认产品和版本信息后获取， 并上传至安装环境的任意目录 |
| 昇腾NPU固件 | 固件包含昇腾AI处理器自带的OS 、电源器件和功耗管理器件控制软件，分别用于后续加载到AI处理器的模型计算、处理器启动控制和功耗控制。 | Ascend-hdk-<chip_type>-npu-firmware_<version>.run |  |

| 软件类型 | 软件包说明 | 软件包名称 | 获取方式 |
| --- | --- | --- | --- |
| Toolkit | Pip方式安装的CANN Toolkit开发套件包，主要用于框架侧运行训练和推理业务。若需要开发调试场景下（算子/应用/模型的开发和编译等）的Toolkit包，请选择其他安装方式。 CANN部署时，必须同时部署Toolkit和ops软件包。 | Ascend-cann-toolkit_<version>_linux-<arch>.run | Pip在线安装时，支持在线一键下载和安装，无需获取软件包 |
| ops | CANN算子包集成一系列库文件，包括算子基础框架、算子库（包含 math、nn、cv、 transformer和ras）、 TBE算子、HCCL集合通信库、HIXL单边通信库和 DVPP库，具体文件包括单算子API执行（如 aclnn类API）动态库/静态库文件、算子源码以及kernel二进制文件，优化高性能计算场景下的整体运行能力。 安装ops前，需已安装兼容版本的Toolkit软件包，请选择运行设备对应的ops软件包。 | Ascend-cann-<chip_type>-ops_<version>_linux-<arch>.run |  |

说明

-  <chip_type>表示AI处理器类型。

-  <version>表示软件版本号。

-  <arch>表示CPU架构。

-  昇腾AI处理器出厂时已预装昇腾NPU固件，请参考“查询驱动固件版本”查看已安装的版本是否满足兼容性要求；若已满足则可以跳过安装固件；若不满足，请将“安装方式”修改为 “离线安装（驱动&Toolkit独立包）”获取对应的软件包及安装说明。

---

## 2 安装CANN（离线安装合一包）

2 安装CANN（离线安装合一包）

物理机和容器部署场景，只需要在物理机安装NPU驱动。

虚拟机部署场景，请参考本章节在物理机和虚拟机安装NPU驱动。

准备用户

本节指导用户创建安装和运行用户，若用户已存在，请跳过本节内容。

表2-1 用户类型

| 安装用户 | 运行用户 |
| --- | --- |
| root | • 由于安装驱动时，运行用户和用户组默认指定为 HwHiAiUser，需在安装软件包前自行创建 HwHiAiUser的运行用户和用户组。; • 若创建的用户和用户组是非HwHiAiUser（含 root），安装驱动和固件时必须指定运行用户。 |

本文档中的示例步骤使用的用户如下：

-  以root用户安装（非root用户安装合一包时，仅安装Toolkit包）。

-  以非root用户HwHiAiUser（驱动固件的默认运行用户）为运行用户。

```
执行如下示例命令，创建HwHiAiUser用户和用户组：
groupadd HwHiAiUser
useradd -g HwHiAiUser -d /home/HwHiAiUser -m HwHiAiUser -s /bin/bash
```

默认用户HwHiAiUser的用途和配置要求，请以《Atlas 系列硬件产品 账户清单》为准，若想创建其他非root用户，请用户自行创建。

安装依赖

合一包中含NPU驱动和Toolkit，需先安装驱动编译所需依赖。

请根据不同类型的操作系统，选择对应的命令安装所需依赖。

步骤1 执行如下命令检查源是否可用。

Debian、Ubuntu、veLinux： apt-get update

如果命令执行报错或者等待时间过长，则检查网络是否连接或修改“/etc/apt/sources.list”文件为可用源（以配置华为镜像源为例，可参考华为开源镜像站中镜像源对应的配置方法操作）。

openEuler、CentOS、Kylin、BC-Linux、UOS、AntOS、CTyunOS、CULinux、 Tlinux、MTOS、vesselOS、Euler： yum makecache

如果命令执行报错或者等待时间过长，则检查网络是否连接或修改“/etc/yum.repos.d/xxxx.repo”文件为可用源（以配置华为镜像源为例，可参考华为开源镜像站中镜像源对应的配置方法操作）。

步骤2 执行命令安装所需依赖

Debian、Ubuntu、veLinux： apt-get install -y make dkms gcc linux-headers-$(uname -r) python3 python3-pip

openEuler、CentOS、Kylin、BC-Linux、UOS、AntOS、CTyunOS、CULinux、 Tlinux、MTOS、vesselOS、Euler： yum install -y make dkms gcc kernel-headers-$(uname -r) kernel-devel-$(uname -r) python3 python3-pip

如果出现报错或者依赖不存在，请参见18.2 安装驱动源码编译所需依赖解决。若 Python安装失败、版本不满足或未包含动态库libpython3.x.so，请参考18.9 编译安装 Python操作。

----结束

安装驱动&Toolkit 合一包

驱动&Toolkit合一包支持一键式全量安装，或通过--whitelist参数指定安装。

须知

- 安装前请确保安装目录可用空间大于10GB，如不满足请清理空间或更换安装目录。

- 必须同时安装Toolkit和ops。

| 架构 | 安装命令 |
| --- | --- |
| aarc h | wget https://ascend-cann-open.obs.cn-north-4.myhuaweicloud.com/CANN/CANN%209.3.0-beta.2/Ascend-cann_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann_9.3.0-beta.2_linux-aarch64.run --install |
| x86_64 | wget https://ascend-cann-open.obs.cn-north-4.myhuaweicloud.com/CANN/CANN%209.3.0-beta.2/Ascend-cann_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann_9.3.0-beta.2_linux-x86_64.run --install |

安装命令支持--install-path=<path>等参数，具体使用方式请参见参数说明。如果用户未指定安装路径，则软件会安装到默认路径下，默认安装路径如下。root用户： “/usr/local/Ascend”，非root用户：“${HOME}/Ascend”，${HOME}为当前用户目录。

安装完成后请配置环境变量，当前以root用户安装后的默认路径为例，请用户根据 set_env.sh的实际路径执行如下命令。 source /usr/local/Ascend/cann/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

安装ops 算子包

CANN算子包集成一系列库文件，包括算子基础框架、算子库（包含math、nn、cv、 transformer和ras）、TBE算子、HCCL集合通信库、HIXL单边通信库和 DVPP库，具体文件包括单算子API执行（如aclnn类API）动态库/静态库文件、算子源码以及kernel 二进制文件，优化高性能计算场景下的整体运行能力。

安装ops算子包前，需已安装兼容版本的Toolkit软件包，并安装在同一路径下，请选择运行设备对应的ops软件包。多个芯片的ops算子包暂不支持安装在同一路径下，用户可以在不同路径下分别安装Toolkit和不同芯片的ops，以满足多芯片环境下的开发和部署需求。

安装命令支持--install-path=<path>等参数，具体使用方式请参见参数说明。

表2-2 安装ops 算子包

| 产品类型 | 架构 | 安装命令 |
| --- | --- | --- |
| Ascend 950PR&950 DT系列产品 | aar ch | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-950-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-950-ops_9.3.0-beta.2_linux-aarch64.run --install |
|  | x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-950-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-950-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas A3系列产品 | aar ch | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-A3-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-A3-ops_9.3.0-beta.2_linux-aarch64.run --install |
|  | x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-A3-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-A3-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas A2系列产品 | aar ch | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-910b-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-910b-ops_9.3.0-beta.2_linux-aarch64.run --install |
|  | x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-910b-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-910b-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas训练系列产品 | aar ch | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-910-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-910-ops_9.3.0-beta.2_linux-aarch64.run --install |
|  | x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-910-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-910-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas推理系列产品 | aar ch x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-310p-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-310p-ops_9.3.0-beta.2_linux-aarch64.run --install wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-310p-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-310p-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas 200I/500 A2 推理产品 | aar ch x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-310b-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-310b-ops_9.3.0-beta.2_linux-aarch64.run --install wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-310b-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-310b-ops_9.3.0-beta.2_linux-x86_64.run --install |

安装NNAL 神经网络加速库（可选）

NNAL神经网络加速库中提供了ATB（Ascend Transformer Boost）加速库和SiP （AscendSiPBoost）信号处理加速库。

加速库安装之前，需已安装同一版本的Toolkit并配置环境变量。

| 架构 | 安装命令 |
| --- | --- |
| aarc h | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN%209.3.T3/Ascend-cann-nnal_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-nnal_9.3.0-beta.2_linux-aarch64.run --install |
| x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN%209.3.T3/Ascend-cann-nnal_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-nnal_9.3.0-beta.2_linux-x86_64.run --install |

安装命令支持--install-path=<path>等参数，具体使用方式请参见参数说明。如果用户未指定安装路径，则软件会安装到默认路径下，默认安装路径如下。root用户： “/usr/local/Ascend”，非root用户：“${HOME}/Ascend”，${HOME}为当前用户目录。

配置环境变量，当前以root用户安装后的默认路径为例，请用户根据加速库对应的 set_env.sh的实际路径进行替换。

-  ATB加速库： source /usr/local/Ascend/nnal/atb/set_env.sh

-  SiP加速库： source /usr/local/Ascend/nnal/asdsip/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

---

## 3 安装NPU驱动和固件（离线安装）

3 安装NPU 驱动和固件（离线安装）

物理机和容器部署场景，只需要在物理机安装NPU驱动和固件。

虚拟机部署场景，请参考本章节在物理机安装NPU驱动和固件，同时在虚拟机仅安装 NPU驱动。

安装说明

用户可使用如下命令查询当前环境是否安装驱动，若返回驱动相关信息说明已安装。 npu-smi info

-  首次安装场景：硬件设备刚出厂时未安装驱动，或者硬件设备前期安装过驱动和固件但是当前已卸载，上述场景属于首次安装场景，需按照“驱动 > 固件”的顺序安装驱动和固件。

-  覆盖安装场景：硬件设备前期安装过驱动和固件且未卸载，当前要再次安装驱动和固件，此场景属于覆盖安装场景，需按照“固件 > 驱动”的顺序安装。

准备用户

本节指导用户创建安装和运行用户，若用户已存在，请跳过本节内容。

表3-1 用户类型

| 组件 | 安装用户 | 运行用户 |
| --- | --- | --- |
| NPU驱动和固件 | root | • 由于安装驱动固件时，运行用户和用户组默认指定为HwHiAiUser，需在安装软件包前自行创建HwHiAiUser的运行用户和用户组。; • 若创建的用户和用户组是非HwHiAiUser （含root），安装驱动和固件时必须指定运行用户。 |

本文档中的示例步骤使用的用户如下：

-  以root用户安装驱动、固件。

-  以非root用户HwHiAiUser（驱动固件的默认运行用户）为运行用户。

```
执行如下示例命令，创建HwHiAiUser用户和用户组：
groupadd HwHiAiUser
useradd -g HwHiAiUser -d /home/HwHiAiUser -m HwHiAiUser -s /bin/bash
```

默认用户HwHiAiUser的用途和配置要求，请以《Atlas 系列硬件产品 账户清单》为准，若想创建其他非root用户，请用户自行创建。

需注意，若安装驱动时未使用--install-for-all参数，CANN软件包运行用户需与驱动固件的运行用户为同一个用户组。

安装依赖

请根据不同类型的操作系统，选择对应的命令安装所需依赖。

步骤1 执行如下命令检查源是否可用。

Debian、Ubuntu、veLinux： apt-get update

如果命令执行报错或者等待时间过长，则检查网络是否连接或修改“/etc/apt/sources.list”文件为可用源（以配置华为镜像源为例，可参考华为开源镜像站中镜像源对应的配置方法操作）。

openEuler、CentOS、Kylin、BC-Linux、UOS、AntOS、CTyunOS、CULinux、 Tlinux、MTOS、vesselOS、Euler： yum makecache

如果命令执行报错或者等待时间过长，则检查网络是否连接或修改“/etc/yum.repos.d/xxxx.repo”文件为可用源（以配置华为镜像源为例，可参考华为开源镜像站中镜像源对应的配置方法操作）。

步骤2 执行命令安装所需依赖

Debian、Ubuntu、veLinux： apt-get install -y make dkms gcc linux-headers-$(uname -r)

openEuler、CentOS、Kylin、BC-Linux、UOS、AntOS、CTyunOS、CULinux、 Tlinux、MTOS、vesselOS、Euler： yum install -y make dkms gcc kernel-headers-$(uname -r) kernel-devel-$(uname -r)

如果出现报错或者依赖不存在，请参见18.2 安装驱动源码编译所需依赖解决。

----结束

安装驱动和固件

步骤1 以root用户登录安装环境，将驱动包和固件包上传到安装环境的任意目录如“/

home”。

步骤2 进入软件包所在目录，执行如下命令增加执行权限。

```
chmod +x Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run
chmod +x Ascend-hdk-<chip_type>-npu-firmware_<version>.run
```

步骤3 安装驱动和固件，软件包默认安装路径为“/usr/local/Ascend”。

1. 执行如下命令安装驱动。 ./Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run --full --install-for-all

若系统出现如下关键回显信息，则表示驱动安装成功。 Driver package installed successfully!

若执行上述安装命令出现缺失部分Linux工具，请根据安装过程中回显信息提示自行安装。若出现dkms和缺少依赖等相关报错，请参见19.2 驱动安装问题解决。

2. 执行如下命令安装固件。 ./Ascend-hdk-<chip_type>-npu-firmware_<version>.run --full

若系统出现如下关键回显信息，表示固件安装成功。

```
Firmware package installed successfully! Reboot now or after driver installation for the installation/
upgrade to take effect
```

说明

如果驱动的运行用户和运行用户组未按照示例步骤创建为HwHiAiUser时，则在安装驱动和固件包时必须指定运行用户和用户组，示例命令如下：

```
./Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run --full --install-
username=<username> --install-usergroup=<usergroup>
```

步骤4 根据系统提示信息决定是否重启系统，若需要重启，请执行以下命令；否则，请跳过

此步骤。

驱动安装完成后，重启提示信息示例如下：“Driver package installed successfully! Reboot needed for installation/upgrade to take effect!”

固件安装完成后，重启提示信息示例如下：“Firmware package installed successfully! Reboot now or after driver installation for the installation/upgrade to take effect.”

执行重启命令：

reboot

步骤5 执行如下命令查看驱动加载是否成功。

npu-smi info

若返回驱动相关信息说明加载成功。否则，说明加载失败，请访问支持与服务在论坛求助或提交技术工单。

----结束

---

## 4 安装CANN（离线安装）

4 安装CANN（离线安装）

本节将介绍手动安装xxx.run格式CANN软件包的操作步骤。

前提条件

安装前需确保已具备Python环境及pip3，当前CANN支持Python3.7.x至3.14.x版本， 若不满足可执行以下命令安装。

Debian、Ubuntu、veLinux： sudo apt-get install -y python3 python3-pip

openEuler、CentOS、Kylin、BC-Linux、UOS、AntOS、AliOS、CTyunOS、 CULinux、Tlinux、MTOS、Euler： sudo yum install -y python3 python3-pip

若安装失败、版本不满足或未包含动态库libpython3.x.so，请参考18.9 编译安装 Python操作。

安装Toolkit 开发套件包

CANN Toolkit开发套件包，在训练&推理&开发调试场景下安装，主要用于训练和推理业务、模型转换、算子/应用/模型的开发和编译。

须知

安装Toolkit软件前请确保安装目录可用空间大于10GB，如不满足请清理空间或更换安装目录。

| 架构 | 安装命令 |
| --- | --- |
| aarc h | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN%209.3.T3/Ascend-cann-toolkit_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-toolkit_9.3.0-beta.2_linux-aarch64.run --install |
| x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN%209.3.T3/Ascend-cann-toolkit_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-toolkit_9.3.0-beta.2_linux-x86_64.run --install |

安装命令支持--install-path=<path>等参数，具体使用方式请参见参数说明。如果用户未指定安装路径，则软件会安装到默认路径下，默认安装路径如下。root用户： “/usr/local/Ascend”，非root用户：“${HOME}/Ascend”，${HOME}为当前用户目录。

安装完成后请配置环境变量，当前以非root用户安装后的默认路径为例，请用户根据 set_env.sh的实际路径执行如下命令。 source ${HOME}/Ascend/cann/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

安装ops 算子包

CANN算子包集成一系列库文件，包括算子基础框架、算子库（包含math、nn、cv、 transformer和ras）、TBE算子、HCCL集合通信库、HIXL单边通信库和 DVPP库，具体文件包括单算子API执行（如aclnn类API）动态库/静态库文件、算子源码以及kernel 二进制文件，优化高性能计算场景下的整体运行能力。

安装ops算子包前，需已安装兼容版本的Toolkit软件包，并安装在同一路径下，请选择运行设备对应的ops软件包。多个芯片的ops算子包暂不支持安装在同一路径下，用户可以在不同路径下分别安装Toolkit和不同芯片的ops，以满足多芯片环境下的开发和部署需求。

表4-1 安装ops 算子包

| 产品类型 | 架构 | 安装命令 |
| --- | --- | --- |
| Ascend 950PR&950 DT系列产品 | aar ch | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-950-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-950-ops_9.3.0-beta.2_linux-aarch64.run --install |
|  | x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-950-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-950-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas A3系列产品 | aar ch | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-A3-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-A3-ops_9.3.0-beta.2_linux-aarch64.run --install |
|  | x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-A3-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-A3-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas A2系列产品 | aar ch | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-910b-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-910b-ops_9.3.0-beta.2_linux-aarch64.run --install |
|  | x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-910b-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-910b-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas训练系列产品 | aar ch | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-910-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-910-ops_9.3.0-beta.2_linux-aarch64.run --install |
|  | x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-910-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-910-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas推理系列产品 | aar ch x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-310p-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-310p-ops_9.3.0-beta.2_linux-aarch64.run --install wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-310p-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-310p-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas 200I/500 A2 推理产品 | aar ch x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-310b-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-310b-ops_9.3.0_linux-aarch64.run --install wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-310b-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-310b-ops_9.3.0-beta.2_linux-x86_64.run --install |

安装NNAL 神经网络加速库（可选）

NNAL神经网络加速库中提供了ATB（Ascend Transformer Boost）加速库和SiP （AscendSiPBoost）信号处理加速库。

加速库安装之前，需已安装同一版本的Toolkit并配置环境变量。

| 架构 | 安装命令 |
| --- | --- |
| aarc h | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN%209.3.T3/Ascend-cann-nnal_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-nnal_9.3.0-beta.2_linux-aarch64.run --install |
| x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN%209.3.T3/Ascend-cann-nnal_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-nnal_9.3.0-beta.2_linux-x86_64.run --install |

安装命令支持--install-path=<path>等参数，具体使用方式请参见参数说明。如果用户未指定安装路径，则软件会安装到默认路径下，默认安装路径如下。root用户： “/usr/local/Ascend”，非root用户：“${HOME}/Ascend”，${HOME}为当前用户目录。

配置环境变量，当前以非root用户安装后的默认路径为例，请用户根据加速库对应的 set_env.sh的实际路径进行替换。

-  ATB加速库： source ${HOME}/Ascend/nnal/atb/set_env.sh

-  SiP加速库： source ${HOME}/Ascend/nnal/asdsip/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

---

## 5 安装NPU驱动（Yum在线安装）

5 安装NPU 驱动（Yum 在线安装）

本节将介绍通过Yum快速安装NPU驱动的操作步骤。

针对Atlas 200I/500 A2推理产品，须参考安装NPU驱动和固件章节安装NPU驱动。

准备用户

本节指导用户创建安装和运行用户，若用户已存在，请跳过本节内容。

表5-1 用户类型

| 组件 | 安装用户 | 运行用户 |
| --- | --- | --- |
| NPU驱动 | root | • 由于安装驱动时，运行用户和用户组默认指定为HwHiAiUser，需在安装软件包前自行创建HwHiAiUser的运行用户和用户组。; • 若创建的用户和用户组是非HwHiAiUser （含root），安装驱动时必须指定运行用户。 |

本文档中的示例步骤使用的用户如下：

-  以root用户安装驱动。

-  以非root用户HwHiAiUser（驱动的默认运行用户）为运行用户。

```
执行如下示例命令，创建HwHiAiUser用户和用户组：
groupadd HwHiAiUser
useradd -g HwHiAiUser -d /home/HwHiAiUser -m HwHiAiUser -s /bin/bash
```

默认用户HwHiAiUser的用途和配置要求，请以《Atlas 系列硬件产品 账户清单》为准，若想创建其他非root用户，请用户自行创建。

安装依赖和配置昇腾源

步骤1 执行如下命令检查源是否可用。

yum makecache

如果命令执行报错或者等待时间过长，则检查网络是否连接或修改“/etc/yum.repos.d/xxxx.repo”文件为可用源（以配置华为镜像源为例，可参考华为开源镜像站中镜像源对应的配置方法操作）。

步骤2 执行命令安装所需依赖

yum install -y make dkms gcc kernel-headers-$(uname -r) kernel-devel-$(uname -r)

如果出现报错或者依赖不存在，请参见18.2 安装驱动源码编译所需依赖解决。

步骤3 配置昇腾源，否则将无法安装。

curl https://repo.oepkgs.net/ascend/cann/ascend.repo -o /etc/yum.repos.d/ascend.repo && yum makecache

----结束

安装NPU 驱动

表5-2 安装驱动

| 产品类型 | 安装命令 |
| --- | --- |
| Ascend 950PR&950D T系列产品 | yum install -y Atlas-A5-hdk-npu-driver-25.7.rc1 |
| Atlas A3系列产品 | yum install -y Atlas-A3-hdk-npu-driver-26.1.1 |
| Atlas A2系列产品 | yum install -y Ascend910B-driver-26.1.1 |
| Atlas训练系列产品 | yum install -y Ascend-hdk-910-npu-driver-26.1.0 |
| Atlas推理系列产品 | yum install -y Ascend-hdk-310p-npu-driver-26.1.1 |

安装完成后，可根据系统提示信息决定是否重启系统，若需要重启，请执行reboot命令，并执行如下命令查看驱动加载是否成功。 npu-smi info

若返回驱动相关信息说明加载成功。否则，说明加载失败，请访问支持与服务在论坛求助或提交技术工单。

---

## 6 安装CANN（Yum在线安装）

6 安装CANN（Yum 在线安装）

本节将介绍通过Yum快速安装CANN软件的操作步骤。

安装依赖

安装前需确保已具备Python环境及pip3，当前CANN支持的Python版本为Python3.7.x 至3.14.x，若不满足可执行以下命令安装。 sudo yum install -y python3 python3-pip

若安装失败、版本不满足或者未包含动态库libpython3.x.so请参考18.9 编译安装 Python操作。

配置昇腾源

执行如下命令配置昇腾源，否则将无法安装。

```
sudo curl https://repo.oepkgs.net/ascend/cann/ascend.repo -o /etc/yum.repos.d/ascend.repo && yum
makecache
```

安装Toolkit 开发套件包

CANN Toolkit开发套件包，在训练&推理&开发调试场景下安装，主要用于训练和推理业务、模型转换、算子/应用/模型的开发和编译。

须知

安装Toolkit软件前请确保安装目录可用空间大于10GB，如不满足请清理空间或更换安装目录。

步骤1 执行安装命令。

sudo yum install -y Ascend-cann-toolkit-9.3.0_beta.2

Yum在线安装时仅支持安装在默认路径“/usr/local/Ascend”下。

步骤2 配置环境变量。

source /usr/local/Ascend/cann/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

----结束

安装ops 算子包

CANN算子包集成一系列库文件，包括算子基础框架、算子库（包含math、nn、cv、 transformer和ras）、TBE算子、HCCL集合通信库、HIXL单边通信库和 DVPP库，具体文件包括单算子API执行（如aclnn类API）动态库/静态库文件、算子源码以及kernel 二进制文件，优化高性能计算场景下的整体运行能力。

安装ops算子包前，需已安装兼容版本的Toolkit软件包，并安装在同一路径下，请选择运行设备对应的ops软件包。多个芯片的ops算子包暂不支持安装在同一路径下，用户可以在不同路径下分别安装Toolkit和不同芯片的ops，以满足多芯片环境下的开发和部署需求。

表6-1 安装ops 算子包

| 产品类型 | 安装命令 |
| --- | --- |
| Ascend 950PR&950D T系列产品 | sudo yum install -y Ascend-cann-950-ops-9.3.0_beta.2 |
| Atlas A3系列产品 | sudo yum install -y Ascend-cann-A3-ops-9.3.0_beta.2 |
| Atlas A2系列产品 | sudo yum install -y Ascend-cann-910b-ops-9.3.0_beta.2 |
| Atlas训练系列产品 | sudo yum install -y Ascend-cann-910-ops-9.3.0_beta.2 |
| Atlas推理系列产品 | sudo yum install -y Ascend-cann-310p-ops-9.3.0_beta.2 |
| Atlas 200I/500 A2 推理产品 | sudo yum install -y Ascend-cann-310b-ops-9.3.0_beta.2 |

安装NNAL 神经网络加速库（可选）

NNAL神经网络加速库中提供了ATB（Ascend Transformer Boost）加速库和SiP （AscendSiPBoost）信号处理加速库。

加速库安装之前，需已安装同一版本的Toolkit并配置环境变量。

步骤1 执行安装命令。

sudo yum install -y Ascend-cann-nnal-9.3.0_beta.2

Yum在线安装时仅支持安装在默认路径“/usr/local/Ascend”下。

步骤2 配置环境变量。

-  ATB加速库： source /usr/local/Ascend/nnal/atb/set_env.sh

-  SiP加速库： source /usr/local/Ascend/nnal/asdsip/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

----结束

---

## 7 安装NPU驱动（Apt-get在线安装）

7 安装NPU 驱动（Apt-get 在线安装）

准备用户

本节指导用户创建安装和运行用户，若用户已存在，请跳过本节内容。

针对Atlas 200I/500 A2推理产品，须参考安装NPU驱动和固件章节安装NPU驱动。

表7-1 用户类型

| 组件 | 安装用户 | 运行用户 |
| --- | --- | --- |
| NPU驱动 | root | • 由于安装驱动时，运行用户和用户组默认指定为HwHiAiUser，需在安装软件包前自行创建HwHiAiUser的运行用户和用户组。; • 若创建的用户和用户组是非HwHiAiUser （含root），安装驱动时必须指定运行用户。 |

本文档中的示例步骤使用的用户如下：

-  以root用户安装驱动。

-  以非root用户HwHiAiUser（驱动的默认运行用户）为运行用户。

```
执行如下示例命令，创建HwHiAiUser用户和用户组：
groupadd HwHiAiUser
useradd -g HwHiAiUser -d /home/HwHiAiUser -m HwHiAiUser -s /bin/bash
```

默认用户HwHiAiUser的用途和配置要求，请以《Atlas 系列硬件产品 账户清单》为准，若想创建其他非root用户，请用户自行创建。

安装依赖和配置昇腾源

步骤1 执行如下命令检查源是否可用。

apt-get update

如果命令执行报错或者等待时间过长，则检查网络是否连接或修改“/etc/apt/sources.list”文件为可用源（以配置华为镜像源为例，可参考华为开源镜像站中镜像源对应的配置方法操作）。

步骤2 执行命令安装所需依赖

apt-get install -y make dkms gcc linux-headers-$(uname -r)

步骤3 执行如下命令配置昇腾源，否则将无法安装。

```
wget https://ascend.devcloud.huaweicloud.com/cann/debian/cann-keyring_1.0.0_all.deb
sudo dpkg -i cann-keyring_1.0.0_all.deb
sudo apt-get update
```

----结束

安装NPU 驱动

表7-2 安装驱动

| 产品类型 | 安装命令 |
| --- | --- |
| Ascend 950PR&950D T系列产品 | apt-get install atlas-a5-hdk-npu-driver=25.7.rc1 |
| Atlas A3系列产品 | apt-get install atlas-a3-hdk-npu-driver=26.1.1 |
| Atlas A2系列产品 | apt-get install ascend910b-driver=26.1.1 |
| Atlas训练系列产品 | apt-get install ascend910-driver=26.1.0 |
| Atlas推理系列产品 | apt-get install ascend310p-driver=26.1.1 |

安装完成后，可根据系统提示信息决定是否重启系统，若需要重启，请执行reboot命令，并执行如下命令查看驱动加载是否成功。 npu-smi info

若返回驱动相关信息说明加载成功。否则，说明加载失败，请访问支持与服务在论坛求助或提交技术工单。

---

## 8 安装CANN（Apt-get在线安装）

8 安装CANN（Apt-get 在线安装）

本节将介绍通过apt-get快速安装CANN软件的操作步骤。

安装依赖

安装前需确保已具备Python环境及pip3，当前CANN支持的Python版本为Python3.7.x 至3.14.x版本，若不满足可执行以下命令安装。 sudo apt-get install -y python3 python3-pip

若安装失败、版本不满足或者未包含动态库libpython3.x.so请参考18.9 编译安装 Python操作。

配置昇腾源

执行如下命令配置昇腾源，否则将无法安装。

```
wget https://ascend.devcloud.huaweicloud.com/cann/debian/cann-keyring_1.0.0_all.deb
sudo dpkg -i cann-keyring_1.0.0_all.deb
sudo apt-get update
```

安装Toolkit 开发套件包

CANN Toolkit开发套件包，在训练&推理&开发调试场景下安装，主要用于训练和推理业务、模型转换、算子/应用/模型的开发和编译。

须知

安装Toolkit软件前请确保安装目录可用空间大于10GB，如不满足请清理空间或更换安装目录。

步骤1 执行安装命令。

sudo apt-get install ascend-cann-toolkit=9.3.0-beta.2

apt-get在线安装时仅支持安装在默认路径“/usr/local/Ascend”下。

步骤2 配置环境变量。

source /usr/local/Ascend/cann/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

----结束

安装ops 算子包

CANN算子包集成一系列库文件，包括算子基础框架、算子库（包含math、nn、cv、 transformer和ras）、TBE算子、HCCL集合通信库、HIXL单边通信库和 DVPP库，具体文件包括单算子API执行（如aclnn类API）动态库/静态库文件、算子源码以及kernel 二进制文件，优化高性能计算场景下的整体运行能力。

安装ops算子包前，需已安装兼容版本的Toolkit软件包，并安装在同一路径下，请选择运行设备对应的ops软件包。多个芯片的ops算子包暂不支持安装在同一路径下，用户可以在不同路径下分别安装Toolkit和不同芯片的ops，以满足多芯片环境下的开发和部署需求。

表8-1 安装ops 算子包

| 产品类型 | 安装命令 |
| --- | --- |
| Ascend 950PR&950D T系列产品 | sudo apt-get install ascend-cann-950-ops=9.3.0-beta.2 |
| Atlas A3系列产品 | sudo apt-get install ascend-cann-a3-ops=9.3.0-beta.2 |
| Atlas A2系列产品 | sudo apt-get install ascend-cann-910b-ops=9.3.0-beta.2 |
| Atlas训练系列产品 | sudo apt-get install ascend-cann-910-ops=9.3.0-beta.2 |
| Atlas推理系列产品 | sudo apt-get install ascend-cann-310p-ops=9.3.0-beta.2 |
| Atlas 200I/500 A2 推理产品 | sudo apt-get install ascend-cann-310b-ops=9.3.0-beta.2 |

安装NNAL 神经网络加速库（可选）

NNAL神经网络加速库中提供了ATB（Ascend Transformer Boost）加速库和SiP （AscendSiPBoost）信号处理加速库。

加速库安装之前，需已安装同一版本的Toolkit并配置环境变量。

步骤1 执行安装命令。

sudo apt-get install ascend-cann-nnal=9.3.0-beta.2

apt-get在线安装时仅支持安装在默认路径“/usr/local/Ascend”下。

步骤2 配置环境变量。

-  ATB加速库： source /usr/local/Ascend/nnal/atb/set_env.sh

-  SiP加速库： source /usr/local/Ascend/nnal/asdsip/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

----结束

---

## 9 安装CANN（Conda在线安装）

9 安装CANN（Conda 在线安装）

本节提供了通过Conda快速安装CANN软件的操作步骤，支持的CANN软件包及版本详见软件包列表。

前提条件

Conda虚拟环境的安装目录（及其所有上级目录）都需有755权限。

配置昇腾源

执行如下命令配置昇腾源，否则将无法安装。 conda config --add channels https://repo.huaweicloud.com/ascend/repos/conda/

安装Toolkit 开发套件包

CANN Toolkit开发套件包，在训练&推理&开发调试场景下安装，主要用于训练和推理业务、模型转换、算子/应用/模型的开发和编译。

须知

安装Toolkit软件前请确保安装目录可用空间大于10GB，如不满足请清理空间或更换安装目录。

步骤1 执行安装命令。

conda install ascend::cann-toolkit==9.3.0.beta.2

以上指令安装9.3.0版本的软件包，若需安装其他版本的软件包，可参考软件包列表执行对应指令。

软件包的默认安装路径为所在Conda虚拟环境的Ascend目录下，例如/home/miniconda3/Ascend。

步骤2 配置环境变量，以安装在/home/miniconda3/Ascend为例，请根据实际情况替换路

径。

source /home/miniconda3/Ascend/cann/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

步骤3 安装后检查。执行如下命令查询CANN版本信息，查询结果与安装软件包的版本一致

时，则验证安装成功。

conda list | grep cann

----结束

安装ops 算子包

CANN算子包集成一系列库文件，包括算子基础框架、算子库（包含math、nn、cv、 transformer和ras）、TBE算子、HCCL集合通信库、HIXL单边通信库和 DVPP库，具体文件包括单算子API执行（如aclnn类API）动态库/静态库文件、算子源码以及kernel 二进制文件，优化高性能计算场景下的整体运行能力。

安装ops算子包前，需已安装兼容版本的Toolkit软件包，并安装在同一路径下，请选择运行设备对应的ops软件包。多个芯片的ops算子包暂不支持安装在同一路径下，用户可以在不同路径下分别安装Toolkit和不同芯片的ops，以满足多芯片环境下的开发和部署需求。

表9-1 安装ops 算子包

| 产品类型 | 安装命令 |
| --- | --- |
| Ascend 950PR&950D T系列产品 | conda install ascend::cann-950-ops==9.3.0.beta.2 |
| Atlas A3系列产品 | conda install ascend::cann-a3-ops==9.3.0.beta.2 |
| Atlas A2系列产品 | conda install ascend::cann-910b-ops==9.3.0.beta.2 |
| Atlas训练系列产品 | conda install ascend::cann-910-ops==9.3.0.beta.2 |
| Atlas推理系列产品 | conda install ascend::cann-310p-ops==9.3.0.beta.2 |
| Atlas 200I/500 A2 推理产品 | conda install ascend::cann-310b-ops==9.3.0.beta.2 |

以上指令安装9.3.0-beta.2版本的软件包，若需安装其他版本，请自行在软件包后更换版本号，单击软件包列表查看对应指令。

安装NNAL 神经网络加速库（可选）

NNAL神经网络加速库中提供了ATB（Ascend Transformer Boost）加速库和SiP （AscendSiPBoost）信号处理加速库。

加速库安装之前，需已安装同一版本的Toolkit并配置环境变量。

步骤1 执行安装命令。

conda install ascend::cann-nnal==9.3.0.beta.2

以上指令安装9.3.0版本的软件包，若需安装其他版本的软件包，可参考软件包列表执行对应指令。

软件包的默认安装路径为所在Conda虚拟环境的Ascend目录下，例如/home/miniconda3/Ascend。

步骤2 配置环境变量，以安装在/home/miniconda3/Ascend为例，请根据实际情况替换路

径。

-  ATB加速库： source /home/miniconda3/Ascend/nnal/atb/set_env.sh

-  SiP加速库： source /home/miniconda3/Ascend/nnal/asdsip/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

步骤3 安装后检查。执行如下命令查询CANN版本信息，查询结果与安装软件包的版本一致

时，则验证安装成功。

conda list | grep cann

----结束

---

## 10 安装CANN（Pip在线安装）

10 安装CANN（Pip 在线安装）

前提条件

安装前需确保已具备Python环境及pip3，当前CANN支持Python3.7.x至3.14.x版本， 若不满足可执行以下命令安装。

Debian、Ubuntu、veLinux： sudo apt-get install -y python3 python3-pip

openEuler、CentOS、Kylin、BC-Linux、UOS、AntOS、CTyunOS、CULinux、 Tlinux、MTOS、vesselOS、Euler： sudo yum install -y python3 python3-pip

若安装失败、版本不满足或未包含动态库libpython3.x.so，请参考18.9 编译安装 Python操作。

配置昇腾源

执行如下命令配置昇腾源，否则将无法安装。

```
pip config set global.extra-index-url https://ascend.devcloud.huaweicloud.com/cann/pypi/simple
pip config set global.trusted-host ascend.devcloud.huaweicloud.com
```

安装Toolkit 开发套件包

Pip方式安装的CANN Toolkit开发套件包，主要用于框架侧运行训练和推理业务。若需要开发调试场景下（算子/应用/模型的开发和编译等）的Toolkit包，请选择其他安装方式。

须知

安装Toolkit软件前请确保安装目录可用空间大于10GB，如不满足请清理空间或更换安装目录。

步骤1 执行安装命令。

pip install ascend-cann-toolkit==9.3.0b2

软件包会安装在“<Python所在路径>/site-packages/ascend”目录下，可以执行pip show ascend-cann-toolkit查询软件包具体路径。

步骤2 配置环境变量，以安装路径在“${HOME}/lib/python3.14/site-packages/ascend”下

为例。

source ${HOME}/lib/python3.14/site-packages/ascend/cann-9.3.0.beta.2/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

----结束

安装ops 算子包

CANN算子包集成一系列库文件，包括算子基础框架、算子库（包含math、nn、cv、 transformer和ras）、TBE算子、HCCL集合通信库、HIXL单边通信库和 DVPP库，具体文件包括单算子API执行（如aclnn类API）动态库/静态库文件、算子源码以及kernel 二进制文件，优化高性能计算场景下的整体运行能力。

安装ops算子包前，需已安装兼容版本的Toolkit软件包，并安装在同一路径下，请选择运行设备对应的ops软件包。多个芯片的ops算子包暂不支持安装在同一路径下，用户可以在不同路径下分别安装Toolkit和不同芯片的ops，以满足多芯片环境下的开发和部署需求。

表10-1 安装ops 算子包

| 产品类型 | 安装命令 |
| --- | --- |
| Ascend 950PR&950D T系列产品 | pip install ascend-cann-950-ops==9.3.0b2 |
| Atlas A3系列产品 | pip install ascend-cann-a3-ops==9.3.0b2 |
| Atlas A2系列产品 | pip install ascend-cann-910b-ops==9.3.0b2 |
| Atlas训练系列产品 | pip install ascend-cann-910-ops==9.3.0b2 |
| Atlas推理系列产品 | pip install ascend-cann-310p-ops==9.3.0b2 |
| Atlas 200I/500 A2 推理产品 | pip install ascend-cann-310b-ops==9.3.0b2 |

---

## 11 安装CANN（容器镜像安装）

11 安装CANN（容器镜像安装）

AscendHub提供多种应用场景的容器镜像，可以直接获取使用。

推荐使用AscendHub提供的CANN容器镜像，从AscendHub获取镜像请参考如下步骤：

步骤1 单击AscendHub访问昇腾镜像仓库，如图11-1所示登录。

图11-1 登录AscendHub

步骤2 进入所选的镜像类型，选择“镜像版本”页签，下载对应版本的容器镜像，单击“立

即下载”，如图11-2所示。

图11-2 下载容器镜像

步骤3 弹出“镜像下载须知”弹窗，阅读并同意后，单击“立即下载”。如图11-3所示。

图11-3 镜像下载须知

步骤4 按照下载页面的提示步骤，在宿主机上执行命令拉取镜像。如图11-4所示。

图11-4 镜像下载

步骤5 选择“镜像概述”页签，根据概述中的操作步骤启动容器。

----结束

---

## 12 安装后配置

12 安装后配置

安装软件包后，请根据业务要求参考本节内容进行配置。

安装运行所需依赖

运行业务时，依赖g++和以下Python第三方库，请执行如下命令安装：

步骤1 安装g++（如果使用root用户安装，请将命令中的sudo删除）。

Debian、Ubuntu、veLinux： sudo apt-get install -y g++

openEuler、CentOS、Kylin、BC-Linux、UOS、AntOS、AliOS、CTyunOS、 CULinux、Tlinux、MTOS、Euler： sudo yum install -y gcc-c++

步骤2 安装Python第三方库（如果使用root用户安装，请将命令中的--user删除）。

```
pip3 install attrs cython numpy decorator sympy cffi pyyaml pathlib2 psutil protobuf scipy requests absl-py
--user
```

以上命令会安装最新版本的依赖，关于Python第三方库（numpy、scipy等）需与 Python版本配套使用，具体版本要求请参见17.4 运行依赖列表。

-  若安装过程中提示pip源不可用，请参见配置pip源，完成后再执行安装命令。

-  若执行pip3 install相关命令出现报错，请参见第三方依赖安装问题解决。

----结束

安装后验证

执行以下命令，若返回芯片型号，则验证CANN安装成功。

python3 -c "import acl;print(acl.get_soc_name())"

配置最大线程数（可选）

训练场景下，OS的最大线程数可能不满足训练要求，以root用户执行以下命令修改最大线程数为无限制。

1. 配置环境变量，修改线程数为无限制，打开“/etc/profile”文件。 vi /etc/profile

2. 添加如下内容后保存退出。 ulimit -u unlimited

3. 执行如下命令使环境变量生效。 source /etc/profile

---

## 13 升级

13 升级

13.1 升级前必读

13.2 升级固件和驱动

13.3 升级CANN

13.1 升级前必读

升级影响

-  升级过程禁止进行其他维护操作。

-  软件版本升级过程中会导致业务中断。

注意事项

软件版本升级时的注意事项如表13-1所示。

表13-1 升级时注意事项

| 序号 | 描述 |
| --- | --- |
| 1 | 在进行升级操作之前，请仔细阅读本文档，确定已经理解全部内容。 |
| 2 | 为了减少对业务的影响，请提前切换业务或停止业务再进行升级操作。 |
| 3 | 升级后，请确保所有软件满足版本配套关系。 |
| 4 | 如果需要从高版本回退至低版本，需卸载高版本后重新安装所需版本。 |
| 5 | CANN升级时，默认会升级安装目录下，“cann”软链接指向的版本。 |

升级流程

-  在驱动、固件和CANN软件配套场景下，可单独升级CANN软件，版本配套关系请参见《版本说明》。

-  如果同时升级固件和驱动，请按照“固件 > 驱动 > CANN软件”的顺序进行升级。

13.2 升级固件和驱动

升级步骤

升级NPU固件和驱动时，需按照“固件 > 驱动”的顺序升级。操作步骤如下：

步骤1 以root用户登录服务器。

步骤2 将驱动包和固件包上传到服务器任意目录如“/home”。

步骤3 执行如下命令，增加驱动和固件包的可执行权限。

```
chmod +x Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run
chmod +x Ascend-hdk-<chip_type>-npu-firmware_<version>.run
```

步骤4 执行以下命令，完成驱动和固件升级。软件包默认升级路径为“/usr/local/

Ascend”。

1. 升级固件

执行以下命令，完成固件升级。

./Ascend-hdk-<chip_type>-npu-firmware_<version>.run --upgrade

若系统出现如下关键回显信息，表示固件升级成功。

```
Firmware package upgraded successfully! Reboot now or after driver installation for the installation/
upgrade to take effect.
```

2. 升级驱动

执行以下命令，完成驱动升级。

./Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run --upgrade

若系统出现如下关键回显信息，则表示驱动升级成功。 Driver package upgraded successfully!Reboot needed for installation/upgrade to take effect!

步骤5 执行reboot命令重启系统。

步骤6 执行npu-smi info命令查看驱动是否升级成功。

若返回驱动相关信息说明加载成功。否则，说明加载失败，请访问支持与服务在论坛求助或提交技术工单。

----结束

13.3 升级CANN

若通过Yum在线安装的CANN软件，升级步骤是通过在指令中指定目标版本号，示例： sudo yum install -y Ascend-cann-toolkit-9.3.0_beta.2

若通过Apt-get在线安装的CANN软件，升级步骤是通过在指令中指定目标版本号，示例： sudo apt-get install -y ascend-cann-toolkit=9.3.0-beta.2

若通过Conda在线安装的CANN软件，请参考软件包列表，执行对应指令安装。

通过xxx.run格式的软件包离线安装CANN软件后，可参考以下步骤进行升级。需注意，合一包（Ascend-cann_<version>_linux-<arch>.run）不支持通过“--upgrade” 参数升级，可以通过卸载后再安装的方式完成升级。

CANN 软件兼容性

-  CANN软件中，Toolkit和ops包支持独立升级（需确保Toolkit和ops安装在同一版本目录下），当前主版本（标记为N）与相邻的前后一年的版本兼容，版本兼容区间为[N-1，N，N+1]，最低支持的版本为CANN 8.5.0，例如：9.1.0版本的Toolkit 兼容8.5.0版本的ops。

-  单独升级CANN部分组件（如ops包）时，CANN软件安装目录cann-<version>的版本号保持不变，仅升级组件相关的文件，已安装9.1.0版本的Toolkit和ops后，单独将ops包升级至9.2.0版本，则安装目录仍为cann-9.1.0。

前提条件

-  升级前，请执行以下示例命令查看当前已安装软件的版本号，确认是否执行升级步骤： bash ${HOME}/Ascend/cann/query_pkg_version.sh

-  升级Toolkit前请确保已满足以下磁盘空间要求：待安装目录可用空间大于已安装软件包所占用空间+10GB，如不满足需清理空间。

示例命令如下：执行df -h <安装目录>查询安装目录的可用空间，执行du -sh <安装目录>查询已安装的软件包占用空间： df -h ${HOME}/Ascend/cann du -sh ${HOME}/Ascend/cann

CANN 软件包升级

步骤1 以安装用户登录安装环境，并进入软件包所在路径。

步骤2 执行如下命令，增加软件包的可执行权限（其中xxx.run请根据实际软件包全名替

换）。

chmod +x xxx.run

步骤3 升级软件包。

./xxx.run --upgrade

升级完成后，显示如下信息，则说明软件升级成功： xxx upgrade success

xxx表示升级成功的实际软件包名。

----结束

CANN 子包独立升级

CANN开源开放后，提供了组合包（Toolkit、ops、nnal）和开源子包（hccl、hixl、 ops-math等），其中部分子包支持独立升级，用户可以按需升级子包，子包升级时需满足版本配套关系，支持独立升级的子包和版本配套关系详见《版本说明》的“CANN ops子包内可独立升级子包配套关系”。

例如，当前环境已安装9.1.0版本的Toolkit和ops，若需要单独升级单边通信库能力，可以通过独立升级9.2.0版本的cann-hixl来实现。示例命令如下： bash ./cann-hixl_9.2.0_linux-aarch64.run --upgrade --install-path=/home/custom_path

-  cann-hixl_9.2.0_linux-aarch64.run为示例子包，执行时请替换为实际子包。

-  /home/custom_path为示例安装路径，执行时请替换为实际安装路径。需注意， 子包升级时，升级路径应与原CANN软件的路径保持一致。

---

## 14 卸载

14 卸载

14.1 卸载CANN

14.2 卸载驱动和固件

14.1 卸载CANN

通过xxx.run格式离线安装或包管理器方式在线安装CANN软件后，可参考以下方式进行卸载。

须知

ops跟随Toolkit安装后，卸载Toolkit时，会自动卸载ops。

脚本卸载（推荐）

xxx.run格式离线安装后，用户可以通过卸载脚本完成卸载，执行如下步骤：

进入卸载脚本所在路径，执行卸载指令。

-  Toolkit： cd <path>/cann-<version>/<arch>-linux/script ./uninstall.sh

-  单独卸载ops： cd <path>/cann-<version>/<arch>-linux/script ./ops_uninstall.sh

-  NNAL： cd <path>/nnal ./nnal_uninstall.sh

其中<path>为软件包的安装路径，<version>为软件包版本，<arch>-linux为CPU架构，请用户根据实际情况替换。

卸载完成后，若显示如下信息，则说明软件卸载成功： [INFO] xxx uninstall success

xxx表示卸载的实际软件包名。

软件包参数卸载

xxx.run格式离线安装后，用户可以通过卸载软件包完成卸载，可以执行如下步骤：

进入软件包所在路径，执行以下命令卸载软件包。 ./xxx.run --uninstall

卸载完成后，若显示类似如下信息，则说明软件卸载成功： [INFO] xxx uninstall success

xxx表示卸载的实际软件包名。

说明

该方式会根据配置文件中Install_Path所指向的路径，卸载CANN软件包，备份时间戳文件夹下的配置文件中的Install_Path不会被读取。

配置文件所在路径：

-  root用户：/etc/Ascend/ascend_cann_install.info

-  非root用户：${HOME}/Ascend/ascend_cann_install.info

包管理器方式卸载（Yum）

通过Yum方式在线安装后，可以使用以下方式卸载。

须知

如果同时卸载ops和Toolkit包，请按照“ops > Toolkit”的顺序进行卸载。

以安装用户登录服务器，执行如下指令卸载rpm包（其中xxx请根据实际软件包全名替换，如Ascend-cann-toolkit）。

-  若使用非root用户安装，执行命令如下： sudo yum remove xxx

-  若使用root用户安装，执行命令如下： yum remove xxx

包管理器方式卸载（Apt-get）

通过Apt-get方式在线安装后，可以使用以下方式卸载。

须知

如果同时卸载ops和Toolkit包，请按照“ops > Toolkit”的顺序进行卸载。

以安装用户登录服务器，执行如下指令卸载deb包（其中xxx请根据实际软件包全名替换，如ascend-cann-toolkit）。

-  若使用非root用户安装，执行命令如下： sudo apt-get remove xxx

-  若使用root用户安装，执行命令如下： apt-get remove xxx

包管理器方式卸载（Conda）

通过Conda方式在线安装后，可以通过以下方式卸载。

须知

如果同时卸载ops和Toolkit包，请按照“ops > Toolkit”的顺序进行卸载。

以安装用户登录服务器，并进入软件包所在的Conda虚拟环境，执行如下指令卸载软件包（其中xxx请根据实际软件包名称替换，如cann-toolkit）。 conda remove ascend::xxx

包管理器方式卸载（Pip）

通过Pip方式在线安装后，必须同时卸载ops和Toolkit包（若只卸载一个软件包，遗留的软件包所在文件夹也会被删除），可以通过以下方式卸载。

执行如下指令卸载软件包（其中xxx和yyy请根据实际软件包名称替换，如ascend-cann-toolkit和ascend-cann-a3-ops）。 pip uninstall xxx yyy

14.2 卸载驱动和固件

若驱动是通过包管理器方式安装的，请参考卸载CANN进行相应操作。

驱动和固件的卸载没有先后顺序要求，操作步骤如下：

步骤1 以root用户登录服务器。

步骤2 执行如下命令卸载驱动和固件。

-  卸载驱动。 /usr/local/Ascend/driver/script/uninstall.sh

若出现如下关键回显信息，则表示驱动卸载成功。 Driver package uninstalled successfully!

-  卸载固件。 /usr/local/Ascend/firmware/script/uninstall.sh

若出现如下关键回显信息，则表示固件卸载成功。 Firmware package uninstalled successfully!

----结束

说明

上述步骤中根据系统提示信息决定是否重启服务器，若需要重启系统，请执行reboot命令。

---

## 15 高性能配置

15 高性能配置

15.1 高性能内存分配器

15.2 BIOS配置

15.3 OS配置

15.4 磁盘I/O配置

15.5 编译优化

15.1 高性能内存分配器

jemalloc是一款内存分配器，与传统内存分配器（例如，glibc）相比，其优势在于减少内存碎片和提升多线程高并发场景下内存的分配效率，进而充分发挥多核多并发的优势。

在内存分配过程中，锁会造成线程等待，对性能影响很大。jemalloc采用如下措施避免线程竞争锁的发生：使用线程变量，每个线程有对应的内存管理器，内存分配在该线程内完成，无需和其它线程竞争锁。

开启与关闭

通过配置环境变量，开启或关闭jemalloc内存分配器。

开启：

export LD_PRELOAD=/usr/local/Ascend/cann/lib64/libjemalloc.so

关闭：

unset LD_PRELOAD

请将示例中“/usr/local/Ascend/cann”替换为CANN软件安装后实际路径。以Toolkit 的默认安装路径为例，root用户：“/usr/local/Ascend/cann”，非root用户：“${HOME}/Ascend/cann”。

实际应用

经过开发人员的实际测试，jemalloc在基于MindIE框架的推理场景下，一定程度可以提升推理性能。以下模型性能基于MindIE Benchmark工具进行测试，因为使用硬件和软件存在差异，以下实验数据仅作为对照使用，并非性能标准。

表15-1 实验数据

| 模型 | 并发数 | 输入长度 | 实验编号 | 不开启 jemalloc (tokens/s) | 开启jemalloc (tokens/s) | 性能收益 (%) |
| --- | --- | --- | --- | --- | --- | --- |
| Qwen2 -7B | 1 | 128 | 实验1 | 151.123 | 155.3789 | 2.82 |
|  |  |  | 实验2 | 151.2461 | 155.362 | 2.72 |
|  |  |  | 实验3 | 151.5677 | 154.433 | 1.89 |
|  |  |  | 平均值 | 151.3122667 | 155.0579667 | 2.48 |

15.2 BIOS 配置

本节将介绍基于昇腾AI处理器通过BIOS进行高性能配置的一系列操作。

配置高性能模式

原理：通常昇腾AI处理器在能耗菜单（Power Policy）提供Efficiency和Performance两种配置。

-  Efficiency表示节能模式，CPU支持动态调频调压，可根据负载情况，动态调整工作频率。

-  Performance表示性能模式，CPU无动态调频，固定运行在最大频率。

调优配置：将Power Policy设置为Performance，获得更优性能。

缺点：开启高性能模式，会产生较大的能耗。

推荐场景：建议推理场景下，打开高性能模式，可以有效提升CPU性能，减少CPU运行空转，从而提升模型性能。

实验室在Atlas 800T A2上安装openEuler 22.03 LTS SP4，部署Llama-7B、Qwen2-7B 模型，对开启高性能开关前后模型的推理性能进行了研究。以下实验数据基于MindIE 进行测试，由于软硬件存在差异，以下数据仅作为参考，不作为性能标准。

表15-2 实验数据

| 模型 | 并发数 | 输入长度 | 实验编号 | 默认Efficiency (tokens/s) | Performance (tokens/s) | 性能收益 (%) |
| --- | --- | --- | --- | --- | --- | --- |
| Llama-7B | 8 | 128 | 实验1 | 75.4373 | 76.1809 | 0.99 |
|  |  |  | 实验2 | 75.3953 | 76.0922 | 0.92 |
|  |  |  | 实验3 | 75.4051 | 76.0719 | 0.88 |
|  |  |  | 平均值 | 75.4126 | 76.1150 | 0.93 |
|  | 8 | 256 | 实验1 实验2 实验3 平均值 | 76.5359 76.5362 77.0832 76.7184 | 77.5444 77.3321 77.9778 77.6181 | 1.32 1.04 1.16 1.17 |
| Qwen2 -7B | 8 8 | 128 256 | 实验1 实验2 实验3 平均值 实验1 实验2 实验3 平均值 | 83.5893 83.4479 83.3766 83.4713 84.7990 84.7267 84.8510 84.7922 | 84.6158 84.4310 84.3732 84.4733 85.8575 85.5879 86.2523 85.8992 | 1.23 1.18 1.20 1.20 1.25 1.02 1.65 1.31 |

配置方式：通过BMC进入BIOS后，将配置项“PowerPolicy”的值设置为 “Performance”，配置路径为“Advanced->Performance Config->Power Policy”。

图15-1 配置示例

修改内存刷新速率

原理：DRAM内存内部使用电容来存储数据，由于电容有漏电现象，经过一段时间电荷会泄放，导致数据无法长时间存储。因此需要不断充电，这个充电的动作叫做刷新。刷新操作与读写操作无法同时进行，即刷新时会对内存的性能造成影响。BIOS为内存刷新速率选项提供了Auto选项，可以根据工作温度自动调节内存刷新速率，相比默认32ms配置可以提升内存性能。

调优配置：将内存刷新速率设置为Auto。

推荐场景：动态调整内存刷新速率，一定程度上可以提升内存拷贝性能，从而有助于提升模型性能。

实验室在Atlas 800T A2上安装openEuler 22.03 LTS SP4，部署Llama-7B、Qwen2-7B 模型，研究了不同内存刷新速率对模型的推理性能影响。以下实验数据基于MindIE进行测试，由于软硬件存在差异，以下数据仅作为参考，不作为性能标准。

表15-3 实验数据

| 模型 | 并发数 | 输入长度 | 请求数 | 实验编号 | 默认32ms (tokens/s) | Auto (tokens/s) | 性能收益 (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Llama-7 B | 8 | 128 | 200 0 | 实验1 | 75.4373 | 80.4640 | 6.66 |
|  |  |  |  | 实验2 | 75.3953 | 80.3319 | 6.55 |
|  |  |  |  | 实验3 | 75.4051 | 80.4814 | 6.73 |
|  |  |  |  | 平均值 | 75.4126 | 80.4258 | 6.65 |
|  | 8 | 256 | 200 0 | 实验1 | 76.5359 | 81.8636 | 6.96 |
|  |  |  |  | 实验2 | 76.5362 | 81.8073 | 6.89 |
|  |  |  |  | 实验3 | 77.0832 | 81.7618 | 6.07 |
|  |  |  |  | 平均值 | 76.7184 | 81.8109 | 6.64 |
| Qwen2-7B | 8 | 128 | 200 0 | 实验1 | 83.5893 | 87.0385 | 4.13 |
|  |  |  |  | 实验2 | 83.4479 | 87.1340 | 4.42 |
|  |  |  |  | 实验3 | 83.3766 | 86.9090 | 4.24 |
|  |  |  |  | 平均值 | 83.4713 | 87.0272 | 4.26 |
|  | 8 | 256 | 200 0 | 实验1 | 84.7990 | 87.9068 | 3.66 |
|  |  |  |  | 实验2 | 84.7267 | 87.8995 | 3.74 |
|  |  |  |  | 实验3 | 84.8510 | 87.8859 | 3.58 |
|  |  |  |  | 平均值 | 84.7922 | 87.8974 | 3.66 |

配置方式：通过BMC进入BIOS后，将配置项“Custom Refresh Rate”的值设置为 “Auto”，配置路径为“Advanced->Memory Config->Custom Refresh Rate”。

图15-2 配置示例

修改CPU 的预取开关

原理：CPU将内存中的数据读取到内部高速缓存Cache时，会根据局部性原理，除了读取本次要访问的数据，还会预取本次数据的周边数据到Cache里面，如果预取的数据是下次要访问的数据，则性能会提升。

调优配置：打开CPU预取。

缺点：对于数据比较集中的场景，预取的命中率高，适合打开CPU预取，反之需要关闭CPU预取。

推荐场景：在推理场景下，打开CPU预取功能，可以有效提升CPU读取数据的性能， 从而提升模型的性能。

实验室在Atlas 800T A2上安装openEuler 22.03 LTS SP4，部署Llama-7B、Qwen2-7B 模型，对开启CPU预取开关前后模型的推理性能进行了研究。以下实验数据基于 MindIE进行测试，由于软硬件存在差异，以下数据仅作为参考，不作为性能标准。

表15-4 实验数据

| 模型 | 并发数 | 输入长度 | 实验编号 | 默认开启 CPU预取 (tokens /s) | 关闭CPU预取 (tokens/s) | 性能收益 (%) |
| --- | --- | --- | --- | --- | --- | --- |
| Llam a-7B | 8 | 128 | 实验1 | 75.4373 | 74.7984 | -0.85 |
|  |  |  | 实验2 | 75.3953 | 74.6472 | -0.99 |
|  | 8 | 256 | 实验3 平均值 实验1 实验2 实验3 平均值 | 75.4051 75.4126 76.5359 76.5362 77.0832 76.7184 | 74.6587 74.7014 75.9913 75.9398 76.4258 76.1190 | -0.99 -0.94 -0.71 -0.78 -0.85 -0.78 |
| Qwe n2-7 B | 8 8 | 128 256 | 实验1 实验2 实验3 平均值 实验1 实验2 实验3 平均值 | 83.5893 83.4479 83.3766 83.4713 84.7990 84.7267 84.8510 84.7922 | 82.1724 81.9364 82.0396 82.0495 83.6620 83.0590 83.9055 83.5422 | -1.70 -1.81 -1.60 -1.70 -1.34 -1.97 -1.11 -1.47 |

配置方式：通过BMC进入BIOS后，将配置项“CPU Prefetching Configuration”配置为“Enabled”，配置路径为“Advanced->MISC Config->CPU Prefetching Configuration”。

图15-3 配置示例

关闭SMMU

原理：SMMU主要实现虚拟地址到物理地址的转换,，但是SMMU可能会增加额外的查表开销和延迟，从而降低系统的性能。

调优配置：关闭SMMU。

推荐场景：在非虚拟机场景下（裸机、Docker）关闭SMMU，有助于提升模型性能。

实验室在Atlas 800T A2上安装openEuler 22.03 LTS SP4，部署Llama-7B、Qwen2-7B 模型，对开启SMMU开关前后模型的推理性能进行了研究。以下实验数据基于MindIE 进行测试，由于软硬件存在差异，以下数据仅作为参考，不作为性能标准。

表15-5 实验数据

| 模型 | 并发数 | 输入长度 | 实验编号 | 默认关闭 SMMU (tokens/s) | 开启SMMU (tokens/s) | 性能收益(%) |
| --- | --- | --- | --- | --- | --- | --- |
| Llama -7B | 8 | 128 | 实验1 | 75.4373 | 74.9460 | -0.65 |
|  |  |  | 实验2 | 75.3953 | 74.7320 | -0.88 |
|  |  |  | 实验3 | 75.4051 | 75.0313 | -0.50 |
|  |  |  | 平均值 | 75.4126 | 74.9031 | -0.68 |
|  | 8 | 256 | 实验1 | 76.5359 | 75.7005 | -1.09 |
|  |  |  | 实验2 | 76.5362 | 75.6460 | -1.16 |
|  |  |  | 实验3 平均值 | 77.0832 76.7184 | 75.8298 75.7254 | -1.63 -1.29 |
| Qwen 2-7B | 8 8 | 128 256 | 实验1 实验2 实验3 平均值 实验1 实验2 实验3 平均值 | 83.5893 83.4479 83.3766 83.4713 84.7990 84.7267 84.8510 84.7922 | 81.5155 81.7802 82.2530 81.8496 82.8234 82.7696 82.7741 82.7890 | -2.48 -2.00 -1.35 -1.94 -2.33 -2.31 -2.45 -2.36 |

配置方式：通过BMC进入BIOS后，将配置项“Support Smmu”配置为 “Disabled”，配置路径为“Advanced->MISC Config->Support Smmu”。

图15-4 配置示例

15.3 OS 配置

本节将介绍基于openEuler操作系统，进行Linux内核Page Size调优操作。

原理

页表在操作系统中作为最基础的内存分配结构，ARM64 支持 4K、16K、64K 不同大小的页表。当前页表大小只支持静态配置，不支持动态修改。页表大小与服务器性能息息相关，针对推理场景下，不同业务要求调整页表大小，可以得到可观的性能收益。

调优配置

以在Atlas 900 A2 PoD上安装openEuler 22.03 LTS SP4为例演示调优操作。

openEuler 22.03 LTS SP4默认使用的是4k页表，现将页表调整为64k，并测试调整前后常见的NLP模型的推理性能。

Linux内核页表大小查询命令。

getconf PAGESIZE

可以通过以下两种方式调整Linux内核页表大小。

方式一：下载官网提供的64k内核安装包，执行如下命令安装。 rpm -ivh --nodeps --force *.rpm

方式二：源码编译安装。

步骤1 安装所需依赖。

yum install -y ncurses-devel bc openssl-devel rpm-build bison flex rsync dwarves elfutils-libelf-devel

步骤2 获取内核源码。

yum -y install kernel-source

下载的内核源码保存在/usr/src目录下。

步骤3 编译内核。

1. 修改.config文件，执行以下命令打开配置文件。 cd /usr/src/linux-5.10.0-254.0.0.158.oe2203sp4.aarch64 vim .config

在.config文件中，修改为CONFIG_LOCALVERSION="64k"。主要用于新内核版本号显示，便于区分默认内核和64k内核。

2. 使配置文件生效，修改内核参数。 make menuconfig

3. 进入图形化界面，进入以下路径“Kernel Features ->Page Size”，将Page Size 设置为64KB，并保存退出。

4. 执行编译命令。 make rpm-pkg -j

编译结束后，生成的内核rpm安装包保存在/root/rpmbuild/RPMS/aarch64路径下。

步骤4 安装内核包。

```
cd /root/rpmbuild/RPMS/aarch64
rpm -ivh --nodeps --force *.rpm
```

步骤5 重启服务器。

reboot

步骤6 重启之后，执行命令查看内核，检查page size。

uname -a

查看结果已修改为64k。

----结束

性能测试结果

本次测试模型均来自MindSpeed-LLM，详见官网。

表15-6 实验数据

| OS | 模型 | 实验编号 | 推理时长(s) page size 4K | 推理时长(s) page size 64K | 性能收益(%) |
| --- | --- | --- | --- | --- | --- |
| openEuler 22.03 LTS SP4 | llama2_7b | 实验1 | 15.49 | 13.83 | 10.7166 |
|  |  | 实验2 | 16.02 | 14.18 | 11.4856 |
|  |  | 实验3 | 15.73 | 13.99 | 11.0617 |
|  |  | 平均 | 15.75 | 14 | 11.0923 |
|  | deepseek_r1 | 实验1 | 10.91 | 9.79 | 10.2658 |
|  |  | 实验2 | 11.03 | 9.79 | 11.2421 |
|  |  | 实验3 | 10.99 | 9.36 | 14.8317 |
|  |  | 平均 | 10.98 | 9.65 | 12.1166 |

15.4 磁盘I/O 配置

原理：NVMe SSD比普通SATA SSD的读、写性能更快、更高效，主要区别在于传输接口和协议。NVMe SSD使用更快的PCIe 接口和专门为SSD设计的NVMe协议，可直连 CPU，实现更低延迟和数倍于SATA的读写速度。

调优配置：推荐使用NVMe SSD盘代替普通SSD盘作为系统盘。

推荐场景：使用NVMe代替普通SSD盘做系统盘，可以有效提升磁盘的读、写性能，在推理场景下，有助于提升模型的性能。

实验中使用Atlas 800T A2，分别以NVMe盘、普通SSD盘作为系统盘安装openEuler
22.03 LTS SP4，研究不同介质系统盘对模型推理性能的影响。由于软硬件存在差异， 以下数据仅作为参考，不作为性能标准。

表15-7 实验数据

| 模型 | 并发数 | 输入长度 | 实验编号 | 普通SSD 系统盘 (tokens/s) | NVMe系统盘 (tokens/s) | 性能收益 (%) |
| --- | --- | --- | --- | --- | --- | --- |
| Llama-7B | 8 | 128 | 实验1 | 75.0003 | 75.4373 | 0.58 |
|  |  |  | 实验2 | 75.1019 | 75.3953 | 0.39 |
|  |  |  | 实验3 | 75.1043 | 75.4051 | 0.40 |
|  |  |  | 平均值 | 75.0688 | 75.4126 | 0.46 |
|  | 8 | 256 | 实验1 | 76.3483 | 76.5359 | 0.25 |
|  |  |  | 实验2 实验3 平均值 | 76.1594 76.2051 76.2376 | 76.5362 77.0832 76.7184 | 0.49 1.15 0.63 |
| Qwen2-7B | 8 8 | 128 256 | 实验1 实验2 实验3 平均值 实验1 实验2 实验3 平均值 | 82.2465 82.9202 82.8264 82.6644 83.7558 84.1594 84.2340 84.0497 | 83.5893 83.4479 83.3766 83.4713 84.7990 84.7267 84.8510 84.7922 | 1.63 0.64 0.66 0.98 1.25 0.67 0.73 0.88 |

15.5 编译优化

在推理业务场景下，使用毕昇编译器编译安装的Python，能有效提升推理性能。

当前主要使用了毕昇编译器的链接时优化（LTO）和PGO（Profile-Guided Optimization）编译优化能力，了解更多原理请参考《毕昇编译器优化与编程指导》。

前提条件

参考《毕昇编译器用户指南》安装毕昇编译器，并配置环境变量。

编译安装Python

步骤1 安装编译Python所需依赖。

Debian、Ubuntu、veLinux： sudo apt-get install -y make cmake libsqlite3-dev libbz2-dev zlib1g-dev libssl-dev libffi-dev

openEuler、CentOS、Kylin、BC-Linux、UOS、AntOS、AliOS、CTyunOS、 CULinux、Tlinux、MTOS： sudo yum install -y make cmake sqlite-devel bzip2-devel zlib-devel openssl-devel libffi-devel

步骤2 执行以下命令配置环境变量，指定毕昇编译器进行编译。

```
export CC=clang
export CXX=clang++
```

步骤3 执行以下命令，使用wget下载python源码包，当前以Python 3.7.5为例，下载到安装

环境的任意目录。

wget https://www.python.org/ftp/python/3.7.5/Python-3.7.5.tgz

步骤4 执行以下命令解压源码包。

tar -zxvf Python-3.7.5.tgz

步骤5 使用毕昇编译器编译Python。进入解压后的文件夹，执行配置、编译和安装命令。

```
cd Python-3.7.5
./configure --prefix=/usr/local/python3.7.5_bisheng --enable-loadable-sqlite-extensions --enable-shared --
with-lto --enable-optimizations
make -j32 && make install
```

步骤6 配置Python环境变量，以安装路径/usr/local/python3.7.5_bisheng为例，请替换为

Python实际安装路径。

```
export LD_LIBRARY_PATH=/usr/local/python3.7.5_bisheng/lib:$LD_LIBRARY_PATH
export PATH=/usr/local/python3.7.5_bisheng/bin:$PATH
```

----结束

---

## 16 安全加固

16 安全加固

16.1 加固须知

16.2 禁止使用root账户远程登录系统

16.3 账户UID安全加固

16.4 内存地址随机化机制安全加固

16.5 禁止使用SetUID或SetGID的shell脚本

16.6 无属主文件安全加固

16.7 设置umask

16.1 加固须知

本文中列出的安全加固措施为基本的加固建议项。用户应根据自身业务，重新审视整个系统的网络安全加固措施。用户应按照所在组织的安全策略进行相关配置，包括但不限于软件版本、口令复杂度要求、安全配置（协议、加密套件、密钥长度等）、权限配置、防火墙设置等。必要时可参考业界优秀加固方案和安全专家的建议。

16.2 禁止使用root 账户远程登录系统

root是Linux系统中的超级特权用户，具有所有Linux系统资源的访问权限。如果允许直接使用root账号登录Linux系统对系统进行操作，会带来潜在的安全风险。通常情况下，建议在“/etc/ssh/sshd_config”文件中将“PermitRootLogin”参数设置为 “no”，设置后，root用户无法通过SSH登录到系统，增加了系统的安全性。如果需要使用root权限进行管理操作，可以通过其他普通用户登录系统后，再使用su或sudo 命令切换到root用户进行操作。这样可以避免直接使用root用户登录系统，从而减少系统被攻击的风险。

16.3 账户UID 安全加固

UID为0的账户具有系统最高权限，应保证只有一个，其中只有root是Linux系统中的超级特权用户，确保当前系统中只有root账户UID=0，同时，各系统账号的UID必须是不同的，可以执行id查询用户UID。

16.4 内存地址随机化机制安全加固

ASLR（address space layout randomization）开启后能增强漏洞攻击防护能力，建议用户将/proc/sys/kernel/randomize_va_space里面的值设置为2，开启该功能。

16.5 禁止使用SetUID 或SetGID 的shell 脚本

特殊权限的脚本有可能被恶意使用，给系统带来巨大的威胁，如非必要，建议禁止使用SUID、SGID脚本。

可以执行如下命令查找系统中SUID/SGID文件，查看是否有必要存在。若无必要，去掉“s”位以取消文件的SetUID或SetGID权限，或删除文件。

```
find / -perm -2000 -exec ls -l {} \; -exec md5sum {} \;
find / -perm -4000 -exec ls -l {} \; -exec md5sum {} \;
```

16.6 无属主文件安全加固

用户可以执行如下命令，查找系统中的无属主文件。

find / -nouser -o -nogroup

根据文件的UID和GID创建相应的用户和用户组，或者修改已有用户的UID、用户组的 GID以适配，设置文件属主，避免无属主文件给系统带来安全隐患。

16.7 设置umask

建议用户将主机（包括宿主机）和容器中的umask设置为0027及以上，提高安全性。

以设置umask为0077为例，具体操作如下所示。

步骤1 以root用户登录服务器，编辑“/etc/profile”文件。

vim /etc/profile

步骤2 在“/etc/profile”文件末尾加上umask 0077，保存并退出。

步骤3 执行如下命令使配置生效。

source /etc/profile

----结束

---

## 17 附录A：参考信息

17 附录A：参考信息

17.1 参数说明

17.2 相关信息记录路径

17.3 操作系统兼容性说明

17.4 运行依赖列表

17.5 账号口令复杂度要求

17.6 公网地址

17.1 参数说明

本章节介绍了run格式软件包相关参数说明，run格式软件包支持通过命令行参数进行一键式安装，各个命令之间可以配合使用，用户根据安装需要选择对应参数，所有参数都是可选参数。

安装命令格式： ./xxx.run [options]

详细参数请参见表17-1。

须知

- 如果通过./xxx.run --help命令查询出的参数未在如下表格中解释，则说明该参数为预留参数或适用于其他产品类型，用户无需关注。

- 以下参数未展示在--help参数中，用户请勿直接使用。

-  --xwin：使用xwin模式运行。

-  --phase2：要求执行第二步动作。

表17-1 参数说明

| 参数 | 说明 |
| --- | --- |
| --help \| -h | 查询帮助信息。 |
| --info | 查询软件包构建信息。 |
| --list | 查询软件包文件列表。 |
| --check | 检查软件包的一致性和完整性。 |
| --quiet \| -q | 静默安装或升级，跳过交互式信息，需配合--install或--upgrade参数使用。 使用此参数安装或升级时，将默认同意《CANN软件用户许可协议2.0》。 |
| --nox11 | 不使用x11模式运行。 |
| --noexec | 不执行安装脚本。配套--extract=<path>使用，格式为：--noexec --extract=<path>。 |
| --extract=<path> | 解压软件包中的文件到指定目录。使用该参数时，用户无需手动建立指定的目录，解压过程中会自动创建，例如：--noexec --extract=./package，则命令执行后会自动将解压后的内容放在package目录。 |
| --tar arg1 [arg2 ...] | 对软件包执行tar命令，使用tar后面的参数作为命令的参数。例如执行--tar xvf命令，解压run安装包的内容到当前目录。 |
| --install | 安装软件包。后面可以指定安装路径--install-path=<path>，也可以不指定安装路径，直接安装到默认路径下。 |
| --devel | 仅驱动&Toolkit合一包、Toolkit、ops支持使用该参数。 按照开发模式安装软件包，即只安装开发环境需安装的文件。 |
| --full | 仅软件包Toolkit支持使用该参数。 支持在无驱动场景下实现全量安装。 |

| 参数 | 说明 |
| --- | --- |
| --install-path=<path> | 指定操作路径，需配合安装--install、升级--upgrade和卸载--uninstall参数使用。 当环境上已存在全局配置文件 “ascend_cann_install.info”时，该参数指定的路径会自动重置该文件中的安装路径，并在原路径下创建时间戳文件夹，备份旧配置文件。 可在如下目录查看是否存在全局配置文件 “ascend_cann_install.info”：; • root用户：/etc/Ascend; • 非root用户：${HOME}/Ascend 若不指定，将安装到默认路径下：; • 若使用root用户安装，默认安装路径为：/usr/local/Ascend。; • 若使用非root用户安装，则默认安装路径为：${HOME}/Ascend。 若通过该参数指定了安装目录，root用户需要对指定的安装路径有755权限，非root用户需要750权限。 |
| --install-for-all | 安装或升级时，允许其他用户具有安装用户组的权限。 当安装或者升级携带该参数时，支持安装用户属组内其他用户使用CANN运行业务，会放宽目录权限，存在被篡改的安全风险，请谨慎使用。 该参数需要与--install、--devel、--upgrade等其中一个参数配合使用，例如： ./xxx.run --install --install-for-all |
| --force | 强制安装、升级命令。当安装、升级检测不通过导致安装或升级失败时，则会提示用户使用该参数跳过安装检测，使用后方可安装或升级成功。 该参数需要配合--install、--upgrade、--devel或--full一起使用。 |
| --torch_atb | 仅软件包nnal支持使用该参数。 安装Python库时使用，需配合--install和--upgrade参数使用。 需注意，Python库会安装在Python的site-packages目录下，示例路径：“/usr/local/python3.10/lib/python3.10/site-packages”，可执行如下命令查看已安装Python库版本。 pip3 list |
| --feature | 仅软件包Toolkit和ops支持使用该参数，当前版本配置该参数暂不生效。 |
| --whitelist=<feature_type > | 可选安装白名单，用于在执行安装或升级的时候指定部分可选安装特性，需根据参数功能配合--install和--upgrade一起使用。 仅驱动&Toolkit合一包支持使用的取值。; • toolkit：仅安装合一包中的Toolkit包。; • driver：仅安装合一包中的驱动包。; • all：同时安装驱动&toolkit包。 仅软件包Toolkit支持使用的参数。; • nnae：用于支持离线推理、在线推理、训练以及IR构图场景。; • nnrt：用于支持离线推理场景，主要用于应用程序的模型推理。; • hccl：主要用于多机多卡推理场景。; • hccl-only：仅安装hccl基础依赖包。; • atc：仅安装ATC转换工具特性，用于支持模型编译、 模型转换。; • devtools：仅安装开发工具包，主要为调测、仿真工具。 仅软件包ops支持使用的参数。 nnrt：用于支持离线推理场景，主要用于应用程序的模型推理。 仅软件包nnal支持使用的参数。; • atb：只安装ATB加速库。; • sip：只安装SiP加速库。; • all：同时安装ATB加速库和SiP加速库。 |
| --upgrade | 升级已安装的软件，支持在低版本升级至高版本场景下使用。 如果需要从高版本回退至低版本，需卸载高版本后重新安装所需版本。 驱动&Toolkit合一包不支持使用该参数。 |
| --feature-list=<feature> | 仅软件包Toolkit支持使用该参数。 指定升级特性。仅支持升级使用，参数仅支持输入 “Acclibs”（独立升级算子包），如“--feature-list=Acclibs”。 该参数需要配合“--upgrade”一起使用。 说明推荐用户全量升级。 |
| --uninstall | 卸载已安装的软件。 |
| --type=<package_type> | 仅软件包ops支持使用该参数。 指定已安装的CANN软件包类型，用于在执行安装（--install）时指定跟随Toolkit安装，以识别到具体的安装目录。该参数需要配合--install或--uninstall或--upgrade一起使用。 |
| --version | 查询版本信息。 |

17.2 相关信息记录路径

CANN软件包在安装过程中会生成相关配置、日志信息等，文件存放路径如表17-2所示。

其中<arch>表示CPU架构，${HOME}为当前用户目录。

说明

请参考本文档正确安装和使用CANN软件，不建议将CANN安装在共享磁盘后，通过挂载的方式使用CANN，因为CANN对文件系统有文件锁的依赖，部分共享存储不支持文件锁，可能导致任务拉起失败。

表17-2 信息记录路径

| 信息说明 | 路径 |
| --- | --- |
| 软件包安装详细日志路径 | 如下为软件包默认安装路径，若指定了其他路径，请根据实际替换。 以软件包Toolkit为例：; • root用户：“/var/log/ascend_seclog/ascend_toolkit_install.log”; • 非root用户：“${HOME}/var/log/ascend_seclog/ascend_toolkit_install.log” 安装日志文件大小超过50MB时，会自动在当前路径下转存为备份文件，例如转存为 ascend_toolkit_install_bak.log。 |
| 安装后软件包版本、CPU架构和安装路径等信息的记录路径 | 如下为软件包默认安装路径，若指定了其他路径，请根据实际替换。 以软件包Toolkit为例：; • root用户： “/usr/local/Ascend/cann/<arch>-linux/ascend_toolkit_install.info”; • 非root用户： “${HOME}/Ascend/cann/<arch>-linux/ascend_toolkit_install.info” |
| 软件包安装路径的记录路径 | • root用户：“/etc/Ascend/ascend_cann_install.info”; • 非root用户：“${HOME}/Ascend/ascend_cann_install.info” |
| 软件包安装时指定的安装参数 （如--install-for-all、--whitelist等）的记录路径 | 如下为软件包的默认安装路径，若指定了其他路径，请根据实际替换。; • root用户： Toolkit：“/usr/local/Ascend/cann/<arch>-linux/install.conf”; • 非root用户： Toolkit：“${HOME}/Ascend/cann/<arch>-linux/install.conf” |
| 自定义算子包默认安装路径 | 如下为软件包默认安装路径，若指定了其他路径，请根据实际替换。 以软件包Toolkit为例：; • root用户：“/usr/local/Ascend/cann/opp/vendors”，该目录权限为755。; • 非root用户：“${HOME}/Ascend/cann/opp/vendors”，非root用户使用--install-for-all参数安装时，该目录权限为755。不带--install-for-all参数安装OPP时，该目录权限为750。 如果权限不足导致自定义算子包安装失败，可通过算子包的安装用户修改vendors目录权限来解决。自定义算子包详细信息请参考《CANN TBE&AI CPU算子开发》。 |

17.3 操作系统兼容性说明

各硬件产品对应物理机部署场景支持的操作系统和内核版本要求请参考兼容性查询助手。

各硬件产品对应虚拟机部署场景支持的操作系统请参考表17-3，指导文档中提供的操作系统为已验证过的版本，具体请以实际获取的操作系统镜像版本为准。

表17-3 虚拟机支持的操作系统

| 产品型号 | 虚拟机部署 |
| --- | --- |
| Atlas 350加速卡 | 《Atlas 350 加速卡 25.7.0 NPU驱动和固件安装指南》的“虚拟机安装与卸载” |
| Atlas 850超节点 Atlas 850E超节点 | 不支持 |
| Atlas 650服务器 Atlas 650E服务器 | 不支持 |
| Atlas 950 SuperPoD超节点 | 不支持 |
| A200T A3 Box8 Atlas 900 A3 SuperPoD | 请参考《Atlas A3 中心推理和训练硬件 26.1.x NPU驱动和固件安装指南》的“虚拟机安装与卸载”章节 |
| Atlas 800I A2 Atlas 800T A2 Atlas 900 A2 PoDAtlas 900 A2 PoDcAtlas 200T A2 Box16 A200I A2 Box | 请参考《Atlas A2 中心推理和训练硬件 26.1.x NPU驱动和固件安装指南》中的“虚拟机安装与卸载”章节 |
| Atlas 300I Pro Atlas 300V Pro Atlas 300I Duo Atlas 300V | 请参考《Atlas 中心推理卡 26.1.x NPU驱动和固件安装指南》 的“虚拟机安装与卸载”章节 |
| A800-9000 A800-9010 A900-9000 | 请参考《Atlas 中心训练服务器 26.1.x NPU驱动和固件安装指南》的“虚拟机安装与卸载”章节 |
| A300T-9000 Atlas 300T Pro | 不支持 |
| Atlas 200I A2（EP 场景） | 请参考《Atlas 200I A2 加速模块 26.0.RC1及以上 NPU驱动和固件安装指南（EP场景）》的“虚拟机安装与卸载”章节 |
| Atlas 200I SoC A1 | 不支持 |

各硬件产品对应容器部署场景支持的操作系统请参考表17-4，指导文档中提供操作的系统为已验证过的版本，具体请以实际获取的操作系统镜像版本为准。

表17-4 容器支持的操作系统

| 产品型号 | 容器部署 |
| --- | --- |
| Atlas 350加速卡 | 《Atlas 350 加速卡 25.7.0 NPU驱动和固件安装指南》的“容器内安装与卸载” |
| Atlas 850超节点 Atlas 850E超节点 | 请访问Atlas 850E产品页获取产品文档，具体请参考《Atlas 850 超节点 25.6.RC1 NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |
| Atlas 650服务器 Atlas 650E服务器 | 《Atlas 650E 服务器 25.6.RC1 NPU驱动和固件安装指南》的 “容器内安装与卸载” |
| Atlas 950 SuperPoD超节点 | 《Atlas 950 SuperPoD 液冷超节点 25.1.RCx NPU驱动和固件安装指南》的“容器内安装与卸载” |
| A200T A3 Box8 Atlas 800I A3 Atlas 800T A3 Atlas 900 A3 SuperPoD | 请参考《Atlas A3 中心推理和训练硬件 26.1.x NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |
| Atlas 800I A2 Atlas 800T A2 Atlas 900 A2 PoDAtlas 900 A2 PoDcAtlas 200T A2 Box16 A200I A2 Box | 请参考《Atlas A2 中心推理和训练硬件 26.1.x NPU驱动和固件安装指南》中的“容器内安装与卸载”章节 |
| Atlas 300I Pro Atlas 300V Pro Atlas 300I Duo Atlas 300V | 请参考《Atlas 中心推理卡 26.1.x NPU驱动和固件安装指南》 的“容器内安装与卸载”章节 |
| A800-9000 A800-9010 A900-9000 | 请参考《Atlas 中心训练服务器 26.1.x NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |
| A300T-9000 Atlas 300T Pro | 请参考《Atlas 中心训练卡 26.1.x NPU驱动和固件安装指南》 的“容器内安装与卸载”章节 |
| Atlas 200I A2（EP 场景） | 请参考《Atlas 200I A2 加速模块 26.0.RC1及以上 NPU驱动和固件安装指南（EP场景）》的“容器内安装与卸载”章节 |
| Atlas 200I SoC A1 | 请参考《Atlas 200I SoC A1核心板 25.2.x NPU驱动和固件安装指南》中“容器内运行”章节 |

17.4 运行依赖列表

须知

Python 3.7.x和Python 3.8.x版本的官方支持已经正式结束，进入日落阶段，CANN将于2027年3月30日之后的版本不再支持Python 3.7.x~3.8.x版本，建议用户升级至更高版本（Python 3.9.x~3.14.x）以确保软件长期稳定运行。

CANN软件安装和运行时需安装相关依赖，详见表17-5。

表17-5 依赖列表

| 名称 | 版本要求 |
| --- | --- |
| Python | Python 3.7.x至3.14.x版本。 如果需安装NNAL软件包的Python库，请安装Python; 3.10.x或3.11.x版本。 安装失败、版本不满足或者未包含动态库 libpython3.x.so请参考18.9 编译安装Python操作。 |
| python3-pip | 与已安装的Python版本配套使用。 |
| gcc | >=7.3.0，以系统源提供的版本为准。 |
| g++ | 与已安装gcc版本配套使用。 |
| numpy | >=1.19.2 使用时numpy版本需与已安装的Python版本配套使用。 |
| decorator | >=4.4.0 |
| sympy | >=1.5.1 |
| cffi | >=1.12.3 |
| attrs cython pyyaml pathlib2 protobuf scipy requests psutil absl-py | 无版本要求，安装的版本以pip源为准。 |

17.5 账号口令复杂度要求

账号口令至少满足如下要求：

1. 口令长度至少8个字符。

2. 口令必须包含如下至少两种字符的组合：

– 一个小写字母

– 一个大写字母

– 一个数字

– 一个特殊字符：`~!@#$%^&*()-_=+\|[{}];:'",<.>/?和空格

3. 口令不能和账号一样。

17.6 公网地址

CANN源码包含开源软件和公网URL，主要用于下载相关软件包时的相关协议和分析迁移工具中提供的性能调优建议：

CANN 公网地址.xlsx

---

## 18 附录B：常用操作

18 附录B：常用操作

18.1 快速安装FAQ

18.2 安装驱动源码编译所需依赖

18.3 在边缘设备上部署

18.4 在非昇腾设备上安装CANN

18.5 离线安装CANN软件

18.6 安装、回退和卸载CANN冷补丁包

18.7 安装、升级和卸载CANN软件包（适用于deb格式）

18.8 安装、升级和卸载CANN软件包（适用于rpm格式）

18.9 编译安装Python

18.10 编译安装gcc

18.11 查询软件包版本信息

18.12 设置用户有效期

18.1 快速安装FAQ

CANN快速安装提供了安装驱动、Toolkit、ops算子包，以及安装后验证的操作步骤， 帮助您迅速部署CANN环境。

在CANN快速安装中，稳定版本为核心功能完善，稳定性较高的版本，Weekly版本为提供新特性，供开发者提前试用的版本。请根据需求进行选择。

CANN 部署时，Toolkit与ops软件包须一并安装，且两者安装路径相同。

本节以稳定版本为例，提供该页面的使用方式和常见问题的解决方案。

步骤1 访问CANN快速安装获取安装指令，可参考以下步骤进行筛选。

步骤2 阅读并接受《CANN软件用户许可协议2.0》。

步骤3 根据界面提示选择CANN版本和待部署环境的产品类型。

步骤4 选择CPU架构，可执行以下指令查询。

arch

步骤5 选择操作系统类型，可执行以下指令查询。

cat /etc/os-release

步骤6 选择安装方式，各安装方式的使用场景如下：

-  在线安装（Yum）和在线安装（Apt-get）：分别安装NPU驱动、Toolkit和ops 包；分别支持部分OS使用，以页面筛选结果为准。

-  在线安装（Conda）：分别安装Toolkit和ops包，若需要安装NPU驱动，请参考其他安装方式。

需注意，Conda虚拟环境的安装目录（及其所有上级目录）都需有755权限，可执行如下命令查询目录权限： ls -ld /path/to/your/directory

-  离线安装：一键安装NPU驱动&Toolkit的合一包以及ops包。

针对合一包，当前版本仅支持安装、卸载，不支持升级，默认同时安装驱动和 Toolkit，可以通过--whitelist参数指定安装，示例指令：

– 仅安装驱动： bash ./Ascend-cann_9.3.0-beta.2_linux-aarch64.run --install --whitelist=driver

– 仅安装Toolkit： bash ./Ascend-cann_9.3.0-beta.2_linux-aarch64.run --install --whitelist=toolkit

步骤7 按照界面显示执行安装命令。

安装完成后配置环境变量，并执行验证指令，验证安装是否成功。

----结束

18.2 安装驱动源码编译所需依赖

各操作系统安装驱动源码编译所需的依赖及其检查命令、安装命令可参见本节内容。

Debian系列操作系统：Debian、Ubuntu、veLinux。

表18-1

| 操作系统 | 所需依赖 | 检查依赖命令 | 安装依赖命令 |
| --- | --- | --- | --- |
| Debian | make dkms gcc linux-headers | make -v dpkg-query -s xxx; • 若回显相关软件包版本信息，表示已安装。; • 若未安装请执行安装命令。; • 对于linux-headers 软件包，检查时须在包名后添加-$(uname -r)，如 linux-headers-$(uname -r)。 | apt-get install -y xxx 对于linux-headers软件包，安装时须在包名后添加-$(uname -r)，如 linux-headers-$(uname -r)。 若安装失败，请自行在相应操作系统厂商网站获取并安装。 |
| Ubuntu |  |  |  |
| veLinux |  |  |  |

openEuler系列操作系统：openEuler、CentOS、Kylin、BC-Linux、UOS、AntOS、 CTyunOS、CULinux、Tlinux、MTOS、vesselOS、Euler。

表18-2

| 操作系统 | 所需依赖 | 检查依赖命令 | 安装依赖命令 |
| --- | --- | --- | --- |
| openEulerEuler | make dkms gcc kernel-headers kernel-devel | make -v rpm -qa \| grep xxx; • 若回显相关软件包版本信息，表示已安装；; • 若未安装请执行安装命令。; • 对于kernel-devel、 kernel-headers软件包，检查时须在包名后添加-$(uname -r)，如kernel-headers-$(uname -r)。 | yum install -y xxx 对于kernel-devel、 kernel-headers软件包， 安装时须在包名后添加-$(uname -r)，如kernel-headers-$(uname -r)。 若安装失败，请自行在相应操作系统厂商网站获取并安装。 |
| AntOS |  |  |  |
| AliOS |  |  |  |
| BCLinux |  |  |  |
| CULinux |  |  |  |
| MTOS |  |  |  |
| vesselOS |  |  |  |
| Kylin | make dkms gcc kernel-devel |  |  |
| CentOS 7.6 CentOS 8.2 | make dkms gcc kernel-headers kernel-devel elfutils-libelf-devel（仅 CentOS 8.2在 x86架构下需安装） |  |  |
| CTyunOS | make gcc kernel-devel |  |  |
| UOS | make dkms gcc kernel-devel |  |  |
| Tlinux | make、 dkms、gcc、 kernel-headers、 kernel-devel 其中Tlinux3.2 请安装make、 dkms、gcc、 kernel-tlinux4-devel、 kernel-tlinux4-headers |  |  |

针对CentOS，请参考如下内容获取内核包后再执行安装操作。

-  x86架构：单击链接kernel-headers和kernel-devel下载。

-  Arm架构：单击链接kernel-headers和kernel-devel下载。

针对使用rpm包的OS（openEuler系列），如果出现dkms安装失败，可执行如下操作步骤解决。

1. 单击dkms下载软件包。

2. 将软件包上传到服务器后，执行rpm -ivh xxx.rpm命令安装rpm包。

若出现如下报错信息。

```
error: Failed dependencies:
        elfutils-libelf-devel is needed by dkms-2.7.1-1.el7.noarch
```

可执行如下命令安装相关依赖。

yum install -y elfutils-libelf-devel

再执行rpm -ivh xxx.rpm命令安装rpm包。

18.3 在边缘设备上部署

表18-3 参考文档

| 产品型号 | 指导文档 |
| --- | --- |
| Atlas 200I A2加速模块（RC场景） | 《Atlas 200I A2 加速模块 昇腾软件安装指南》 |
| Atlas 500 A2智能小站 | 初始配置请参考《Atlas 500 A2 智能小站 用户指南》，在容器内部署运行环境具体请参考《Atlas 500 A2 智能小站 昇腾软件安装指南》。 |

18.4 在非昇腾设备上安装CANN

18.4.1 安装CANN

前提条件

-  获取软件包：

– 通过wget方式一键下载，详见安装步骤

– 单击获取链接，确认产品和版本信息后获取，并上传至安装环境的任意目录如“/home”

-  安装开发套件包前请确保安装目录可用空间大于10GB，如不满足请清理空间或更换安装目录。

安装依赖

可使用root或非root用户（非root用户需与CANN软件包安装用户保持一致）安装。如果使用非root用户安装，需要用到提权命令，请用户自行获取所需的sudo权限，使用完成后请取消涉及高危命令的权限，否则有sudo提权风险。

请参考以下操作进行安装，以下命令会安装最新版本或指定版本的依赖，关于Python 第三方库版本要求请参见17.4 运行依赖列表。

步骤1 执行命令安装所需依赖

Debian、Ubuntu、veLinux： sudo apt-get install -y gcc g++ python3 python3-pip

openEuler、CentOS、Kylin、BC-Linux、UOS、AntOS、AliOS、CTyunOS、 CULinux、Tlinux、MTOS、Euler： sudo yum install -y gcc gcc-c++ python3 python3-pip

CANN支持Python3.7.x至3.14.x版本，若安装失败、版本不满足或者未包含动态库 libpython3.x.so请参见18.9 编译安装Python操作。

步骤2 安装Python第三方库（如果使用root用户安装，请将命令中的--user删除）。

```
pip3 install attrs cython numpy decorator sympy cffi pyyaml pathlib2 psutil protobuf scipy requests absl-py
--user
```

以上命令会安装最新版本的依赖，关于Python第三方库（numpy、scipy等）需与 Python版本配套使用，具体版本要求请参见17.4 运行依赖列表。

-  若安装过程中提示pip源不可用，请参见配置pip源，完成后再执行安装命令。

-  若执行pip3 install相关命令出现报错，请参见第三方依赖安装问题解决。

----结束

安装Toolkit

须知

安装Toolkit软件前请确保安装目录可用空间大于10GB，如不满足请清理空间或更换安装目录。

步骤1 以软件包的安装用户登录安装环境。将获取到的Toolkit上传到安装环境任意路径（如

“/home/package”）。

步骤2 安装软件包（安装命令支持--install-path=<path>等参数，具体使用方式请参见参数说

明）。

bash ./Ascend-cann-toolkit_9.3.0-beta.2_linux-aarch64.run --install

如果用户未指定安装路径，则软件会安装到默认路径下，默认安装路径如下。root用户：“/usr/local/Ascend”，非root用户：“${HOME}/Ascend”，${HOME}为当前用户目录。

步骤3 配置环境变量，当前以非root用户安装后的默认路径为例，请用户根据set_env.sh的实

际路径执行如下命令。

```
# 安装Toolkit包时配置
source ${HOME}/Ascend/cann/set_env.sh
# 其中<arch>请替换为实际架构
export LD_LIBRARY_PATH=${HOME}/Ascend/cann/<arch>-linux/devlib/:$LD_LIBRARY_PATH
```

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

步骤4 安装后检查。执行如下命令查询CANN版本信息，查询结果与安装软件包的版本一致

时，则验证安装成功。

1. 进入软件包安装信息文件目录。 cd ${HOME}/Ascend/cann/<arch>-linux

其中${HOME}/Ascend为非root用户默认安装路径，请用户根据实际安装路径替换。<arch>表示CPU架构（aarch64或x86_64）。

2. 执行命令，查看version字段提供的版本信息。 cat ascend_toolkit_install.info

----结束

安装ops

CANN算子包集成一系列库文件，包括算子基础框架、算子库（包含math、nn、cv、 transformer和ras）、TBE算子、HCCL集合通信库、HIXL单边通信库和 DVPP库，具体文件包括单算子API执行（如aclnn类API）动态库/静态库文件、算子源码以及kernel 二进制文件，优化高性能计算场景下的整体运行能力。

表18-4 安装ops 算子包

| 产品类型 | 架构 | 安装命令 |
| --- | --- | --- |
| Ascend 950PR&950 DT系列产品 | aar ch | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-950-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-950-ops_9.3.0-beta.2_linux-aarch64.run --install |
|  | x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-950-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-950-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas A3系列产品 | aar ch | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-A3-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-A3-ops_9.3.0-beta.2_linux-aarch64.run --install |
|  | x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-A3-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-A3-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas A2系列产品 | aar ch x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-910b-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-910b-ops_9.3.0-beta.2_linux-aarch64.run --install wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-910b-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-910b-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas训练系列产品 | aar ch x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-910-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-910-ops_9.3.0-beta.2_linux-aarch64.run --install wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-910-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-910-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas推理系列产品 | aar ch x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-310p-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-310p-ops_9.3.0-beta.2_linux-aarch64.run --install wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-310p-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-310p-ops_9.3.0-beta.2_linux-x86_64.run --install |
| Atlas 200I/500 A2 推理产品 | aar ch x86_64 | wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-310b-ops_9.3.0-beta.2_linux-aarch64.run bash ./Ascend-cann-310b-ops_9.3.0_linux-aarch64.run --install wget https://ascend-repo.obs.cn-east-2.myhuaweicloud.com/CANN/CANN %209.3.T3/Ascend-cann-310b-ops_9.3.0-beta.2_linux-x86_64.run bash ./Ascend-cann-310b-ops_9.3.0-beta.2_linux-x86_64.run --install |

18.4.2 配置交叉编译环境

若开发环境和运行环境上的操作系统架构不同，需在开发环境中使用交叉编译工具， 并使用运行环境架构的库文件进行编译，这样编译出来的可执行文件，才可以在运行环境中执行。

例如针对运行环境为边缘设备，若使用一台X86服务器（或者PC）搭建开发环境，则需要在开发环境使用交叉编译工具和aarch64架构的库文件进行编译。

当前支持使用开发套件包中提供的交叉编译工具和Linux上支持的g++交叉编译工具进行编译，CANN已适配的操作系统（如openEuler、Ubuntu等）可以使用开发套件包中提供的交叉编译工具，未适配的操作系统和其他昇腾AI处理器，请用户自行安装g++交叉编译工具。具体如表18-5所示。

表18-5 安装交叉编译工具

| 开发环境架构 | 运行环境架构 | 编译环境配置 |
| --- | --- | --- |
| x86_64 | aarch64 | • g++交叉编译工具：请使用软件包的安装用户，在开发环境执行aarch64-linux-gnu-g++ --version 命令检查是否安装g++交叉编译工具，若已经安装则可以忽略。 安装命令示例如下（以下命令仅为示例，请用户根据实际情况替换，如果使用root用户安装依赖，请删除命令中的sudo）： sudo apt-get install g++-aarch64-linux-gnu; • 开发套件包中交叉编译工具所在路径（以非root用户默认安装路径为例）：${HOME}/Ascend/cann/toolkit/toolchain/hcc/bin。; • aarch64架构的库文件所在路径（以非root用户默认安装路径为例）：${HOME}/Ascend/cann/runtime/lib64/stub/aarch64。 |

18.5 离线安装CANN 软件

本节内容指导用户在离线场景（待安装环境无法连接网络）下，通过拷贝已下载的OS 镜像文件、依赖软件包、驱动和固件、CANN软件包至离线环境，并在离线环境上安装依赖和CANN软件。

环境要求

-  操作系统：openEuler 22.03 LTS SP4

-  磁盘空间：安装Toolkit开发套件包前请确保安装目录可用空间大于10GB，如不满足请清理空间或更换安装目录。

-  配置本地源：请参考以下示例步骤配置openEuler本地源，若已配置，请跳过。

a. 上传操作系统镜像xxx.iso文件至/home目录。

b. 新建一个挂载目录，挂载系统镜像xxx.iso文件，请注意替换为实际文件名称。 mkdir -p /mnt/iso cd /home mount xxx.iso /mnt/iso

c. 备份环境上已有源文件xxx.repo。 cd /etc/yum.repos.d mv /etc/yum.repos.d/xxx.repo /etc/yum.repos.d/xxx.repo.bak

d. 新建源文件。 vi local.repo

```
e.
在源文件local.repo中添加如下内容，保存并退出。
[openeuler]
name=openeuler
baseurl=file:///mnt/iso
enabled=1
gpgcheck=0
```

f. 更新源索引。 yum clean all && yum makecache

准备软件包

-  请参考1 准备软件包，自行下载NPU驱动和固件、CANN软件包，并复制到待安装环境的任意目录下（如“/home”）。

-  因NPU驱动和固件安装时需要部分依赖，请参考表18-6，配置本地源后，从本地 OS镜像获取依赖并安装。

表18-6 依赖列表

| 名称 | 版本要求 | 检查依赖命令 | 安装方式 |
| --- | --- | --- | --- |
| make | - | make -v rpm -qa \| grep dkms rpm -qa \| grep gcc rpm -qa \| grep kernel-headers-$(uname -r) rpm -qa \| grep kernel-devel-$(uname -r); • 若回显相关软件包版本信息，表示已安装；; • 若未安装请执行安装命令。 | 示例安装命令： yum install -y make dkms gcc kernel-headers-$(uname -r) kernel-devel-$(uname -r) |
| dkms | - |  |  |
| gcc | >=7.3.0 |  |  |
| kernel-headers | - |  |  |
| kernel-devel | - |  |  |

安装NPU 驱动和固件

请参考3 安装NPU驱动和固件（离线安装）执行安装命令。

安装CANN 软件

请参考4 安装CANN（离线安装）执行安装命令。

18.6 安装、回退和卸载CANN 冷补丁包

CANN软件包支持冷补丁升级，即支持独立升级单个或多个库文件的功能。因此发布 CANN冷补丁包。

约束

-  冷补丁仅能支持对应的基线版本或相关的冷补丁版本进行升级。

-  基于同一基线版本的冷补丁，需保证后续安装的冷补丁版本大于之前安装的冷补丁版本。

-  仅支持回退一个冷补丁版本。

-  冷补丁包提供run和rpm格式的软件包。

安装、回退影响

-  安装、回退过程禁止进行其他维护操作。

-  冷补丁包安装、回退过程中会导致业务中断。

-  冷补丁包安装、回退后，不会影响正常业务。

CANN 冷补丁包相关操作（run 格式）

CANN冷补丁包支持安装、回退等操作，用户根据实际需要选择相应参数。参数说明请参见表18-7。

以安装冷补丁为例，命令参考如下（请注意将命令中的xxx.run替换为实际包名）：

./xxx.run --install

表18-7 补丁包支持参数说明

| 参数 | 说明 |
| --- | --- |
| --help \| -h | 查询帮助信息。 |
| --version | 查询软件包版本。 |
| --info | 查询软件包构建信息。 |
| --list | 查询软件包文件列表。 |
| --check | 检查软件包的一致性和完整性。 |
| --quiet | 静默安装，跳过交互式信息。 |
| --nox11 | 不使用x11模式运行。 |
| --noexec | 不执行安装脚本。配套--extract=<path>使用，格式为：--noexec --extract=<path>。 |
| --extract=<path> | 解压软件包中文件到指定目录。使用该参数时，用户无需手动建立指定的目录，解压过程中会自动创建，例如：--noexec --extract=./package，则命令执行后会自动将解压后的内容放在package目录。 |
| --tar arg1 [arg2 ...] | 对软件包执行tar命令，使用tar后面的参数作为命令的参数。例如执行--tar xvf命令，解压run安装包的内容到当前目录。 |
| --install | 安装冷补丁包。 |
| --rollback | 回退到前一版本。 |
| --uninstall | 清除原版本冷补丁的备份库文件，不支持回退。 |

| 参数 | 说明 |
| --- | --- |
| --install-path=<path> | 指定冷补丁包安装路径。 若通过该参数指定了安装路径，运行用户需要对指定的安装路径有可读写权限。 若不指定：; • 优先读取全局配置文件“ascend_cann_install.info”中的安装路径。 可在如下目录查看是否存在该文件： – root用户：/etc/Ascend – 非root用户：${HOME}/Ascend; • 如果当前环境不存在“ascend_cann_install.info”，则将安装到默认路径下： – 若使用root用户安装，默认安装路径为：/usr/local/Ascend – 若使用非root用户安装，默认安装路径为：${HOME}/Ascend |

18.7 安装、升级和卸载CANN 软件包（适用于deb 格式）

deb格式只能在root权限下操作，非root用户需用到提权命令，请用户自行获取所需的 sudo权限。使用完成后请取消涉及高危命令的权限，否则有sudo提权风险。

安装和升级

xxx.deb包安装和升级过程一致，操作步骤参考如下：

1. 以安装用户登录服务器。

2. 安装deb包（命令中xxx.deb请根据实际软件包全名替换）。

– 若使用root用户安装，执行命令如下： dpkg -i xxx.deb

– 若使用非root用户安装，执行命令如下： sudo -E dpkg -i xxx.deb

说明

-  deb格式的CANN软件包遵循deb通用规则，安装后其他用户均可使用。如果安装驱动时未携带“--install-for-all”，并且CANN软件包运行用户为非root，则该CANN软件包运行用户所属的用户组必须和驱动运行用户所属用户组相同；如果不同，请用户自行添加到驱动运行用户组。

-  非root用户安装后，安装用户组为root用户组。

-  安装完成后可执行命令apt list | grep toolkit查询软件包安装信息。

-  deb格式的CANN软件包只支持默认路径安装，默认安装路径为“/usr/local/Ascend”。

卸载

若您获取的是xxx.deb包，卸载命令参考如下：

-  dpkg方式：

– root用户： dpkg -P ascend-cann-toolkit

– 非root用户（请自行获取所需的sudo权限）： sudo -E dpkg -P ascend-cann-toolkit

-  apt方式：

– root用户： apt remove ascend-cann-toolkit

– 非root用户（请自行获取所需的sudo权限）： sudo -E apt remove ascend-cann-toolkit

18.8 安装、升级和卸载CANN 软件包（适用于rpm 格式）

rpm格式只能在root权限下操作，非root用户需用到提权命令，请用户自行获取所需的 sudo权限。使用完成后请取消涉及高危命令的权限，否则有sudo提权风险。

安装

若您获取的是xxx.rpm的CANN软件包，安装过程参考如下：

1. 以安装用户登录服务器。

2. 安装rpm包（其中xxx.rpm请根据实际软件包全名替换）。

– 若使用root用户安装，执行命令如下： rpm -ivh xxx.rpm

– 若使用非root用户安装，执行命令如下： sudo -E rpm -ivh xxx.rpm

说明

-  rpm格式的CANN软件包遵循rpm通用规则，安装后其他用户均可使用。如果安装驱动时未携带“--install-for-all”，并且CANN软件包运行用户为非root，则该CANN软件包运行用户所属的用户组必须和驱动运行用户所属用户组相同；如果不同，请用户自行添加到驱动运行用户组。

-  非root用户安装后，安装用户组为root用户组。

-  如果用户之前已安装过同一CANN软件包，请先卸载该软件包，再执行安装操作。

-  安装完成后可执行命令yum list | grep toolkit查询软件包安装信息。

-  rpm格式的CANN软件包只支持默认路径安装，默认安装路径为“/usr/local/Ascend”。

升级

升级命令参考如下（其中xxx.rpm请根据实际软件包名称替换）：

-  root用户： rpm -Uvh xxx.rpm

-  非root用户（请自行获取所需的sudo权限）： sudo -E rpm -Uvh xxx.rpm

如果执行以上命令升级失败，并确认需要升级，则可使用“--force”强制升级。

rpm -Uvh xxx.rpm --force

卸载

若您获取的是xxx.rpm的CANN软件包，卸载命令参考如下（命令中的<arch>请根据实际架构替换）：

-  rpm方式：

– root用户： rpm -e Ascend-cann-toolkit.<arch>

– 非root用户（请自行获取所需的sudo权限）： sudo -E rpm -e Ascend-cann-toolkit.<arch>

-  yum方式：

– root用户： yum remove Ascend-cann-toolkit.<arch>

– 非root用户（请自行获取所需的sudo权限）： sudo -E yum remove Ascend-cann-toolkit.<arch>

18.9 编译安装Python

以安装Python3.9.2为例演示编译安装操作，编译前请检查系统时间，确认与当前一致后再进行编译，避免编译安装Python时陷入死循环。

编译安装其他版本的Python时，请自行替换源码包或参考Python官网进行安装。

步骤1 安装源码编译所需依赖。

```
Debian、Ubuntu、veLinux：
sudo apt-get install -y make zlib1g zlib1g-dev build-essential libbz2-dev libsqlite3-dev libssl-dev libxslt1-dev
libffi-dev openssl python3-tk
```

openEuler、CentOS、Kylin、BC-Linux、UOS、AntOS、AliOS、CTyunOS、 CULinux、Tlinux、MTOS、Euler： sudo yum install -y make zlib-devel libffi-devel openssl-devel sqlite-devel

步骤2 使用wget下载python3.9.2源码包，可以下载到安装环境的任意目录，命令为：

wget https://www.python.org/ftp/python/3.9.2/Python-3.9.2.tgz

步骤3 进入下载后的目录，解压源码包，命令为：

tar -zxvf Python-3.9.2.tgz

步骤4 进入解压后的文件夹，执行配置、编译和安装命令：

```
cd Python-3.9.2
./configure --prefix=/usr/local/python3.9.2 --with-ssl-default-suites=openssl --enable-shared CFLAGS=-fPIC
make
sudo make install
```

-  --prefix参数用于指定Python安装路径，用户根据实际情况进行修改。

-  --enable-shared参数用于编译出动态库。

步骤5 设置python3.9.2环境变量。

```
export LD_LIBRARY_PATH=/usr/local/python3.9.2/lib:$LD_LIBRARY_PATH
export PATH=/usr/local/python3.9.2/bin:$PATH
```

您也可以将以上命令写入~/.bashrc文件中，然后执行source ~/.bashrc命令使其立即生效。

步骤6 安装完成之后，执行如下命令查看安装版本，如果返回相关版本信息，则说明安装成

功。

```
python3 --version
pip3 --version
```

步骤7 配置pip源。

1. 使用软件包的安装用户，执行如下命令： cd ~/.pip

如果提示目录不存在，则执行如下命令创建：

```
mkdir ~/.pip
cd ~/.pip
```

2. 编辑pip.conf文件。

使用vi pip.conf打开pip.conf文件，写入如下内容：

```
[global]
#以华为源为例，请根据实际情况进行替换。
index-url = https://mirrors.huaweicloud.com/repository/pypi/simple
trusted-host = mirrors.huaweicloud.com
timeout = 120
```

3. 执行:wq!命令保存文件。

----结束

18.10 编译安装gcc

以安装gcc 7.3.0为例演示编译安装操作，编译安装其他版本的gcc时，请自行替换源码包或参考gcc官网进行安装。

以下步骤请在root用户下执行。

步骤1 在服务器任意目录（如“/home”）下，执行如下命令获取gcc-7.3.0.tar.gz源码包。

wget https://repo.huaweicloud.com/gnu/gcc/gcc-7.3.0/gcc-7.3.0.tar.gz

若该命令报错，用户可单击gcc-7.3.0.tar.gz源码包手动下载并上传源码包。

步骤2 安装gcc时会占用大量临时空间，请确认在tmp目录下无其他服务正在使用的临时文

件，若无，请执行下面的命令清空“/tmp”目录。

rm -rf /tmp/*

步骤3 根据系统依赖包相应的在线安装方式安装依赖。

-  openEuler系列执行如下命令安装。 yum install bzip2

-  Ubuntu系列执行如下命令安装。 apt-get install bzip2

步骤4 编译安装gcc。

1. 进入gcc-7.3.0.tar.gz源码包所在目录，解压源码包，命令为： tar -zxvf gcc-7.3.0.tar.gz

2. 进入解压后的文件夹，执行如下命令下载gcc依赖包： cd gcc-7.3.0 ./contrib/download_prerequisites

如果执行上述命令报错，需要执行如下命令在“gcc-7.3.0/”文件夹下下载依赖包：

```
wget https://gcc.gnu.org/pub/gcc/infrastructure/gmp-6.1.0.tar.bz2
wget https://gcc.gnu.org/pub/gcc/infrastructure/mpfr-3.1.4.tar.bz2
wget https://gcc.gnu.org/pub/gcc/infrastructure/mpc-1.0.3.tar.gz
wget https://gcc.gnu.org/pub/gcc/infrastructure/isl-0.16.1.tar.bz2
```

下载好上述依赖包后，执行以下命令：

./contrib/download_prerequisites

执行上述命令若显示类似如下报错：

```
gmp-6.1.0.tar.bz2: FAILED
sha512sum: WARNING: 1 computed checksum did NOT match
error: Cannot verify integrity of possibly corrupted file gmp-6.1.0.tar.bz2
```

表示可能因网络原因gmp包没有下载完全，可执行rm -rf gmp-6.1.0.tar.bz2命令删除gmp包，再执行wget https://gcc.gnu.org/pub/gcc/infrastructure/gmp-6.1.0.tar.bz2命令重新下载。再执行./contrib/download_prerequisites命令。

```
3.
执行配置、编译和安装命令：
./configure --enable-languages=c,c++ --disable-multilib --with-system-zlib --prefix=/usr/local/gcc7.3.0
make -j15    # 通过grep -w processor /proc/cpuinfo|wc -l查看cpu数，示例为15，用户可自行设置相应参
数。
make install
```

须知

– 编译耗时1小时左右，请用户耐心等待。

– 其中“--prefix”参数用于指定gcc7.3.0安装路径，用户可自行配置，但注意不要配置为“/usr/local”及“/usr”，因为会与系统使用软件源默认安装的gcc 相冲突，导致系统原始gcc编译环境被破坏。示例指定为“/usr/local/gcc7.3.0”。

步骤5 配置环境变量（请在实际需要时再进行配置）。

用户在启动在线推理或训练进程前需执行如下命令配置环境变量。

```
export LD_LIBRARY_PATH=/usr/local/gcc7.3.0/lib64:${LD_LIBRARY_PATH}
export CC=/usr/local/gcc7.3.0/bin/gcc
export CXX=/usr/local/gcc7.3.0/bin/g++
export PATH=/usr/local/gcc7.3.0/bin:${PATH}
```

其中“/usr/local/gcc7.3.0”为步骤4.3中配置的gcc7.3.0安装路径，请根据实际情况替换。

执行gcc --version命令查看gcc版本，若返回如下版本信息，表示安装成功。 gcc (GCC) 7.3.0

须知

如果用户明确需要gcc 7.3.0编译，且由于用户编译脚本等问题，无法通过环境变量控制gcc版本时，可执行如下操作，修改软链接。

```
1. 备份旧版本软链接。
mv /usr/bin/gcc /usr/bin/gcc.bak
mv /usr/bin/g++ /usr/bin/g++.bak
mv /usr/bin/c++ /usr/bin/c++.bak
mv /usr/bin/cc /usr/bin/cc.bak
2. 建立新版本软链接。
ln -s /usr/local/gcc7.3.0/bin/gcc /usr/bin/gcc
ln -s /usr/local/gcc7.3.0/bin/g++ /usr/bin/g++
ln -s /usr/local/gcc7.3.0/bin/c++ /usr/bin/c++
ln -s /usr/local/gcc7.3.0/bin/gcc /usr/bin/cc
```

3. 执行gcc --version命令查看gcc版本，若返回如下版本信息，表示配置成功。 gcc (GCC) 7.3.0

----结束

18.11 查询软件包版本信息

以下操作适用于查询驱动固件和CANN软件包的版本信息。

-  查询驱动和固件的版本信息，其中id请替换为实际的设备ID，可通过npu-smi info -l命令查看的NPU ID字段信息： npu-smi info -t board -i id

– Software Version为NPU驱动版本。

– Firmware Version为NPU固件版本。

– Compatibility为NPU驱动和NPU固件兼容性，OK为兼容，NOK为不兼容， 其他返回值以实际情况为准。

-  安装Toolkit和ops后，通过query_pkg_version.sh脚本一键查询各组件的版本信息。示例命令为非root用户的默认安装路径，请用户根据实际安装路径替换。 bash ${HOME}/Ascend/cann/query_pkg_version.sh

-  安装NNAL后，执行示例命令查看版本信息。

– ATB加速库： cat ${HOME}/Ascend/nnal/atb/latest/version.info

– SiP加速库： cat ${HOME}/Ascend/nnal/asdsip/latest/version.info

18.12 设置用户有效期

为保证用户的安全性，应设置用户的有效期，使用系统命令chage来设置用户的有效期。

命令为：

chage [-m mindays] [-M maxdays] [-d lastday] [-I inactive] [-E expiredate] [-W warndays] user

相关参数请参见表18-8。

表18-8 设置用户有效期

| 参数 | 参数说明 |
| --- | --- |
| -d --lastday | 上一次更改的日期。 |
| -E --expiredate | 用户到期的日期。超过该日期，此用户将不可用。 |
| -h --help | 显示命令帮助信息。 |
| -i --iso8601 | 使用ISO 8601格式（YYYY-MM-DD）显示日期。 |
| -I --inactive | 停滞时期。过期指定天数后，设定密码为失效状态。 |
| -l --list | 列出当前的设置。由非特权用户来确定口令或账户何时过期。 |
| -m --mindays | 口令可更改的最小天数。设置为“0”表示任何时候都可以更改口令。 |
| -M --maxdays | 口令保持有效的最大天数。设置为“-1”表示可删除这项口令的检测。设置为“99999”，表示无限期。 |
| -R --root | 将命令执行的根目录设置为指定目录。 |
| -W --warndays | 用户口令到期前，提前收到警告信息的天数。 |

说明

-  日期格式为YYYY-MM-DD，如chage -E 2017-12-01 test表示用户test的账号在2017-12-01 过期。

-  User必须填写，填写时请替换为具体用户，默认为root用户。

举例说明：修改用户test的有效期为90天。

chage -M 90 test

---

## 19 附录C：安装故障处理

19 附录C：安装故障处理

19.1 环境配置与系统兼容性问题

19.2 驱动安装问题

19.3 CANN安装问题

19.4 第三方依赖安装问题

19.5 运行时业务问题

19.1 环境配置与系统兼容性问题

19.1.1 Python 版本不一致导致的问题

问题描述

普通用户下，如果用户的其他软件依赖的Python版本和要求的Python版本不一致，可能会出现问题。

解决措施

建议使用Python虚拟环境，将软件包安装与系统隔离开来。

19.1.2 检查源或者安装依赖时，报错“No module named 'dnf'”

问题描述

执行yum makecache或yum install -y xxx安装某个依赖包命令，显示如下错误：

```
Traceback (most recent call last):
  File "/usr/bin/yum", line 57, in <module>
    from dnf.cli import main
ModuleNotFoundError: No module named 'dnf'
```

可能原因

yum依赖于系统默认的Python3版本，用户自行下载安装的Python3版本不支持yum。

解决措施

-  将写入“~/.bashrc”文件中的Python环境变量删除，操作步骤如下：

a. 在服务器任意目录下执行vi ~/.bashrc命令，删除Python环境变量。类似如下内容（以下仅为示例，请用户根据现场实际Python环境变量进行删除）： export LD_LIBRARY_PATH=/usr/local/python3.7.5/lib:$LD_LIBRARY_PATH export PATH=/usr/local/python3.7.5/bin:$PATH

b. 删除后，执行如下命令使其生效。 source ~/.bashrc

-  若用户是使用的export方式设置Python环境变量，该种方式设置的环境变量只在当前窗口有效，则用户重新打开另一个窗口执行yum相关命令即可。

说明

在另一个窗口执行完yum命令后，请用户注意回到之前的窗口进行操作，避免使用的 Python环境错误。

19.1.3 使用glibc 2.28 版本运行业务调用malloc 接口出现Core Dump 问题

问题描述

在glibc 2.28版本的Docker环境中运行视频解析、目标识别相关业务时出现Core Dump，通过排查堆栈信息，实际为调用glibc的malloc接口时出现异常，堆栈信息如
图1所示。

图19-1 堆栈信息

解决措施

因glibc 2.28版本存在bug引发该问题，glibc 2.29版本现已修复，用户可以在执行业务之前，通过设置环境变量的方式修改malloc接口，配置命令如下：

export GLIBC_TUNABLES=glibc.malloc.tcache_count=0

19.2 驱动安装问题

19.2.1 创建UID 和GID 为1000 的驱动运行用户HwHiAiUser 失败

问题描述

创建UID和GID为1000的驱动运行用户HwHiAiUser失败，回显如下：

groupadd:GID '1000' already exists

可能原因

该UID和GID被占用。

解决措施

步骤1 执行如下命令查看占用1000的用户。

cat /etc/passwd | grep 1000

回显如下，表示1000被st用户（该用户仅为示例，请用户以实际回显内容为准）占用。

st:x:1000:1000:st:/home/st:/bin/bash

步骤2 执行如下命令修改该用户的GID和UID（1002仅为示例）。

```
usermod -u 1002 st
groupmod -g 1002 st
```

执行cat /etc/passwd | grep 1000命令，无回显信息，再执行cat /etc/passwd | grep 1002命令，回显如下信息表示修改成功。 st:x:1002:1002:st:/home/st:/bin/bash

步骤3 执行如下命令创建UID和GID为1000的驱动运行用户HwHiAiUser。

```
groupadd -g 1000 HwHiAiUser
useradd -g HwHiAiUser -u 1000 -d /home/HwHiAiUser -m HwHiAiUser -s /bin/bash
```

----结束

19.2.2 执行命令安装驱动时报错“The list of missing tools:lspci,ifconfig”

问题描述

执行命令安装驱动时报如下错误信息：

[ERROR]The list of missing tools: lspci,ifconfig

可能原因

缺少lspci和ifconfig命令工具。

解决措施

执行如下命令安装。

-  Debian、Ubuntu、veLinux： apt-get install -y net-tools pciutils

-  openEuler、CentOS、Kylin、BC-Linux、UOS、AntOS、AliOS、CTyunOS、 CULinux、Tlinux、MTOS、Euler： yum install -y net-tools pciutils

说明

ifconfig命令在net-tools安装包内，lspci命令在pciutils安装包内。

19.2.3 驱动安装出现报错“Dkms install failed”和 “Driver_ko_install failed”

问题描述

驱动安装过程中出现类似如下报错。

```
[ERROR]Dkms install failed, details in : /var/log/ascend_seclog/ascend_install.log.
[ERROR]Driver_ko_install failed, details in : /var/log/ascend_seclog/ascend_install.log.
```

可能原因

-  由于dkms工具问题导致驱动编译失败后残留dkms相关文件。

-  由于gcc版本原因导致驱动编译失败。

解决措施

步骤1 进入“/var/lib/dkms”目录。

cd /var/lib/dkms

步骤2 删除“davinci_ascend”目录。

rm -rf davinci_ascend

步骤3 重新安装驱动。若依旧报错，请用户执行如下操作解决。

以编译安装gcc7.3.0版本为例，执行如下命令建立软链接控制gcc版本，其他gcc版本请根据实际安装路径进行替换。

```
1.
备份旧版本软链接。
mv /usr/bin/gcc /usr/bin/gcc.bak
mv /usr/bin/g++ /usr/bin/g++.bak
mv /usr/bin/c++ /usr/bin/c++.bak
mv /usr/bin/cc /usr/bin/cc.bak
2.
建立新版本软链接。
ln -s /usr/local/gcc7.3.0/bin/gcc /usr/bin/gcc
ln -s /usr/local/gcc7.3.0/bin/g++ /usr/bin/g++
ln -s /usr/local/gcc7.3.0/bin/c++ /usr/bin/c++
ln -s /usr/local/gcc7.3.0/bin/gcc /usr/bin/cc
```

----结束

19.3 CANN 安装问题

19.3.1 安装run 包失败，日志中报错“usergroup=root not right!”

问题描述

安装run包失败，日志中报错“usergroup=root not right!”。

图19-2 报错截图

可能原因

使用非root用户登录环境，切换至root用户执行安装操作时，切换后系统环境变量 USER值仍为登录环境的非root用户。

解决措施

执行如下命令，手动将USER环境变量设置为实际执行安装的用户后，再进行安装：

export USER=root

19.3.2 安装run 包时，日志中报错“Not enough space”

问题描述

安装CANN软件包时，日志中报错“Not enough space left in /tmp_extract_path （427500 KB） to decompress ./run_package/*.run（640852 KB）”。

可能原因

因为CANN软件包安装时所需空间较大，安装CANN软件包时，会自动解压到临时目录 （默认目录为$HOME）。若临时目录空间不足，将导致安装中止。

解决措施

可以通过设置TMPDIR环境变量，将临时目录指定为磁盘空间较大的目录。配置完成后，执行安装操作，示例命令如下:

export TMPDIR=/path/to/directory

/path/to/directory请替换为临时文件夹的路径，设置前确保文件夹是存在的，并且有足够的权限来创建和访问文件。如果设置为无效路径，则默认解压至$HOME下。

19.3.3 安装Toolkit 包时，报错Can not combine '--user' and '--target'

问题描述

安装Toolkit包时报错“ERROR: Can not combine '--user' and '--target'”。

可能原因

CANN包通过pip安装组件时，pip install可能同时配置了--user或--target，导致报错。

解决措施

步骤1 执行以下命令打开pip配置文件。

vim ~/.pip/pip.conf

步骤2 将配置文件中的user配置选项修改为user = false。

步骤3 修改完成后执行:wq!命令保存文件并退出。

步骤4 重新执行CANN安装操作。

----结束

19.3.4 CentOS 7.6 容器镜像内安装CANN 包报错 “which:command not found”

问题描述

在CentOS 7.6容器镜像内安装CANN软件包的时候，报错“which:command not found”，导致安装中止。

图19-3 报错截图

可能原因

CANN软件包中部分组件依赖Linux工具which进行安装，但CentOS 7.6上默认未安装 which，导致安装失败。

解决措施

执行如下命令，安装which，安装完成后继续执行CANN软件包的安装命令。

yum install -y which

19.3.5 安装CANN 包时报错pip3:command not found

问题描述

安装CANN软件包的时候，报错pip3:command not found，导致安装中止。

图19-4 报错截图

可能原因

CANN软件包中部分组件依赖pip3进行安装，但当前环境pip3命令不生效，可能是未配置相关环境变量。

解决措施

以配置Python3.7.5环境变量为例，请根据实际情况修改Python所在路径。

```
#用于设置python3.7.5库文件路径
export LD_LIBRARY_PATH=/usr/local/python3.7.5/lib:$LD_LIBRARY_PATH
#如果用户环境存在多个python3版本，则指定使用python3.7.5版本
export PATH=/usr/local/python3.7.5/bin:$PATH
```

通过以上export方式设置环境变量，该种方式设置的环境变量只在当前窗口有效。

您也可以通过将以上命令写入~/.bashrc文件中，然后执行如下命令，使上述环境变量永久生效。

source ~/.bashrc

注意如果后续您有使用环境上其他Python版本的需求，则不建议将以上命令写入到 ~/.bashrc文件中。

19.3.6 安装软件包时提示解压失败

问题描述

安装软件包的时候提示解压失败报错信息示例如下，导致安装中止。

```
Extraction failed.
... Decompression failed.
```

可能原因

常见OS中会自带tar命令，所以本文档中只提供了最小化安装依赖的步骤，但是部分极简OS镜像中可能未默认安装tar，导致CANN软件安装中止。

解决措施

执行如下命令安装报错提示的依赖：

-  Debian、Ubuntu、veLinux： apt-get install -y tar

-  openEuler、CentOS、Kylin、BC-Linux、UOS、AntOS、CTyunOS、CULinux、 Tlinux、MTOS、vesselOS、Euler： yum install -y tar

19.3.7 容器里安装CANN 时报错提示“Cannot fork”

问题描述

在Ubuntu系统的容器里安装CANN软件包时，出现报错提示“Cannot fork”。

解决措施

步骤1 执行如下命令检查软链接指向的文件是否为dash。

ls -l /bin/sh

步骤2 如果回显为dash，执行如下命令，将/bin/sh链接修改为/bin/bash，修改后重新执行

安装命令。

ln -sf /bin/bash /bin/sh

回显示例如下：

----结束

19.4 第三方依赖安装问题

19.4.1 pip3 install scipy 报错

问题描述

安装scipy时，提示如下错误信息。

图19-5 错误信息

可能原因

报错信息提示在/usr/lib64目录下找不到lapack和blas的库，但是实际在该目录下能找到，应该是识别不到so.3的库。

解决措施

创建liblapack.so.3和libblas.so.3对应的so的软链接。

```
使用软件包的安装用户，执行如下命令：
cd /usr/lib64
ln -s libblas.so.3 libblas.so
ln -s liblapack.so.3 liblapack.so
```

19.4.2 pip3 install numpy 报错

问题描述

安装依赖时，使用pip3 install numpy命令安装时报错“Could not build wheels for numpy which use PEP 517 and cannot be install directly”，提示信息如下：

可能原因

CentOS等系统默认安装的gcc版本较低，导致numpy安装失败。

解决措施

执行如下命令安装：

```
export CFLAGS=-std=c99
pip3 install numpy==1.19.2
```

19.4.3 pip3 安装报错lsb_release 异常

问题描述

安装依赖时，使用pip3 install xxx命令安装相关软件时报错 “subprocess.CalledProcessError:Command '('lsb_release', '-a')' return non-zero exit status 1”，提示信息如下：

可能原因

用户自行编译安装的python3.7.5在执行subprocess模块时，提示找不到lsb_release.py 模块，用户自行编译安装的python3.7.5的lib路径是“/usr/local/python3.7.5/lib/python3.7/”，该路径下没有lsb_release.py模块，因此会报错。

解决措施

步骤1 查找缺失文件“lsb_release”，使用如下命令：

find / -name lsb_release

执行上述命令后，得到如下路径，以下仅为示例，用户实际可能有差别： /usr/bin/lsb_release

步骤2 将上一步找到的“/usr/bin/lsb_release”文件备份：

mv /usr/bin/lsb_release /usr/bin/lsb_release.bak

步骤3 然后执行命令查看是否解决。

pip3 list

----结束

19.4.4 pip3 安装软件包时，出现timed out 报错

问题描述

使用pip3下载相关依赖报错，比如执行pip3 install scipy进行安装出现timed out错误，如下图所示：

可能原因

网络不稳定的情况下，下载时间长而且下载速度慢，尤其是下载numpy和scipy这种较大的包的时候socket数据通信会经常出现这个问题。

解决措施

用-i参数来指定常用的其它源，如下命令所示：

pip3 install scipy -i xxx

xxx请用户根据需求自行填写可用的源。

19.4.5 openssl-devel 安装时报错提示so 文件冲突

问题描述

运行yum install -y openssl-devel命令进行安装时，出现so文件冲突错误，如下图所示：

可能原因

原生包openssl-libs-1.1.1f-7.h1.eulerosv2r9和即将安装的openssl-SMx-libs-1.1.1f-7.eulerosv2r9包冲突。

注意：不要去强制卸载openssl-libs，因为SSL认证的服务依赖这个包，比如scp或者 SSH等服务依赖于这个包的libcrypto.so.1.1库。另外这个包丢失，会导致rpm包失效。

解决措施

步骤1 新创建一个文件夹并进入。

```
mkdir openDown
cd openDown
```

步骤2 下载openssl的rpm包，通过以下命令下载到当前文件夹。

yum install --downloadonly --downloaddir=. openssl-devel

步骤3 rpm命令强制安装。

rpm -Uvh xxx.rpm --force

----结束

19.5 运行时业务问题

19.5.1 msopgen 生成算子工程后，编译时出现ln 命令报错

问题描述

msopgen生成算子工程后，执行build.sh编译时失败，编译过程出现ln命令执行报错。

图19-6 报错截图

可能原因

当前OS的ln命令出现问题，导致编译报错。

解决措施

执行如下命令配置环境变量，让/usr/bin的优先级更高，再编译时，使用/usr/bin下的 ln命令。

export PATH=/usr/bin:$PATH

19.5.2 openEuler 22.03 上运行业务时，出现firewalld 相关soft lockup 或ksoftirqd 占用CPU 过高

问题描述

在openEuler 22.03上同时使用默认的18.09版本Docker与1.0.2版本firewalld时，运行业务出现firewalld相关soft lockup或ksoftirqd占用CPU过高的情况。

查询结果如下所示：

图19-7 查询结果1

图19-8 查询结果2

可能原因

18.09版本Docker基于iptables写入规则，1.0.2版本firewalld基于nftables写入规则， 两者无法匹配。

解决措施

编辑“/etc/firewalld/firewalld.conf”文件，将FirewallBackend字段修改为 iptables。

19.5.3 模型训练时报错“NotImplementedError: Cannot convert a symbolic Tensor to a numpy array”

问题描述

部分模型训练时，会出现报错“NotImplementedError: Cannot convert a symbolic Tensor to a numpy array”，导致模型训练失败，报错示例如下：

图19-9 报错截图

可能原因

numpy的版本过高，不支持当前模型进行训练。

解决措施

卸载当前版本的numpy，安装1.19.5版本的numpy，重新启动训练任务。

19.5.4 执行atc 转换或模型训练时，报错：fatal error: 'cstdint' file not found

问题描述

在Ubuntu 22.04上执行atc转换命令或者在CentOS 7.6上进行模型训练时，报错：fatal error: 'cstdint' file not found。

图19-10 报错截图

可能原因一

Ubuntu 22.04环境上安装了gcc的多个版本，使用CCEC编译时，会寻找默认安装路径下高版本的gcc和包含gcc的其他工具（如devtoolset-9-gcc），但gcc高版本安装时缺失了文件，导致找不到cstdint头文件。

示例定位思路如下：

步骤1 执行命令查看环境上gcc情况。

```
cd /usr/lib/gcc/aarch64-linux-gnu
ll
```

查询结果如下图所示，存在gcc11和gcc12两个安装目录。

步骤2 执行命令查询环境上的gcc版本。

dpkg -l | grep gcc

查询结果如下所示，存在gcc 11和gcc 12两个版本。

或者通过运行一个简单的c程序，使用CCEC编译，执行如下示例命令查看使用的gcc版本：

ccec -o test ./test.cc -v

查询结果如下所示，当前使用的是gcc 12版本。

步骤3 检查各版本下是否包含头文件，发现仅gcc 11版本下存在头文件，路径如下所示。

/usr/include/c++/11/cstdint

----结束

解决措施

执行如下命令，卸载环境上的gcc 12，使用已安装的gcc 11进行编译。

apt remove gcc-12 libgcc-12-dev

可能原因二

CentOS 7.6系统的默认gcc版本为4.8.5，即使用户已安装了更高版本的gcc 7.3.0，但 CCEC编译时找到了默认安装的gcc 4.8.5的cstdint头文件，导致出现兼容性问题。

解决措施

执行模型训练前，编译时使用符合版本要求的gcc 7.3.0头文件，配置如下环境变量 （aarch64和x86_64配置相同），以下配置以安装路径“/usr/local/Ascend/”，以gcc 7.3.0版本为例，请根据软件包实际安装路径和gcc版本进行修改。

```
export C_INCLUDE_PATH=/usr/local/Ascend/cann/toolkit/toolchain/hcc/aarch64-target-linux-gnu/include/c+
+/7.3.0/:/usr/local/Ascend/cann/toolkit/toolchain/hcc/aarch64-target-linux-gnu/include/c++/7.3.0/aarch64-
target-linux-gnu/
export CPLUS_INCLUDE_PATH=/usr/local/Ascend/cann/toolkit/toolchain/hcc/aarch64-target-linux-gnu/
include/c++/7.3.0/:/usr/local/Ascend/cann/toolkit/toolchain/hcc/aarch64-target-linux-gnu/include/c++/7.3.0/
aarch64-target-linux-gnu/
```
