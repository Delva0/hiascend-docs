# CANN 8.0.0 Software Installation Guide (ZH)

> Version: `CANN 8.0.0` | Sections: 13 | Source: CANN 8.0.0 Software Installation Guide (ZH) (CANN 8.0.0, official PDF)

## Table of Contents

1. 1 安装说明
2. 2 准备软件包
3. 3 准备安装和运行用户
4. 4 安装NPU驱动固件
5. 5 安装CANN（物理机/虚拟机上场景）
6. 6 安装CANN（容器场景）
7. 7 后续任务
8. 8 升级
9. 9 卸载
10. 10 安全加固
11. 11 附录A：参考信息
12. 12 附录B：常用操作
13. 13 附录C：安装故障处理

---

## 1 安装说明

1 安装说明

本文主要向用户介绍如何快速完成昇腾NPU（Neural-Network Processing Unit，神经网络处理器单元）驱动固件、CANN（Compute Architecture for Neural Networks， 异构计算架构）软件的安装。

安装方案

本文以物理机、容器、虚拟机场景介绍驱动固件和CANN软件的安装方案，物理机、 容器、虚拟机部署架构如图1-1所示。

图1-1 安装方案

以上安装方案不支持Atlas 200I A2 加速模块（RC场景）、Atlas 500 A2 智能小站，边缘设备请参考边缘设备的指导文档进行环境部署。

非昇腾设备请参考12.4 在非昇腾设备上安装CANN。

硬件配套和支持的操作系统

各硬件产品对应物理机部署场景支持的操作系统请参考兼容性查询助手。

各硬件产品对应虚拟机部署场景支持的操作系统请参考表1-1，指导文档中提供容器操作系统为已验证过的版本，具体请以实际获取的操作系统镜像版本为准。

表1-1 虚拟机支持的操作系统

| 产品型号 | 虚拟机部署 |
| --- | --- |
| Atlas 800I A2 Atlas 800T A2 Atlas 900 A2 PoDAtlas 900 A2 PoDcAtlas 200T A2 Box16 | 请参考《Atlas A2 中心推理和训练硬件 24.1.RC3 NPU驱动和固件安装指南》中的“虚拟机安装与卸载 ”章节 |
| Atlas 300I Pro Atlas 300V Pro Atlas 300I Duo Atlas 300V | 请参考《Atlas 中心推理卡 24.1.RC3 NPU驱动和固件安装指南》的“虚拟机安装与卸载”章节 |
| A800-9000 A800-9010 A900-9000 | 请参考《Atlas 中心训练服务器 24.1.RC3 NPU驱动和固件安装指南》的“虚拟机安装与卸载”章节 |
| A300T-9000 Atlas 300T Pro | 不支持 |
| Atlas 200I A2（EP 场景） | 请参考《Atlas 200I A2 加速模块 24.1.RC3 NPU驱动和固件安装指南（EP场景）》的“虚拟机安装与卸载”章节 |
| Atlas 200I SoC A1 | 不支持 |
| A300-3000 | 不支持 |
| A300-3010 | 不支持 |

各硬件产品对应容器部署场景支持的操作系统请参考表1-2，指导文档中提供容器操作系统为已验证过的版本，具体请以实际获取的操作系统镜像版本为准。

表1-2 容器支持的操作系统

| 产品型号 | 容器部署 |
| --- | --- |
| Atlas 800I A2 Atlas 800T A2 Atlas 900 A2 PoDAtlas 900 A2 PoDcAtlas 200T A2 Box16 | 请参考《Atlas A2 中心推理和训练硬件 24.1.RC3 NPU驱动和固件安装指南》中的“容器内安装与卸载 ”章节 |
| Atlas 300I Pro Atlas 300V Pro Atlas 300I Duo Atlas 300V | 请参考《Atlas 中心推理卡 24.1.RC3 NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |
| A800-9000 A800-9010 A900-9000 | 请参考《Atlas 中心训练服务器 24.1.RC3 NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |
| A300T-9000 Atlas 300T Pro | 请参考《Atlas 中心训练卡 24.1.RC3 NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |
| Atlas 200I A2（EP 场景） | 请参考《Atlas 200I A2 加速模块 24.1.RC3 NPU驱动和固件安装指南（EP场景）》的“容器内安装与卸载”章节 |
| Atlas 200I SoC A1 | 请参考《Atlas 200I SoC A1 核心板 24.1.RC3 NPU驱动和固件安装指南》的“容器内运行”章节 |
| A300-3000 | 请参考《Atlas 300I 推理卡 24.1.RC3 NPU驱动和固件安装指南（型号 3000）》的“容器内安装与卸载”章节 |
| A300-3010 | 请参考《Atlas 300I 推理卡 24.1.RC3 NPU驱动和固件安装指南（型号 3010）》的“容器内安装与卸载”章节 |

---

## 2 准备软件包

2 准备软件包

软件包下载

CANN软件包中，Toolkit、NNAE和NNRT根据业务需求选其一安装，Kernels根据业务需求可选安装。

下载本软件即表示您同意华为企业业务最终用户许可协议（EULA）的条款和条件。

表2-1 软件包清单

| 软件类型 | 软件包说明 | 软件包名称 | 获取链接 |
| --- | --- | --- | --- |
| 昇腾 NPU驱动 | 部署在昇腾AI处理器，用于管理查询昇腾AI处理器，同时为上层CANN软件提供处理器控制、资源分配等接口。 | Ascend-hdk-<chip_type>-npu-driver_<version>_linux -<arch>.run | 单击获取链接，确认产品信息和CANN 版本后，获取驱动和固件包 |
| 昇腾 NPU固件 | 固件包含昇腾AI处理器自带的 OS 、电源器件和功耗管理器件控制软件，分别用于后续加载到AI处理器的模型计算、处理器启动控制和功耗控制。 | Ascend-hdk-<chip_type>-npu-frimware_<version>.ru n |  |
| Toolkit | CANN开发套件包，在训练& 推理&开发调试场景下安装， 主要用于训练和推理业务、模型转换、算子/应用/模型的开发和编译。 | Ascend-cann-toolkit_<version>_linu x-<arch>.run | 单击获取链接，确认版本信息后获取 CANN软件包 |
| NNAE | CANN深度学习引擎包，在训练&推理场景下安装，主要用于训练和推理业务。 | Ascend-cann-nnae_<version>_linux-<arch>.run | 单击获取链接，确认版本信息后获取 CANN软件包 |
| NNRT | CANN离线推理引擎包，在边缘推理场景下安装，仅支持离线推理，主要用于应用程序的模型推理。 | Ascend-cann-nnrt_<version>_linux-<arch>.run | 单击获取链接，确认版本信息后获取 CANN软件包 |
| Kernels | CANN二进制算子包，包括单算子API执行（例如aclnn类 API）动态库/静态库文件，以及kernel二进制文件。 使用场景：; • 单算子API执行（例如 aclnn类API）场景下必须安装该软件包。; • 图模式动态shape场景下， 建议安装该软件包，安装后可提升编译性能。; • 图模式静态shape场景下， 若安装该软件包，安装后可以提升编译性能。若不安装该软件包，按照确定 shape编译新的kernel，可以提升算子执行性能。 安装时需已安装Toolkit或 NNAE或NNRT软件包，请选择运行设备对应产品类型和架构的Kernels软件包。 | Ascend-cann-kernels-<chip_type>_<version >_linux-<arch>.run | 单击获取链接，确认版本信息后获取 CANN软件包 |

说明

-  <version>表示软件版本号

-  <arch>表示CPU架构

-  <chip_type>表示处理器类型

软件数字签名验证

为了防止软件包在传递过程或存储期间被恶意篡改，下载软件包时需下载对应的数字签名文件用于完整性验证。

请单击PGP数字签名工具包获取工具包，将工具包解压后，请参考文件夹中的 《OpenPGP签名验证指南》，对下载的软件包进行PGP数字签名校验。如果校验失败，请不要使用该软件包，访问支持与服务在论坛求助或提交技术工单。

---

## 3 准备安装和运行用户

3 准备安装和运行用户

-  安装用户：安装NPU驱动固件和CANN软件包的用户。

-  运行用户：使用NPU驱动固件和在CANN上执行开发、训练和推理业务的用户。

请参考表3-1中的介绍，创建安装和运行用户。

表3-1 用户类型

| 组件 | 安装用户 | 运行用户 |
| --- | --- | --- |
| 驱动和固件 | root | root |
|  |  | 非root |
| CANN | root | 支持所有用户运行业务。 运行用户不建议为root用户属组，权限控制可能存在安全风险，请谨慎使用。 |
|  | 非root | 使用--install-for-all参数安装时，支持所有用户运行业务，未使用时，安装用户和运行用户需为同一个。 运行用户需与驱动固件的运行用户为同一个用户属组。 |

本文档示例步骤将以root安装驱动、固件和CANN，以HwHiAiUser为驱动固件运行用户和运行用户属组。

```
执行如下命令，创建HwHiAiUser用户和用户属组：
groupadd HwHiAiUser
useradd -g HwHiAiUser -d /home/HwHiAiUser -m HwHiAiUser -s /bin/bash
```

创建其他非root用户操作方法如下，如下命令请以root用户执行，<usergroup>和 <username>请自行替换为实际用户名。

1. 创建非root用户。 groupadd <usergroup> useradd -g <usergroup> -d /home/<username> -m <username> -s /bin/bash

2. 设置非root用户密码。 passwd <username>

说明

-  创建完运行用户后， 请勿关闭该用户的登录认证功能。

-  设置的口令需符合口令复杂度要求（请参见11.5 口令复杂度要求）。密码有效期为90天，您可以在/etc/login.defs文件中修改有效期的天数，或者通过chage命令来设置用户的有效期， 详情请参见12.12 设置用户有效期。

---

## 4 安装NPU驱动固件

4 安装NPU 驱动固件

物理机和容器部署场景，只需要在物理机安装NPU驱动固件。

虚拟机部署场景，除了在物理机安装NPU驱动固件外，还需要在虚拟机安装NPU驱动。

安装说明

-  首次安装场景：硬件设备刚出厂时未安装驱动，或者硬件设备前期安装过驱动固件但是当前已卸载，上述场景属于首次安装场景，需按照“驱动 > 固件”的顺序安装驱动固件。

-  覆盖安装场景：硬件设备前期安装过驱动固件且未卸载，当前要再次安装驱动固件，此场景属于覆盖安装场景，需按照“固件 > 驱动”的顺序安装固件驱动。用户可使用npu-smi info命令查询当前环境是否安装驱动。

安装驱动和固件

步骤1 以root用户登录安装环境，将驱动包和固件包上传到服务器任意目录如“/home”。

步骤2 安装驱动所需依赖。

1. 执行如下命令检查源是否可用。

Debian系列（包含Ubuntu、Debian、UOS20、UOS20 SP1操作系统）： apt-get update

如果命令执行报错或者等待时间过长，则检查网络是否连接或修改“/etc/apt/sources.list”文件为可用源（以配置华为镜像源为例，可参考华为开源镜像站中镜像源对应的配置方法操作）。

openEuler系列（包含openEuler、CentOS、Kylin、BCLinux、BC-Linux-for-Euler、UOS20 1050e、UOS20 1020e、UOS、AntOS、CTyunOS、CULinux、 Tlinux操作系统）： yum makecache

如果命令执行报错或者等待时间过长，则检查网络是否连接或修改“/etc/yum.repos.d/xxxx.repo”文件为可用源（以配置华为镜像源为例，可参考华为开源镜像站中镜像源对应的配置方法操作）。

2. 执行命令安装所需依赖

Debian系列： apt-get install -y dkms gcc linux-headers-$(uname -r)

openEuler系列：

yum install -y make dkms gcc kernel-headers-$(uname -r) kernel-devel-$(uname -r)

Tlinux由于内核进行过针对性适配，需要使用版本为8.2.1的GCC编译器，因此编译驱动前需保证8.2.1的GCC编译器已经部署。

如果出现报错，或者依赖不存在请参考12.2 安装驱动源码编译所需依赖解决。

步骤3 进入软件包所在目录，执行如下命令增加执行权限和校验软件包的一致性和完整性。

```
chmod +x Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run
chmod +x Ascend-hdk-<chip_type>-npu-firmware_<version>.run
./Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run --check
./Ascend-hdk-<chip_type>-npu-firmware_<version>.run --check
```

出现如下回显信息，表示软件包校验成功。

Verifying archive integrity...  100%   SHA256 checksums are OK. All good.

步骤4 安装驱动固件，软件包默认安装路径为“/usr/local/Ascend”。

-  执行如下命令安装驱动。 ./Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run --full --install-for-all

– 若系统出现如下关键回显信息，则表示驱动安装成功。 Driver package installed successfully!

– 若执行上述安装命令出现类似如下回显信息，请参见13.2 驱动安装缺少依赖报错解决。 [ERROR]The list of missing tools: lspci,ifconfig

– 若执行上述安装命令出现类似如下回显信息，请参见13.3 驱动安装过程中出现dkms编译失败报错解决。 [ERROR]Dkms install failed, details in : var/log/ascend_seclog/ascend_install.log. [ERROR]Driver_ko_install failed, details in : /var/log/ascend_seclog/ascend_install.log.

– 若执行上述安装命令出现缺失部分Linux工具，请根据安装过程中回显信息提示自行安装。

-  执行如下命令安装固件。 ./Ascend-hdk-<chip_type>-npu-firmware_<version>.run --full

若系统出现如下关键回显信息，表示固件安装成功。

```
Firmware package installed successfully! Reboot now or after driver installation for the installation/
upgrade to take effect
```

说明

如果驱动固件运行用户和运行用户属组未按照示例步骤创建为HwHiAiUser时，则在安装驱动和固件包时必须指定运行用户和属组，示例命令如下：

```
./Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run --full --install-
username=<username> --install-usergroup=<usergroup>
```

步骤5 执行如下命令重启系统。

reboot

步骤6 执行如下命令查看驱动加载是否成功

npu-smi info

若返回驱动相关信息说明加载成功。否则，说明加载失败。请访问支持与服务在论坛求助或提交技术工单。

----结束

---

## 5 安装CANN（物理机/虚拟机上场景）

5 安装CANN（物理机/虚拟机上场景）

5.1 安装依赖

5.2 安装CANN软件包

5.1 安装依赖

前提条件

-  用户需已安装支持的操作系统，具体请参考硬件配套和支持的操作系统。

-  在OS上安装依赖前需确认服务器已连接网络。

-  安装CANN软件（Toolkit和NNAE软件包）前需安装相关依赖，请根据不同类型的操作系统，选择对应的命令安装CANN软件包所需依赖。

Debian系列操作系统包括：Ubuntu、Debian、UOS20、UOS20 SP1。

openEuler系列操作系统包括：openEuler、CentOS、Kylin、BCLinux、BC-Linux-for-Euler、UOS20 1050e、UOS20 1020e、UOS、AntOS、CTyunOS、 CULinux、Tlinux。

检查源

请在root用户下执行如下命令检查源是否可用。

Debian系列： apt-get update

如果命令执行报错或者等待时间过长，则检查网络是否连接或修改“/etc/apt/sources.list”文件为可用源（以配置华为镜像源为例，可参考华为开源镜像站中镜像源对应的配置方法操作）。

openEuler系列： yum makecache

如果命令执行报错或者等待时间过长，则检查网络是否连接或修改“/etc/yum.repos.d/xxxx.repo”文件为可用源（以配置华为镜像源为例，可参考华为开源镜像站中镜像源对应的配置方法操作）。

配置最大线程数

训练场景下，OS的最大线程数可能不满足训练要求，需执行以下命令修改最大线程数为无限制。

1. 以root用户登录安装环境。

2. 配置环境变量，修改线程数为无限制，编辑“/etc/profile”文件，在文件的最后添加如下内容后保存退出： ulimit -u unlimited

3. 执行如下命令使环境变量生效。 source /etc/profile

安装依赖

步骤1 以安装用户登录服务器，根据操作系统类型，以root用户为例执行如下命令安装依赖

软件，非root用户在命令前添加sudo（请自行获取所需的sudo权限，安装完成后请取消涉及高危命令的权限，否则有sudo提权风险）。

Debian系列： apt-get install -y gcc make net-tools python3 python3-dev python3-pip

openEuler系列： yum install -y gcc make net-tools python3 python3-devel python3-pip

当前命令会安装最新版本的依赖，更多版本要求请参考11.3 依赖列表。

步骤2 检查系统是否安装满足版本要求的Python开发环境（支持Python3.7.x至3.11.4版

本）。

```
python3 --version
pip3 --version
```

符合要求则执行下一步，若未安装或者版本不满足请参考12.9 编译安装Python3.7.5 操作。

步骤3 执行如下命令安装所需的Python第三方库：

```
root用户安装，执行如下命令：
pip3 install attrs cython numpy==1.24.0 decorator sympy cffi pyyaml pathlib2 psutil protobuf==3.20 scipy
requests absl-py
```

非root用户安装，执行如下命令：

```
pip3 install attrs cython numpy==1.24.0 decorator sympy cffi pyyaml pathlib2 psutil protobuf==3.20 scipy
requests absl-py --user
```

若源不可以用，请参考配置pip源，完成后再执行安装命令。当前命令会安装最新或指定版本的依赖，若安装报错或更多版本要求请参考11.3 依赖列表安装。

----结束

5.2 安装CANN 软件包

使用安装用户登录服务器，将待安装的CANN软件包上传到安装环境任意路径（如“/home”）后，执行安装步骤。本章节下述安装步骤均以root用户默认安装路径/usr/local/Ascend为例，请用户根据实际安装路径替换（更改默认安装路径需使用--install-path参数，使用方式参见11.1 参数说明）。

安装Toolkit 开发套件包

CANN开发套件包，在训练&推理&开发调试场景下安装，主要用于训练和推理业务、 模型转换、算子/应用/模型的开发和编译。

须知

安装Toolkit软件前请确保安装目录可用空间大于7G，如不满足请清理空间或更换安装目录。

步骤1 增加对软件包的可执行权限，校验软件包安装文件的一致性和完整性。

```
chmod +x Ascend-cann-toolkit_<version>_linux-<arch>.run
./Ascend-cann-toolkit_<version>_linux-<arch>.run --check
```

出现如下回显信息，表示软件包校验成功。

Verifying archive integrity...  100%   SHA256 checksums are OK. All good.

步骤2 安装软件包。

./Ascend-cann-toolkit_<version>_linux-<arch>.run --install

执行以上命令会打屏展示华为企业业务最终用户许可协议（EULA）的条款和条件，请输入Y或y同意协议，继续安装流程。

安装完成后，若显示如下信息，则说明软件安装成功： xxx install success

xxx表示安装的实际软件包名。

步骤3 配置环境变量，请根据set_env.sh的实际安装路径进行替换。

source /usr/local/Ascend/ascend-toolkit/set_env.sh

步骤4 安装后检查。执行如下命令查询CANN版本信息，查询结果与安装软件包的版本一致

时，则验证安装成功。

1. 进入软件包安装信息文件目录，请用户根据实际安装路径替换。<arch>表示CPU 架构（aarch64或x86_64）。 cd /usr/local/Ascend/ascend-toolkit/latest/<arch>-linux

2. 执行以下命令获取版本信息。 cat ascend_toolkit_install.info

----结束

安装NNAE 深度学习引擎包

CANN深度学习引擎包，在训练&推理场景下安装，主要用于训练和推理业务。

步骤1 增加对软件包的可执行权限，校验软件包安装文件的一致性和完整性。

```
chmod +x Ascend-cann-nnae_<version>_linux-<arch>.run
./Ascend-cann-nnae_<version>_linux-<arch>.run --check
```

出现如下回显信息，表示软件包校验成功。

Verifying archive integrity...  100%   SHA256 checksums are OK. All good.

步骤2 安装软件包。

./Ascend-cann-nnae_<version>_linux-<arch>.run --install

执行以上命令会打屏展示华为企业业务最终用户许可协议（EULA）的条款和条件，请输入Y或y同意协议，继续安装流程。

安装完成后，若显示如下信息，则说明软件安装成功： xxx install success

xxx表示安装的实际软件包名。

步骤3 配置环境变量，请根据set_env.sh的实际安装路径进行替换。

source /usr/local/Ascend/nnae/set_env.sh

步骤4 安装后检查。执行如下命令查询CANN版本信息，查询结果与安装软件包的版本一致

时，则验证安装成功。

1. 进入软件包安装信息文件目录，请用户根据实际安装路径替换。 cd /usr/local/Ascend/nnae/latest

2. 执行以下命令获取版本信息。 cat ascend_nnae_install.info

----结束

安装NNRT 离线推理引擎包

CANN离线推理引擎包，在边缘推理场景下安装，仅支持离线推理，主要用于应用程序的模型推理。

步骤1 增加对软件包的可执行权限，校验软件包安装文件的一致性和完整性。

```
chmod +x Ascend-cann-nnrt_<version>_linux-<arch>.run
./Ascend-cann-nnrt_<version>_linux-<arch>.run --check
```

出现如下回显信息，表示软件包校验成功。

Verifying archive integrity...  100%   SHA256 checksums are OK. All good.

步骤2 安装软件包。

./Ascend-cann-nnrt_<version>_linux-<arch>.run --install

执行以上命令会打屏展示华为企业业务最终用户许可协议（EULA）的条款和条件，请输入Y或y同意协议，继续安装流程。

安装完成后，若显示如下信息，则说明软件安装成功： xxx install success

xxx表示安装的实际软件包名。

步骤3 配置环境变量，请根据set_env.sh的实际安装路径进行替换。

source /usr/local/Ascend/nnrt/set_env.sh

步骤4 安装后检查。执行如下命令查询CANN版本信息，查询结果与安装软件包的版本一致

时，则验证安装成功。

1. 进入软件包安装信息文件目录，请用户根据实际安装路径替换。<arch>表示CPU 架构（aarch64或x86_64）。 cd /usr/local/Ascend/nnrt/latest/<arch>-linux

2. 执行以下命令获取版本信息。 cat ascend_nnrt_install.info

----结束

安装Kernels 算子包

CANN二进制算子包，包括单算子API执行（例如aclnn类API）动态库/静态库文件，以及kernel二进制文件。

使用场景：

-  单算子API执行（例如aclnn类API）场景下必须安装该软件包。

-  图模式动态shape场景下，建议安装该软件包，安装后可提升编译性能。

-  图模式静态shape场景下，若安装该软件包，安装后可以提升编译性能。若不安装该软件包，按照确定shape编译新的kernel，可以提升算子执行性能。

Kernels算子包安装之前，需已安装配套版本的CANN软件并配置环境变量，请使用同一用户安装。

步骤1 增加对软件包的可执行权限，校验软件包安装文件的一致性和完整性。

```
chmod +x Ascend-cann-kernels-<chip_type>_<version>_linux-<arch>.run
./Ascend-cann-kernels-<chip_type>_<version>_linux-<arch>.run --check
```

出现如下回显信息，表示软件包校验成功。

Verifying archive integrity...  100%   SHA256 checksums are OK. All good.

步骤2 请根据所需的文件，执行对应的命令安装软件包。

-  安装所有文件，包括单算子API执行（例如aclnn类API）动态库/静态库文件，以及kernel二进制文件，请执行如下命令： ./Ascend-cann-kernels-<chip_type>_<version>_linux-<arch>.run --devel

-  安装除静态库之外的文件，请执行如下命令： ./Ascend-cann-kernels-<chip_type>_<version>_linux-<arch>.run --install

执行以上命令会打屏展示华为企业业务最终用户许可协议（EULA）的条款和条件，请输入Y或y同意协议，继续安装流程。

安装完成后，若显示如下信息，则说明软件安装成功： xxx install success

xxx表示安装的实际软件包名。

步骤3 安装后检查。执行如下命令查询软件版本信息，查询结果与安装软件包的版本一致

时，则验证安装成功。

1. 进入软件包安装信息文件目录，请用户根据实际安装路径替换。 cd <path>/latest/opp_kernel

<path>请替换为Kernels依赖的CANN软件包安装路径。

2. 执行以下命令，查看version_dir字段提供的版本信息。 cat version.info

----结束

---

## 6 安装CANN（容器场景）

6 安装CANN（容器场景）

6.1 方式一：拉取容器镜像

6.2 方式二：自行构建并部署容器镜像

6.3 容器部署常见操作

6.1 方式一：拉取容器镜像

AscendHub提供多种应用场景的容器镜像，可以直接获取使用，该方式仅用于开发调试，正式商用请自行准备镜像。

AscendHub提供如下常用容器镜像：

-  PyTorch：ascend-pytorch

-  MindSpore：ascend-mindspore

-  TensorFlow：ascend-tensorflow

从AscendHub获取镜像请参考如下步骤：

步骤1 单击AscendHub访问昇腾镜像仓库。如图6-1所示登录。

图6-1 登录AscendHub

步骤2 进入所选的镜像类型，选择“镜像版本”页签，下载对应版本的容器镜像，单击“立

即下载”。如图6-2所示。

图6-2 下载容器镜像

步骤3 弹出“镜像下载须知”弹窗，阅读并同意后，单击“立即下载”。如图6-3所示。

图6-3 镜像下载须知

步骤4 根据弹出的下载页面提示步骤，在宿主机上执行命令拉取镜像。如图6-4所示。

图6-4 镜像下载

步骤5 选择“镜像概述”页签，根据概述中的操作步骤启动容器。

----结束

6.2 方式二：自行构建并部署容器镜像

6.2.1 安装前准备

-  宿主机的操作系统满足兼容性要求，并查找的对应容器操作系统版本，详见硬件配套和支持的操作系统。

-  宿主机已经安装过驱动和固件，详情请参见4 安装NPU驱动固件。

-  用户在宿主机自行安装docker（需注意，宿主机版本为Ubuntu 22.04时，docker 版本要求大于等于21.10）。

-  获取OS基础镜像。

a. 执行docker pull {OS名称:OS版本号}拉取OS基础镜像，OS名称需为小写字母，例如拉取OS基础镜像为Ubuntu 20.04，执行docker pull ubuntu:20.04。
-  如果获取openEuler20.03请参考6.3.1 拉取openEuler 20.03的OS基础镜像。
-  CentOS 7.6基础镜像，建议从Ascend Hub上获取。

b. 执行docker images命令查看宿主机上是否已存在所需的容器镜像。

完成以上准备操作后，参考如下具体步骤完成容器部署：

1. 请按照容器内操作系统类型，参考对应章节制作CANN容器镜像。

2. 参考6.2.6 安装Ascend-Docker安装容器引擎插件。

3. 参考6.2.7 部署容器镜像，使用Ascend-Docker容器引擎插件启动容器，完成容器内部署。

4. （可选）如果需要搭建包含AI框架的训练容器镜像，请在完成以上容器内部署后，参考如下指导文档在容器内安装AI框架。

– TensorFlow：请根据所需版本，参考《CANN TensorFlow 1.15模型迁移指南》的“安装开源框架TensorFlow”和“安装框架插件包”章节或《CANN TensorFlow 2.6.5模型迁移指南》的“安装开源框架TensorFlow”和“安装框架插件包”章节安装。

– MindSpore：请根据所需版本，参考MindSpore官网安装。

– PyTorch：后续步骤提供的Dockerfile示例脚本中包含了PyTorch 1.11.0版本安装的内容，如果用户需安装其他版本或者选择手动在容器内安装，请参考 《Ascend Extension for PyTorch 配置与安装》安装。

6.2.2 构建训练&推理容器镜像（Debian 系列）

本章节以在容器镜像Ubuntu 20.04上为例，制作包含CANN软件包Toolkit/NNAE、 Kernels和PyTorch框架的CANN训练&推理容器镜像。

可以参考本节内容定制修改Dockerfile，自定义制作CANN容器镜像。

步骤1 执行如下命令，在任意目录（如“/home”）新建ascend-cann文件夹。

mkdir ascend-cann

步骤2 执行如下命令，进入ascend-cann目录。

cd ascend-cann

请在当前目录准备以下软件包。

表6-1 所需软件或文件

| 软件或文件 | 说明 | 获取方法 |
| --- | --- | --- |
| Toolkit或NNAE | ToolKit和NNAE 根据业务场景选其一安装。 | 参见2 准备软件包。 |
| Kernels（可选） | 二进制算子包， 可以节省算子编译时间，根据业务场景可选安装。 |  |
| torch-*.whl | torch包 | 参考《Ascend Extension for PyTorch 配置与安装》中的“安装PyTorch框架”章节获取Python3.7.5对应的torch; 1.11.0软件包。 因为示例脚本中默认安装Python3.7.5， 支持用户自定义修改dockerfile脚本中安装的Python版本和所需torch包。 |
| torch_npu-*.whl | torch_npu插件包 | 参考《Ascend Extension for PyTorch 配置与安装》中的“安装torch_npu插件”章节获取Python3.7.5对应的 torch_npu 1.11.0软件包。 因为示例脚本中默认安装Python3.7.5， 支持用户自定义修改dockerfile脚本中安装的Python版本和所需torch_npu 包。 |
| apex-*.whl | apex软件包 | 参考《Ascend Extension for PyTorch 配置与安装》中的“（可选）安装 APEX模块”章节获取 |

步骤3 执行vi Dockerfile命令新建Dockerfile文件，添加如下内容。用户可以根据操作系统类

型和待安装的软件包，自行修改脚本中的加粗字体信息。

```
ARG BASE=$BASE
FROM $BASE
WORKDIR /tmp
COPY . ./
ENV LD_LIBRARY_PATH=/usr/local/python3.7.5/lib:$LD_LIBRARY_PATH
ENV PATH=/usr/local/python3.7.5/bin:$PATH
# 设置驱动路径环境变量
ARG ASCEND_BASE=/usr/local/Ascend
ENV LD_LIBRARY_PATH=\
$ASCEND_BASE/driver/lib64:\
$ASCEND_BASE/driver/lib64/common:\
$ASCEND_BASE/driver/lib64/driver:\
$ASCEND_BASE/driver/tools/hccn_tool/:/lib64:\
$LD_LIBRARY_PATH
SHELL ["/bin/bash","-c"]
# 1 环境准备
RUN apt update && \
    apt install -y gcc g++ make cmake libsqlite3-dev zlib1g-dev libssl-dev libffi-dev libbz2-dev liblzma-dev
wget && \
    wget https://www.python.org/ftp/python/3.7.5/Python-3.7.5.tgz --no-check-certificate && \
    tar -zxvf Python-3.7.5.tgz && \
    cd Python-3.7.5 && \
    ./configure --prefix=/usr/local/python3.7.5 --enable-loadable-sqlite-extensions --enable-shared && \
make -j16 && make install && \
    cd /tmp && \
    mkdir ~/.pip && \
    echo -e '[global]\nindex-url = https://mirrors.huaweicloud.com/repository/pypi/simple\ntrusted-host =
mirrors.huaweicloud.com' >> ~/.pip/pip.conf && \
    pip3 install pip==23.0.1
# 2 安装CANN，以toolkit包为例，请自行替换为待安装的软件包
ARG CANN_PKG=Ascend-cann-toolkit_*.run
ARG KERNEL_PKG=Ascend-cann-kernels-*.run
RUN chmod +x $CANN_PKG && \
    ./$CANN_PKG --quiet --install --install-path=$ASCEND_BASE --install-for-all && \
    chmod +x $KERNEL_PKG && \
    ./$KERNEL_PKG --quiet --install --install-for-all && \
    pip3 install attrs && \
    pip3 install numpy && \
    pip3 install decorator && \
    pip3 install sympy && \
    pip3 install cffi && \
    pip3 install pyyaml && \
    pip3 install pathlib2 && \
    pip3 install psutil && \
    pip3 install protobuf && \
    pip3 install scipy && \
    pip3 install requests && \
    pip3 install absl-py
# 3 安装torch，可替换为待安装的AI框架软件包和所需依赖
RUN pip3 install --upgrade torch-*.whl && \
    pip3 install --upgrade torch_npu*.whl && \
    pip3 install --upgrade apex-*.whl && \
    pip3 install torchvision==0.12.0
# 4 环境清理
RUN rm -rf /root/.cache/pip && \
    rm -rf ./*
```

修改后执行:wq!命令保存文件并退出。

说明

当前dockerfile脚本会安装最新或指定版本的依赖，若安装报错或更多版本要求请参考11.3 依赖列表安装。

步骤4 在当前目录执行以下命令构建镜像。

docker build -t {image_name}:{new_tag} --build-arg BASE={image_name}:{tag} .

注意不要遗漏命令结尾的“.”，命令示例如下所示。

docker build -t ascend-cann:8.0.RC3-ubuntu-pt --build-arg BASE=ubuntu:focal .

表6-2 命令参数说明

| 参数 | 说明 |
| --- | --- |
| {image_name}: {new_tag} | 此次构建的镜像名称与标签，建议将{image_name}: {new_tag}命名为“软件包:软件包版本-容器OS-框架类型”（例如“ascend-cann:8.0.RC3-ubuntu-pt”） |
| --build-arg | 指定dockerfile文件内的参数 |
| {image_name}:{tag} | {image_name}:{tag}为6.2.1 安装前准备的OS基础容器镜像 |

----结束

6.2.3 构建训练&推理容器镜像（openEuler 系列）

本章节以在容器镜像openEuler 20.03上为例，制作包含CANN软件包Toolkit/NNAE、 Kernels和PyTorch框架的CANN训练&推理容器镜像。

可以参考本节内容定制修改Dockerfile，自定义制作CANN容器镜像。

步骤1 执行如下命令，在任意目录（如“/home”）新建ascend-cann文件夹。

mkdir ascend-cann

步骤2 执行如下命令，进入ascend-cann目录。

cd ascend-cann

请在当前目录准备以下软件包。

表6-3 所需软件或文件

| 软件或文件 | 说明 | 获取方法 |
| --- | --- | --- |
| Toolkit或NNAE | ToolKit和NNAE 根据业务场景选其一安装。 | 参见2 准备软件包。 |
| Kernels（可选） | 二进制算子包， 可以节省算子编译时间，根据业务场景可选安装。 |  |
| torch-*.whl | torch包 | 参考《Ascend Extension for PyTorch 配置与安装》中的“安装PyTorch框架”章节获取Python3.7.5对应的torch; 1.11.0软件包。 因为示例脚本中默认安装Python3.7.5， 支持用户自定义修改dockerflie脚本中安装的Python版本和所需torch包。 |
| torch_npu-*.whl | torch_npu插件包 | 参考《Ascend Extension for PyTorch 配置与安装》中的“安装torch_npu插件”章节获取Python3.7.5对应的 torch_npu 1.11.0软件包。 因为示例脚本中默认安装Python3.7.5， 支持用户自定义修改dockerfile脚本中安装的Python版本和所需torch_npu 包。 |
| apex-*.whl | apex软件包 | 参考《Ascend Extension for PyTorch 配置与安装》中的“（可选）安装 APEX模块”章节获取 |

步骤3 执行vi Dockerfile命令新建Dockerfile文件，添加如下内容。用户可以根据操作系统类

型和待安装的软件包，自行修改脚本中的加粗字体信息。

```
ARG BASE=$BASE
FROM $BASE
WORKDIR /tmp
COPY . ./
# 设置驱动路径环境变量
ARG ASCEND_BASE=/usr/local/Ascend
ENV LD_LIBRARY_PATH=\
$ASCEND_BASE/driver/lib64:\
$ASCEND_BASE/driver/lib64/common:\
$ASCEND_BASE/driver/lib64/driver:\
$ASCEND_BASE/driver/tools/hccn_tool/:/lib64:\
$LD_LIBRARY_PATH
SHELL ["/bin/bash","-c"]
# 1 环境准备
RUN yum install -y python3-pip && \
    yum install -y shadow-utils && \
    ln -s /usr/lib64/libpython3.7m.so.1.0 /usr/lib64/libpython3.7m.so && \
    mkdir ~/.pip && \
    echo -e '[global]\nindex-url = https://mirrors.huaweicloud.com/repository/pypi/simple\ntrusted-host =
mirrors.huaweicloud.com' >> ~/.pip/pip.conf && \
    pip3 install pip==23.0.1
# 2 安装CANN，以toolkit包为例，请自行替换为待安装的软件包
ARG CANN_PKG=Ascend-cann-toolkit_*.run
ARG KERNEL_PKG=Ascend-cann-kernels-*.run
RUN chmod +x $CANN_PKG && \
    ./$CANN_PKG --quiet --install --install-path=$ASCEND_BASE --install-for-all && \
    chmod +x $KERNEL_PKG && \
    ./$KERNEL_PKG --quiet --install --install-for-all && \
    pip3 install attrs && \
    pip3 install numpy && \
    pip3 install decorator && \
    pip3 install sympy && \
    pip3 install cffi && \
    pip3 install pyyaml && \
    pip3 install pathlib2 && \
    pip3 install psutil && \
    pip3 install protobuf && \
    pip3 install scipy && \
    pip3 install requests && \
    pip3 install absl-py
# 3 安装torch，可替换为待安装的AI框架软件包和所需依赖
RUN pip3 install --upgrade torch-*.whl && \
    pip3 install --upgrade torch_npu*.whl && \
    pip3 install --upgrade apex-*.whl && \
    pip3 install torchvision==0.12.0
# 4 环境清理
RUN rm -rf /root/.cache/pip && \
    rm -rf ./*
```

修改后执行:wq!命令保存文件并退出。

说明

当前dockerfile脚本会安装最新或指定版本的依赖，若安装报错或更多版本要求请参考11.3 依赖列表安装。

步骤4 在当前目录执行以下命令构建镜像。

docker build -t {image_name}:{new_tag} --build-arg BASE={image_name}:{tag} .

注意不要遗漏命令结尾的“.”，命令示例如下所示。

docker build -t ascend-cann:8.0.RC3-openEuler-pt --build-arg BASE=openeuler-20.03-lts-sp2:latest .

表6-4 命令参数说明

| 参数 | 说明 |
| --- | --- |
| {image_name}: {new_tag} | 此次构建的镜像名称与标签，建议将{image_name}: {new_tag}命名为“软件包:软件包版本-容器OS-框架类型”（例如“ascend-cann:8.0.RC3-openEuler-pt”） |
| --build-arg | 指定dockerfile文件内的参数 |
| {image_name}:{tag} | {image_name}:{tag}为6.2.1 安装前准备的OS基础容器镜像 |

----结束

6.2.4 构建边缘推理容器镜像（Debian 系列）

本章节以在容器镜像Ubuntu 20.04上为例，制作包含CANN软件包NNRT、Kernels的 CANN边缘推理容器镜像。

可以参考本节内容定制修改Dockerfile，自定义制作CANN容器镜像。

步骤1 执行如下命令，在任意目录（如“/home”）新建ascend-cann文件夹。

mkdir ascend-cann

步骤2 执行如下命令，进入ascend-cann目录。

cd ascend-cann

请参见2 准备软件包，在当前目录放置NNRT和Kernels（可选）软件包。

步骤3 执行vi Dockerfile命令新建Dockerfile文件，添加如下内容。用户可以根据操作系统类

型和待安装的软件包，自行修改脚本。

```
ARG BASE=$BASE
FROM $BASE
WORKDIR /tmp
COPY . ./
# 设置驱动路径环境变量
ARG ASCEND_BASE=/usr/local/Ascend
ENV LD_LIBRARY_PATH=\
$ASCEND_BASE/driver/lib64:\
$ASCEND_BASE/driver/lib64/common:\
$ASCEND_BASE/driver/lib64/driver:\
$LD_LIBRARY_PATH
SHELL ["/bin/bash","-c"]
# 1 安装CANN
ARG CANN_PKG=Ascend-cann-nnrt_*.run
ARG KERNEL_PKG=Ascend-cann-kernels-*.run
RUN chmod +x $CANN_PKG && \
    ./$CANN_PKG --quiet --install --install-path=$ASCEND_BASE --install-for-all && \
    chmod +x $KERNEL_PKG && \
    ./$KERNEL_PKG --quiet --install --install-for-all
# 2 环境清理
RUN rm -rf ./*
```

修改后执行:wq!命令保存文件并退出。

步骤4 在当前目录执行以下命令构建镜像。

docker build -t {image_name}:{new_tag} --build-arg BASE={image_name}:{tag} .

注意不要遗漏命令结尾的“.”，命令示例如下所示。

docker build -t ascend-cann:8.0.RC3-ubuntu --build-arg BASE=ubuntu:focal .

表6-5 命令参数说明

| 参数 | 说明 |
| --- | --- |
| {image_name}: {new_tag} | 此次构建的镜像名称与标签，建议将{image_name}: {new_tag}命名为“软件包:软件包版本-容器OS-框架类型”（例如“ascend-cann:8.0.RC3-ubuntu”） |
| --build-arg | 指定dockerfile文件内的参数 |
| {image_name}:{tag} | {image_name}:{tag}为6.2.1 安装前准备的OS基础容器镜像 |

----结束

6.2.5 构建边缘推理容器镜像（openEuler 系列）

本章节以在容器镜像openEuler 20.03上为例，制作包含CANN软件包NNRT、Kernels 的CANN边缘推理容器镜像。

可以参考本节内容定制修改Dockerfile，自定义制作CANN容器镜像。

步骤1 执行如下命令，在任意目录（如“/home”）新建ascend-cann文件夹。

mkdir ascend-cann

步骤2 执行如下命令，进入ascend-cann目录。

cd ascend-cann

请参见2 准备软件包，在当前目录放置NNRT和Kernels（可选）软件包。

步骤3 执行vi Dockerfile命令新建Dockerfile文件，添加如下内容。用户可以根据操作系统类

型和待安装的软件包，自行修改脚本。

```
ARG BASE=$BASE
FROM $BASE
WORKDIR /tmp
COPY . ./
# 设置驱动路径环境变量
ARG ASCEND_BASE=/usr/local/Ascend
ENV LD_LIBRARY_PATH=\
$ASCEND_BASE/driver/lib64:\
$ASCEND_BASE/driver/lib64/common:\
$ASCEND_BASE/driver/lib64/driver:\
$LD_LIBRARY_PATH
SHELL ["/bin/bash","-c"]
# 1 环境准备
RUN yum install -y shadow-utils
# 2 安装CANN
ARG CANN_PKG=Ascend-cann-nnrt_*.run
ARG KERNEL_PKG=Ascend-cann-kernels-*.run
RUN chmod +x $CANN_PKG && \
    ./$CANN_PKG --quiet --install --install-path=$ASCEND_BASE --install-for-all && \
    chmod +x $KERNEL_PKG && \
    ./$KERNEL_PKG --quiet --install --install-for-all
# 3 环境清理
RUN rm -rf ./*
```

修改后执行:wq!命令保存文件并退出。

步骤4 在当前目录执行以下命令构建镜像。

docker build -t {image_name}:{new_tag} --build-arg BASE={image_name}:{tag} .

注意不要遗漏命令结尾的“.”，命令示例如下所示。

docker build -t ascend-cann:8.0.RC3-openEuler --build-arg BASE=openeuler-20.03-lts-sp2:latest .

表6-6 命令参数说明

| 参数 | 说明 |
| --- | --- |
| {image_name}: {new_tag} | 此次构建的镜像名称与标签，建议将{image_name}: {new_tag}命名为“软件包:软件包版本-容器OS”（例如 “ascend-cann:8.0.RC3-openEuler”） |
| --build-arg | 指定dockerfile文件内的参数 |
| {image_name}:{tag} | {image_name}:{tag}为6.2.1 安装前准备的OS基础容器镜像 |

----结束

6.2.6 安装Ascend-Docker

Ascend Docker（容器引擎插件）本质上是基于OCI标准（开放容器倡议标准）实现的 Docker Runtime（容器运行环境），不修改Docker引擎，对Docker以插件方式提供 Ascend NPU适配功能，使用户AI作业能够以Docker容器的方式平滑运行在昇腾设备上。

本节将提供快速安装Ascend-Docker的步骤，用以后续部署容器镜像。

获取软件包

| 软件类型 | 软件包名称 | 获取链接 |
| --- | --- | --- |
| 容器引擎插件 | Ascend-docker-runtime_<version>_linux-<arch>.run | 获取链接 |

安装步骤

步骤1 以root用户登录服务器，将软件包Ascend-docker-runtime_<version>_linux-

<arch>.run上传到服务器任意目录（如“/home”）。

步骤2 增加对软件包的可执行权限，校验软件包安装文件的一致性和完整性。

```
chmod +x Ascend-docker-runtime_<version>_linux-<arch>.run
./Ascend-docker-runtime_<version>_linux-<arch>.run --check
校验完成的回显如下：
[WARNING]: --check is meaningless for Ascend-docker-runtime and will be discarded in the future
Verifying archive integrity... ./Ascend-docker-runtime_
<version>_linux-<arch>.run does not contain an embedded SHA256 checksum.
...
 All good.
```

步骤3 执行以下命令安装软件。

./Ascend-docker-runtime_<version>_linux-<arch>.run --install

```
安装完成后，若显示类似如下信息，则说明软件安装成功：
Uncompressing ascend-docker-runtime  100%
[INFO]: installing ascend docker runtime
...
[INFO] Ascend Docker Runtime install success
```

步骤4 执行如下命令，使容器引擎插件在docker配置文件中添加的内容生效。

systemctl daemon-reload && systemctl restart docker

----结束

6.2.7 部署容器镜像

须知

当宿主机环境为CentOS系统时，由于CentOS的安全模块selinux默认开启，会导致挂载到容器的本地目录没有执行权限，因此需要临时关闭selinux，命令为：su -c "setenforce 0"。完成相关业务后再重新开启selinux，命令为： su -c "setenforce 1"。

步骤1 请执行如下命令基于新镜像运行一个容器。

docker run -itd -e ASCEND_VISIBLE_DEVICES=xxx --pids-limit 409600 <image-name:tag> /bin/bash

命令示例：

docker run -itd -e ASCEND_VISIBLE_DEVICES=0 ascend-cann:8.0.RC3-ubuntu /bin/bash

表6-7 参数解释

| 参数 | 参数说明 |
| --- | --- |
| ASCEND_VISIBLE_DEV ICES=xxx | 使用ASCEND_VISIBLE_DEVICES环境变量指定被挂载至容器中的NPU设备（用户可执行ls /dev/ \| grep davinci*命令查询宿主机的NPU设备），使用设备序号指定设备，支持单个和范围指定且支持混用。例如：; • ASCEND_VISIBLE_DEVICES=0 表示将0号设备（/dev/davinci0）挂载入容器中。; • ASCEND_VISIBLE_DEVICES=1,3 表示将1、3号设备挂载入容器中。; • ASCEND_VISIBLE_DEVICES=0-2 表示将0号至2号设备 （包含0号和2号）挂载入容器中，效果同 ASCEND_VISIBLE_DEVICES=0,1,2。; • ASCEND_VISIBLE_DEVICES=0-2,4 表示将0号至2号以及4号设备挂载入容器，效果同 ASCEND_VISIBLE_DEVICES=0,1,2,4。 |
| --pids-limit 409600 | 当host宿主机系统为CentOS和BC-linux时，docker内的线程数最大为4092，无法满足训练要求，启动容器时需要添加该参数以配置CentOS/BC-linux下docker的最大线程。 |
| image-name:tag | 镜像名称与标签，填写已构建的CANN容器镜像（如 “ascend-cann:cann-openeuler”）。 |

执行该命令后，如果显示CONTAINER ID即容器ID（本例为“1dc80f32c263”），则表示已经启动该容器。

执行如下命令进入容器。

docker exec -it <CONTAINER ID> /bin/bash

示例命令：

docker exec -it 1dc80f32c263 /bin/bash

回显以下信息，表示成功进入该容器。

uername@1dc80f32c263:~$

如果用户在宿主机创建了模型文件目录（用于容器中调用模型进行训练），可以在启动容器时挂载模型目录（如“/data/model ”），命令示例如下所示：

```
docker run -itd -e ASCEND_VISIBLE_DEVICES=0 -v /data/model:/data/model ascend-tensorflow:8.0.RC3-
ubuntu18.04-arm64  /bin/bash
```

步骤2 容器启动后，执行以下命令查看当前docker容器中可以使用的davinci设备：

ls /dev/ | grep davinci*

命令执行情况如下图。

其中：

-  davinci_manager为管理模块的字符设备节点。

-  davinci0为该容器使用的davinci设备。

步骤3 配置环境变量。

source <path>/set_env.sh

<path>请替换为CANN软件包实际安装路径。

----结束

6.3 容器部署常见操作

6.3.1 拉取openEuler 20.03 的OS 基础镜像

如果需要在容器内使用openeuler 20.03，可执行如下步骤拉取。

1. 登录链接，下载镜像文件“openEuler-docker.aarch64.tar.xz”。

2. 将镜像文件上传到服务器任意目录（如“/home”）。

3. 在存放镜像的目录下执行如下命令导入镜像。 docker load -i openEuler-docker.aarch64.tar.xz docker images

```
回显类似如下信息表示成功导入。
REPOSITORY                                TAG                 IMAGE ID       CREATED         SIZE
openeuler-20.03-lts-sp2                   latest              58b9cc5bcb76   10 months ago   331MB
```

6.3.2 删除容器镜像

用户可将不需要的容器镜像删除，避免占用磁盘空间。

-  删除容器

a. 以root用户登录服务器。

```
b.
执行如下命令查看CONTAINER ID（容器ID）。
# 查看正在运行的容器
docker ps
# 查看所有容器
docker ps -a
```

回显类似如下信息（示例容器ID为“5f45daf9eb8f”）：

```
CONTAINER ID      IMAGE                    COMMAND       CREATED            STATUS
PORTS       NAMES
5f45daf9eb8f      ascend-toolkit:8.0.RC3     "/bin/bash"   39 seconds ago     Up 28
minutes               boring_wright
```

c. 删除正在运行的容器，需要先将容器停止运行。若删除的是已经停止运行的容器，请跳过该步骤。 docker stop <CONTAINER ID>

<CONTAINER ID>替换为上述步骤查询的容器ID。

d. 执行如下命令删除容器。 docker rm <CONTAINER ID>

-  删除镜像

删除镜像前，先要删除依赖它的容器，删除镜像步骤如下：

a. 参见a~d删除依赖镜像的容器。若没有依赖镜像的容器，可跳过该步骤。

b. 执行docker images命令查看IMAGE ID（镜像ID）。

回显类似如下信息（镜像ID为“feb5d9fea6a5”）：

REPOSITORY              TAG                 IMAGE ID            CREATED             SIZE docker.io/hello-world   latest              feb5d9fea6a5        14 months ago       13.3 kB c. 执行如下命令删除镜像。 docker rmi <IMAGE ID>

6.3.3 容器镜像导入导出

用户可将容器导出为一个镜像文件，再导入其它服务器使用。

步骤1 以root用户登录服务器。

步骤2 执行docker ps -a命令查看容器。

```
回显类似如下信息（该容器仅为示例，请用户以实际情况为准）：
CONTAINER ID        IMAGE                                   COMMAND        CREATED           STATUS
PORTS        NAMES
2ad9695f9589        ascend-toolkit:8.0.RC3-ubuntu18.04-arm64   "/bin/bash"     41 hours ago      Up 41
hours                 cranky_lamport
```

步骤3 执行如下命令将容器保存成镜像。

docker commit <CONTAINER ID> <image-name:tag>

表6-8 命令参数说明

| 参数 | 参数说明 |
| --- | --- |
| CONTAINER ID | 容器ID。 |
| image-name:tag | 镜像名称与标签，用户可自定义。（例：ascend-toolkit:8.0.RC3-ubuntu18.04-arm64-20230109）。 |

命令示例如下：

docker commit 2ad9695f9589 ascend-toolkit:8.0.RC3-ubuntu18.04-arm64-20230109

步骤4 执行docker images命令查看镜像。

```
回显类似如下信息（该镜像仅为示例，请用户以实际情况为准）：
REPOSITORY          TAG                                   IMAGE ID       CREATED          SIZE
ascend-toolkit      8.0.RC3-ubuntu18.04-arm64-20230109      c885a9197446   9 seconds ago    5.62GB
```

步骤5 执行如下命令保存镜像文件。

docker save -o <image.tar> <image-name:tag>

表6-9 命令参数说明

| 参数 | 参数说明 |
| --- | --- |
| image.tar | 镜像压缩文件名称，用户可自定义。（例： ascend-toolkit.tar） |
| image-name:tag | 镜像名称与标签，填写3中保存的镜像和tag（如 “ascend-toolkit:8.0.RC3-ubuntu18.04-arm64-20230109”）。 |

命令示例如下：

docker save -o ascend-toolkit.tar ascend-toolkit:8.0.RC3-ubuntu18.04-arm64-20230109

镜像打包完成后，会在当前目录下生成，执行ls命令查看。

步骤6 将生成的镜像文件下载至本地，再将镜像文件上传到另一台服务器的任意目录（如“/

home”），在存放镜像的目录下执行docker load -i ascend-toolkit.tar命令导入镜像，再执行docker images命令查看镜像是否已导入，回显如下镜像信息表示导入成功。

```
REPOSITORY         TAG                                  IMAGE ID       CREATED             SIZE
ascend-toolkit     8.0.RC3-ubuntu18.04-arm64-20230109     c885a9197446   About an hour ago   5.62GB
```

----结束

---

## 7 后续任务

7 后续任务

| 文档 | 内容介绍 | 关键资源获取 |
| --- | --- | --- |
| 开发指南 | 模型开发：主要介绍如何将PyTorch/TensorFlow网络迁移到昇腾平台并执行训练或推理，如何直接使用昇腾提供的构图接口构图。 | • 安装PyTorch 请参考12.1 安装PyTorch，使用PyTorch 请参考《PyTorch 训练模型迁移调优指南》; • 《CANN TensorFlow 1.15模型迁移指南》; • 《CANN TensorFlow 2.6.5 模型迁移指南》 |
|  | 应用开发：主要介绍如何基于昇腾计算语言AscendCL（Ascend Computing Language），进行图形图像预处理、单算子加速计算、深度学习推理计算等应用的开发。 | • 《CANN AscendCL应用软件开发指南 (C&C++)》; • 《CANN AscendCL应用软件开发指南 (Python)》 |
|  | 算子开发：介绍如何基于Ascend C编程语言进行自定义算子的开发，充分释放硬件算力，支撑开发者多种AI应用场景。 | 《CANN Ascend C 算子开发指南》 |
| API参考 | 主要用于开发者查阅与业务开发相关的各类API说明、环境变量与算子信息。 | 《CANN API参考导读》 |
| 开发工具 | 主要介绍基于昇腾平台进行AI应用开发、测试、调优各阶段提供的工具及其使用方法。 | 《CANN 开发工具指南》 |

---

## 8 升级

8 升级

8.1 升级前必读

8.2 升级固件和驱动

8.3 升级CANN

8.1 升级前必读

升级影响

-  升级过程禁止进行其他维护操作动作。

-  软件版本升级过程中会导致业务中断。

注意事项

软件版本升级时的注意事项如表8-1所示。

表8-1 升级时注意事项

| 序号 | 描述 |
| --- | --- |
| 1 | 在进行升级操作之前，请仔细阅读本文档，确定已经理解全部内容。 |
| 2 | 为了减少对业务的影响，请提前切走业务或停止业务后再进行升级操作。 |
| 3 | 升级后，请确保所有软件满足版本配套关系。 |
| 4 | 支持多版本情况下升级，但默认只升级安装目录下latest软链接指向的版本（即当前版本）。 |
| 5 | 如果需要从高版本回退至低版本，需卸载高版本后重新安装所需版本。 |
| 6 | 如果您对文档或者操作有任何疑问或建议，请访问支持与服务在论坛求助或提交技术工单。 |

升级流程

-  在驱动和固件和CANN软件配套场景下，可单独升级CANN软件。

-  如果同时升级固件和驱动，请按照“固件 > 驱动 > CANN软件”的顺序进行升级。

8.2 升级固件和驱动

升级步骤

升级NPU固件驱动时，需按照“固件 > 驱动”的顺序升级。操作步骤如下：

步骤1 以root用户登录服务器。

步骤2 将驱动包和固件包上传到服务器任意目录如“/home”。

步骤3 执行如下命令，增加驱动和固件包的可执行权限。

```
chmod +x Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run
chmod +x Ascend-hdk-<chip_type>-npu-firmware_<version>.run
```

步骤4 执行以下命令，完成驱动固件升级。软件包默认升级路径为“/usr/local/Ascend”。

1. 升级固件

执行以下命令，完成固件升级。

./Ascend-hdk-<chip_type>-npu-firmware_<version>.run --upgrade

若系统出现如下关键回显信息，表示固件升级成功。

```
Firmware package upgraded successfully! Reboot now or after driver installation for the installation/
upgrade to take effect
```

2. 升级驱动

执行以下命令，完成驱动升级。

./Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run --upgrade

若系统出现如下关键回显信息，则表示驱动升级成功。 Driver package upgraded successfully!Reboot needed for installation/upgrade to take effect.

步骤5 执行reboot命令重启系统。

步骤6 执行npu-smi info命令查看驱动是否升级成功。

若出现类似如下图所示回显信息，说明升级成功。否则，说明升级失败。请访问支持与服务在论坛求助或提交技术工单。

----结束

8.3 升级CANN

通过xxx.run格式安装CANN软件后，可参考以下步骤进行升级。

前提条件

升级Toolkit前请确保已满足以下内存要求：安装目录可用空间≥待升级软件包所占用空间+7G，如不满足请清理空间或更换安装目录。可执行df -h <安装目录>查询安装目录的可用空间；执行du -sh <安装目录>查询待升级的软件包占用空间，示例如下：

```
df -h /usr/local/Ascend/ascend-toolkit
du -sh /usr/local/Ascend/ascend-toolkit
```

升级步骤

须知

Kernels跟随其他CANN软件包安装后，升级其他CANN软件时，会自动卸载Kernels， 请用户按需重新安装Kernels软件包。

步骤1 以安装用户登录安装环境，并进入软件包所在路径。

步骤2 执行如下命令增加对软件包的可执行权限和校验软件包安装文件的一致性和完整性

（其中xxx.run请根据实际软件包全名替换）。

```
chmod +x xxx.run
./xxx.run --check
```

步骤3 软件包升级。

执行如下命令，可自动从安装配置文件中导入原有配置信息，无需输入任何安装参数。

./xxx.run --upgrade

执行以上命令会打屏展示华为企业业务最终用户许可协议（EULA）的条款和条件，请输入Y或y同意协议，继续升级流程。

升级完成后，若显示如下信息，则说明软件升级成功： xxx upgrade success

xxx表示升级成功的实际软件包名。

----结束

---

## 9 卸载

9 卸载

9.1 卸载CANN

9.2 卸载驱动固件

9.1 卸载CANN

通过xxx.run格式安装CANN软件后，可参考以下两种方式进行卸载。

须知

Kernels跟随其他CANN软件包安装后，卸载其他CANN软件时，会自动卸载Kernels， 请用户按需重新安装Kernels软件包。

方法一 脚本卸载

用户可以通过卸载脚本完成卸载，可以执行如下步骤：

步骤1 进入软件的卸载脚本所在路径，一般放置在“script”或“scripts”目录下，所在路径

请以实际为准。

-  Toolkit： cd <path>/ascend-toolkit/<version>/<arch>-linux/script

-  NNAE： cd <path>/nnae/<version>/script

-  NNRT： cd <path>/nnrt/<version>/<arch>-linux/script

-  单独卸载Kernels（以跟随Toolkit安装的路径为例）： cd <path>/ascend-toolkit/<version>/opp_kernel/script

其中<path>为软件包的安装路径，<version>为软件包版本，<arch>-linux为CPU架构，请用户根据实际情况替换。

步骤2 执行./uninstall.sh命令运行脚本，完成卸载。

卸载完成后，若显示如下信息，则说明软件卸载成功： [INFO] xxx uninstall success

xxx表示卸载的实际软件包名。

----结束

方法二 软件包卸载

用户可以通过卸载软件包完成卸载，可以执行如下步骤：

步骤1 以软件包的安装用户登录软件包的安装环境。

步骤2 进入软件包所在路径。

步骤3 执行以下命令卸载软件包。

./xxx.run --uninstall

卸载完成后，若显示类似如下信息，则说明软件卸载成功： [INFO] xxx uninstall success

xxx表示卸载的实际软件包名。

----结束

9.2 卸载驱动固件

驱动和固件的卸载没有先后顺序要求，操作步骤如下：

步骤1 以root用户登录服务器。

步骤2 执行如下命令卸载驱动或固件。

-  卸载驱动。 /usr/local/Ascend/driver/script/uninstall.sh

若出现如下关键回显信息，则表示驱动卸载成功。 Driver package uninstalled successfully!

-  卸载固件。 /usr/local/Ascend/firmware/script/uninstall.sh

若出现如下关键回显信息，则表示驱动卸载成功。 Firmware package uninstalled successfully!

----结束

说明

上述步骤中根据系统提示信息决定是否重启服务器，若需要重启系统，请执行reboot命令。

---

## 10 安全加固

10 安全加固

10.1 加固须知

10.2 禁止使用root账户远程登录系统

10.3 账户UID安全加固

10.4 内存地址随机化机制安全加固

10.5 禁止使用SetUID或SetGID的shell脚本

10.6 无属主文件安全加固

10.7 设置umask

10.1 加固须知

本文中列出的安全加固措施为基本的加固建议项。用户应根据自身业务，重新审视整个系统的网络安全加固措施。用户应按照所在组织的安全策略进行相关配置，包括并不局限于软件版本、口令复杂度要求、安全配置（协议、加密套件、密钥长度等）， 权限配置、防火墙设置等。必要时可参考业界优秀加固方案和安全专家的建议。

10.2 禁止使用root 账户远程登录系统

root是Linux系统中的超级特权用户，具有所有Linux系统资源的访问权限。如果允许直接使用root账号登录Linux系统对系统进行操作，会带来很多潜在的安全风险。通常情况下，建议将在“/etc/ssh/sshd_config”文件中将“PermitRootLogin”参数设置为 “no”，设置后root用户无法通过SSH登录到系统，增加了系统的安全性。如果需要使用root权限进行管理操作，可以通过其他普通用户登录系统后，再使用su或sudo命令切换到root用户进行操作。这样可以避免直接使用root用户登录系统，从而减少系统被攻击的风险。

10.3 账户UID 安全加固

UID为0的账户具有系统最高权限，应保证只有一个，其中只有root是Linux系统中的超级特权用户，确保当前系统中只有root账户uid=0，同时，各系统账号的UID必须是不同的，可以执行id查询用户UID。

10.4 内存地址随机化机制安全加固

ASLR（address space layout randomization）开启后能增强漏洞攻击防护能力，建议用户将/proc/sys/kernel/randomize_va_space里面的值设置为2，开启该功能。

10.5 禁止使用SetUID 或SetGID 的shell 脚本

特殊权限的脚本有可能被恶意使用，给系统带来巨大的威胁，如非必要，建议禁止使用SUID、SGID脚本。

可以执行如下命令查找系统中SUID/SGID文件，查看是否必要存在。若无必要，去掉 “s”位以取消文件的SetUID或SetGID权限，或删除文件。

```
find / -perm -2000 -exec ls -l {} \; -exec md5sum {} \;
find / -perm -4000 -exec ls -l {} \; -exec md5sum {} \;
```

10.6 无属主文件安全加固

用户可以执行如下命令，查找系统中的无属主文件。

find / -nouser -o -nogroup

根据文件的uid和gid创建相应的用户和用户组，或者修改已有用户的uid、用户组的gid 来适配，赋予文件属主，避免无属主文件给系统带来安全隐患。

10.7 设置umask

建议用户将主机（包括宿主机）和容器中的umask设置为0027及以上，提高安全性。

以设置umask为0077为例，具体操作如下所示。

步骤1 以root用户登录服务器，编辑“/etc/profile”文件。

vim /etc/profile

步骤2 在“/etc/profile”文件末尾加上umask 0077，保存并退出。

步骤3 执行如下命令使配置生效。

source /etc/profile

----结束

---

## 11 附录A：参考信息

11 附录A：参考信息

11.1 参数说明

11.2 相关信息记录路径

11.3 依赖列表

11.4 AICPU Kernel加载说明

11.5 口令复杂度要求

11.6 公网URL

11.1 参数说明

本章节介绍了run格式软件包相关参数说明，run格式软件包支持根据命令行完成一键式安装，各个命令之间可以配合使用，用户根据安装需要选择对应参数完成安装，所有参数都是可选参数。

安装命令格式： ./xxx.run [options]

详细参数请参见表11-1。

须知

- 如果通过./xxx.run --help命令查询出的参数未解释在如下表格，则说明该参数预留或适用于其他产品类型，用户无需关注。

- 以下参数未展示在--help参数中，用户请勿直接使用。

-  --xwin：使用xwin模式运行。

-  --phase2：要求执行第二步动作。

表11-1 run 格式软件包支持的参数说明

| 参数 | 说明 |
| --- | --- |
| --help \| -h | 查询帮助信息。 |
| --info | 查询软件包构建信息。 |
| --list | 查询软件包文件列表。 |
| --check | 检查软件包的一致性和完整性。 |
| --quiet \| -q | 静默安装或升级，跳过交互式信息。 使用此参数安装或升级时，将默认签署华为企业业务最终用户许可协议（EULA）。 |
| --nox11 | 不使用x11模式运行。 |
| --noexec | 不执行安装脚本。配套--extract=<path>使用，格式为：--noexec --extract=<path>。 |
| --extract=<path> | 解压软件包中文件到指定目录。使用该参数时，用户无需手动建立指定的目录，解压过程中会自动创建，例如：--noexec --extract=./package，则命令执行后会自动将解压后的内容放在package目录。 |
| --tar arg1 [arg2 ...] | 对软件包执行tar命令，使用tar后面的参数作为命令的参数。例如执行--tar xvf命令，解压run安装包的内容到当前目录。 |
| --install | 安装软件包。后面可以指定安装路径--install-path=<path>，也可以不指定安装路径，直接安装到默认路径下。 说明针对kernels包，使用--install参数会安装除静态库之外的文件。 |
| --devel | 仅软件包toolkit，nnrt，kernels支持使用该参数。 按照开发模式安装软件包，即只安装开发环境需安装的文件。 说明针对kernels包，使用--devel参数会安装所有的文件，包括单算子API执行（例如aclnn类API）动态库/静态库文件，以及kernel 二进制文件。 |
| --full | 仅软件包toolkit支持使用该参数。 支持在无驱动场景下实现全量安装。 |

| 参数 | 说明 |
| --- | --- |
| --install-path=<path> | 指定操作路径，需配合安装--install、升级--upgrade和卸载--uninstall参数使用。 当环境上已存在全局配置文件 “ascend_cann_install.info”时，该参数指定的路径必须与该文件中保存的安装路径保持一致。如用户想更换安装路径，请删除该文件或者文件内的安装路径为指定路径，同时建议卸载原路径下的CANN软件包。 可在如下目录查看是否存在全局配置文件 “ascend_cann_install.info”; • root用户：/etc/Ascend; • 非root用户：${HOME}/Ascend 若不指定，将安装到默认路径下：; • 若使用root用户安装，默认安装路径为：/usr/local/Ascend。; • 若使用非root用户安装，则默认安装路径为：${HOME}/Ascend。 若通过该参数指定了安装目录，root用户需要对指定的安装路径有755权限，非root用户需要750权限。 |
| --install-for-all | 安装或升级时，允许其他用户具有安装属组的权限。 当安装或者升级携带该参数时，软件包中创建的目录及文件，安装用户所在的用户组下的其他用户也有相同访问权限，存在安全风险，请谨慎使用。 该参数需要与--install、--devel、--upgrade等其中一个参数配合使用，例如： ./xxx.run --install --install-for-all |
| --force | 强制安装、升级命令。当安装、升级检测不通过导致安装或升级失败时，则会提示用户使用该参数跳过安装检测，使用后方可安装或升级成功。 该参数需要配合--install、--upgrade、--devel或--full一起使用。 |

- **--feature**
  - **说明**: 仅软件包toolkit、nnrt、nnae、kernels支持使用该参数。 toolkit、nnrt、nnae安装/升级时和kernels安装时可以通过该参数指定某些特性。; • toolkit、nnrt、nnae软件包当前取值仅支持输入 “ascendc”，表示只安装公共必选的文件和已标识 AscendC算子开发特性的文件，未标识AscendC算子开发特性的文件会跳过不安装。需注意，ascendc特性在只包括Kernel开发（基于Kernel Launch算子工程，通过基础调用方式调用算子），不包含ACLNN 开发（通过单算子API执行的方式开发单算子调用应用）。 该参数需要与--install、--devel、--full、--upgrade 配合使用，例如： ./xxx.run --install --feature=ascendc; • kernels软件包当前取值范围如下，支持单个或者多个特性同时输入： – aclnn_ops_infer：NN网络算子推理库。由于推理库依赖数学库，安装时会包含标识 aclnn_ops_infer和aclnn_math特性的文件。 – aclnn_ops_train：NN网络算子训练库。由于训练库依赖推理库、随机数算子库和数学库，安装时会包含标识aclnn_ops_train、aclnn_ops_infer、 aclnn_rand和aclnn_math的文件。 – aclnn_math：数学算子库。 – aclnn_rand：随机数算子库。 示例命令如下 ./Ascend-cann-kernels-<chip_type>_<version>_linux-<arch>.run --install --feature=aclnn_ops_infer 说明; •
  如上各个库对应的算子接口范围请参考《算子加速库接口参考》的“NN算子接口列表”章节。; • 多次选择特性安装时，新特性为增量安装，不会覆盖已安装特性。

| 参数 | 说明 |
| --- | --- |
| --whitelist=<feature_type > | 仅软件包toolkit和nnae支持使用该参数。 可选安装白名单，用于在执行安装或升级的时候指定部分可选安装特性，需根据参数功能配合--install和--upgrade一起使用。; • nnae：仅安装nnae包相关特性，用于支持离线推理、在线推理、训练以及IR构图场景。仅支持toolkit 包使用。; • nnrt：仅安装nnrt包相关特性，用于支持离线推理场景。仅支持toolkit包使用。; • hccl：仅安装hccl基础依赖包和nnrt包，主要用于多机多卡推理场景，支持toolkit和nnae包使用。; • hccl-only：仅安装hccl基础依赖包，支持toolkit和 nnae包使用。; • atc：仅安装ATC转换工具特性，用于支持模型编译、 模型转换。仅支持toolkit包使用。; • devtools：仅安装开发工具包，主要为调测、仿真工具。选择安装该特性时请配套安装nnae。仅支持 toolkit包使用。 |
| --chip=<chip_type> | 仅软件包toolkit、nnrt、nnae支持使用该参数。未指定此参数时，默认安装软件包内的全部AICPU算子包。 指定昇腾产品类型，以便在安装过程中选择匹配的软件 （如AICPU算子包）。 |
| --upgrade | 升级已安装的软件，支持在低版本升级至高版本场景下使用。 如果需要从高版本回退至低版本，需卸载高版本后重新安装所需版本。 |
| --feature-list=<feature> | 仅软件包toolkit、nnae支持使用该参数。 指定升级特性。仅支持升级使用，参数仅支持输入 “Acclibs”（独立升级算子包），如“--feature-list=Acclibs”。 该参数需要配合--upgrade一起使用。 说明推荐用户全量升级。如果版本配套表中有算子包独立升级的兼容性列表，则参考该兼容性列表，否则推荐用户全量升级。 |
| --uninstall | 卸载已安装的软件。 |
| --type=<package_type> | 仅软件包kernels支持使用该参数。 指定已安装的CANN软件包类型，用于在执行安装（--install）时指定跟随安装的软件包（nnae、nnrt或 toolkit），以识别到具体的安装目录。该参数需要配合--install或--uninstall一起使用。 |
| --version | 仅软件包toolkit、nnrt、nnae、kernels、tfplugin支持使用该参数。 查询版本信息。 |

11.2 相关信息记录路径

CANN软件包在安装过程中会生成相关配置、日志信息等，文件存放路径如表11-2所示。

其中<arch>表示CPU架构，${HOME}为当前用户目录。

表11-2 信息记录路径

| 信息说明 | 路径 |
| --- | --- |
| 软件包安装详细日志路径 | 如下为软件包默认安装路径，若指定了其他路径，请根据实际替换。 以软件包toolkit为例：; • root用户：“/var/log/ascend_seclog/ascend_toolkit_install.log”; • 非root用户：“${HOME}/var/log/ascend_seclog/ascend_toolkit_install.log” 安装日志文件大小超过50M时，会自动在当前路径下转存为备份文件，例如转存为 ascend_toolkit_install_bak.log。 |
| 安装后软件包版本、CPU架构和安装路径等信息的记录路径 | 如下为软件包默认安装路径，若指定了其他路径，请根据实际替换。 以软件包toolkit（nnrt目录结构同toolkit）和 nnae（tfplugin目录结构同nnae）为例：; • root用户： toolkit：“/usr/local/Ascend/ascend-toolkit/latest/<arch>-linux/ascend_toolkit_install.info” nnae：“/usr/local/Ascend/nnae/latest/ascend_nnae_install.info”; • 非root用户： toolkit：“${HOME}/Ascend/ascend-toolkit/latest/<arch>-linux/ascend_toolkit_install.info” nnae：“${HOME}/Ascend/nnae/latest/ascend_nnae_install.info” |
| 软件包安装路径的记录路径 | • root用户：“/etc/Ascend/ascend_cann_install.info”; • 非root用户：“${HOME}/Ascend/ascend_cann_install.info” |
| 软件包安装时指定的安装参数 （如--install-for-all、--whitelist等）的记录路径 | 如下为软件包默认安装路径，若指定了其他路径，请根据实际替换。 以软件包toolkit（nnrt目录结构同toolkit）和 nnae（tfplugin目录结构同nnae）为例：; • root用户： toolkit：“/usr/local/Ascend/ascend-toolkit/latest/<arch>-linux/install.conf” nnae：“/usr/local/Ascend/nnae/latest/install.conf”; • 非root用户： toolkit：“${HOME}/Ascend/ascend-toolkit/latest/<arch>-linux/install.conf” nnae：“${HOME}/Ascend/nnae/latest/install.conf” |
| 自定义算子包默认安装路径 | 如下为软件包默认安装路径，若指定了其他路径，请根据实际替换。 以软件包toolkit（nnae目录结构同toolkit）为例：; • root用户：“/usr/local/Ascend/ascend-toolkit/latest/opp/vendors”，该目录权限为 755。; • 非root用户：“${HOME}/Ascend/ascend-toolkit/latest/opp/vendors”，非root用户使用--install for all参数安装时，该目录权限为 755。不带--install for all参数安装OPP时，该目录权限为750。 如果权限不足导致自定义算子包安装失败，可通过算子包的安装用户修改vendors目录权限来解决。自定义算子包详细信息请参考《CANN TBE&AI CPU算子开发指南》。 |

11.3 依赖列表

安装CANN软件前需安装相关依赖，详见表1 依赖信息。

表11-3 依赖列表

| 类别 | 名称 | 版本要求 |
| --- | --- | --- |
| 相关软件或工具 | gcc | 要求7.3.0版本及以上gcc，若gcc版本低于7.3.0，可参考12.10 安装7.3.0版本gcc 进行安装。 |
|  | make | - |
|  | net-tools | - |
|  | Python | Python3.7.x至3.11.4版本。 如果需安装TensorFlow，请安装要求的 Python版本：; • TensorFlow1.15配套的Python版本是：Python3.7.x（3.7.5~3.7.11）。; • TensorFlow2.6.5配套的Python版本是：Python3.7.x（3.7.5~3.7.11）、 Python3.8.x、Python3.9.x。 |
|  | python3-devel | 与已安装的Python版本配套使用。 |
|  | python3-pip | 与已安装的Python版本配套使用。 |
| Python第三方库 | numpy | 大于等于1.19.2，小于等于1.24。 Python3.7.x时推荐安装numpy 1.21.6版本。 |
|  | decorator | >=4.4.0 |
|  | sympy | >=1.5.1 |
|  | cffi | >=1.12.3 |
|  | protobuf | 3.20 |
|  | attrs cython pyyaml pathlib2 scipy requests psutil absl-py | 无版本要求，安装的版本以pip源为准。 |

11.4 AICPU Kernel 加载说明

表11-4 AICPU Kernel 加载说明

| 场景 | 说明 | 约束 |
| --- | --- | --- |
| 物理机 | AICPU Kernel安装后跟随业务进程初始化，自动加载到Device。 | • 一个昇腾AI处理器同时被多个用户使用时，不支持各用户加载不同版本AICPU Kernel。; • 在用户运行环境内，不支持指定某个昇腾AI处理器加载特定版本的 AICPU Kernel。 |

11.5 口令复杂度要求

口令至少满足如下要求：

1. 口令长度至少8个字符。

2. 口令必须包含如下至少两种字符的组合：

– 一个小写字母

– 一个大写字母

– 一个数字

– 一个特殊字符：`~!@#$%^&*()-_=+\|[{}];:'",<.>/?和空格

3. 口令不能和账号一样。

11.6 公网URL

CANN源码涉及包含开源软件和公网URL，主要用于下载华为相关软件包时的相关协议和分析迁移工具中提供的性能调优建议：

CANN 公网地址.xlsx

---

## 12 附录B：常用操作

12 附录B：常用操作

12.1 安装PyTorch

12.2 安装驱动源码编译所需依赖

12.3 在边缘设备上部署

12.4 在非昇腾设备上安装CANN

12.5 安装、回退和卸载CANN冷补丁包

12.6 安装、升级和卸载CANN软件包（适用于deb格式）

12.7 安装、升级和卸载CANN软件包（适用于rpm格式）

12.8 手动挂载方式制作容器镜像

12.9 编译安装Python3.7.5

12.10 安装7.3.0版本gcc

12.11 查询软件包版本信息

12.12 设置用户有效期

12.1 安装PyTorch

若用户仅进行离线推理，请跳过此章节。

为使用PyTorch框架的开发者提供昇腾AI处理器的超强算力，昇腾开发Ascend Extension for PyTorch插件用于适配PyTorch框架，请参考《Ascend Extension for PyTorch 配置与安装》的如下章节在昇腾环境安装PyTorch框架和Ascend Extension for PyTorch插件。

1. 安装前必读。

2. 安装PyTorch框架。

3. 安装torch_npu插件。

参考"源码编译安装torch_npu插件"章节进行安装，此过程中需要将分支代码修改成如下对应版本。

表12-1 分支代码获取方式

| 版本号 | 获取方式 |
| --- | --- |
| 2.1.0 | git clone -b v6.0.0.alpha003-pytorch2.1.0 https://gitee.com/ascend/pytorch.git |
| 2.3.1 | git clone -b v6.0.0.alpha003-pytorch2.3.1 https://gitee.com/ascend/pytorch.git |
| 2.4.0 | git clone -b v6.0.0.alpha003-pytorch2.4.0 https://gitee.com/ascend/pytorch.git |

4. 安装APEX模块。

12.2 安装驱动源码编译所需依赖

各操作系统安装驱动源码编译所需的依赖及其检查命令、安装命令可参见本节内容。

Debian系列操作系统：Ubuntu、Debian、UOS20、UOS20 SP1

表12-2 依赖列表

| 操作系统 | 所需依赖 | 检查依赖命令 | 安装依赖命令 |
| --- | --- | --- | --- |
| Debian | dkms gcc linux-headers | make -v dpkg-query -s xxx; • 若回显相关软件包版本信息，表示已安装。; • 若未安装请执行安装命令。 | apt-get install -y xxx 对于linux-headers、 kernel-devel软件包，安装时须在包名后添加-$(uname -r)，如linux-headers-$(uname -r)。 |
| Ubuntu |  |  |  |
| UOS20 UOS20 SP1 | dkms gcc kernel-devel |  |  |

openEuler系列操作系统：openEuler、CentOS、Kylin、BCLinux、BC-Linux-for-Euler、UOS20 1050e、UOS20 1020e、UOS、AntOS、CTyunOS、CULinux、Tlinux

表12-3 依赖列表

| 操作系统 | 所需依赖 | 检查依赖命令 | 安装依赖命令 |
| --- | --- | --- | --- |
| openEuler | make dkms gcc kernel-headers kernel-devel | make -v rpm -qa \| grep xxx; • 若回显相关软件包版本信息，表示已安装；; • 若未安装请执行安装命令。 | yum install -y xxx 对于kernel-devel、 kernel-headers软件包， 安装时须在包名后添加-$(uname -r)，如kernel-headers-$(uname -r)。 |
| BC-Linux |  |  |  |
| CUlinux 3.0 |  |  |  |
| Kylin | make dkms gcc kernel-devel |  |  |
| CentOS 7.6 CentOS 8.2 | make dkms gcc kernel-headers kernel-devel elfutils-libelf-devel（仅 CentOS 8.2在 x86架构下需安装） |  |  |
| CTyunOS 22.06 | make gcc kernel-devel |  |  |
| AntOS | dkms gcc kernel-headers kernel-devel |  |  |
| UOS20 1050e UOS20 1020e UOS V20 | dkms gcc kernel-devel |  |  |

针对CentOS，请参考如下内容获取内核包后再执行安装操作。

-  x86架构：单击链接kernel-headers和kernel-devel下载。

-  Arm架构：单击链接kernel-headers和kernel-devel下载。

针对使用rpm包的OS（openEuler系列），如果出现dkms安装失败，可执行如下操作步骤解决。

1. 单击dkms下载软件包。

2. 将软件包上传到服务器后，执行rpm -ivh xxx.rpm命令安装rpm包。

若出现如下报错信息。

```
error: Failed dependencies:
        elfutils-libelf-devel is needed by dkms-2.6.1-1.el7.noarch
```

可执行如下命令安装相关依赖。

yum install -y elfutils-libelf-devel

再执行rpm -ivh xxx.rpm命令安装rpm包。

12.3 在边缘设备上部署

表12-4 参考文档

| 产品型号 | 指导文档 |
| --- | --- |
| Atlas 200I A2 加速模块（RC场景） | 《Atlas 200I A2 加速模块 24.0.RC3 昇腾软件安装指南》 |
| Atlas 500 A2 智能小站 | 初始配置请参考《Atlas 500 A2 智能小站 用户指南》，在容器内部署运行环境具体请参考《Atlas 500 A2 智能小站 24.0.RC3 昇腾软件安装指南》。 |

12.4 在非昇腾设备上安装CANN

12.4.1 安装CANN

前提条件

-  请参见5.1 安装依赖完成安装前准备。

-  单击获取链接，确认版本信息后，获取开发套件包Ascend-cann-toolkit_<version>_linux-<arch>.run和二进制算子包Ascend-cann-kernels-<chip_type>_<version>_linux-<arch>.run（可选），以安装用户登录安装环境， 将软件包上传到安装环境任意路径（如“/home/package”）。

-  安装开发套件包前请确保安装目录可用空间大于7G，如不满足请清理空间或更换安装目录。

安装Toolkit

步骤1 以软件包的安装用户登录安装环境。将获取到的Toolkit上传到安装环境任意路径（如

“/home/package”）。

步骤2 增加对软件包的可执行权限，校验软件包安装文件的一致性和完整性。

```
chmod +x Ascend-cann-toolkit_<version>_linux-<arch>.run
./Ascend-cann-toolkit_<version>_linux-<arch>.run --check
```

出现如下回显信息，表示软件包校验成功。

Verifying archive integrity...  100%   SHA256 checksums are OK. All good.

步骤3 安装软件包。

./Ascend-cann-toolkit_<version>_linux-<arch>.run --install

执行以上命令会打屏展示华为企业业务最终用户许可协议（EULA）的条款和条件，请输入Y或y同意协议，继续安装流程。

安装完成后，若显示如下信息，则说明软件安装成功： xxx install success

xxx表示安装的实际软件包名。

步骤4 配置环境变量，当前以root用户安装后的默认路径为例，请修改为set_env.sh的实际安

装路径。

```
# 安装toolkit包时配置
source /usr/local/Ascend/ascend-toolkit/set_env.sh
# 其中<arch>请替换为实际架构
export LD_LIBRARY_PATH=/usr/local/Ascend/ascend-toolkit/latest/<arch>-linux/devlib/:$LD_LIBRARY_PATH
```

步骤5 安装后检查。执行如下命令查询CANN版本信息，查询结果与安装软件包的版本一致

时，则验证安装成功。

1. 进入软件包安装信息文件目录。 cd /usr/local/Ascend/ascend-toolkit/latest/<arch>-linux

其中/usr/local/Ascend为root用户默认安装路径，请用户根据实际安装路径替换。 <arch>表示CPU架构（aarch64或x86_64）。

2. 执行以下命令获取版本信息。 cat ascend_toolkit_install.info

----结束

安装Kernels（可选）

CANN二进制算子包，包括单算子API执行（例如aclnn类API）动态库/静态库文件，以及kernel二进制文件。

使用场景：

-  单算子API执行（例如aclnn类API）场景下必须安装该软件包。

-  图模式动态shape场景下，建议安装该软件包，安装后可提升编译性能。

-  图模式静态shape场景下，若安装该软件包，安装后可以提升编译性能。若不安装该软件包，按照确定shape编译新的kernel，可以提升算子执行性能。

步骤1 增加对软件包的可执行权限，校验软件包安装文件的一致性和完整性。

```
chmod +x Ascend-cann-kernels-<chip_type>_<version>_linux-<arch>.run
./Ascend-cann-kernels-<chip_type>_<version>_linux-<arch>.run --check
```

出现如下回显信息，表示软件包校验成功。

Verifying archive integrity...  100%   SHA256 checksums are OK. All good.

步骤2 请根据所需的文件，执行对应的命令安装软件包。

-  安装所有文件，包括单算子API执行（例如aclnn类API）动态库/静态库文件，以及kernel二进制文件，请执行如下命令： ./Ascend-cann-kernels-<chip_type>_<version>_linux-<arch>.run --devel

-  安装除静态库之外的文件，请执行如下命令： ./Ascend-cann-kernels-<chip_type>_<version>_linux-<arch>.run --install

执行以上命令会打屏展示华为企业业务最终用户许可协议（EULA）的条款和条件，请输入Y或y同意协议，继续安装流程。

安装完成后，若显示如下信息，则说明软件安装成功： xxx install success

xxx表示安装的实际软件包名。

步骤3 安装后检查。执行如下命令查询软件版本信息，查询结果与安装软件包的版本一致

时，则验证安装成功。

1. 进入软件包安装信息文件目录，请用户根据实际安装路径替换。 cd /usr/local/Ascend/ascend-toolkit/latest/opp_kernel

2. 执行以下命令，查看version_dir字段提供的版本信息。 cat version.info

----结束

12.4.2 配置交叉编译环境

若开发环境和运行环境上的操作系统架构不同，需在开发环境中使用交叉编译工具， 并使用运行环境架构的库文件进行编译，这样编译出来的可执行文件，才可以在运行环境中执行。

例如针对运行环境为Atlas 200I A2 加速模块（RC场景）和Atlas 500 A2 智能小站，若使用一台X86服务器（或者PC）搭建开发环境，则需要在开发环境使用交叉编译工具和aarch64架构的库文件进行编译。

当前支持使用开发套件包中提供的交叉编译工具和Linux上支持的g++交叉编译工具进行编译，CANN已适配的操作系统（如openEuler，Ubuntu等）可以使用开发套件包中提供的交叉编译工具，未适配的操作系统和其他昇腾AI处理器（如运行环境为Atlas
200 AI加速模块 （RC场景））请用户自行安装g++交叉编译工具。具体如表12-5所示。

表12-5 安装交叉编译工具

| 开发环境架构 | 运行环境架构 | 编译环境配置 |
| --- | --- | --- |
| x86_64 | aarch64 | • g++交叉编译工具：请使用软件包的安装用户，在开发环境执行aarch64-linux-gnu-g++ --version 命令检查是否安装g++交叉编译工具，若已经安装则可以忽略。 安装命令示例如下（以下命令仅为示例，请用户根据实际情况替换，如果使用root用户安装依赖，请删除命令中的sudo）： sudo apt-get install g++-aarch64-linux-gnu; • 开发套件包中交叉编译工具所在路径（以root用户默认安装路径为例）：/usr/local/Ascend/ascend-toolkit/latest/toolkit/toolchain/hcc/bin。; • aarch64架构的库文件所在路径（以root用户默认安装路径为例）：/usr/local/Ascend/ascend-toolkit/latest/runtime/lib64/stub/aarch64。 |

12.5 安装、回退和卸载CANN 冷补丁包

CANN软件包支持冷补丁升级，即支持独立升级单个或多个库文件的功能。因此发布 CANN冷补丁包。

约束

-  冷补丁仅能支持对应的基线版本或相关的冷补丁版本进行升级。

-  基于同一基线版本的冷补丁，需保证后续安装的冷补丁版本大于之前安装的冷补丁版本。

-  仅支持回退一个冷补丁版本。

-  冷补丁包提供run和rpm格式的软件包。

安装、回退影响

-  安装、回退过程禁止进行其他维护操作动作。

-  冷补丁包安装、回退过程中会导致业务中断。

-  冷补丁包安装、回退后，不会影响正常业务。

CANN 冷补丁包相关操作（run 格式）

CANN冷补丁包支持安装、回退等操作，用户根据实际需要选择相应参数。参数说明请参见表12-6。

以安装冷补丁为例，命令参考如下（请注意将命令中的xxx.run替换为实际包名）：

./xxx.run --install

表12-6 补丁包支持参数说明

| 参数 | 说明 |
| --- | --- |
| --help \| -h | 查询帮助信息。 |
| --version | 查询软件包版本。 |
| --info | 查询软件包构建信息。 |
| --list | 查询软件包文件列表。 |
| --check | 检查软件包的一致性和完整性。 |
| --quiet | 静默安装，跳过交互式信息。 |
| --nox11 | 安装过程中不弹出图形终端窗口。 |
| --noexec | 解压软件包到当前目录，但不执行安装脚本。配套--extract=<path>使用，格式为：--noexec --extract=<path> |
| --extract=<path> | 解压软件包中文件到指定目录。 |
| --tar arg1 [arg2 ...] | 对软件包执行tar命令，使用tar后面的参数作为命令的参数。例如执行--tar xvf命令，解压run安装包的内容到当前目录。 |
| --install | 安装冷补丁包。 |
| --rollback | 回退到前一版本。 |
| --uninstall | 清除原版本冷补丁的备份库文件，不支持回退。 |
| --install-path=<path> | 指定冷补丁包安装路径。 若通过该参数指定了安装路径，运行用户需要对指定的安装路径有可读写权限。 若不指定：; • 优先读取全局配置文件“ascend_cann_install.info”中的安装路径。 可在如下目录查看是否存在该文件： – root用户：/etc/Ascend – 非root用户：${HOME}/Ascend; • 如果当前环境不存在“ascend_cann_install.info”，则将安装到默认路径下： – 若使用root用户安装，默认安装路径为：/usr/local/Ascend – 若使用非root用户安装，默认安装路径为：${HOME}/Ascend |

12.6 安装、升级和卸载CANN 软件包（适用于deb 格式）

deb格式只能在root权限下操作，非root用户需用到提权命令，请用户自行获取所需的 sudo权限。使用完成后请取消涉及高危命令的权限，否则有sudo提权风险。

安装和升级

xxx.deb包安装和升级过程一致，操作步骤参考如下：

1. 以安装用户登录服务器。

2. 安装deb包（命令中xxx.deb请根据实际软件包全名替换）。

– 若使用root用户安装，执行命令如下： dpkg -i xxx.deb

– 若使用非root用户安装，执行命令如下： sudo -E dpkg -i xxx.deb

执行以上命令会打屏展示华为企业业务最终用户许可协议（EULA）的条款和条件，请输入Y或y同意协议，继续安装流程。

说明

-  deb格式的CANN软件包遵循deb通用规则，安装后其他用户均可使用。如果安装驱动时未携带“--install-for-all”，并且CANN软件包运行用户为非root，则该CANN软件包运行用户所属的属组必须和驱动运行用户所属属组相同；如果不同，请用户自行添加到驱动运行用户属组。

-  安装完成后可执行命令apt list | grep nnrt（以nnrt软件包为例）查询软件包安装信息。

-  deb格式的CANN软件包只支持默认路径安装，默认安装路径为“/usr/local/Ascend”。

卸载

若您获取的是xxx.deb包，卸载命令参考如下，以卸载nnrt软件为例：

-  dpkg方式：

– root用户： dpkg -P ascend-cann-nnrt

– 非root用户（请自行获取所需的sudo权限）： sudo -E dpkg -P ascend-cann-nnrt

-  apt方式：

– root用户： apt remove ascend-cann-nnrt

– 非root用户（请自行获取所需的sudo权限）： sudo -E apt remove ascend-cann-nnrt

12.7 安装、升级和卸载CANN 软件包（适用于rpm 格式）

rpm格式只能在root权限下操作，非root用户需用到提权命令，请用户自行获取所需的 sudo权限。使用完成后请取消涉及高危命令的权限，否则有sudo提权风险。

安装

xxx.rpm的CANN软件包安装过程参考如下：

1. 以安装用户登录服务器。

2. 安装rpm包（其中xxx.rpm请根据实际软件包全名替换）。

– 若使用root用户安装，执行命令如下： rpm -ivh xxx.rpm

– 若使用非root用户安装，执行命令如下： sudo -E rpm -ivh xxx.rpm

说明

-  rpm格式的CANN软件包遵循rpm通用规则，安装后其他用户均可使用。如果安装驱动时未携带“--install-for-all”，并且CANN软件包运行用户为非root，则该CANN软件包运行用户所属的属组必须和驱动运行用户所属属组相同；如果不同，请用户自行添加到驱动运行用户属组。

-  如果用户之前已安装过同一CANN软件包，请先卸载该软件包，再执行安装操作。

-  安装完成后可执行命令yum list | grep nnrt（以nnrt软件包为例）查询软件包安装信息。

-  rpm格式的CANN软件包只支持默认路径安装，默认安装路径为“/usr/local/Ascend”。

升级

升级命令参考如下（其中xxx.rpm请根据实际软件包名称替换）：

-  root用户： rpm -Uvh xxx.rpm

-  非root用户（请自行获取所需的sudo权限）： sudo -E rpm -Uvh xxx.rpm

如果执行以上命令升级失败，并确认需要升级，则可使用“--force”强制升级。

rpm -Uvh xxx.rpm --force

卸载

若您获取的是xxx.rpm的CANN软件包，如卸载nnrt软件，卸载命令参考如下（命令中的<arch>请根据实际架构替换）：

-  rpm方式：

– root用户： rpm -e Ascend-cann-nnrt.<arch>

– 非root用户（请自行获取所需的sudo权限）： sudo -E rpm -e Ascend-cann-nnrt.<arch>

-  yum方式：

– root用户： yum remove Ascend-cann-nnrt.<arch>

– 非root用户（请自行获取所需的sudo权限）： sudo -E yum remove Ascend-cann-nnrt.<arch>

12.8 手动挂载方式制作容器镜像

前提条件

-  宿主机已经安装过驱动和固件，详情请参见4 安装NPU驱动固件。

-  用户在宿主机自行安装docker。当硬件产品为A800-9000/A800-9010/A300T-9000/Atlas 300T Pro且宿主机版本为Ubuntu 22.04时，docker版本要求大于等于21.10。

-  运行环境中的一个Device只能被一个容器使用，只有当使用该Device的容器退出后，该Device才可以被其他容器使用。

-  执行如下命令，重启服务与容器。 systemctl daemon-reload systemctl restart docker

-  用户自行获取所需OS镜像后，执行如下命令，查看镜像。 docker images

安装步骤

-  Atlas 200I SoC A1产品的容器镜像制作请参见《Atlas 200I SoC A1 核心板 24.1.RC3 NPU驱动和固件安装指南》的“容器内运行”章节。

-  本章节提供手动挂载宿主机固件驱动目录至容器的方式制作镜像，其他更多内容请参考表12-7。

步骤1 在宿主机使用id HwHiAiUser命令查看宿主机HwHiAiUser的gid，并记录该gid的取

值，如图12-1所示，则记录gid为1001。

如果用户安装Driver包时使用--install-username=username --install-usergroup=usergroup参数指定了其他非root用户，则需要使用同样的方法记录此非 root用户的gid，容器内创建非root用户时，需要使用该gid，确保宿主机和容器内相关进程的非root用户同属组。

图12-1 查看宿主机HwHiAiUser 的gid

步骤2 在宿主机创建并启动docker容器。可参考如下示例命令启动容器，具体挂载信息需根

据产品类型和实际路径进行修改。

```
docker run -it \
--ipc=host \
--device=/dev/davinci0:ro \
--device=/dev/davinci_manager:ro \
--device=/dev/devmm_svm:ro \
--device=/dev/hisi_hdc:ro \
-v /usr/local/dcmi:/usr/local/dcmi:ro \
-v /usr/local/bin/npu-smi:/usr/local/bin/npu-smi:ro \
-v /usr/local/Ascend/driver/lib64/common:/usr/local/Ascend/driver/lib64/common:ro \
-v /usr/local/Ascend/driver/lib64/driver:/usr/local/Ascend/driver/lib64/driver:ro \
-v /etc/ascend_install.info:/etc/ascend_install.info:ro \
-v /etc/vnpu.cfg:/etc/vnpu.cfg:ro \
-v /usr/local/Ascend/driver/version.info:/usr/local/Ascend/driver/version.info:ro \
-v /var/queue_schedule:/var/queue_schedule:ro \
docker_image_id /bin/bash
```

-  --ipc=host：可能存在容器中共享内存不足的情况，启动容器时需要添加该参数以配置和host宿主机共享内存。

-  /var/queue_schedule：用于管理FlowGW调度框架，推理场景使用LLM Datadist 框架作PD分离和使用Dataflow时必须挂载。

-  docker_image_id：镜像ID，用户需自行替换，可以使用docker images命令查看镜像信息。

以上挂载目录仅为示例，各个产品型号需要挂载的目录参见操作指导。

说明

-  挂载/var/queue_schedule时，Ascend HDK的版本需≥24.1.RC2。

-  多容器场景下，为了防止某个容器的恶意代码大量申请甚至耗尽内核态内存，从而对其它容器造成影响。需要用户根据实际情况通过“--kernel-memory”参数指定容器能够占用的最大内核态内存。此功能依赖客户主机侧内核开启kmem accounting功能。

-  训练场景下，当host宿主机系统为CentOS和BC-linux时，docker内的线程数最大为4092，无法满足训练要求，启动容器时需要添加--pids-limit 409600参数，以配置CentOS/BC-linux 下docker的最大线程。

-  可能存在容器中共享内存不足的情况，启动容器时需要添加--ipc=host参数，以配置和host 宿主机共享内存。

容器启动后，执行如下命令查看当前docker容器中可以使用的davinci设备。 ls /dev/ | grep davinci*

命令执行情况参见图12-2，其中davinci_manager为管理模块的字符设备节点， davinci0为该容器使用的davinci设备。

图12-2 查询docker 容器中使用的davinci 设备

步骤3 在容器内创建HwHiAiUser用户用于启动相关进程。如果用户创建了其他非root用户，

请确保该用户所属的属组必须和Driver运行用户所属属组相同，如果不同，请用户自行添加到Driver运行用户属组。命令如下所示，注意请将其中的gid替换为步骤1中查出的 gid值。若返回“ok”，则说明创建成功。

groupadd -g gid HwHiAiUser && useradd -g HwHiAiUser -d /home/HwHiAiUser -m HwHiAiUser && echo ok

步骤4 设置如下环境变量，用于在容器中加载驱动so。

```
export LD_LIBRARY_PATH=/usr/local/Ascend/driver/lib64/common:/usr/local/Ascend/driver/lib64/driver:$
{LD_LIBRARY_PATH}
```

其中“/usr/local/Ascend”为默认安装路径，请根据实际情况修改。通过export方式设置环境变量，只在当前窗口有效，设置完成后立即生效。

步骤5 使用exit命令退出容器，在宿主机CANN软件包所在路径，执行如下命令将软件包复制

到容器内部。

```
docker cp /home/HwHiAiUser/Ascend-cann-nnrt_<version>_linux-<arch>.run container_id:/home/
HwHiAiUser/software
```

所有路径请根据实际情况进行修改：

-  “/home/HwHiAiUser”为宿主机上软件包的存放路径。

-  Ascend-cann-nnrt_<version>_linux-<arch>.run请替换为具体CANN软件包名。

-  container_id为容器ID，可以使用docker ps -a命令查看所使用容器的ID。

-  “/home/HwHiAiUser/software”为容器内软件包的存放路径，如果没有该路径，请先手动创建。

步骤6 使用如下命令重新进入容器。

```
docker start container_id
docker attach container_id
```

步骤7 进入CANN软件包所在目录，参考宿主机的安装方式5.1 安装依赖和5.2 安装CANN软

件包自行安装所需CANN软件。

----结束

操作指导

请根据产品型号，参考表12-7进行宿主机目录挂载至容器的操作。

表12-7 手动挂载方式制作容器的操作指导

| 产品型号 | 操作指导 |
| --- | --- |
| A300-3000 | 《Atlas 300I 推理卡 24.1.RC3 NPU驱动和固件安装指南（型号 3000）》的“容器内安装与卸载”章节 |
| A300-3010 | 《Atlas 300I 推理卡 24.1.RC3 NPU驱动和固件安装指南（型号 3010）》的“容器内安装与卸载”章节 |
| Atlas 200I A2（EP场景） | 《Atlas 200I A2 加速模块 24.1.RC3 NPU驱动和固件安装指南（EP场景）》的“容器内安装与卸载”章节 |
| Atlas 300I Pro Atlas 300V Pro Atlas 300V Atlas 300I Duo | 《Atlas 中心推理卡 24.1.RC3 NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |
| A800-9000 A800-9010 | 《Atlas 中心训练服务器 24.1.RC3 NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |
| A300T-9000 Atlas 300T Pro | 《Atlas 中心训练卡 24.1.RC3 NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |
| Atlas 900 A2 PoDAtlas 900 A2 PoDcAtlas 800I A2 Atlas 800T A2 Atlas 200T A2 Box16 | 《Atlas A2 中心推理和训练硬件 24.1.RC3 NPU驱动和固件安装指南》中的“容器内安装与卸载 ”章节 |
| Atlas 200I SoC A1 | 《Atlas 200I SoC A1 核心板 24.1.RC3 NPU驱动和固件安装指南》的“容器内运行”章节 |

12.9 编译安装Python3.7.5

以root安装Python3.7.5为例演示编译安装操作，编译前请检查系统时间，确认与当前一致后再进行编译，避免编译安装Python时陷入死循环。

步骤1 安装源码编译所需依赖。

Debian系列： apt-get install -y gcc g++ make cmake libsqlite3-dev zlib1g-dev libssl-dev libffi-dev

openEuler系列： yum install -y gcc gcc-c++ make cmake sqlite-devel zlib-devel openssl-devel libffi-devel

步骤2 使用wget下载python3.7.5源码包，可以下载到安装环境的任意目录，命令为：

wget https://www.python.org/ftp/python/3.7.5/Python-3.7.5.tgz

步骤3 进入下载后的目录，解压源码包，命令为：

tar -zxvf Python-3.7.5.tgz

步骤4 进入解压后的文件夹，执行配置、编译和安装命令：

```
cd Python-3.7.5
./configure --prefix=/usr/local/python3.7.5 --enable-loadable-sqlite-extensions --enable-shared
make
make install
```

其中“--prefix”参数用于指定python安装路径，用户根据实际情况进行修改。

步骤5 设置python3.7.5环境变量。用户通过修改~/.bashrc文件方式设置永久环境变量，操作

如下：

1. 执行vi ~/.bashrc命令，打开.bashrc文件添加如下内容。 export LD_LIBRARY_PATH=/usr/local/python3.7.5/lib:$LD_LIBRARY_PATH export PATH=/usr/local/python3.7.5/bin:$PATH

2. 保存文件后，执行source ~/.bashrc命令使其立即生效。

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

使用vi pip.conf命令打开pip.conf文件，写入如下内容：

```
[global]
#以华为源为例，请根据实际情况进行替换。
index-url = https://mirrors.huaweicloud.com/repository/pypi/simple
trusted-host = mirrors.huaweicloud.com
timeout = 120
```

3. 执行:wq!命令保存文件。

----结束

12.10 安装7.3.0 版本gcc

以下步骤请在root用户下执行。

步骤1 在服务器任意目录（如“/home”）下，执行如下命令获取gcc-7.3.0.tar.gz源码包。

wget https://repo.huaweicloud.com/gnu/gcc/gcc-7.3.0/gcc-7.3.0.tar.gz

若该命令报错，用户可单击Link手动下载并上传源码包。

步骤2 安装gcc时候会占用大量临时空间，所以先执行下面的命令清空“/tmp”目录。

rm -rf /tmp/*

步骤3 根据系统依赖包相应的在线安装方式安装依赖。

-  openEuler系列执行如下命令安装。 yum install bzip2

-  Ubuntu系列执行如下命令安装。 apt-get install bzip2

步骤4 编译安装gcc。

1. 进入gcc-7.3.0.tar.gz源码包所在目录，解压源码包，命令为： tar -zxvf gcc-7.3.0.tar.gz

2. 进入解压后的文件夹，执行如下命令下载gcc依赖包： cd gcc-7.3.0 ./contrib/download_prerequisites

如果执行上述命令报错，需要执行如下命令在“gcc-7.3.0/”文件夹下下载依赖包：

```
wget http://gcc.gnu.org/pub/gcc/infrastructure/gmp-6.1.0.tar.bz2
wget http://gcc.gnu.org/pub/gcc/infrastructure/mpfr-3.1.4.tar.bz2
wget http://gcc.gnu.org/pub/gcc/infrastructure/mpc-1.0.3.tar.gz
wget http://gcc.gnu.org/pub/gcc/infrastructure/isl-0.16.1.tar.bz2
```

下载好上述依赖包后，执行以下命令：

./contrib/download_prerequisites

执行上述命令若显示类似如下报错：

```
gmp-6.1.0.tar.bz2: FAILED
sha512sum: WARNING: 1 computed checksum did NOT match
error: Cannot verify integrity of possibly corrupted file gmp-6.1.0.tar.bz2
```

表示可能因网络原因gmp包没有下载完全，可执行rm -rf gmp-6.1.0.tar.bz2命令删除gmp包，再执行wget http://gcc.gnu.org/pub/gcc/infrastructure/gmp-6.1.0.tar.bz2命令重新下载。再执行./contrib/download_prerequisites命令。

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

12.11 查询软件包版本信息

以下操作适用于查询CANN软件包（如toolkit等）的版本信息。

步骤1 以软件包的安装用户登录软件包的安装环境。

步骤2 进入软件包安装信息文件目录。（以下以Ascend-cann-toolkit软件包为例，其他软件

包以实际目录为准）

cd /usr/local/Ascend/ascend-toolkit/latest/<arch>-linux

其中/usr/local/Ascend为root用户默认安装路径，请用户根据实际安装路径替换。 <arch>表示CPU架构（aarch64或x86_64）。

步骤3 执行以下命令获取版本信息。

cat ascend_toolkit_install.info

----结束

12.12 设置用户有效期

为保证用户的安全性，应设置用户的有效期，使用系统命令chage来设置用户的有效期。

命令为：

chage [-m mindays] [-M maxdays] [-d lastday] [-I inactive] [-E expiredate] [-W warndays] user

相关参数请参见表12-8。

表12-8 设置用户有效期

| 参数 | 参数说明 |
| --- | --- |
| -d --lastday | 上一次更改的日期。 |
| -E --expiredate | 用户到期的日期。超过该日期，此用户将不可用。 |
| -h --help | 显示命令帮助信息。 |
| -i --iso8601 | 更改用户密码的过期日期并以YYYY-MM-DD格式显示。 |
| -I --inactive | 停滞时期。过期指定天数后，设定密码为失效状态。 |
| -l --list | 列出当前的设置。由非特权用户来确定口令或账户何时过期。 |
| -m --mindays | 口令可更改的最小天数。设置为“0”表示任何时候都可以更改口令。 |
| -M --maxdays | 口令保持有效的最大天数。设置为“-1”表示可删除这项口令的检测。设置为“99999”，表示无限期。 |
| -R --root | 将命令执行的根目录设置为指定目录。 |
| -W --warndays | 用户口令到期前，提前收到警告信息的天数。 |

说明

-  日期格式为YYYY-MM-DD，如chage -E 2017-12-01 test表示用户test的口令在2017年12月1 日过期。

-  User必须填写，填写时请替换为具体用户，默认为root用户。

举例说明：修改用户test的有效期为90天。

chage -M 90 test

---

## 13 附录C：安装故障处理

13 附录C：安装故障处理

13.1 安装驱动时提示“The user and group are not same with last installation”

13.2 驱动安装缺少依赖报错

13.3 驱动安装过程中出现dkms编译失败报错

13.4 创建uid和gid为1000的驱动运行用户HwHiAiUser失败

13.5 检查源或者安装依赖时，报错“No module named 'dnf'”

13.6 安装CANN包时报错pip3：command not found

13.7 CentOS 7.6容器镜像内安装CANN包报错“which:command not found”

13.8 容器里安装CANN时报错提示“Cannot fork”

13.9 openssl-devel安装时报错提示so文件冲突

13.10 pip3安装软件包时，出现read time out报错

13.11 pip3 install scipy报错

13.12 pip3 install numpy报错

13.13 pip3 install报错“subprocess.CalledProcessError：Command '('lsb_release', '-a')' return non-zero exit status 1”

13.14 Python版本不一致导致的问题

13.15 安装时配置临时文件的路径

13.16 安装run包失败，日志中报错“usergroup=root not right！”

13.17 使用glibc 2.28版本运行业务调用malloc接口出现Core Dump问题

13.18 模型训练时报错“NotImplementedError: Cannot convert a symbolic Tensor to a numpy array”

13.19 openEuler 22.03上运行业务时，出现firewalld相关soft lockup或ksoftirqd占用 CPU过高

13.20 在Ubuntu 22.04上执行atc转换时，报错：fatal error: 'cstdint' file not found

13.1 安装驱动时提示“The user and group are not same with last installation”

问题描述

安装驱动时提示：

The user and group are not same with last installation,do not support overwriting installation

可能原因

当前指定的驱动运行用户与“/etc/ascend_install.info”文件中记录的运行用户不一致，导致校验失败，安装退出。原因是之前卸载驱动和CANN软件时，aicpu没有被卸载，导致“/etc/ascend_install.info”文件未清空。

解决措施

先卸载aicpu，再安装驱动。卸载aicpu操作如下：

步骤1 以root用户登录安装环境。

步骤2 进入卸载脚本所在目录。

cd /usr/local/Ascend/opp/aicpu/script

步骤3 执行命令运行脚本，完成卸载。

./uninstall.sh

----结束

13.2 驱动安装缺少依赖报错

问题描述

执行命令安装驱动时报如下错误信息：

[ERROR]The list of missing tools: lspci,ifconfig

可能原因

缺少lspci和ifconfig命令工具。

解决方法

步骤1 请参见检查源配置软件源。

步骤2 执行如下示例命令进行安装。

-  openEuler系列： yum install -y net-tools pciutils

-  Debian系列： apt-get install -y net-tools pciutils

说明

ifconfig命令在net-tools安装包内，lspci命令在pciutils安装包内。

----结束

13.3 驱动安装过程中出现dkms 编译失败报错

问题描述

驱动安装过程中出现类似如下报错。

```
[ERROR]Dkms install failed, details in : var/log/ascend_seclog/ascend_install.log.
[ERROR]Driver_ko_install failed, details in : /var/log/ascend_seclog/ascend_install.log.
```

图13-1 报错信息

图13-2 报错信息日志

可能原因

-  由于dkms工具问题导致驱动编译失败后残留。

-  由于gcc版本原因导致驱动编译失败。

解决方法

步骤1 进入“/var/lib/dkms”目录。

cd /var/lib/dkms

步骤2 删除“davinci_ascend”目录。

rm -rf davinci_ascend

步骤3 重新安装驱动。若依旧报错，请用户执行如下操作解决。

若用户使用的是编译安装的gcc7.3.0，则执行如下命令建立软连接控制gcc版本。

```
1.
备份旧版本软连接。
mv /usr/bin/gcc /usr/bin/gcc.bak
mv /usr/bin/g++ /usr/bin/g++.bak
mv /usr/bin/c++ /usr/bin/c++.bak
mv /usr/bin/cc /usr/bin/cc.bak
2.
建立新版本软连接。
ln -s /usr/local/gcc7.3.0/bin/gcc /usr/bin/gcc
ln -s /usr/local/gcc7.3.0/bin/g++ /usr/bin/g++
ln -s /usr/local/gcc7.3.0/bin/c++ /usr/bin/c++
ln -s /usr/local/gcc7.3.0/bin/gcc /usr/bin/cc
```

----结束

13.4 创建uid 和gid 为1000 的驱动运行用户HwHiAiUser 失败

问题描述

创建uid和gid为1000的驱动运行用户HwHiAiUser失败，回显如下：

groupadd：GID '1000' already exists

可能原因

该uid和gid被占用。

解决方法

步骤1 执行如下命令查看占用1000的用户。

cat /etc/passwd | grep 1000

回显如下，表示1000被st用户（该用户仅为示例，请用户以实际回显内容为准）占用。

st:x:1000:1000:st:/home/st:/bin/bash

步骤2 执行如下命令修改该用户的gid和uid（1002仅为示例）。

```
usermod -u 1002 st
groupmod -g 1002 st
```

执行cat /etc/passwd | grep 1000命令，无回显信息，再执行cat /etc/passwd | grep 1002命令，回显如下信息表示修改成功。 st:x:1002:1002:st:/home/st:/bin/bash

步骤3 执行如下命令创建uid和gid为1000的驱动运行用户HwHiAiUser。

```
groupadd -g 1000 HwHiAiUser
useradd -g HwHiAiUser -u 1000 -d /home/HwHiAiUser -m HwHiAiUser -s /bin/bash
```

----结束

13.5 检查源或者安装依赖时，报错“No module named 'dnf'”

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

解决方法

-  将写入“~/.bashrc”文件中的Python环境变量删除，操作步骤如下：

a. 在服务器任意目录下执行vi ~/.bashrc命令，删除Python环境变量。类似如下内容（以下仅为示例，请用户根据现场实际Python环境变量进行删除）： export LD_LIBRARY_PATH=/usr/local/python3.7.5/lib:$LD_LIBRARY_PATH export PATH=/usr/local/python3.7.5/bin:$PATH b. 删除后，执行如下命令使其生效。 source ~/.bashrc

-  若用户是使用的export方式设置Python环境变量，该种方式设置的环境变量只在当前窗口有效，则用户重新打开另一个窗口执行yum相关命令即可。

说明

在另一个窗口执行完yum命令后，请用户注意回到之前的窗口进行操作，避免使用的 Python环境错误。

13.6 安装CANN 包时报错pip3：command not found

问题描述

安装CANN软件包的时候，报错pip3：command not found，导致安装中止。

图13-3 报错截图

可能原因

CANN 软件包中部分组件依赖pip3进行安装，但当前环境pip3命令不生效，可能是未配置相关环境变量。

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

注意如果后续您有使用环境上其他python版本的需求，则不建议将以上命令写入到 ~/.bashrc文件中。

13.7 CentOS 7.6 容器镜像内安装CANN 包报错 “which:command not found”

问题描述

在CentOS 7.6容器镜像内安装CANN软件包的时候，报错“which:command not found”，导致安装中止。

图13-4 报错截图

可能原因

CANN 软件包中部分组件依赖Linux工具which进行安装，但CentOS 7.6上默认未安装 which，导致安装失败。

解决措施

执行如下命令，安装which，安装完成后继续执行CANN软件包的安装命令。

yum install -y which

13.8 容器里安装CANN 时报错提示“Cannot fork”

问题描述

在ubuntu系统的容器里安装CANN软件包时，出现报错提示“Cannot fork”。

解决措施

步骤1 执行如下命令检查软链接指向的文件是否为dash。

ls -l /bin/sh

步骤2 如果回显为dash，执行如下命令，将/bin/sh链接修改为/bin/bash，修改后重新执行

安装命令。

ln -sf bash /bin/sh

回显示例如下：

----结束

13.9 openssl-devel 安装时报错提示so 文件冲突

问题描述

运行yum install -y openssl-devel命令进行安装时，出现so文件冲突错误，如下图所示：

可能原因

原生包openssl-libs-1.1.1f-7.h1.eulerosv2r9 和即将安装的openssl-SMx-libs-1.1.1f-7.eulerosv2r9 包冲突。

注意：不要去强制卸载openssl-libs,因为ssl认证的服务依赖这个包，比如scp或者ssh等服务依赖于这个包的libcrypto.so.1.1库。另外这个包丢失，会导致rpm包失效。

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

13.10 pip3 安装软件包时，出现read time out 报错

问题描述

使用pip3下载相关依赖报错，比如执行pip3 install scipy进行安装出现read time out 错误，如下图所示：

可能原因

网络不稳定的情况下，下载时间长而且下载速度慢，尤其是下载numpy和scipy这种较大的包的时候socket数据通信会经常出现这个问题。

解决措施

用-i参数来指定常用的其它源，如下命令所示：

pip3 install scipy -i xxx

xxx请用户根据需求自行填写可用的源。

13.11 pip3 install scipy 报错

问题描述

安装scipy时，提示如下错误信息。

图13-5 错误信息

可能原因

报错信息提示在/usr/lib64目录下找不到lapack和blas的库，但是实际在该目录下能找到，应该是识别不到so.3的库。

解决措施

创建liblapack.so.3和libblas.so.3对应的so的软连接。

```
使用软件包的安装用户，执行如下命令：
cd /usr/lib64
ln -s libblas.so.3 libblas.so
ln -s liblapack.so.3 liblapack.so
```

13.12 pip3 install numpy 报错

问题描述

安装依赖时，使用pip3 install numpy命令安装时报错“Could not build wheels for numpy which use PEP 517 and cannot be install directly”，提示信息如下：

可能原因

centos等系统默认安装的gcc版本较低，导致numpy安装失败。

解决措施

执行如下命令安装：

```
export CFLAGS=-std=c99
pip3 install numpy==1.19.2
```

13.13 pip3 install 报错 “subprocess.CalledProcessError：Command '('lsb_release', '-a')' return non-zero exit status 1”

问题描述

安装依赖时，使用pip3 install xxx命令安装相关软件时报错 “subprocess.CalledProcessError：Command '('lsb_release', '-a')' return non-zero exit status 1”，提示信息如下：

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

13.14 Python 版本不一致导致的问题

问题描述

普通用户下，如果用户的其他软件依赖的Python版本和我们要求的Python版本不一致，可能会出现问题。

解决措施

建议使用Python的venv。Python虚拟环境用于将软件包安装与系统隔离开来。

13.15 安装时配置临时文件的路径

因为CANN软件包安装时所需空间较大，如果安装时遇到空间不足，可以通过TMPDIR 环境变量，将解压的临时文件存放目录修改为剩余空间更大的磁盘上的目录，配置后再执行安装操作，示例命令如下:

export TMPDIR=/path/to/directory

/path/to/directory为想要设置的临时文件夹的路径，设置前确保路径是存在的，并且有足够的权限来创建和访问文件。如果设置为无效路径，则默认解压至$HOME下。

13.16 安装run 包失败，日志中报错“usergroup=root not right！”

问题描述

安装run包失败，日志中报错“usergroup=root not right！”。

图13-6 报错截图

可能原因

使用非root用户登录环境，切换至root用户执行安装操作时，切换后系统环境变量 USER值仍为登录环境的非root用户。

解决措施

执行如下命令，手动将USER环境变量设置为实际执行安装的用户后，再进行安装：

export USER=root

13.17 使用glibc 2.28 版本运行业务调用malloc 接口出现 Core Dump 问题

问题描述

在glibc 2.28版本的docker环境中运行视频解析、目标识别相关业务时出现Core Dump，通过排查堆栈信息，实际为调用glibc的malloc接口时出现异常，堆栈信息如下图所示。

图13-7 堆栈信息

解决措施

因glibc 2.28版本存在bug引发该问题，glibc 2.29版本现已修复，用户可以在执行业务之前，通过设置环境变量的方式修改malloc接口，配置命令如下：

export GLIBC_TUNABLES=glibc.malloc.tcache_count=0

13.18 模型训练时报错“NotImplementedError: Cannot convert a symbolic Tensor to a numpy array”

问题描述

部分模型训练时，会出现报错“NotImplementedError: Cannot convert a symbolic Tensor to a numpy array”，导致模型训练失败，报错示例如下：

图13-8 报错截图

可能原因

numpy的版本过高，不支持当前模型进行训练。

解决措施

卸载当前版本的numpy，安装1.19.5版本的numpy，重新启动训练任务。

13.19 openEuler 22.03 上运行业务时，出现firewalld 相关 soft lockup 或ksoftirqd 占用CPU 过高

问题描述

在openEuler 22.03上同时使用默认的18.09版本docker与1.0.2版本firewalld时，运行业务出现firewalld相关soft lockup或ksoftirqd占用CPU过高的情况。

查询结果如下所示：

图13-9 查询结果1

图13-10 查询结果2

可能原因

18.09版本docker基于iptables写入规则，1.0.2版本firewalld基于nftables写入规则，两者无法匹配。

解决措施

编辑“/etc/firewalld/firewalld.conf”文件，将FirewallBackend字段修改为 iptables。

13.20 在Ubuntu 22.04 上执行atc 转换时，报错：fatal error: 'cstdint' file not found

问题描述

在Ubuntu 22.04上执行atc转换命令时，报错：fatal error: 'cstdint' file not found。

图13-11 报错截图

可能原因

环境上安装了gcc的多个版本，ccec编译时，会寻找默认安装路径下高版本的gcc，但 gcc高版本安装是缺失了文件，导致找不到cstdint头文件。

定位思路如下：

步骤1 执行命令查看环境上gcc情况。

```
cd /usr/lib/gcc/aarch64-linux-gnu
ll
```

查询结果如下图所示，存在gcc11和gcc12两个安装目录。

步骤2 执行命令查询环境上的gcc版本。

dpkg -l | grep gcc

查询结果如下所示，存在gcc 11和gcc 12两个版本。

步骤3 检查各版本下是否包含头文件，发现仅gcc 11版本下存在头文件，路径如下所示。

/usr/include/c++/11/cstdint

----结束

解决措施

执行如下命令，卸载环境上的gcc 12，使用已安装的gcc 11进行编译。

apt remove gcc-12 libgcc-12-dev
