# CANN 8.2.RC1 Software Installation Guide (ZH)

> Version: `CANN 8.2.RC1` | Sections: 6 | Source: CANN 8.2.RC1 Software Installation Guide (ZH) (CANN 8.2.RC1, official PDF)

## Table of Contents

1. 1 快速安装CANN
2. 2 安装指南
3. 3 安全加固
4. 4 附录A：参考信息
5. 5 附录B：常用操作
6. 6 附录C：安装故障处理

---

## 1 快速安装CANN

1 快速安装CANN

本节提供快速安装CANN软件的示例命令，详细安装步骤请参考安装指南。

推荐使用在线安装（Conda）方式，无需安装前置依赖，可直接安装最新版本的软件包。

安装前准备

-  安装前请确认已安装NPU驱动和固件。

-  除在线安装（Conda）方式外，使用其他的安装方式时，需确保已具备Python环境及pip3，当前CANN支持Python3.7.x至3.11.4版本。

-  离线安装时，请单击获取链接下载CANN软件包，并上传到安装环境任意路径。

安装CANN

表1-1 安装CANN

- **Atl as A3 系列产品**
  - **操作系统**: openEuler 、 CentOS、 Kylin、 BCLinux、 UOSV20、 AntOS、 CTyunOS 、 CULinux、 Tlinux、 MTOS
  - **安装方式**: 在线安装 （Co nda ）
  - **安装命令**: # 安装Toolkit开发套件包 conda config --add channels https://repo.huaweicloud.com/ascend/repos/conda/conda install ascend::cann-toolkit # 配置环境变量 source /home/miniconda3/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 conda install ascend::a3-cann-kernels
- **产品类型**
  - **操作系统**: Debian、 Ubuntu、 veLinux
  - **安装方式**: 在线安装 （Yu m） 离线安装 在线安装 （Co nda ） 离线安装
  - **安装命令**: # 安装Toolkit开发套件包 sudo curl https://repo.oepkgs.net/ascend/cann/ascend.repo -o /etc/yum.repos.d/ascend.repo && yum makecache sudo yum install -y Ascend-cann-toolkit-8.2.RC1 # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 sudo yum install -y Atlas-A3-cann-kernels-8.2.RC1 # 安装Toolkit开发套件包 chmod +x Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run ./Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run --install # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 chmod +x Atlas-A3-cann-kernels_8.2.RC1_linux-aarch64.run ./Atlas-A3-cann-kernels_8.2.RC1_linux-aarch64.run --install # 安装Toolkit开发套件包 conda config --add channels https://repo.huaweicloud.com/ascend/repos/conda/conda install ascend::cann-toolkit # 配置环境变量 source
  /home/miniconda3/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 conda install ascend::a3-cann-kernels # 安装Toolkit开发套件包 chmod +x Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run ./Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run --install # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 chmod +x Atlas-A3-cann-kernels_8.2.RC1_linux-aarch64.run ./Atlas-A3-cann-kernels_8.2.RC1_linux-aarch64.run --install
- **Atl as A2 系列产品**
  - **操作系统**: openEuler 、 CentOS、 Kylin、 BCLinux、 UOSV20、 AntOS、 CTyunOS 、 CULinux、 Tlinux、 MTOS
  - **安装方式**: 在线安装 （Co nda ） 在线安装 （Yu m）
  - **安装命令**: # 安装Toolkit开发套件包 conda config --add channels https://repo.huaweicloud.com/ascend/repos/conda/conda install ascend::cann-toolkit # 配置环境变量 source /home/miniconda3/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 conda install ascend::cann-kernels-910b # 安装Toolkit开发套件包 sudo curl https://repo.oepkgs.net/ascend/cann/ascend.repo -o /etc/yum.repos.d/ascend.repo && yum makecache sudo yum install -y Ascend-cann-toolkit-8.2.RC1 # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 sudo yum install -y Ascend-cann-kernels-910b-8.2.RC1

| 产品类型 | 操作系统 | 安装方式 | 安装命令 |
| --- | --- | --- | --- |
|  |  | 离线安装 | # 安装Toolkit开发套件包 chmod +x Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run ./Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run --install # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 chmod +x Ascend-cann-kernels-910b_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-910b_8.2.RC1_linux-aarch64.run --install |
|  | Debian、 Ubuntu、 veLinux | 在线安装 （Co nda ） | # 安装Toolkit开发套件包 conda config --add channels https://repo.huaweicloud.com/ascend/repos/conda/conda install ascend::cann-toolkit # 配置环境变量 source /home/miniconda3/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 conda install ascend::cann-kernels-910b |
|  |  | 离线安装 | # 安装Toolkit开发套件包 chmod +x Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run ./Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run --install # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 chmod +x Ascend-cann-kernels-910b_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-910b_8.2.RC1_linux-aarch64.run --install |
| Atl as 训练系列产品 | openEuler 、 CentOS、 Kylin、 BCLinux、 UOSV20、 AntOS、 CTyunOS 、 CULinux、 Tlinux、 MTOS | 在线安装 （Co nda ） | # 安装Toolkit开发套件包 conda config --add channels https://repo.huaweicloud.com/ascend/repos/conda/conda install ascend::cann-toolkit # 配置环境变量 source /home/miniconda3/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 conda install ascend::cann-kernels-910 |
|  |  | 在线安装 （Yu m） | # 安装Toolkit开发套件包 sudo curl https://repo.oepkgs.net/ascend/cann/ascend.repo -o /etc/yum.repos.d/ascend.repo && yum makecache sudo yum install -y Ascend-cann-toolkit-8.2.RC1 # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包# sudo yum install -y Ascend-cann-kernels-910-8.2.RC1 |

| 产品类型 | 操作系统 | 安装方式 | 安装命令 |
| --- | --- | --- | --- |
|  |  | 离线安装 | # 安装Toolkit开发套件包 chmod +x Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run ./Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run --install # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包# chmod +x Ascend-cann-kernels-910_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-910_8.2.RC1_linux-aarch64.run --install |
|  | Debian、 Ubuntu、 veLinux | 在线安装 （Co nda ） | # 安装Toolkit开发套件包 conda config --add channels https://repo.huaweicloud.com/ascend/repos/conda/conda install ascend::cann-toolkit # 配置环境变量 source /home/miniconda3/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 conda install ascend::cann-kernels-910 |
|  |  | 离线安装 | # 安装Toolkit开发套件包 chmod +x Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run ./Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run --install # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包# chmod +x Ascend-cann-kernels-910_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-910_8.2.RC1_linux-aarch64.run --install |
| Atl as 推理系列产品 | openEuler 、 CentOS、 Kylin、 BCLinux、 UOSV20、 AntOS、 CTyunOS 、 CULinux、 Tlinux、 MTOS | 在线安装 （Co nda ） | # 安装Toolkit开发套件包 conda config --add channels https://repo.huaweicloud.com/ascend/repos/conda/conda install ascend::cann-toolkit # 配置环境变量 source /home/miniconda3/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 conda install ascend::cann-kernels-310p |
|  |  | 在线安装 （Yu m） | # 安装Toolkit开发套件包 sudo curl https://repo.oepkgs.net/ascend/cann/ascend.repo -o /etc/yum.repos.d/ascend.repo && yum makecache sudo yum install -y Ascend-cann-toolkit-8.2.RC1 # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包# sudo yum install -y Ascend-cann-kernels-310p-8.2.RC1 |

| 产品类型 | 操作系统 | 安装方式 | 安装命令 |
| --- | --- | --- | --- |
|  |  | 离线安装 | # 安装Toolkit开发套件包 chmod +x Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run ./Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run --install # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包# chmod +x Ascend-cann-kernels-310p_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-310p_8.2.RC1_linux-aarch64.run --install |
|  | Debian、 Ubuntu、 veLinux | 在线安装 （Co nda ） | # 安装Toolkit开发套件包 conda config --add channels https://repo.huaweicloud.com/ascend/repos/conda/conda install ascend::cann-toolkit # 配置环境变量 source /home/miniconda3/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 conda install ascend::cann-kernels-310p |
|  |  | 离线安装 | # 安装Toolkit开发套件包 chmod +x Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run ./Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run --install # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包# chmod +x Ascend-cann-kernels-310p_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-310p_8.2.RC1_linux-aarch64.run --install |
| Atl as 200 I/50 0 A2 推理产品 | openEuler 、 CentOS、 Kylin、 BCLinux、 UOSV20、 AntOS、 CTyunOS 、 CULinux、 Tlinux、 MTOS | 在线安装 （Co nda ） | # 安装Toolkit开发套件包 conda config --add channels https://repo.huaweicloud.com/ascend/repos/conda/conda install ascend::cann-toolkit # 配置环境变量 source /home/miniconda3/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 conda install ascend::cann-kernels-310b |
|  |  | 在线安装 （Yu m） | # 安装Toolkit开发套件包 sudo curl https://repo.oepkgs.net/ascend/cann/ascend.repo -o /etc/yum.repos.d/ascend.repo && yum makecache sudo yum install -y Ascend-cann-toolkit-8.2.RC1 # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包# sudo yum install -y Ascend-cann-kernels-310b-8.2.RC1 |

| 产品类型 | 操作系统 | 安装方式 | 安装命令 |
| --- | --- | --- | --- |
|  |  | 离线安装 | # 安装Toolkit开发套件包 chmod +x Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run ./Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run --install # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包# chmod +x Ascend-cann-kernels-310b_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-310b_8.2.RC1_linux-aarch64.run --install |
|  | Debian、 Ubuntu、 veLinux | 在线安装 （Co nda ） | # 安装Toolkit开发套件包 conda config --add channels https://repo.huaweicloud.com/ascend/repos/conda/conda install ascend::cann-toolkit # 配置环境变量 source /home/miniconda3/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包 conda install ascend::cann-kernels-310b |
|  |  | 离线安装 | # 安装Toolkit开发套件包 chmod +x Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run ./Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run --install # 配置环境变量 source /usr/local/Ascend/ascend-toolkit/set_env.sh # 安装Kernels算子包# chmod +x Ascend-cann-kernels-310b_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-310b_8.2.RC1_linux-aarch64.run --install |

安装后配置

安装业务运行时依赖的Python第三方库（如果使用root用户安装，请将命令中的--user 删除）。 pip3 install attrs cython 'numpy>=1.19.2,<=1.24.0' decorator sympy cffi pyyaml pathlib2 psutil protobuf==3.20.0 scipy requests absl-py --user

---

## 2 安装指南

2 安装指南

2.1 安装说明

2.2 准备软件包

2.3 安装NPU驱动和固件

2.4 安装CANN（离线安装）

2.5 安装CANN（Yum在线安装）

2.6 安装CANN（Conda在线安装）

2.7 安装CANN（容器场景）

2.8 安装后配置

2.9 高性能配置

2.10 升级

2.11 卸载

2.1 安装说明

本文主要向用户介绍如何快速完成昇腾NPU（Neural Network Processing Unit，神经网络处理器单元）驱动和固件、CANN（Compute Architecture for Neural Networks，异构计算架构）软件的安装。

安装方案

本文档包含物理机、容器、虚拟机场景下，安装驱动、固件和CANN软件的方案，部署架构如图2-1所示。

图2-1 安装方案

以上安装方案不支持Atlas 200I A2 加速模块（RC场景）、Atlas 500 A2 智能小站，边缘设备请参考边缘设备的指导文档进行环境部署。

非昇腾设备请参考5.3 在非昇腾设备上安装CANN。

操作系统为openEuler 22.03 LTS SP4时，若待部署环境无法连接网络，请参考离线安装部署。

硬件配套和支持的操作系统

各硬件产品对应物理机部署场景支持的操作系统和内核版本要求请参考兼容性查询助手。

各硬件产品对应虚拟机部署场景支持的操作系统请参考4.3 操作系统兼容性说明。

各硬件产品对应容器部署场景支持的操作系统请参考4.3 操作系统兼容性说明。

2.2 准备软件包

软件包下载

当前CANN软件支持通过离线安装run格式软件包、Yum在线安装和Conda在线安装， 不同的安装类型获取软件包的方式不同，请参考本节内容进行获取。

离线安装时，请单击获取链接，确认版本信息后获取如下所示软件包，并上传至安装环境的任意目录如“/home”。

在线安装时，请参考下表，获取昇腾NPU驱动和昇腾NPU固件，CANN软件包支持在线一键下载和安装。

CANN软件包中，Toolkit、NNAE和NNRT根据业务需求选其一安装，Kernels和NNAL 根据业务需求可选安装。

下载本软件即表示您同意华为企业业务最终用户许可协议（EULA）的条款和条件。

表2-1 软件包清单（离线安装）

| 软件类型 | 软件包说明 | 软件包名称 |
| --- | --- | --- |
| 昇腾NPU驱动 | 部署在昇腾AI处理器，用于管理查询昇腾AI处理器，同时为上层 CANN软件提供处理器控制、资源分配等接口。 | Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run |
| 昇腾NPU固件 | 固件包含昇腾AI处理器自带的OS 、 电源器件和功耗管理器件控制软件，分别用于后续加载到AI处理器的模型计算、处理器启动控制和功耗控制。 | Ascend-hdk-<chip_type>-npu-frimware_<version>.run |
| Toolkit | CANN开发套件包，在训练&推理& 开发调试场景下安装，主要用于训练和推理业务、模型转换、算子/应用/模型的开发和编译。 | Ascend-cann-toolkit_<version>_linux-<arch>.run |
| NNAE （Ascend Neural Network Acceleration Engine） | CANN深度学习引擎包，在训练& 推理场景下安装，主要用于训练和推理业务。 | Ascend-cann-nnae_<version>_linux-<arch>.run |
| NNRT （Ascend Neural Network Runtime） | CANN离线推理引擎包，在边缘推理场景下安装，仅支持离线推理， 主要用于应用程序的模型推理。 | Ascend-cann-nnrt_<version>_linux-<arch>.run |
| Kernels | CANN二进制算子包，包括单算子 API执行（例如aclnn类API）动态库/静态库文件，以及kernel二进制文件。 使用场景：; • 单算子API执行（例如aclnn类 API）场景下必须安装该软件包。; • 图模式动态shape场景下，建议安装该软件包，安装后可提升编译性能。; • 图模式静态shape场景下，若安装该软件包，安装后可以提升编译性能。若不安装该软件包，按照确定shape编译新的kernel， 可以提升算子执行性能。 安装时需已安装Toolkit或NNAE或 NNRT软件包，请选择运行设备对应产品类型和架构的Kernels软件包。 | Ascend-cann-kernels-<chip_type>_<version>_li nux-<arch>.run 针对Atlas A3 训练系列产品和Atlas A3 推理系列产品，请获取：Atlas-<type>-cann-kernels_<version>_linux-<arch>.run |
| NNAL （Ascend Neural Network Acceleration Library） | CANN神经网络加速库，包含ATB （Ascend Transformer Boost）加速库和SiP（Ascend SiP Boost）信号处理加速库。; • ATB加速库：面向大模型领域， 可以提升大模型训练和推理性能。; • SiP加速库：面向AI模型场景 （Python）、Torch NPU Adapter（PTA）和信号处理场景（C++），提供一系列信号处理领域相关的高性能算子。 安装时需已安装Toolkit或NNAE软件包。 | Ascend-cann-nnal_<version>_linux-<arch>.run |

表2-2 软件包清单（在线安装Yum）

| 软件类型 | 软件包说明 | 软件包名称 | 获取链接 |
| --- | --- | --- | --- |
| 昇腾NPU驱动 | 部署在昇腾AI处理器，用于管理查询昇腾AI处理器，同时为上层CANN软件提供处理器控制、资源分配等接口。 | Ascend-hdk-<chip_type>-npu-driver_<version>_linux -<arch>.run | 获取链接 |
| 昇腾NPU固件 | 固件包含昇腾AI处理器自带的OS 、电源器件和功耗管理器件控制软件，分别用于后续加载到AI处理器的模型计算、处理器启动控制和功耗控制。 | Ascend-hdk-<chip_type>-npu-firmware_<version>.ru n |  |
| Toolkit | CANN开发套件包，在训练& 推理&开发调试场景下安装， 主要用于训练和推理业务、 模型转换、算子/应用/模型的开发和编译。 | Ascend-cann-toolkit_<version>_linux | 支持在线一键下载和安装， 无需获取软件包 |
| NNAE （Ascend Neural Network Acceleration Engine） | CANN深度学习引擎包，在训练&推理场景下安装，主要用于训练和推理业务。 | Ascend-cann-nnae_<version>_linux | 支持在线一键下载和安装， 无需获取软件包 |
| NNRT （Ascend Neural Network Runtime） | CANN离线推理引擎包，在边缘推理场景下安装，仅支持离线推理，主要用于应用程序的模型推理。 | Ascend-cann-nnrt_<version>_linux | 支持在线一键下载和安装， 无需获取软件包 |
| Kernels | CANN二进制算子包，包括单算子API执行（例如aclnn 类API）动态库/静态库文件，以及kernel二进制文件。 使用场景：; • 单算子API执行（例如 aclnn类API）场景下必须安装该软件包。; • 图模式动态shape场景下，建议安装该软件包， 安装后可提升编译性能。; • 图模式静态shape场景下，若安装该软件包，安装后可以提升编译性能。 若不安装该软件包，按照确定shape编译新的 kernel，可以提升算子执行性能。 安装时需已安装Toolkit或 NNAE或NNRT软件包，请选择运行设备对应产品类型和架构的Kernels软件包。 | Ascend-cann-kernels-<chip_type>_<version>_linux 针对Atlas A3 训练系列产品和Atlas A3 推理系列产品，请获取： Atlas-<type>-cann-kernels_<version>_linu x | 支持在线一键下载和安装， 无需获取软件包 |
| NNAL （Ascend Neural Network Acceleration Library） | CANN神经网络加速库，包含ATB（Ascend Transformer Boost）加速库和SiP （Ascend SiP Boost）信号处理加速库。; • ATB加速库：面向大模型领域，可以提升大模型训练和推理性能。; • SiP加速库：面向AI模型场景（Python）、Torch NPU Adapter（PTA）和信号处理场景（C++）， 提供一系列信号处理领域相关的高性能算子。 安装时需已安装Toolkit或 NNAE软件包。 | Ascend-cann-nnal_<version>_linux | 支持在线一键下载和安装， 无需获取软件包 |

表2-3 软件包清单（在线安装Conda）

| 软件类型 | 软件包说明 | 软件包名称 | 获取链接 |
| --- | --- | --- | --- |
| 昇腾NPU驱动 | 部署在昇腾AI处理器，用于管理查询昇腾AI处理器，同时为上层CANN软件提供处理器控制、资源分配等接口。 | Ascend-hdk-<chip_type>-npu-driver_<version>_linux -<arch>.run | 获取链接 |
| 昇腾NPU固件 | 固件包含昇腾AI处理器自带的OS 、电源器件和功耗管理器件控制软件，分别用于后续加载到AI处理器的模型计算、处理器启动控制和功耗控制。 | Ascend-hdk-<chip_type>-npu-frimware_<version>.ru n |  |
| Toolkit | CANN开发套件包，在训练& 推理&开发调试场景下安装， 主要用于训练和推理业务、 模型转换、算子/应用/模型的开发和编译。 | Ascend-cann-toolkit_<version>_linux | 支持在线一键下载和安装， 无需获取软件包 |
| Kernels | CANN二进制算子包，包括单算子API执行（例如aclnn 类API）动态库/静态库文件，以及kernel二进制文件。 使用场景：; • 单算子API执行（例如 aclnn类API）场景下必须安装该软件包。; • 图模式动态shape场景下，建议安装该软件包， 安装后可提升编译性能。; • 图模式静态shape场景下，若安装该软件包，安装后可以提升编译性能。 若不安装该软件包，按照确定shape编译新的 kernel，可以提升算子执行性能。 安装时需已安装Toolkit软件包，请选择运行设备对应产品类型和架构的Kernels软件包。 | Ascend-cann-kernels-<chip_type>_<version>_linux 针对Atlas A3 训练系列产品和Atlas A3 推理系列产品，请获取： Atlas-<type>-cann-kernels_<version>_linu x | 支持在线一键下载和安装， 无需获取软件包 |
| NNAL （Ascend Neural Network Acceleration Library） | CANN神经网络加速库，包含ATB（Ascend Transformer Boost）加速库和SiP （Ascend SiP Boost）信号处理加速库。; • ATB加速库：面向大模型领域，可以提升大模型训练和推理性能。; • SiP加速库：面向AI模型场景（Python）、Torch NPU Adapter（PTA）和信号处理场景（C++）， 提供一系列信号处理领域相关的高性能算子。 安装时需已安装Toolkit软件包。 | Ascend-cann-nnal_<version>_linux | 支持在线一键下载和安装， 无需获取软件包 |

说明

-  <version>表示软件版本号

-  <arch>表示CPU架构

-  <type>表示产品类型

-  <chip_type>表示处理器类型

软件数字签名验证

为了防止软件包在传递过程或存储期间被恶意篡改，下载软件包时需下载对应的数字签名文件用于完整性验证。

请单击PGP数字签名工具包获取工具包，将工具包解压后，请参考文件夹中的 《OpenPGP签名验证指南》，对下载的软件包进行PGP数字签名校验。如果校验失败，请不要使用该软件包，访问支持与服务在论坛求助或提交技术工单。

2.3 安装NPU 驱动和固件

物理机和容器部署场景，只需要在物理机安装NPU驱动和固件。

虚拟机部署场景，请参考本章节在物理机安装NPU驱动和固件，同时在虚拟机仅安装 NPU驱动。

安装前检查

用户可使用如下命令查询当前环境是否安装驱动，若返回驱动相关信息说明已安装。 npu-smi info

-  首次安装场景：硬件设备刚出厂时未安装驱动，或者硬件设备前期安装过驱动和固件但是当前已卸载，上述场景属于首次安装场景，需按照“驱动 > 固件”的顺序安装驱动和固件。

-  覆盖安装场景：硬件设备前期安装过驱动和固件且未卸载，当前要再次安装驱动和固件，此场景属于覆盖安装场景，需按照“固件 > 驱动”的顺序安装。

准备用户

本节指导用户创建安装和运行用户，若用户已存在，请跳过本节内容。

表2-4 用户类型

| 组件 | 安装用户 | 运行用户 |
| --- | --- | --- |
| NPU驱动和固件 | root | • 由于安装驱动固件时，运行用户和用户组默认指定为HwHiAiUser，需在安装软件包前自行创建HwHiAiUser的运行用户和用户组。; • 若创建的用户和用户组是非 HwHiAiUser，安装驱动和固件时必须指定运行用户。 |

本文档中的示例步骤使用的用户如下：

-  以root用户安装驱动、固件。

-  以非root用户HwHiAiUser（驱动固件的默认运行用户）为运行用户。

```
执行如下示例命令，创建HwHiAiUser用户和用户组：
groupadd HwHiAiUser
useradd -g HwHiAiUser -d /home/HwHiAiUser -m HwHiAiUser -s /bin/bash
```

默认用户HwHiAiUser的用途和配置要求，请以《Atlas 系列硬件产品 账户清单》为准，若想创建其他非root用户，请用户自行创建。

需注意，若安装驱动固件时未使用--install-for-all参数，CANN软件包运行用户需与驱动固件的运行用户为同一个用户组。

安装依赖

请根据不同类型的操作系统，选择对应的命令安装所需依赖。

步骤1 执行如下命令检查源是否可用。

Debian、Ubuntu、veLinux： apt-get update

如果命令执行报错或者等待时间过长，则检查网络是否连接或修改“/etc/apt/sources.list”文件为可用源（以配置华为镜像源为例，可参考华为开源镜像站中镜像源对应的配置方法操作）。

openEuler、CentOS、Kylin、BCLinux、UOS V20、AntOS、CTyunOS、CULinux、 Tlinux、MTOS、Euler： yum makecache

如果命令执行报错或者等待时间过长，则检查网络是否连接或修改“/etc/yum.repos.d/xxxx.repo”文件为可用源（以配置华为镜像源为例，可参考华为开源镜像站中镜像源对应的配置方法操作）。

步骤2 执行命令安装所需依赖

Debian、Ubuntu、veLinux： apt-get install -y make dkms gcc linux-headers-$(uname -r)

openEuler、CentOS、Kylin、BCLinux、UOS V20、AntOS、CTyunOS、CULinux、 Tlinux、MTOS、Euler： yum install -y make dkms gcc kernel-headers-$(uname -r) kernel-devel-$(uname -r)

-  如果出现报错或者依赖不存在，请参见5.1 安装驱动源码编译所需依赖解决。

-  openEuler 24.03需手动配置环境变量，指定标准库头文件路径，请参见指定标准库头文件路径（可选）操作。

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

1. 执行如下命令安装驱动。 ./Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run --full --install-for-all 若系统出现如下关键回显信息，则表示驱动安装成功。 Driver package installed successfully! 若执行上述安装命令出现缺失部分Linux工具，请根据安装过程中回显信息提示自行安装。若出现dkms和缺少依赖等相关报错，请参见6.1 驱动安装出现报错解决。

2. 执行如下命令安装固件。 ./Ascend-hdk-<chip_type>-npu-firmware_<version>.run --full 若系统出现如下关键回显信息，表示固件安装成功。

```
Firmware package installed successfully! Reboot now or after driver installation for the installation/
upgrade to take effect
```

说明

如果驱动和固件运行用户和运行用户组未按照示例步骤创建为HwHiAiUser时，则在安装驱动和固件包时必须指定运行用户和用户组，示例命令如下：

```
./Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run --full --install-
username=<username> --install-usergroup=<usergroup>
```

步骤4 根据系统提示信息决定是否重启系统，若需要重启，请执行以下命令；否则，请跳过

此步骤。

reboot

步骤5 执行如下命令查看驱动加载是否成功

npu-smi info

若返回驱动相关信息说明加载成功。否则，说明加载失败，请访问支持与服务在论坛求助或提交技术工单。

----结束

2.4 安装CANN（离线安装）

本节将介绍手动安装xxx.run格式CANN软件包的操作步骤。

安装依赖

安装前需确保已具备Python环境及pip3，当前CANN支持Python3.7.x至3.11.4版本， 若不满足可执行以下命令安装。

Debian、Ubuntu、veLinux： sudo apt-get install -y python3 python3-pip

openEuler、CentOS、Kylin、BCLinux、UOS V20、AntOS、CTyunOS、CULinux、 Tlinux、MTOS、Euler： sudo yum install -y python3 python3-pip

若安装失败、版本不满足或未包含动态库libpython3.x.so请参考5.9 编译安装Python 操作。

安装Toolkit 开发套件包

CANN Toolkit开发套件包，在训练&推理&开发调试场景下安装，主要用于训练和推理业务、模型转换、算子/应用/模型的开发和编译。

须知

安装Toolkit软件前请确保安装目录可用空间大于10G，如不满足请清理空间或更换安装目录。

步骤1 增加对软件包的可执行权限，以aarch64架构为例。

chmod +x Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run

步骤2 安装软件包（安装命令支持--install-path=<path>等参数，具体使用方式请参见参数说

明）。

./Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run --install

如果用户未指定安装路径，则软件会安装到默认路径下，默认安装路径如下。root用户：“/usr/local/Ascend”，非root用户：“${HOME}/Ascend”，${HOME}为当前用户目录。

步骤3 配置环境变量，当前以非root用户安装后的默认路径为例，请用户根据set_env.sh的实

际路径执行如下命令。

source ${HOME}/Ascend/ascend-toolkit/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

----结束

安装NNAE 深度学习引擎包

CANN NNAE深度学习引擎包，在训练&推理场景下安装，主要用于训练和推理业务。

步骤1 增加对软件包的可执行权限，以aarch64架构为例。

chmod +x Ascend-cann-nnae_8.2.RC1_linux-aarch64.run

步骤2 安装软件包（安装命令支持--install-path=<path>等参数，具体使用方式请参见参数说

明）。

./Ascend-cann-nnae_8.2.RC1_linux-aarch64.run --install

如果用户未指定安装路径，则软件会安装到默认路径下，默认安装路径如下。root用户：“/usr/local/Ascend”，非root用户：“${HOME}/Ascend”，${HOME}为当前用户目录。

步骤3 配置环境变量，当前以非root用户安装后的默认路径为例，请用户根据set_env.sh的实

际路径执行如下命令。

source ${HOME}/Ascend/nnae/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

----结束

安装NNRT 离线推理引擎包

CANN NNRT离线推理引擎包，在边缘推理场景下安装，仅支持离线推理，主要用于应用程序的模型推理。

步骤1 增加对软件包的可执行权限，以aarch64架构为例。

chmod +x Ascend-cann-nnrt_8.2.RC1_linux-aarch64.run

步骤2 安装软件包（安装命令支持--install-path=<path>等参数，具体使用方式请参见参数说

明）。

./Ascend-cann-nnrt_8.2.RC1_linux-aarch64.run --install

如果用户未指定安装路径，则软件会安装到默认路径下，默认安装路径如下。root用户：“/usr/local/Ascend”，非root用户：“${HOME}/Ascend”，${HOME}为当前用户目录。

步骤3 配置环境变量，当前以非root用户安装后的默认路径为例，请用户根据set_env.sh的实

际路径执行如下命令。

source ${HOME}/Ascend/nnrt/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

----结束

安装Kernels 算子包

CANN二进制算子包，包括单算子API执行（例如aclnn类API）动态库/静态库文件，以及kernel二进制文件。

Kernels算子包安装之前，需已安装配套版本的CANN软件并配置环境变量。

表2-5 安装Kernels 算子包

| 产品类型 | 架构 | 安装命令 |
| --- | --- | --- |
| Atlas A3 系列产品 | aar ch | chmod +x Atlas-A3-cann-kernels_8.2.RC1_linux-aarch64.run ./Atlas-A3-cann-kernels_8.2.RC1_linux-aarch64.run --install |
|  | x86_64 | chmod +x Atlas-A3-cann-kernels_8.2.RC1_linux-x86_64.run ./Atlas-A3-cann-kernels_8.2.RC1_linux-x86_64.run --install |
| Atlas A2 系列产品 | aar ch | chmod +x Ascend-cann-kernels-910b_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-910b_8.2.RC1_linux-aarch64.run --install |
|  | x86_64 | chmod +x Ascend-cann-kernels-910b_8.2.RC1_linux-x86_64.run ./Ascend-cann-kernels-910b_8.2.RC1_linux-x86_64.run --install |
| Atlas 训练系列产品 | aar ch | chmod +x Ascend-cann-kernels-910_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-910_8.2.RC1_linux-aarch64.run --install |
|  | x86_64 | chmod +x Ascend-cann-kernels-910_8.2.RC1_linux-x86_64.run ./Ascend-cann-kernels-910_8.2.RC1_linux-x86_64.run --install |
| Atlas 推理系列产品 | aar ch | chmod +x Ascend-cann-kernels-310p_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-310p_8.2.RC1_linux-aarch64.run --install |
|  | x86_64 | chmod +x Ascend-cann-kernels-310p_8.2.RC1_linux-x86_64.run ./Ascend-cann-kernels-310p_8.2.RC1_linux-x86_64.run --install |
| Atlas 200I/500 A2 推理产品 | aar ch | chmod +x Ascend-cann-kernels-310b_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-310b_8.2.RC1_linux-aarch64.run --install |
|  | x86_64 | chmod +x Ascend-cann-kernels-310b_8.2.RC1_linux-x86_64.run ./Ascend-cann-kernels-310b_8.2.RC1_linux-x86_64.run --install |

如需同时安装静态库，请将--install变更为--devel参数，执行以上命令。

安装NNAL 神经网络加速库（可选）

NNAL神经网络加速库中提供了ATB（Ascend Transformer Boost）加速库和SiP （AscendSiPBoost）信号处理加速库。

加速库安装之前，需已安装同一版本的Toolkit或NNAE并配置环境变量。

步骤1 增加对软件包的可执行权限，以aarch64架构为例。

chmod +x Ascend-cann-nnal_8.2.RC1_linux-aarch64.run

步骤2 安装软件包（安装命令支持--install-path=<path>等参数，具体使用方式请参见参数说

明）。

./Ascend-cann-nnal_8.2.RC1_linux-aarch64.run --install

如果用户未指定安装路径，则软件会安装到默认路径下，默认安装路径如下。root用户：“/usr/local/Ascend”，非root用户：“${HOME}/Ascend”，${HOME}为当前用户目录。

步骤3 配置环境变量，当前以非root用户安装后的默认路径为例，请用户根据加速库对应的

set_env.sh的实际路径进行替换。

需注意，不支持同时配置ATB和SiP的环境变量脚本。

-  ATB加速库： source ${HOME}/Ascend/nnal/atb/set_env.sh

-  SiP加速库： source ${HOME}/Ascend/nnal/asdsip/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

----结束

2.5 安装CANN（Yum 在线安装）

本节将介绍通过Yum快速安装CANN软件的操作步骤。

安装依赖

安装前需确保已具备Python环境及pip3，当前CANN支持的Python版本为Python3.7.x 至3.11.4，若不满足可执行以下命令安装。 sudo yum install -y python3 python3-pip

若安装失败、版本不满足或者未包含动态库libpython3.x.so请参考5.9 编译安装 Python操作。

配置昇腾源

执行如下命令配置昇腾源，否则将无法安装。

```
sudo curl https://repo.oepkgs.net/ascend/cann/ascend.repo -o /etc/yum.repos.d/ascend.repo && yum
makecache
```

安装Toolkit 开发套件包

CANN Toolkit开发套件包，在训练&推理&开发调试场景下安装，主要用于训练和推理业务、模型转换、算子/应用/模型的开发和编译。

须知

安装Toolkit软件前请确保安装目录可用空间大于10G，如不满足请清理空间或更换安装目录。

步骤1 执行安装命令。

sudo yum install -y Ascend-cann-toolkit-8.2.RC1

Yum在线安装时仅支持安装在默认路径“/usr/local/Ascend”下。

步骤2 配置环境变量。

source /usr/local/Ascend/ascend-toolkit/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

----结束

安装NNAE 深度学习引擎包

CANN NNAE深度学习引擎包，在训练&推理场景下安装，主要用于训练和推理业务。

步骤1 执行安装命令。

sudo yum install -y Ascend-cann-nnae-8.2.RC1

Yum在线安装时仅支持安装在默认路径“/usr/local/Ascend”下。

步骤2 配置环境变量。

source /usr/local/Ascend/nnae/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

----结束

安装NNRT 离线推理引擎包

CANN NNRT离线推理引擎包，在边缘推理场景下安装，仅支持离线推理，主要用于应用程序的模型推理。

步骤1 执行安装命令。

sudo yum install -y Ascend-cann-nnrt-8.2.RC1

Yum在线安装时仅支持安装在默认路径“/usr/local/Ascend”下。

步骤2 配置环境变量。

source /usr/local/Ascend/nnrt/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

----结束

安装Kernels 算子包

CANN二进制算子包，包括单算子API执行（例如aclnn类API）动态库/静态库文件，以及kernel二进制文件。

Kernels算子包安装之前，需已安装配套版本的CANN软件并配置环境变量。

表2-6 安装Kernels 算子包

| 产品类型 | 安装命令 |
| --- | --- |
| Atlas A3 系列产品 | sudo yum install -y Atlas-A3-cann-kernels-8.2.RC1 |
| Atlas A2 系列产品 | sudo yum install -y Ascend-cann-kernels-910b-8.2.RC1 |
| Atlas 训练系列产品 | sudo yum install -y Ascend-cann-kernels-910-8.2.RC1 |
| Atlas 推理系列产品 | sudo yum install -y Ascend-cann-kernels-310p-8.2.RC1 |
| Atlas 200I/500 A2 推理产品 | sudo yum install -y Ascend-cann-kernels-310b-8.2.RC1 |

安装NNAL 神经网络加速库（可选）

NNAL神经网络加速库中提供了ATB（Ascend Transformer Boost）加速库和SiP （AscendSiPBoost）信号处理加速库。

加速库安装之前，需已安装同一版本的Toolkit或NNAE并配置环境变量。

步骤1 执行安装命令。

sudo yum install -y Ascend-cann-nnal-8.2.RC1

Yum在线安装时仅支持安装在默认路径“/usr/local/Ascend”下。

步骤2 配置环境变量。

需注意，不支持同时配置ATB和SiP加速库的环境变量脚本。

-  ATB加速库： source /usr/local/Ascend/nnal/atb/set_env.sh

-  SiP加速库： source /usr/local/Ascend/nnal/asdsip/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

----结束

2.6 安装CANN（Conda 在线安装）

本节提供了通过Conda快速安装CANN软件的操作步骤，支持的CANN软件包及版本详见软件包列表。

前提条件

Conda虚拟环境的安装目录需有755权限。

配置昇腾源

执行如下命令配置昇腾源，否则将无法安装。 conda config --add channels https://repo.huaweicloud.com/ascend/repos/conda/

安装Toolkit 开发套件包

CANN Toolkit开发套件包，在训练&推理&开发调试场景下安装，主要用于训练和推理业务、模型转换、算子/应用/模型的开发和编译。

须知

安装Toolkit软件前请确保安装目录可用空间大于10G，如不满足请清理空间或更换安装目录。

步骤1 执行安装命令。

conda install ascend::cann-toolkit

以上指令默认安装最新版本的软件包，若需安装其他版本的软件包，可参考软件包列表执行对应指令。

软件包的默认安装路径为所在Conda虚拟环境的Ascend目录下，例如/home/miniconda3/Ascend。

步骤2 配置环境变量，以安装在/home/miniconda3/Ascend为例，请根据实际情况替换路

径。

source /home/miniconda3/Ascend/ascend-toolkit/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

步骤3 安装后检查。执行如下命令查询CANN版本信息，查询结果与安装软件包的版本一致

时，则验证安装成功。

conda list | grep cann

----结束

安装Kernels 算子包

CANN二进制算子包，包括单算子API执行（例如aclnn类API）动态库/静态库文件，以及kernel二进制文件。

Kernels算子包安装之前，需已安装配套版本的Toolkit并配置环境变量。

表2-7 安装Kernels 算子包

| 产品类型 | 安装命令 |
| --- | --- |
| Atlas A3 系列产品 | conda install ascend::a3-cann-kernels |
| Atlas A2 系列产品 | conda install ascend::cann-kernels-910b |
| Atlas 训练系列产品 | conda install ascend::cann-kernels-910 |
| Atlas 推理系列产品 | conda install ascend::cann-kernels-310p |
| Atlas 200I/500 A2 推理产品 | conda install ascend::cann-kernels-310b |

以上指令默认安装最新版本的软件包，需安装指定版本时请自行在软件包后添加版本号，单击软件包列表查看对应指令。

安装NNAL 神经网络加速库（可选）

NNAL神经网络加速库中提供了ATB（Ascend Transformer Boost）加速库和SiP （AscendSiPBoost）信号处理加速库。

步骤1 执行安装命令。

conda install ascend::cann-nnal

以上指令默认安装最新版本的软件包，若需安装其他版本的软件包，可参考软件包列表执行对应指令。

软件包的默认安装路径为所在Conda虚拟环境的Ascend目录下，例如/home/miniconda3/Ascend。

步骤2 配置环境变量，以安装在/home/miniconda3/Ascend为例，请根据实际情况替换路

径。

需注意，不支持同时配置ATB和SiP加速库的环境变量脚本。

-  ATB加速库： source /home/miniconda3/Ascend/nnal/atb/set_env.sh

-  SiP加速库： source /home/miniconda3/Ascend/nnal/asdsip/set_env.sh

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

步骤3 安装后检查。执行如下命令查询CANN版本信息，查询结果与安装软件包的版本一致

时，则验证安装成功。

conda list | grep cann

----结束

2.7 安装CANN（容器场景）

AscendHub提供多种应用场景的容器镜像，可以直接获取使用，该方式仅用于开发调试，正式商用请自行准备镜像。

AscendHub提供如下常用容器镜像：

-  PyTorch：ascend-pytorch

-  MindSpore：ascend-mindspore

-  TensorFlow：ascend-tensorflow

从AscendHub获取镜像请参考如下步骤：

步骤1 单击AscendHub访问昇腾镜像仓库，如图2-2所示登录。

图2-2 登录AscendHub

步骤2 进入所选的镜像类型，选择“镜像版本”页签，下载对应版本的容器镜像，单击“立

即下载”，如图2-3所示。

图2-3 下载容器镜像

步骤3 弹出“镜像下载须知”弹窗，阅读并同意后，单击“立即下载”。如图2-4所示。

图2-4 镜像下载须知

步骤4 根据弹出的下载页面提示步骤，在宿主机上执行命令拉取镜像。如图2-5所示。

图2-5 镜像下载

步骤5 选择“镜像概述”页签，根据概述中的操作步骤启动容器。

----结束

2.8 安装后配置

安装软件包后，请根据业务要求参考本节内容进行配置。

安装运行所需依赖

步骤1 安装g++。

Debian、Ubuntu、veLinux： sudo apt-get install -y g++

openEuler、CentOS、Kylin、BCLinux、UOS V20、AntOS、CTyunOS、CULinux、 Tlinux、MTOS、Euler： sudo yum install -y gcc-c++

步骤2 安装Python第三方库（如果使用root用户安装，请将命令中的--user删除）。

```
pip3 install attrs cython 'numpy>=1.19.2,<=1.24.0' decorator sympy cffi pyyaml pathlib2 psutil
protobuf==3.20.0 scipy requests absl-py --user
```

以上命令会安装最新版本或指定版本的依赖，关于Python第三方库、glibc版本要求请参见4.4 运行依赖列表。

若安装过程中提示pip源不可以用，请参见配置pip源，完成后再执行安装命令。

----结束

运行推理样例

可通过运行一个简单的推理样例，来验证CANN安装的完整性。

单击Link获取快速入门样例，并按README.md中的指导下载样例、准备模型、准备测试图片、编译及运行应用，如果CANN软件安装配置正确，则输出的结果会类似于样例中示例信息。

```
top 1: index[162] value[0.954676]
top 2: index[161] value[0.033442]
top 3: index[166] value[0.006534]
top 4: index[167] value[0.004561]
top 5: index[163] value[0.000315]
```

配置最大线程数（可选）

训练场景下，OS的最大线程数可能不满足训练要求，以root用户执行以下命令修改最大线程数为无限制。

1. 配置环境变量，修改线程数为无限制，打开“/etc/profile”文件。 vi /etc/profile 2. 添加如下内容后保存退出。 ulimit -u unlimited 3. 执行如下命令使环境变量生效。 source /etc/profile

指定标准库头文件路径（可选）

在openEuler 24.03场景下，由于该OS默认的gcc编译器所在路径与常见OS上的编译器路径有差异，在算子开发时，需要通过手动配置CPLUS_INCLUDE_PATH环境变量指定标准库头文件的路径，使毕昇编译器能查找到gcc编译器的头文件。

-  aarch64架构： export CPLUS_INCLUDE_PATH=/usr/include/c++/12:/usr/include/c++/12/backward:/usr/include/c++/12/aarch64-openEuler-linux/:$CPLUS_INCLUDE_PATH

-  x86_64 export CPLUS_INCLUDE_PATH=/usr/include/c++/12:/usr/include/c++/12/backward:/usr/include/c++/12/x86_64-openEuler-linux/:$CPLUS_INCLUDE_PATH

手动配置环境变量（可选）

针对Toolkit和NNAE，除了CANN提供进程级环境变量设置脚本set_env.sh外，用户还可以通过手动配置环境变量。

以Toolkit为例，可执行如下示例命令配置环境变量：

```
export ASCEND_TOOLKIT_HOME=/usr/local/Ascend/ascend-toolkit/latest
export PYTHONPATH=${ASCEND_TOOLKIT_HOME}/python/site-packages:${ASCEND_TOOLKIT_HOME}/opp/
built-in/op_impl/ai_core/tbe:$PYTHONPATH
export LD_LIBRARY_PATH=${ASCEND_TOOLKIT_HOME}/lib64:$LD_LIBRARY_PATH
export PATH=${ASCEND_TOOLKIT_HOME}/bin:${ASCEND_TOOLKIT_HOME}/compiler/ccec_compiler/
bin:$PATH
export ASCEND_AICPU_PATH=${ASCEND_TOOLKIT_HOME}
export ASCEND_OPP_PATH=${ASCEND_TOOLKIT_HOME}/opp
export TOOLCHAIN_HOME=${ASCEND_TOOLKIT_HOME}/toolkit
export ASCEND_HOME_PATH=${ASCEND_TOOLKIT_HOME}
```

示例中，ASCEND_TOOLKIT_HOME请指定为CANN软件安装后文件存储路径。以 Toolkit的默认安装路径为例，root用户：“/usr/local/Ascend/ascend-toolkit/latest”，非root用户：“${HOME}/Ascend/ascend-toolkit/latest”。

2.9 高性能配置

2.9.1 编译优化

在推理业务场景下，使用毕昇编译器编译安装的Python，能有效提升推理性能。

当前主要使用了毕昇编译器的链接时优化（LTO）和PGO（Profile-Guided Optimization）编译优化能力，了解更多原理请参考《毕昇编译器优化与编程指导》。

前提条件

参考《毕昇编译器用户指南》安装毕昇编译器，并配置环境变量。

编译安装Python

步骤1 安装编译Python所需依赖。

Debian、Ubuntu、veLinux： sudo apt-get install -y make cmake libsqlite3-dev libbz2-dev zlib1g-dev libssl-dev libffi-dev

openEuler、CentOS、Kylin、BCLinux、UOS V20、AntOS、CTyunOS、CULinux、 Tlinux、MTOS： sudo yum install -y make cmake sqlite-devel bzip2-devel zlib-devel openssl-devel libffi-devel

步骤2 执行以下命令配置环境变量，指定毕昇编译器进行编译。

```
export CC=clang
export CXX=clang++
export C=clang
```

步骤3 执行以下命令，使用wget下载python源码包，当前以Python 3.9.9为例，下载到安装

环境的任意目录。

wget https://www.python.org/ftp/python/3.9.9/Python-3.9.9.tgz

步骤4 执行以下命令解压源码包。

tar -zxvf Python-3.9.9.tgz

步骤5 使用BiShengCompiler编译Python。进入解压后的文件夹，执行配置、编译和安装命

令。

```
cd Python-3.9.9
./configure --prefix=/usr/local/python3.9.9_bisheng --enable-loadable-sqlite-extensions --enable-shared --
with-lto --enable-optimizations
make -j32 && make install
```

步骤6 配置Python环境变量，以安装路径/usr/local/python3.9.9_bisheng为例，请替换为

Python实际安装路径。

```
export LD_LIBRARY_PATH=/usr/local/python3.9.9_bisheng/lib:$LD_LIBRARY_PATH
export PATH=/usr/local/python3.9.9_bisheng/bin:$PATH
```

----结束

2.9.2 性能优化

本节将介绍基于昇腾AI处理器上的一系列高性能配置操作。

配置高性能模式

原理：通常昇腾AI处理器在能耗菜单（power policy）提供Efficiency 和 Performance 两种配置。Efficiency表示节能模式，CPU支持动态调频调压, 可根据负载情况，动态调整工作频率。Performance表示性能模式，CPU无动态调频，固定运行在最大频率。

调优配置：将power policy设置为Performance，获得更优性能

缺点：开启高性能模式，会产生较大的能耗。

配置方式：通过BMC进入BIOS后，将配置项“PowerPolicy”的值设置为 “Performance”，配置路径为“Advanced->Performance Config- >Power Policy”。

图2-6 配置示例

修改内存刷新速率

原理：DRAM内存内部使用电容来存储数据，由于电容有漏电现象，经过一段时间电荷会泄放，导致数据不能长时间存储。因此需要不断充电，这个充电的动作叫做刷新。刷新操作与读写操作无法同时进行，即刷新时会对内存的性能造成影响。BIOS为内存刷新速率选项提供了auto选项，可以根据工作温度自动调节内存刷新速率，相比默认32ms配置可以提升内存性能。

调优配置：将内存刷新速率设置为auto。

配置方式：通过BMC进入BIOS后，将配置项“Custom Refresh Rate”的值设置为 “auto”，配置路径为“Advanced->Memory Config- >Custom Refresh Rate”。

图2-7 配置示例

修改CPU 的预取开关

原理：CPU将内存中的数据读取到内部高速缓冲Cache时，会根据局部性原理，除了读取本次要访问的数据，还会预取本次数据的周边数据到Cache里面，如果预取的数据是下次要访问的数据，那么性能会提升。

调优配置：打开CPU预取。

缺点：对于数据比较集中的场景，预取的命中率高，适合打开CPU预取，反之需要关闭CPU预取

配置方式：通过BMC进入BIOS后，将配置项“CPU Prefetching Configuration”配置为“Enabled”，配置路径为“Advanced->MISC config- >CPU Prefetching Configuration”。

图2-8 示例配置

关闭SMMU

原理：SMMU主要实现虚拟地址到物理地址的转换, 但是SMMU可能会增加额外的查表开销和延迟，从而降低系统的性能

调优配置：关闭SMMU。

配置方式：通过BMC进入BIOS后，将配置项“Support Smmu”配置为 “Disabled”，配置路径为“Advanced->MISC config- >Support Smmu”。

图2-9 示例配置

2.10 升级

2.10.1 升级前必读

升级影响

-  升级过程禁止进行其他维护操作动作。

-  软件版本升级过程中会导致业务中断。

注意事项

软件版本升级时的注意事项如表2-8所示。

表2-8 升级时注意事项

| 序号 | 描述 |
| --- | --- |
| 1 | 在进行升级操作之前，请仔细阅读本文档，确定已经理解全部内容。 |
| 2 | 为了减少对业务的影响，请提前切走业务或停止业务再进行升级操作。 |
| 3 | 升级后，请确保所有软件满足版本配套关系。 |
| 4 | 如果需要从高版本回退至低版本，需卸载高版本后重新安装所需版本。 |
| 5 | 默认会升级安装目录下，latest软链接指向的版本。 |

升级流程

-  在驱动、固件和CANN软件配套场景下，可单独升级CANN软件。驱动和固件和 CANN的配套关系，请单击CANN并选择对应版本，查看版本说明书中的版本配套表。

-  如果同时升级固件和驱动，请按照“固件 > 驱动 > CANN软件”的顺序进行升级。

2.10.2 升级固件和驱动

升级步骤

升级NPU固件驱动时，需按照“固件 > 驱动”的顺序升级。操作步骤如下：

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
upgrade to take effect
```

2. 升级驱动

执行以下命令，完成驱动升级。

./Ascend-hdk-<chip_type>-npu-driver_<version>_linux-<arch>.run --upgrade

若系统出现如下关键回显信息，则表示驱动升级成功。 Driver package upgraded successfully!Reboot needed for installation/upgrade to take effect.

步骤5 执行reboot命令重启系统。

步骤6 执行npu-smi info命令查看驱动是否升级成功。

若返回驱动相关信息说明加载成功。否则，说明加载失败，请访问支持与服务在论坛求助或提交技术工单。

----结束

2.10.3 升级CANN

若通过Yum在线安装的CANN软件，升级步骤请在yum指令中指定目标版本号，示例： sudo yum install -y Ascend-cann-toolkit-8.2.RC1-linux

若通过Conda在线安装的CANN软件，请参考软件包列表，执行对应指令安装。

通过xxx.run格式的软件包安装CANN软件后，可参考本节内容进行升级。

前提条件

-  升级Toolkit前请确保已满足以下磁盘空间要求：待安装目录可用空间大于已安装软件包所占用空间+10G，如不满足请清理空间。

示例命令如下：执行df -h <安装目录>查询安装目录的可用空间，执行du -sh <安装目录>查询已安装的软件包占用空间： df -h ${HOME}/Ascend/ascend-toolkit du -sh ${HOME}/Ascend/ascend-toolkit

-  Kernels算子包支持独立升级，请参考与CANN包的版本配套关系升级至所需版本。

表2-9 版本关系配套表

| Kernels算子包版本 | 依赖的CANN包（Toolkit、NNAE、 NNRT）版本 |
| --- | --- |
| 8.2.RC1 | >=8.0.0 |
| 8.1.RC1 |  |
| 8.0.0 |  |

升级步骤

须知

Kernels跟随其他CANN软件包（Toolkit、NNAE或NNRT）安装后，升级其他CANN软件时，会自动卸载Kernels，请用户按需使用--install参数重新安装Kernels软件包。

步骤1 以安装用户登录安装环境，并进入软件包所在路径。

步骤2 执行如下命令，增加软件包的可执行权限，校验软件包安装文件的一致性和完整性

（其中xxx.run请根据实际软件包全名替换）。

chmod +x xxx.run

步骤3 软件包升级。

./xxx.run --upgrade

----结束

2.11 卸载

2.11.1 卸载CANN

通过xxx.run格式离线安装或包管理器方式在线安装CANN软件后，可参考以下方式进行卸载。

须知

Kernels跟随其他CANN软件包安装后，卸载其他CANN软件时，会自动卸载Kernels。

脚本卸载（推荐）

xxx.run格式离线安装后，用户可以通过卸载脚本完成卸载，执行如下步骤：

步骤1 进入卸载脚本所在路径。

-  Toolkit： cd <path>/ascend-toolkit/<version>/<arch>-linux/script

-  NNAE： cd <path>/nnae/<version>/script

-  NNRT： cd <path>/nnrt/<version>/<arch>-linux/script

-  单独卸载Kernels（以跟随Toolkit安装的路径为例）： cd <path>/ascend-toolkit/<version>/opp_kernel/script

-  NNAL： cd <path>/nnal/atb/<version>/scripts

其中<path>为软件包的安装路径，<version>为软件包版本，<arch>-linux为CPU架构，请用户根据实际情况替换。

步骤2 执行./uninstall.sh命令运行脚本，完成卸载。

----结束

软件包参数卸载

xxx.run格式离线安装后，用户可以通过卸载软件包完成卸载，可以执行如下步骤：

步骤1 以软件包的安装用户登录软件包的安装环境。

步骤2 进入软件包所在路径。

步骤3 执行以下命令卸载软件包。

./xxx.run --uninstall

----结束

说明

该方式会根据配置文件中Install_Path所指向的路径，卸载CANN软件包，备份时间戳文件夹下的配置文件中的Install_Path不会被读取。

配置文件所在路径：

-  root用户：/etc/Ascend/ascend_cann_install.info

-  非root用户：${HOME}/Ascend/ascend_cann_install.info

包管理器方式卸载（Yum）

通过Yum方式在线安装后，可以使用以下方式卸载。

须知

如果同时卸载Kernels和其依赖的CANN软件包，请按照“Kernels > CANN软件”的顺序进行卸载。

步骤1 以安装用户登录服务器。

步骤2 卸载rpm包（其中xxx请根据实际软件包全名替换，如Ascend-cann-toolkit）。

-  若使用非root用户安装，执行命令如下： sudo yum remove xxx

-  若使用root用户安装，执行命令如下： yum remove xxx

----结束

包管理器方式卸载（Conda）

通过Conda方式在线安装后，可以通过以下方式卸载。

须知

如果同时卸载Kernels和其依赖的CANN软件包，请按照“Kernels > CANN软件”的顺序进行卸载。

步骤1 以安装用户登录服务器，并进入软件包所在的Conda虚拟环境。

步骤2 卸载软件包（其中xxx请根据实际软件包名称替换，如cann-toolkit）。

conda remove ascend::xxx

----结束

2.11.2 卸载驱动和固件

驱动和固件的卸载没有先后顺序要求，操作步骤如下：

步骤1 以root用户登录服务器。

步骤2 执行如下命令卸载驱动或固件。

-  卸载驱动。 /usr/local/Ascend/driver/script/uninstall.sh

若出现如下关键回显信息，则表示驱动卸载成功。 Driver package uninstalled successfully!

-  卸载固件。 /usr/local/Ascend/firmware/script/uninstall.sh

若出现如下关键回显信息，则表示固件卸载成功。 Firmware package uninstalled successfully!

----结束

说明

上述步骤中根据系统提示信息决定是否重启服务器，若需要重启系统，请执行reboot命令。

---

## 3 安全加固

3 安全加固

3.1 加固须知

3.2 禁止使用root账户远程登录系统

3.3 账户UID安全加固

3.4 内存地址随机化机制安全加固

3.5 禁止使用SetUID或SetGID的shell脚本

3.6 无属主文件安全加固

3.7 设置umask

3.1 加固须知

本文中列出的安全加固措施为基本的加固建议项。用户应根据自身业务，重新审视整个系统的网络安全加固措施。用户应按照所在组织的安全策略进行相关配置，包括并不限于软件版本、口令复杂度要求、安全配置（协议、加密套件、密钥长度等），权限配置、防火墙设置等。必要时可参考业界优秀加固方案和安全专家的建议。

3.2 禁止使用root 账户远程登录系统

root是Linux系统中的超级特权用户，具有所有Linux系统资源的访问权限。如果允许直接使用root账号登录Linux系统对系统进行操作，会带来很多潜在的安全风险。通常情况下，建议将在“/etc/ssh/sshd_config”文件中将“PermitRootLogin”参数设置为 “no”，设置后root用户无法通过SSH登录到系统，增加了系统的安全性。如果需要使用root权限进行管理操作，可以通过其他普通用户登录系统后，再使用su或sudo命令切换到root用户进行操作。这样可以避免直接使用root用户登录系统，从而减少系统被攻击的风险。

3.3 账户UID 安全加固

UID为0的账户具有系统最高权限，应保证只有一个，其中只有root是Linux系统中的超级特权用户，确保当前系统中只有root账户uid=0，同时，各系统账号的UID必须是不同的，可以执行id查询用户UID。

3.4 内存地址随机化机制安全加固

ASLR（address space layout randomization）开启后能增强漏洞攻击防护能力，建议用户将/proc/sys/kernel/randomize_va_space里面的值设置为2，开启该功能。

3.5 禁止使用SetUID 或SetGID 的shell 脚本

特殊权限的脚本有可能被恶意使用，给系统带来巨大的威胁，如非必要，建议禁止使用SUID、SGID脚本。

可以执行如下命令查找系统中SUID/SGID文件，查看是否必要存在。若无必要，去掉 “s”位以取消文件的SetUID或SetGID权限，或删除文件。

```
find / -perm -2000 -exec ls -l {} \; -exec md5sum {} \;
find / -perm -4000 -exec ls -l {} \; -exec md5sum {} \;
```

3.6 无属主文件安全加固

用户可以执行如下命令，查找系统中的无属主文件。

find / -nouser -o -nogroup

根据文件的uid和gid创建相应的用户和用户组，或者修改已有用户的uid、用户组的gid 来适配，赋予文件属主，避免无属主文件给系统带来安全隐患。

3.7 设置umask

建议用户将主机（包括宿主机）和容器中的umask设置为0027及以上，提高安全性。

以设置umask为0077为例，具体操作如下所示。

步骤1 以root用户登录服务器，编辑“/etc/profile”文件。

vim /etc/profile

步骤2 在“/etc/profile”文件末尾加上umask 0077，保存并退出。

步骤3 执行如下命令使配置生效。

source /etc/profile

----结束

---

## 4 附录A：参考信息

4 附录A：参考信息

4.1 参数说明

4.2 相关信息记录路径

4.3 操作系统兼容性说明

4.4 运行依赖列表

4.5 AICPU Kernel加载说明

4.6 口令复杂度要求

4.7 公网地址

4.1 参数说明

本章节介绍了run格式软件包相关参数说明，run格式软件包支持通过命令行参数进行一键式安装，各个命令之间可以配合使用，用户根据安装需要选择对应参数，所有参数都是可选参数。

安装命令格式： ./xxx.run [options]

详细参数请参见表4-1。

须知

- 如果通过./xxx.run --help命令查询出的参数未解释在如下表格，则说明该参数为预留参数或适用于其他产品类型，用户无需关注。

- 以下参数未展示在--help参数中，用户请勿直接使用。

-  --xwin：使用xwin模式运行。

-  --phase2：要求执行第二步动作。

表4-1 参数说明

| 参数 | 说明 |
| --- | --- |
| --help \| -h | 查询帮助信息。 |
| --info | 查询软件包构建信息。 |
| --list | 查询软件包文件列表。 |
| --check | 检查软件包的一致性和完整性。 |
| --quiet \| -q | 静默安装或升级，跳过交互式信息，需配合--install或--upgrade参数使用。 使用此参数安装或升级时，将默认签署华为企业业务最终用户许可协议（EULA）。 |
| --nox11 | 不使用x11模式运行。 |
| --noexec | 不执行安装脚本。配套--extract=<path>使用，格式为：--noexec --extract=<path>。 |
| --extract=<path> | 解压软件包中文件到指定目录。使用该参数时，用户无需手动建立指定的目录，解压过程中会自动创建，例如：--noexec --extract=./package，则命令执行后会自动将解压后的内容放在package目录。 |
| --tar arg1 [arg2 ...] | 对软件包执行tar命令，使用tar后面的参数作为命令的参数。例如执行--tar xvf命令，解压run安装包的内容到当前目录。 |
| --install | 安装软件包。后面可以指定安装路径--install-path=<path>，也可以不指定安装路径，直接安装到默认路径下。 说明针对kernels包，使用--install参数会安装除静态库之外的所有的文件。 |
| --devel | 仅软件包toolkit，nnrt，kernels支持使用该参数。 按照开发模式安装软件包，即只安装开发环境需安装的文件。 说明针对kernels包，使用--devel参数会安装所有的文件，包括单算子API执行（例如aclnn类API）动态库/静态库文件，以及kernel 二进制文件。 |
| --full | 仅软件包toolkit支持使用该参数。 支持在无驱动场景下实现全量安装。 |

| 参数 | 说明 |
| --- | --- |
| --install-path=<path> | 指定操作路径，需配合安装--install、升级--upgrade和卸载--uninstall参数使用。 当环境上已存在全局配置文件 “ascend_cann_install.info”时，该参数指定的路径会自动重置该文件中的安装路径，并在原路径下创建时间戳文件夹，备份旧配置文件。 可在如下目录查看是否存在全局配置文件 “ascend_cann_install.info”：; • root用户：/etc/Ascend; • 非root用户：${HOME}/Ascend 若不指定，将安装到默认路径下：; • 若使用root用户安装，默认安装路径为：/usr/local/Ascend。; • 若使用非root用户安装，则默认安装路径为：${HOME}/Ascend。 若通过该参数指定了安装目录，root用户需要对指定的安装路径有755权限，非root用户需要750权限。 |
| --install-for-all | 安装或升级时，允许其他用户具有安装用户组的权限。 当安装或者升级携带该参数时，支持其他用户使用 CANN运行业务，但该参数存在安全风险，请谨慎使用。 该参数需要与--install、--devel、--upgrade等其中一个参数配合使用，例如： ./xxx.run --install --install-for-all |
| --force | 强制安装、升级命令。当安装、升级检测不通过导致安装或升级失败时，则会提示用户使用该参数跳过安装检测，使用后方可安装或升级成功。 该参数需要配合--install、--upgrade、--devel或--full一起使用。 |
| --torch_atb | 仅软件包nnal支持使用该参数。 安装Python库时使用，需配合--install和--upgrade参数使用。 需注意，Python库会安装在Python的site-packages目录下，示例路径：“/usr/local/python3.10/lib/python3.10/site-packages”，可执行如下命令查看已安装Python库版本。 pip3 list |

- **--feature**
  - **说明**: 仅软件包toolkit、nnrt、nnae、kernels支持使用该参数。 toolkit、nnrt、nnae安装/升级时和kernels安装时可以通过该参数指定某些特性。; • toolkit、nnrt、nnae软件包当前取值仅支持输入 “ascendc”，表示只安装公共必选的文件和已标识 AscendC算子开发特性的文件，未标识AscendC算子开发特性的文件会跳过不安装。需注意，ascendc特性只包括Kernel开发（基于Kernel Launch算子工程，通过基础调用方式调用算子），不包含ACLNN 开发（通过单算子API执行的方式开发单算子调用应用）。 该参数需要与--install、--devel、--full、--upgrade 配合使用，例如： ./xxx.run --install --feature=ascendc; • kernels软件包当前取值范围如下，支持单个或者多个特性同时输入： – aclnn_ops_infer：NN网络算子推理库。由于推理库依赖数学库，安装时会包含标识 aclnn_ops_infer和aclnn_math特性的文件。 – aclnn_ops_train：NN网络算子训练库。由于训练库依赖推理库、随机数算子库和数学库，安装时会包含标识aclnn_ops_train、aclnn_ops_infer、 aclnn_rand和aclnn_math的文件。 – aclnn_math：数学算子库。 – aclnn_rand：随机数算子库。 示例命令如下 ./Ascend-cann-kernels-<chip_type>_<version>_linux-<arch>.run --install --feature=aclnn_ops_infer 说明; •
  如上各个库对应的算子接口范围请参考《AOL算子加速库接口》的“NN算子接口列表”章节。; • 多次选择特性安装时，新特性为增量安装，不会覆盖已安装特性。

| 参数 | 说明 |
| --- | --- |
| --whitelist=<feature_type > | 可选安装白名单，用于在执行安装或升级的时候指定部分可选安装特性，需根据参数功能配合--install和--upgrade一起使用。 仅软件包toolkit、nnae支持使用的参数。; • nnae：仅安装nnae包相关特性，用于支持离线推理、在线推理、训练以及IR构图场景。仅支持toolkit 包使用。; • nnrt：仅安装nnrt包相关特性，用于支持离线推理场景。仅支持toolkit包使用。; • hccl：仅安装hccl基础依赖包和nnrt包，主要用于多机多卡推理场景，支持toolkit和nnae包使用。; • hccl-only：仅安装hccl基础依赖包，支持toolkit和 nnae包使用。; • atc：仅安装ATC转换工具特性，用于支持模型编译、 模型转换。仅支持toolkit包使用。; • devtools：仅安装开发工具包，主要为调测、仿真工具。选择安装该特性时请配套安装nnae。仅支持 toolkit包使用。 仅软件包nnal支持使用的参数。; • atb：只安装ATB加速库。; • SIP：只安装SiP加速库。; • all：同时安装ATB加速库和SiP加速库。 |
| --chip=<chip_type> | 仅软件包toolkit、nnrt、nnae支持使用该参数。未指定此参数时，默认安装软件包内的全部AICPU算子包。 指定昇腾产品类型，以便在安装过程中选择匹配的软件 （如AICPU算子包）。 |
| --upgrade | 升级已安装的软件，支持在低版本升级至高版本场景下使用。 如果需要从高版本回退至低版本，需卸载高版本后重新安装所需版本。 说明 kernels软件包升级功能仅支持8.1.RC1及更高的版本。 |
| --feature-list=<feature> | 仅软件包toolkit、nnae支持使用该参数。 指定升级特性。仅支持升级使用，参数仅支持输入 “Acclibs”（独立升级算子包），如“--feature-list=Acclibs”。 该参数需要配合“--upgrade”一起使用。 说明推荐用户全量升级。如果版本配套表中有算子包独立升级的兼容性列表，则参考该兼容性列表，否则推荐用户全量升级。 |
| --uninstall | 卸载已安装的软件。 |
| --type=<package_type> | 仅软件包kernels支持使用该参数。 指定已安装的CANN软件包类型，用于在执行安装（--install）时指定跟随安装的软件包（nnae、nnrt或 toolkit），以识别到具体的安装目录。该参数需要配合--install或--uninstall或--upgrade一起使用。 |
| --version | 查询版本信息。 |

4.2 相关信息记录路径

CANN软件包在安装过程中会生成相关配置、日志信息等，文件存放路径如表4-2所示。其中<arch>表示CPU架构，${HOME}为当前用户目录。

说明

请参考本文档正确安装和使用CANN软件，不建议将CANN安装在共享磁盘后，通过挂载的方式使用CANN，因为CANN对文件系统有文件锁的依赖，部分共享存储不支持文件锁，可能导致任务拉起失败。

表4-2 信息记录路径

| 信息说明 | 路径 |
| --- | --- |
| 软件包安装详细日志路径 | 如下为软件包默认安装路径，若指定了其他路径，请根据实际替换。 以软件包Toolkit为例：; • root用户：“/var/log/ascend_seclog/ascend_toolkit_install.log”; • 非root用户：“${HOME}/var/log/ascend_seclog/ascend_toolkit_install.log” 安装日志文件大小超过50M时，会自动在当前路径下转存为备份文件，例如转存为 ascend_toolkit_install_bak.log。 |

| 信息说明 | 路径 |
| --- | --- |
| 安装后软件包版本、CPU架构和安装路径等信息的记录路径 | 如下为软件包默认安装路径，若指定了其他路径，请根据实际替换。 以软件包Toolkit（nnrt目录结构同toolkit）和 nnae为例：; • root用户： toolkit：“/usr/local/Ascend/ascend-toolkit/latest/<arch>-linux/ascend_toolkit_install.info” nnae：“/usr/local/Ascend/nnae/latest/ascend_nnae_install.info”; • 非root用户： toolkit：“${HOME}/Ascend/ascend-toolkit/latest/<arch>-linux/ascend_toolkit_install.info” nnae：“${HOME}/Ascend/nnae/latest/ascend_nnae_install.info” |
| 软件包安装路径的记录路径 | • root用户：“/etc/Ascend/ascend_cann_install.info”; • 非root用户：“${HOME}/Ascend/ascend_cann_install.info” |
| 软件包安装时指定的安装参数 （如--install-for-all、--whitelist等）的记录路径 | 如下为软件包默认安装路径，若指定了其他路径，请根据实际替换。 以软件包toolkit（nnrt目录结构同toolkit）和 nnae为例：; • root用户： toolkit：“/usr/local/Ascend/ascend-toolkit/latest/<arch>-linux/install.conf” nnae：“/usr/local/Ascend/nnae/latest/install.conf”; • 非root用户： toolkit：“${HOME}/Ascend/ascend-toolkit/latest/<arch>-linux/install.conf” nnae：“${HOME}/Ascend/nnae/latest/install.conf” |

| 信息说明 | 路径 |
| --- | --- |
| 自定义算子包默认安装路径 | 如下为软件包默认安装路径，若指定了其他路径，请根据实际替换。 以软件包toolkit（nnae目录结构同toolkit）为例：; • root用户：“/usr/local/Ascend/ascend-toolkit/latest/opp/vendors”，该目录权限为 755。; • 非root用户：“${HOME}/Ascend/ascend-toolkit/latest/opp/vendors”，非root用户使用--install for all参数安装时，该目录权限为 755。不带--install-for-all参数安装OPP时， 该目录权限为750。 如果权限不足导致自定义算子包安装失败，可通过算子包的安装用户修改vendors目录权限来解决。自定义算子包详细信息请参考《CANN TBE&AI CPU算子开发指南》 |

4.3 操作系统兼容性说明

各硬件产品对应物理机部署场景支持的操作系统和内核版本要求请参考兼容性查询助手。

各硬件产品对应虚拟机部署场景支持的操作系统请参考表4-3，指导文档中提供容器操作系统为已验证过的版本，具体请以实际获取的操作系统镜像版本为准。

表4-3 虚拟机支持的操作系统

| 产品型号 | 虚拟机部署 |
| --- | --- |
| A200T A3 Box8 Atlas 900 A3 SuperPoD | 请参考《Atlas A3 中心推理和训练硬件 25.2.0 NPU驱动和固件安装指南》的“虚拟机安装与卸载”章节 |
| Atlas 800I A2 Atlas 800T A2 Atlas 900 A2 PoDAtlas 900 A2 PoDcAtlas 200T A2 Box16 A200I A2 Box | 请参考《Atlas A2 中心推理和训练硬件 25.2.0 NPU驱动和固件安装指南》中的“虚拟机安装与卸载”章节 |
| Atlas 300I Pro Atlas 300V Pro Atlas 300I Duo Atlas 300V | 请参考《Atlas 中心推理卡 25.2.0 NPU驱动和固件安装指南》 的“虚拟机安装与卸载”章节 |
| A800-9000 A800-9010 A900-9000 | 请参考《Atlas 中心训练服务器 25.2.0 NPU驱动和固件安装指南》的“虚拟机安装与卸载”章节 |
| A300T-9000 Atlas 300T Pro | 不支持 |
| Atlas 200I A2（EP 场景） | 请参考《Atlas 200I A2 加速模块 25.2.0 NPU驱动和固件安装指南（EP场景）》的“虚拟机安装与卸载”章节 |
| Atlas 200I SoC A1 | 不支持 |
| A300-3000 | 不支持 |
| A300-3010 | 不支持 |

各硬件产品对应容器部署场景支持的操作系统请参考表4-4，指导文档中提供容器操作系统为已验证过的版本，具体请以实际获取的操作系统镜像版本为准。

表4-4 容器支持的操作系统

| 产品型号 | 容器部署 |
| --- | --- |
| A200T A3 Box8 Atlas 800I A3 Atlas 800T A3 Atlas 900 A3 SuperPoD | 请参考《Atlas A3 中心推理和训练硬件 25.2.0 NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |
| Atlas 800I A2 Atlas 800T A2 Atlas 900 A2 PoDAtlas 900 A2 PoDcAtlas 200T A2 Box16 A200I A2 Box | 请参考《Atlas A2 中心推理和训练硬件 25.2.0 NPU驱动和固件安装指南》中的“容器内安装与卸载”章节 |
| Atlas 300I Pro Atlas 300V Pro Atlas 300I Duo Atlas 300V | 请参考《Atlas 中心推理卡 25.2.0 NPU驱动和固件安装指南》 的“容器内安装与卸载”章节 |
| A800-9000 A800-9010 A900-9000 | 请参考《Atlas 中心训练服务器 25.2.0 NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |
| A300T-9000 Atlas 300T Pro910 | 请参考《Atlas 中心训练卡 25.2.0 NPU驱动和固件安装指南》 的“容器内安装与卸载”章节 |
| Atlas 200I A2（EP 场景） | 请参考《Atlas 200I A2 加速模块 25.2.0 NPU驱动和固件安装指南（EP场景）》的“容器内安装与卸载”章节 |
| Atlas 200I SoC A1 | 请参考《Atlas 200I SoC A1核心板 25.2.0 NPU驱动和固件安装指南》中“容器内运行”章节 |
| A300-3000 | 请参考《Atlas 300I 推理卡 24.1.0 NPU驱动和固件安装指南 （型号 3000）》的“容器内安装与卸载”章节 |
| A300-3010 | 请参考《Atlas 300I 推理卡 24.1.0 NPU驱动和固件安装指南 （型号 3010）》的“容器内安装与卸载”章节 |

4.4 运行依赖列表

CANN软件运行时需安装相关依赖，详见表4-5。

表4-5 依赖列表

| 名称 | 版本要求 |
| --- | --- |
| Python | Python3.7.x至3.11.4版本。 如果需安装NNAL软件包的Python库，请安装 Python3.10.x或3.11.x版本。 如果需安装TensorFlow，请安装要求的Python版本：; • TensorFlow1.15配套的Python版本是：Python3.7.x （3.7.5~3.7.11）。; • TensorFlow2.6.5配套的Python版本是：Python3.7.x （3.7.5~3.7.11）、Python3.8.x、Python3.9.x。 安装失败、版本不满足或者未包含动态库 libpython3.x.so请参考5.9 编译安装Python操作。 |
| python3-pip | 与已安装的Python版本配套使用。 |
| gcc | >=7.3.0，以系统源提供的版本为准。 |
| g++ | 与已安装gcc版本配套使用。 |
| numpy | 大于等于1.19.2，小于等于1.24。 Python3.7.x时推荐安装numpy 1.21.6版本。 |
| decorator | >=4.4.0 |
| sympy | >=1.5.1 |
| cffi | >=1.12.3 |
| protobuf | 3.20.x |
| attrs cython pyyaml pathlib2 scipy requests psutil absl-py | 无版本要求，安装的版本以pip源为准。 |
| glibc | 运行NNAL加速库时，glibc版本需大于等于2.17，执行 ldd --version可以查询glibc版本（主流Linux系统均满足glibc版本要求，若不满足要求，建议通过重装新版本的系统解决，不推荐直接升级glibc，直接升级glibc可能导致系统崩溃）。 |

4.5 AICPU Kernel 加载说明

表4-6 AICPU Kernel 加载说明

| 场景 | 说明 | 约束 |
| --- | --- | --- |
| 物理机 | AICPU Kernel安装后跟随业务进程初始化，自动加载到Device。 | • 一个昇腾AI处理器同时被多个用户使用时，不支持各用户加载不同版本AICPU Kernel。; • 在用户运行环境内，不支持指定某个昇腾AI处理器加载特定版本的 AICPU Kernel。 |
| 容器 | • 每个容器可以加载一份AICPU Kernel。; • 单处理器多容器场景下，支持各容器加载不同版本的AICPU Kernel。; • 容器内多用户场景下，支持其中一个用户以install-for-all方式安装 AICPU Kernel，其他用户通过设置相应环境变量使用同份AICPU Kernel。 | • 容器内多用户场景下， 不支持各用户安装不同版本的AICPU Kernel。; • AICPU Kernel容器内全局生效，不支持容器内指定某个昇腾AI处理器加载特定版本的AICPU Kernel。 |

4.6 口令复杂度要求

口令至少满足如下要求：

1. 口令长度至少8个字符。

2. 口令必须包含如下至少两种字符的组合：

– 一个小写字母

– 一个大写字母

– 一个数字

– 一个特殊字符：`~!@#$%^&*()-_=+\|[{}];:'",<.>/?和空格

3. 口令不能和账号一样。

4.7 公网地址

CANN源码涉及包含开源软件和公网URL，主要用于下载华为相关软件包时的相关协议和分析迁移工具中提供的性能调优建议：

CANN 公网地址.xlsx

---

## 5 附录B：常用操作

5 附录B：常用操作

5.1 安装驱动源码编译所需依赖
5.2 在边缘设备上部署
5.3 在非昇腾设备上安装CANN
5.4 离线安装CANN软件
5.5 安装、回退和卸载CANN冷补丁包
5.6 安装、升级和卸载CANN软件包（适用于deb格式）
5.7 安装、升级和卸载CANN软件包（适用于rpm格式）
5.8 容器部署常用操作
5.9 编译安装Python
5.10 安装7.3.0版本gcc
5.11 查询软件包版本信息
5.12 设置用户有效期

5.1 安装驱动源码编译所需依赖

各操作系统安装驱动源码编译所需的依赖及其检查命令、安装命令可参见本节内容。

Debian、Ubuntu、veLinux：

表5-1

| 操作系统 | 所需依赖 | 检查依赖命令 | 安装依赖命令 |
| --- | --- | --- | --- |
| Debian | make dkms gcc linux-headers | make -v dpkg-query -s xxx; • 若回显相关软件包版本信息，表示已安装。; • 若未安装请执行安装命令。; • 对于linux-headers 软件包，检查时须在包名后添加-$(uname -r)，如 linux-headers-$(uname -r)。 | apt-get install -y xxx 对于linux-headers软件包，安装时须在包名后添加-$(uname -r)，如 linux-headers-$(uname -r)。 若安装失败，请自行在相应操作系统厂商网站获取并安装。 |
| Ubuntu |  |  |  |
| veLinux |  |  |  |

openEuler、CentOS、Kylin、BCLinux、UOS V20、AntOS、CTyunOS、CULinux、 Tlinux、MTOS、Euler：

表5-2

| 操作系统 | 所需依赖 | 检查依赖命令 | 安装依赖命令 |
| --- | --- | --- | --- |
| openEulerEuler | make dkms gcc kernel-headers kernel-devel | make -v rpm -qa \| grep xxx; • 若回显相关软件包版本信息，表示已安装；; • 若未安装请执行安装命令。; • 对于kernel-devel、 kernel-headers软件包，检查时须在包名后添加-$(uname -r)，如kernel-headers-$(uname -r)。 | yum install -y xxx 对于kernel-devel、 kernel-headers软件包， 安装时须在包名后添加-$(uname -r)，如kernel-headers-$(uname -r)。 若安装失败，请自行在相应操作系统厂商网站获取并安装。 |
| BCLinux |  |  |  |
| CULinux |  |  |  |
| MTOS |  |  |  |
| Kylin | make dkms gcc kernel-devel |  |  |
| CentOS 7.6 CentOS 8.2 | make dkms gcc kernel-headers kernel-devel elfutils-libelf-devel（仅 CentOS 8.2在 x86架构下需安装） |  |  |
| CTyunOS | make gcc kernel-devel |  |  |
| AntOS | dkms gcc kernel-headers kernel-devel |  |  |
| UOS V20 | dkms gcc kernel-devel |  |  |
| Tlinux | • Tlinux3.1： make、 dkms、 gcc、 kernel-headers、 kernel-devel; • Tlinux3.2： make、 dkms、 gcc、 kernel-tlinux4-devel、 kernel-tlinux4-headers |  |  |

针对CentOS，请参考如下内容获取内核包后再执行安装操作。

-  x86架构：单击链接kernel-headers和kernel-devel下载。

-  Arm架构：单击链接kernel-headers和kernel-devel下载。

针对使用rpm包的OS，如果出现dkms安装失败，可执行如下操作步骤解决。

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

5.2 在边缘设备上部署

表5-3 参考文档

| 产品型号 | 指导文档 |
| --- | --- |
| Atlas 200I A2 加速模块（RC场景） | 《Atlas 200I A2 加速模块 25.1.RC1 昇腾软件安装指南》 |
| Atlas 500 A2 智能小站 | 初始配置、制作和启动系统镜像具体请参考《Atlas 500 A2 智能小站 用户指南》，在容器内部署运行环境具体请参考《Atlas 500 A2 智能小站 25.1.RC1 昇腾软件安装指南》。 |

5.3 在非昇腾设备上安装CANN

5.3.1 安装CANN

前提条件

-  单击获取链接，在左侧配套资源的“编辑资源选择”中进行配置，筛选配套的软件包，获取开发套件包Ascend-cann-toolkit_<version>_linux-<arch>.run和二进制算子包Ascend-cann-kernels-<chip_type>_<version>_linux-<arch>.run或Atlas-<type>-cann-kernels_<version>_linux-<arch>.run，以安装用户登录安装环境， 将软件包上传到安装环境任意路径（如“/home/package”）。

-  安装开发套件包前请确保安装目录可用空间大于10G，如不满足请清理空间或更换安装目录。

安装依赖

请参考以下操作进行安装，以下命令会安装最新版本或指定版本的依赖，关于Python 第三方库、glibc版本要求请参见4.4 运行依赖列表。

步骤1 执行命令安装所需依赖

Debian、Ubuntu、veLinux sudo apt-get install -y gcc g++ python3 python3-pip

openEuler、CentOS、Kylin、BCLinux、UOS V20、AntOS、CTyunOS、CULinux、 Tlinux、MTOS、Euler： sudo yum install -y gcc gcc-c++ python3 python3-pip

CANN支持Python3.7.x至3.11.4版本，若安装失败、版本不满足或者未包含动态库 libpython3.x.so请参见5.9 编译安装Python操作。

步骤2 执行如下命令安装业务运行时依赖的Python第三方库：

```
pip3 install attrs cython 'numpy>=1.19.2,<=1.24.0' decorator sympy cffi pyyaml pathlib2 psutil
protobuf==3.20.0 scipy requests absl-py --user
```

若pip源不可以用，请参见配置pip源，完成后再执行安装命令。

----结束

安装Toolkit

步骤1 以软件包的安装用户登录安装环境。将获取到的Toolkit上传到安装环境任意路径（如

“/home/package”）。

步骤2 增加对软件包的可执行权限，以aarch64架构为例。

chmod +x Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run

步骤3 安装软件包（安装命令支持--install-path=<path>等参数，具体使用方式请参见参数说

明）。

./Ascend-cann-toolkit_8.2.RC1_linux-aarch64.run --install

如果用户未指定安装路径，则软件会安装到默认路径下，默认安装路径如下。root用户：“/usr/local/Ascend”，非root用户：“${HOME}/Ascend”，${HOME}为当前用户目录。

步骤4 配置环境变量，当前以非root用户安装后的默认路径为例，请用户根据set_env.sh的实

际路径执行如下命令。

```
# 安装toolkit包时配置
source ${HOME}/Ascend/ascend-toolkit/set_env.sh
# 其中<arch>请替换为实际架构
export LD_LIBRARY_PATH=${HOME}/Ascend/ascend-toolkit/latest/<arch>-linux/devlib/:$LD_LIBRARY_PATH
```

上述环境变量配置只在当前窗口生效，用户可以按需将以上命令写入环境变量配置文件（如.bashrc文件）。

步骤5 安装后检查。执行如下命令查询CANN版本信息，查询结果与安装软件包的版本一致

时，则验证安装成功。

1. 进入软件包安装信息文件目录。 cd ${HOME}/Ascend/ascend-toolkit/latest/<arch>-linux

其中${HOME}/Ascend为非root用户默认安装路径，请用户根据实际安装路径替换。<arch>表示CPU架构（aarch64或x86_64）。

2. 执行命令，查看version字段提供的版本信息。 cat ascend_toolkit_install.info

----结束

安装Kernels（可选）

CANN二进制算子包，包括单算子API执行（例如aclnn类API）动态库/静态库文件，以及kernel二进制文件。

表5-4 安装Kernels 算子包

| 产品类型 | 架构 | 安装命令 |
| --- | --- | --- |
| Atlas A3 系列产品 | aar ch | chmod +x Atlas-A3-cann-kernels_8.2.RC1_linux-aarch64.run ./Atlas-A3-cann-kernels_8.2.RC1_linux-aarch64.run --install |
|  | x86_64 | chmod +x Atlas-A3-cann-kernels_8.2.RC1_linux-x86_64.run ./Atlas-A3-cann-kernels_8.2.RC1_linux-x86_64.run --install |
| Atlas A2 系列产品 | aar ch | chmod +x Ascend-cann-kernels-910b_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-910b_8.2.RC1_linux-aarch64.run --install |
|  | x86_64 | chmod +x Ascend-cann-kernels-910b_8.2.RC1_linux-x86_64.run ./Ascend-cann-kernels-910b_8.2.RC1_linux-x86_64.run --install |
| Atlas 训练系列产品 | aar ch x86_64 | chmod +x Ascend-cann-kernels-910_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-910_8.2.RC1_linux-aarch64.run --install chmod +x Ascend-cann-kernels-910_8.2.RC1_linux-x86_64.run ./Ascend-cann-kernels-910_8.2.RC1_linux-x86_64.run --install |
| Atlas 推理系列产品 | aar ch x86_64 | chmod +x Ascend-cann-kernels-310p_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-310p_8.2.RC1_linux-aarch64.run --install chmod +x Ascend-cann-kernels-310p_8.2.RC1_linux-x86_64.run ./Ascend-cann-kernels-310p_8.2.RC1_linux-x86_64.run --install |
| Atlas 200I/500 A2 推理产品 | aar ch x86_64 | chmod +x Ascend-cann-kernels-310b_8.2.RC1_linux-aarch64.run ./Ascend-cann-kernels-310b_8.2.RC1_linux-aarch64.run --install chmod +x Ascend-cann-kernels-310b_8.2.RC1_linux-x86_64.run ./Ascend-cann-kernels-310b_8.2.RC1_linux-x86_64.run --install |

如需同时安装静态库，请将--install变更为--devel参数，执行以上命令。

5.3.2 配置交叉编译环境

若开发环境和运行环境上的操作系统架构不同，需在开发环境中使用交叉编译工具， 并使用运行环境架构的库文件进行编译，这样编译出来的可执行文件，才可以在运行环境中执行。

例如针对运行环境为Atlas 200I A2 加速模块（RC场景）和Atlas 500 A2 智能小站，若使用一台X86服务器（或者PC）搭建开发环境，则需要在开发环境使用交叉编译工具和aarch64架构的库文件进行编译。

当前支持使用开发套件包中提供的交叉编译工具和Linux上支持的g++交叉编译工具进行编译，CANN已适配的操作系统（如openEuler，Ubuntu等）可以使用开发套件包中提供的交叉编译工具，未适配的操作系统和其他昇腾AI处理器（如运行环境为Atlas
200 AI加速模块 （RC场景））请用户自行安装g++交叉编译工具。具体如表5-5所示。

表5-5 安装交叉编译工具

| 开发环境架构 | 运行环境架构 | 编译环境配置 |
| --- | --- | --- |
| x86_64 | aarch64 | • g++交叉编译工具：请使用软件包的安装用户，在开发环境执行aarch64-linux-gnu-g++ --version 命令检查是否安装g++交叉编译工具，若已经安装则可以忽略。 安装命令示例如下（以下命令仅为示例，请用户根据实际情况替换，如果使用root用户安装依赖，请删除命令中的sudo）： sudo apt-get install g++-aarch64-linux-gnu; • 开发套件包中交叉编译工具所在路径（以非root用户默认安装路径为例）：${HOME}/Ascend/ascend-toolkit/latest/toolkit/toolchain/hcc/bin。; • aarch64架构的库文件所在路径（以非root用户默认安装路径为例）：${HOME}/Ascend/ascend-toolkit/latest/runtime/lib64/stub/aarch64。 |

5.4 离线安装CANN 软件

本节内容指导用户通过在离线场景（待安装环境无法连接网络）下，通过拷贝已下载的OS镜像文件、依赖软件包、驱动和固件、CANN软件包至离线环境，并在离线环境上安装依赖和CANN软件。

环境要求

-  操作系统：openEuler 22.03 LTS SP4

-  内存：安装Toolkit开发套件包前请确保安装目录可用空间大于10G，如不满足请清理空间或更换安装目录。

-  配置本地源：请参考以下示例步骤配置openEuler本地源，若已配置，请跳过。

a. 上传操作系统镜像xxx.iso文件至/home目录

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

-  请参考2.2 准备软件包，自行下载NPU驱动和固件、CANN软件包，并复制到待安装环境的任意目录下（如“/home”）。

-  因NPU驱动和固件安装时需要部分依赖，请参考表5-6，配置本地源后，从本地 OS镜像获取依赖并安装。

表5-6 依赖列表

| 名称 | 版本要求 | 检查依赖命令 | 安装方式 |
| --- | --- | --- | --- |
| make | - | make -v rpm -qa \| grep dkms rpm -qa \| grep gcc rpm -qa \| grep kernel-headers-$(uname -r) rpm -qa \| grep kernel-devel-$(uname -r); • 若回显相关软件包版本信息，表示已安装；; • 若未安装请执行安装命令。 | 示例安装命令： yum install -y make dkms gcc kernel-headers-$(uname -r) kernel-devel-$(uname -r) |
| dkms | - |  |  |
| gcc | >=7.3.0 |  |  |
| kernel-headers | - |  |  |
| kernel-devel | - |  |  |

安装NPU 驱动和固件

请参考2.3 安装NPU驱动和固件执行安装命令。

安装CANN 软件

请参考2.4 安装CANN（离线安装）执行安装命令。

5.5 安装、回退和卸载CANN 冷补丁包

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

CANN冷补丁包支持安装、回退等操作，用户根据实际需要选择相应参数。参数说明请参见表5-7。

以安装冷补丁为例，命令参考如下（请注意将命令中的xxx.run替换为实际包名）：

./xxx.run --install

表5-7 补丁包支持参数说明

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

CANN 冷补丁包安装（rpm 格式）

说明

rpm格式只能在root权限下操作，非root用户操作rpm需用到提权命令，例如sudo -E rpm -Uvh *.rpm，请用户自行获取所需的sudo权限。使用完成后请取消涉及高危命令的权限，否则有sudo 提权风险。

CANN冷补丁包安装命令示例如下（其中xxx.rpm请根据实际软件包全名替换）： rpm -Uvh xxx.rpm

5.6 安装、升级和卸载CANN 软件包（适用于deb 格式）

deb格式只能在root权限下操作，非root用户需用到提权命令，请用户自行获取所需的 sudo权限。使用完成后请取消涉及高危命令的权限，否则有sudo提权风险。

安装和升级

xxx.deb包安装和升级过程一致，操作步骤参考如下：

1. 以安装用户登录服务器。

2. 安装deb包（命令中xxx.deb请根据实际软件包全名替换）。

– 若使用root用户安装，执行命令如下： dpkg -i xxx.deb

– 若使用非root用户安装，执行命令如下： sudo -E dpkg -i xxx.deb

说明

-  deb格式的CANN软件包遵循deb通用规则，安装后其他用户均可使用。如果安装驱动时未携带“--install-for-all”，并且CANN软件包运行用户为非root，则该CANN软件包运行用户所属的用户组必须和驱动运行用户所属用户组相同；如果不同，请用户自行添加到驱动运行用户组。

-  非root用户安装后，安装用户组为root用户。

-  安装完成后可执行命令apt list | grep nnrt（以nnrt软件包为例）查询软件包安装信息。

-  deb格式的CANN软件包只支持默认路径安装，默认安装路径为“/usr/local/Ascend”。

卸载

若您获取的是xxx.deb包，卸载命令参考如下，以卸载nnrt软件为例：：

-  dpkg方式：

– root用户： dpkg -P ascend-cann-nnrt

– 非root用户（请自行获取所需的sudo权限）： sudo -E dpkg -P ascend-cann-nnrt

-  apt方式：

– root用户： apt remove ascend-cann-nnrt

– 非root用户（请自行获取所需的sudo权限）： sudo -E apt remove ascend-cann-nnrt

5.7 安装、升级和卸载CANN 软件包（适用于rpm 格式）

rpm格式只能在root权限下操作，非root用户需用到提权命令，请用户自行获取所需的 sudo权限。使用完成后请取消涉及高危命令的权限，否则有sudo提权风险。

安装

若您获取的是xxx.rpm的CANN软件包，安装过程参考如下：

1. 以安装用户登录服务器。

2. 安装rpm包（其中xxx.rpm请根据实际软件包全名替换）。

– 若使用root用户安装，执行命令如下： rpm -ivh xxx.rpm

– 若使用非root用户安装，执行命令如下： sudo -E rpm -ivh xxx.rpm

说明

-  rpm格式的CANN软件包遵循rpm通用规则，安装后其他用户均可使用。如果安装驱动时未携带“--install-for-all”，并且CANN软件包运行用户为非root，则该CANN软件包运行用户所属的用户组必须和驱动运行用户所属用户组相同；如果不同，请用户自行添加到驱动运行用户组。

-  非root用户安装后，安装用户组为root用户。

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

5.8 容器部署常用操作

5.8.1 自行构建并部署容器镜像

5.8.1.1 安装前准备

-  宿主机的操作系统满足兼容性要求，并查找的对应容器操作系统版本，详见表 4-4。

-  宿主机已经安装过驱动和固件，详情请参见2.3 安装NPU驱动和固件。

-  用户在宿主机自行安装docker（需注意，宿主机版本为Ubuntu 22.04时，docker 版本要求大于等于21.10）。

-  获取OS基础镜像。

a. 执行docker pull {OS名称:OS版本号}拉取OS基础镜像，OS名称需为小写字母，例如拉取OS基础镜像为Ubuntu 20.04，执行docker pull ubuntu:20.04。
-  如果获取openEuler 20.03请参考5.8.3.1 拉取openEuler 20.03的OS基础镜像。
-  CentOS 7.6基础镜像，建议从Ascend Hub上获取。

b. 执行docker images命令查看宿主机上是否已存在所需的容器镜像。

完成以上准备操作后，参考如下具体步骤完成容器部署：

1. 自行拉取或者参考后续章节构建容器镜像。

2. 参考5.8.1.6 安装Ascend Docker Runtime安装容器引擎插件。

3. 参考5.8.1.7 部署容器镜像，使用Ascend Docker Runtime容器引擎插件启动容器，完成容器内部署。

4. （可选）如果需要搭建包含AI框架的训练容器镜像，请在完成以上容器内部署后，参考如下指导文档在容器内安装AI框架。

– PyTorch：请参考《Ascend Extension for PyTorch 软件安装指南》安装。

– TensorFlow：请根据所需版本，参考《TensorFlow 1.15模型迁移指南》的 “安装开源框架TensorFlow 1.15”和“安装框架插件包”章节或《CANN TensorFlow 2.6.5模型迁移指南》的“安装开源框架TensorFlow 2.6.5”和 “安装框架插件包”章节安装。

– MindSpore：请根据所需版本，参考MindSpore官网安装。

5.8.1.2 构建训练&推理容器镜像（Ubuntu）

本章节以在容器镜像Ubuntu 20.04上为例，制作包含CANN软件包Toolkit/NNAE、 Kernels的CANN训练&推理容器镜像。

可以参考本节内容定制修改Dockerfile，自定义制作CANN容器镜像。

步骤1 执行如下命令，在任意目录（如“/home”）新建ascend-cann文件夹。

mkdir ascend-cann

步骤2 执行如下命令，进入ascend-cann目录。

cd ascend-cann

请在当前目录准备以下软件包。

表5-8 所需软件或文件

| 软件或文件 | 说明 | 获取方法 |
| --- | --- | --- |
| Toolkit或NNAE | Toolkit和NNAE根据业务场景选其一安装。 | 参见2.2 准备软件包。 |
| Kernels | 二进制算子包，可以节省算子编译时间，根据业务场景选择安装。 |  |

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
    pip3 install numpy==1.21.6 && \
    pip3 install decorator && \
    pip3 install sympy && \
    pip3 install cffi && \
    pip3 install pyyaml && \
    pip3 install pathlib2 && \
    pip3 install psutil && \
    pip3 install protobuf==3.20.0 && \
    pip3 install scipy && \
    pip3 install requests && \
    pip3 install absl-py
# 3 环境清理
RUN rm -rf /root/.cache/pip && \
    rm -rf ./*
```

修改后执行:wq!命令保存文件并退出。

说明

当前dockerfile脚本会安装最新或指定版本的依赖，若安装报错或更多版本要求请参考4.4 运行依赖列表安装。

步骤4 在当前目录执行以下命令构建镜像。

docker build -t {image_name}:{new_tag} --build-arg BASE={image_name}:{tag} .

注意不要遗漏命令结尾的“.”，命令示例如下所示。

docker build -t ascend-cann:8.1.RC1-ubuntu --build-arg BASE=ubuntu:focal .

表5-9 命令参数说明

| 参数 | 说明 |
| --- | --- |
| {image_name}: {new_tag} | 此次构建的镜像名称与标签，建议将{image_name}: {new_tag}命名为“软件包:软件包版本-容器OS”（例如 “ascend-cann:8.1.RC1-ubuntu”） |
| --build-arg | 指定dockerfile文件内的参数 |
| {image_name}:{tag} | {image_name}:{tag}为5.8.1.1 安装前准备的OS基础容器镜像 |

----结束

5.8.1.3 构建训练&推理容器镜像（openEuler）

本章节以在容器镜像openEuler 20.03上为例，制作包含CANN软件包Toolkit/NNAE、 Kernels的CANN训练&推理容器镜像。

可以参考本节内容定制修改Dockerfile，自定义制作CANN容器镜像。

步骤1 执行如下命令，在任意目录（如“/home”）新建ascend-cann文件夹。

mkdir ascend-cann

步骤2 执行如下命令，进入ascend-cann目录。

cd ascend-cann

离线安装时，请在当前目录准备以下软件包。

表5-10 所需软件或文件

| 软件或文件 | 说明 | 获取方法 |
| --- | --- | --- |
| Toolkit或NNAE | Toolkit和NNAE根据业务场景选其一安装。 | 参见2.2 准备软件包。 |
| Kernels | 二进制算子包，可以节省算子编译时间，根据业务场景选择安装。 |  |

步骤3 执行vi Dockerfile命令新建Dockerfile文件，添加如下内容。用户可以根据操作系统类

型和待安装的软件包，自行修改脚本中的加粗字体信息。

```
离线安装时，请添加如下内容：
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
    pip3 install numpy==1.21.6 && \
    pip3 install decorator && \
    pip3 install sympy && \
    pip3 install cffi && \
    pip3 install pyyaml && \
    pip3 install pathlib2 && \
    pip3 install psutil && \
    pip3 install protobuf==3.20.0 && \
    pip3 install scipy && \
    pip3 install requests && \
    pip3 install absl-py
# 3 环境清理
RUN rm -rf /root/.cache/pip && \
    rm -rf ./*
Yum在线安装时，请添加如下内容：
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
# 2 配置昇腾源，baseurl以aarch架构为例，x86架构请修改加粗字体为x86_64
RUN echo [ascend] > /etc/yum.repos.d/ascend.repo &&\
    echo "name=ascend" >> /etc/yum.repos.d/ascend.repo &&\
    echo "baseurl=https://repo.oepkgs.net/ascend/cann/aarch64/"  >> /etc/yum.repos.d/ascend.repo &&\
    echo "enabled=1" >> /etc/yum.repos.d/ascend.repo &&\
    echo "gpgcheck=1" >> /etc/yum.repos.d/ascend.repo &&\
    echo "gpgkey=https://repo.oepkgs.net/ascend/cann/RPM-GPG-KEY-CANN" >> /etc/yum.repos.d/
ascend.repo &&\
    echo "sslverify=false"  >> /etc/yum.repos.d/ascend.repo
# 3 安装CANN，以Toolkit和kernels包为例，<chip_type>表示处理器类型，可以通过npu-smi info查询，请自行
替换为待安装的软件包
RUN yum install -y Ascend-cann-toolkit  &&\
    yum install -y Ascend-cann-kernels-<chip_type>  &&\
    pip3 install attrs && \
    pip3 install numpy==1.21.6 && \
    pip3 install decorator && \
    pip3 install sympy && \
    pip3 install cffi && \
    pip3 install pyyaml && \
    pip3 install pathlib2 && \
    pip3 install psutil && \
    pip3 install protobuf==3.20.0 && \
    pip3 install scipy && \
    pip3 install requests && \
    pip3 install absl-py
# 4 环境清理
RUN rm -rf /root/.cache/pip && \
    rm -rf ./*
```

修改后执行:wq!命令保存文件并退出。

说明

当前dockerfile脚本会安装最新或指定版本的依赖，若安装报错或更多版本要求请参考4.4 运行依赖列表安装。

步骤4 在当前目录执行以下命令构建镜像。

docker build -t {image_name}:{new_tag} --build-arg BASE={image_name}:{tag} .

注意不要遗漏命令结尾的“.”，命令示例如下所示。

docker build -t ascend-cann:8.1.RC1-openEuler --build-arg BASE=openeuler-20.03-lts-sp2:latest .

表5-11 命令参数说明

| 参数 | 说明 |
| --- | --- |
| {image_name}: {new_tag} | 此次构建的镜像名称与标签，建议将{image_name}: {new_tag}命名为“软件包:软件包版本-容器OS”（例如 “ascend-cann:8.1.RC1-openEuler”） |
| --build-arg | 指定dockerfile文件内的参数 |
| {image_name}:{tag} | {image_name}:{tag}为5.8.1.1 安装前准备的OS基础容器镜像 |

----结束

5.8.1.4 构建边缘推理容器镜像（Ubuntu）

本章节以在容器镜像Ubuntu 20.04上为例，制作包含CANN软件包NNRT、Kernels的 CANN边缘推理容器镜像。

可以参考本节内容定制修改Dockerfile，自定义制作CANN容器镜像。

步骤1 执行如下命令，在任意目录（如“/home”）新建ascend-cann文件夹。

mkdir ascend-cann

步骤2 执行如下命令，进入ascend-cann目录。

cd ascend-cann

请参见2.2 准备软件包，在当前目录放置NNRT和Kernels软件包。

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

docker build -t ascend-cann:8.1.RC1-ubuntu --build-arg BASE=ubuntu:focal .

表5-12 命令参数说明

| 参数 | 说明 |
| --- | --- |
| {image_name}: {new_tag} | 此次构建的镜像名称与标签，建议将{image_name}: {new_tag}命名为“软件包:软件包版本-容器OS-框架类型”（例如“ascend-cann:8.1.RC1-ubuntu”） |
| --build-arg | 指定dockerfile文件内的参数 |
| {image_name}:{tag} | {image_name}:{tag}为5.8.1.1 安装前准备的OS基础容器镜像 |

----结束

5.8.1.5 构建边缘推理容器镜像（openEuler）

本章节以在容器镜像openEuler 20.03上为例，制作包含CANN软件包NNRT、Kernels 的CANN边缘推理容器镜像。

可以参考本节内容定制修改Dockerfile，自定义制作CANN容器镜像。

步骤1 执行如下命令，在任意目录（如“/home”）新建ascend-cann文件夹。

mkdir ascend-cann

步骤2 执行如下命令，进入ascend-cann目录。

cd ascend-cann

离线安装时，请参见2.2 准备软件包，在当前目录放置NNRT和Kernels软件包。

步骤3 执行vi Dockerfile命令新建Dockerfile文件，添加如下内容。用户可以根据操作系统类

型和待安装的软件包，自行修改脚本。

```
离线安装时，请添加如下内容：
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
Yum在线安装时，请添加如下内容：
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
# 2 配置昇腾源，baseurl以aarch架构为例，x86架构请修改加粗字体为x86_64
RUN echo [ascend] > /etc/yum.repos.d/ascend.repo &&\
    echo "name=ascend" >> /etc/yum.repos.d/ascend.repo &&\
    echo "baseurl=https://repo.oepkgs.net/ascend/cann/aarch64/"  >> /etc/yum.repos.d/ascend.repo &&\
    echo "enabled=1" >> /etc/yum.repos.d/ascend.repo &&\
    echo "gpgcheck=1" >> /etc/yum.repos.d/ascend.repo &&\
    echo "gpgkey=https://repo.oepkgs.net/ascend/cann/RPM-GPG-KEY-CANN" >> /etc/yum.repos.d/
ascend.repo &&\
    echo "sslverify=false"  >> /etc/yum.repos.d/ascend.repo
# 3 安装CANN，<chip_type>表示处理器类型，可以通过npu-smi info查询
RUN yum install -y Ascend-cann-nnrt  &&\
    yum install -y Ascend-cann-kernels-<chip_type>  &&\
# 4 环境清理
RUN rm -rf ./*
```

修改后执行:wq!命令保存文件并退出。

步骤4 在当前目录执行以下命令构建镜像。

docker build -t {image_name}:{new_tag} --build-arg BASE={image_name}:{tag} .

注意不要遗漏命令结尾的“.”，命令示例如下所示。

docker build -t ascend-cann:8.1.RC1-openEuler --build-arg BASE=openeuler-20.03-lts-sp2:latest .

表5-13 命令参数说明

| 参数 | 说明 |
| --- | --- |
| {image_name}: {new_tag} | 此次构建的镜像名称与标签，建议将{image_name}: {new_tag}命名为“软件包:软件包版本-容器OS”（例如 “ascend-cann:8.1.RC1-openEuler”） |
| --build-arg | 指定dockerfile文件内的参数 |
| {image_name}:{tag} | {image_name}:{tag}为5.8.1.1 安装前准备的OS基础容器镜像 |

----结束

5.8.1.6 安装Ascend Docker Runtime

MindCluster Ascend Docker Runtime（容器引擎插件）为训推任务提供容器化支持， 自动挂载所需文件和设备依赖。

本节将提供快速安装Ascend Docker Runtime的步骤，用以后续部署容器镜像，更多使用方法请参考《MindCluster 集群调度用户指南》的“安装 > 安装部署 > 手动安装 > Ascend Docker Runtime”章节。

获取软件包

| 软件类型 | 软件包名称 | 获取链接 |
| --- | --- | --- |
| Ascend Docker Runtime容器引擎插件 | Ascend-docker-runtime_<version>_linux-<arch>.run | 获取链接 |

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

5.8.1.7 部署容器镜像

须知

当宿主机环境为CentOS系统时，由于CentOS的安全模块SELinux默认开启，会导致挂载到容器的本地目录没有执行权限，因此需要临时关闭SELinux，命令为：su -c "setenforce 0"。完成相关业务后再重新开启SELinux，命令为： su -c "setenforce 1"。

步骤1 请执行如下命令基于新镜像运行一个容器。

docker run -itd -e ASCEND_VISIBLE_DEVICES=xxx --pids-limit 409600 image-name:tag /bin/bash

命令示例：

docker run -itd -e ASCEND_VISIBLE_DEVICES=0 ascend-cann:8.1.RC1-ubuntu /bin/bash

表5-14 参数解释

| 参数 | 参数说明 |
| --- | --- |
| ASCEND_VISIBLE_DEV ICES=xxx | 使用ASCEND_VISIBLE_DEVICES环境变量指定被挂载至容器中的NPU设备（用户可执行ls /dev/ \| grep davinci*命令查询宿主机的NPU设备），使用设备序号指定设备，支持单个和范围指定且支持混用。例如：; • ASCEND_VISIBLE_DEVICES=0表示将0号设备（/dev/davinci0）挂载入容器中。; • ASCEND_VISIBLE_DEVICES=1,3表示将1、3号设备挂载入容器中。; • ASCEND_VISIBLE_DEVICES=0-2表示将0号至2号设备 （包含0号和2号）挂载入容器中，效果同 ASCEND_VISIBLE_DEVICES=0,1,2。; • ASCEND_VISIBLE_DEVICES=0-2,4表示将0号至2号以及 4号设备挂载入容器，效果同 ASCEND_VISIBLE_DEVICES=0,1,2,4。 |
| --pids-limit 409600 | 当host宿主机系统为CentOS和BC-linux时，docker内的线程数最大为4092，无法满足训练要求，启动容器时需要添加该参数以配置CentOS/BC-linux下docker的最大线程。 |
| image-name:tag | 镜像名称与标签，填写已构建的CANN容器镜像（如 “ascend-cann:cann-openeuler”）。 |

执行该命令后，如果显示CONTAINER ID即容器ID（本例为“1dc80f32c263”），则表示已经启动该容器。

执行如下命令进入容器。

docker exec -it <CONTAINER ID> /bin/bash

示例命令：

docker exec -it 1dc80f32c263 /bin/bash

回显以下信息，表示成功进入该容器。

username@1dc80f32c263:~$

如果用户在宿主机创建了模型文件目录（用于容器中调用模型进行训练），可以在启动容器时挂载模型目录（如“/data/model ”），命令示例如下所示：

```
docker run -itd -e ASCEND_VISIBLE_DEVICES=0 -v /data/model:/data/model ascend-tensorflow:8.1.RC1-
ubuntu18.04-arm64  /bin/bash
```

步骤2 容器启动后，执行以下命令查看当前docker容器中可以使用的davinci设备：

ls /dev/ | grep davinci*

命令执行情况如下图。

其中：

-  davinci_manager为管理模块的字符设备节点。

-  davinci0为该容器使用的davinci设备。

步骤3 配置环境变量，请用户根据set_env.sh的实际安装路径进行替换。

source <path>/set_env.sh

<path>请替换为CANN软件包实际安装路径。

----结束

5.8.2 手动挂载方式启动容器

本章节提供手动挂载宿主机固件驱动目录至容器的方式启动容器。

前提条件

-  宿主机已经安装过驱动和固件，详情请参见2.3 安装NPU驱动和固件。

-  用户在宿主机自行安装docker。当硬件产品为A800-9000/A800-9010/A300T-9000/Atlas 300T Pro且宿主机版本为Ubuntu 22.04时，docker版本要求大于等于21.10。

-  运行环境中的一个Device只能被一个容器使用，只有当使用该Device的容器退出后，该Device才可以被其他容器使用。

-  执行如下命令，重启服务与容器。 systemctl daemon-reload systemctl restart docker

-  用户自行获取所需OS镜像后，执行如下命令，查看镜像。 docker images

安装步骤

步骤1 在宿主机使用id HwHiAiUser命令查看宿主机HwHiAiUser的gid，并记录该gid的取

值，如图5-1所示，则记录gid为1001。

如果用户安装Driver包时使用--install-username=username --install-usergroup=usergroup参数指定了其他非root用户，则需要使用同样的方法记录此非

root用户的gid，容器内创建非root用户时，需要使用该gid，确保宿主机和容器内相关进程的非root用户同用户组。

图5-1 查看宿主机HwHiAiUser 的gid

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

命令执行情况参见图5-2，其中davinci_manager为管理模块的字符设备节点， davinci0为该容器使用的davinci设备。

图5-2 查询docker 容器中使用的davinci 设备

步骤3 在容器内创建HwHiAiUser用户用于启动相关进程。如果用户创建了其他非root用户，

请确保该用户所属的用户组必须和Driver运行用户所属用户组相同，如果不同，请用户自行添加到Driver运行用户组。命令如下所示，注意请将其中的gid替换为步骤1中查出的gid值。若返回“ok”，则说明创建成功。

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

步骤7 进入CANN软件包所在目录，参考物理机/虚拟机的安装方式2.4 安装CANN（离线安

装）自行安装所需CANN软件。

----结束

操作指导

请根据产品型号，参考表5-15进行宿主机目录挂载至容器的操作。

表5-15 手动挂载方式制作容器的操作指导

| 产品型号 | 操作指导 |
| --- | --- |
| A200T A3 Box8 Atlas 800I A3 Atlas 800T A3 Atlas 900 A3 SuperPoD | 《Atlas A3 中心推理和训练硬件 25.2.0 NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |

| 产品型号 | 操作指导 |
| --- | --- |
| Atlas 900 A2 PoDAtlas 900 A2 PoDcAtlas 800I A2 Atlas 800T A2 Atlas 200T A2 Box16 A200I A2 Box | 《Atlas A2 中心推理和训练硬件 25.2.0 NPU驱动和固件安装指南》中的“容器内安装与卸载”章节 |
| Atlas 300I Pro Atlas 300V Pro Atlas 300V Atlas 300I Duo | 《Atlas 中心推理卡 25.2.0 NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |
| A800-9000 A800-9010 A900-9000 | 《Atlas 中心训练服务器 25.2.0 NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |
| A300T-9000 Atlas 300T Pro | 《Atlas 中心训练卡 25.2.0 NPU驱动和固件安装指南》的“容器内安装与卸载”章节 |
| A300-3000 | 《Atlas 300I 推理卡 24.1.0 NPU驱动和固件安装指南 （型号 3000）》的“容器内安装与卸载”章节 |
| A300-3010 | 《Atlas 300I 推理卡 24.1.0 NPU驱动和固件安装指南 （型号 3010）》的“容器内安装与卸载”章节 |
| Atlas 200I A2（EP场景） | 《Atlas 200I A2 加速模块 25.2.0 NPU驱动和固件安装指南（EP场景）》的“容器内安装与卸载”章节 |
| Atlas 200I SoC A1 | 《Atlas 200I SoC A1核心板 25.2.0 NPU驱动和固件安装指南》中“容器内运行”章节 |

5.8.3 常见问题

5.8.3.1 拉取openEuler 20.03 的OS 基础镜像

如果需要在容器内使用openEuler 20.03，可执行如下步骤拉取。

1. 登录链接，下载镜像文件“openEuler-docker.aarch64.tar.xz”。

2. 将镜像文件上传到服务器任意目录（如“/home”）。

3. 在存放镜像的目录下执行如下命令导入镜像。 docker load -i openEuler-docker.aarch64.tar.xz docker images

```
回显类似如下信息表示成功导入。
REPOSITORY                                TAG                 IMAGE ID       CREATED         SIZE
openeuler-20.03-lts-sp2                   latest              58b9cc5bcb76   10 months ago   331MB
```

5.8.3.2 删除容器镜像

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

回显类似如下信息（容器ID为“5f45daf9eb8f”）：

```
CONTAINER ID      IMAGE                    COMMAND       CREATED            STATUS
PORTS       NAMES
5f45daf9eb8f      ascend-toolkit:8.1.RC1     "/bin/bash"   39 seconds ago     Up 28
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

```
REPOSITORY              TAG                 IMAGE ID            CREATED             SIZE
docker.io/hello-world   latest              feb5d9fea6a5        14 months ago       13.3 kB
```

c. 执行如下命令删除镜像。 docker rmi <IMAGE ID>

5.8.3.3 容器镜像导入导出

用户可将容器导出为一个镜像文件，再导入其它服务器使用。

步骤1 以root用户登录服务器。

步骤2 执行docker ps -a命令查看容器。

```
回显类似如下信息（该容器仅为示例，请用户以实际情况为准）：
CONTAINER ID        IMAGE                                   COMMAND        CREATED           STATUS
PORTS        NAMES
2ad9695f9589        ascend-toolkit:8.1.RC1-ubuntu18.04-arm64   "/bin/bash"     41 hours ago      Up 41
hours                 cranky_lamport
```

步骤3 执行如下命令将容器保存成镜像。

docker commit <CONTAINER ID> <image-name:tag>

表5-16 命令参数说明

| 参数 | 参数说明 |
| --- | --- |
| CONTAINER ID | 容器ID。 |
| image-name:tag | 镜像名称与标签，用户可自定义。（例：ascend-toolkit:8.1.RC1-ubuntu18.04-arm64-20230109）。 |

命令示例如下：

docker commit 2ad9695f9589 ascend-toolkit:8.1.RC1-ubuntu18.04-arm64-20230109

步骤4 执行docker images命令查看镜像。

```
回显类似如下信息（该镜像仅为示例，请用户以实际情况为准）：
REPOSITORY          TAG                                   IMAGE ID       CREATED          SIZE
ascend-toolkit      8.1.RC1-ubuntu18.04-arm64-20230109      c885a9197446   9 seconds ago    5.62GB
```

步骤5 执行如下命令保存镜像文件。

docker save -o <image.tar> <image-name:tag>

表5-17 命令参数说明

| 参数 | 参数说明 |
| --- | --- |
| image.tar | 镜像压缩文件名称，用户可自定义。（例： ascend-toolkit.tar） |
| image-name:tag | 镜像名称与标签，填写3中保存的镜像和tag（如 “ascend-toolkit:8.1.RC1-ubuntu18.04-arm64-20230109”）。 |

命令示例如下：

docker save -o ascend-toolkit.tar ascend-toolkit:8.1.RC1-ubuntu18.04-arm64-20230109

镜像打包完成后，会在当前目录下生成，执行ls命令查看。

步骤6 将生成的镜像文件下载至本地，再将镜像文件上传到另一台服务器的任意目录（如“/

home”），在存放镜像的目录下执行docker load -i ascend-toolkit.tar命令导入镜像，再执行docker images命令查看镜像是否已导入，回显如下镜像信息表示导入成功。

```
REPOSITORY         TAG                                  IMAGE ID       CREATED             SIZE
ascend-toolkit     8.1.RC1-ubuntu18.04-arm64-20230109     c885a9197446   About an hour ago   5.62GB
```

----结束

5.9 编译安装Python

以安装Python3.7.5为例演示编译安装操作，编译前请检查系统时间，确认与当前一致后再进行编译，避免编译安装Python时陷入死循环。

编译安装其他版本的Python时，请自行替换源码包或参考Python官网指导安装。

步骤1 安装源码编译所需依赖。

Debian、Ubuntu、veLinux： sudo apt-get install -y gcc g++ make cmake libsqlite3-dev libbz2-dev zlib1g-dev libssl-dev libffi-dev

openEuler、CentOS、Kylin、BCLinux、UOS V20、AntOS、CTyunOS、CULinux、 Tlinux、MTOS、Euler： sudo yum install -y gcc gcc-c++ make cmake sqlite-devel bzip2-devel zlib-devel openssl-devel libffi-devel

步骤2 使用wget下载python3.7.5源码包，可以下载到安装环境的任意目录，命令为：

wget https://www.python.org/ftp/python/3.7.5/Python-3.7.5.tgz

步骤3 进入下载后的目录，解压源码包，命令为：

tar -zxvf Python-3.7.5.tgz

步骤4 进入解压后的文件夹，执行配置、编译和安装命令：

```
cd Python-3.7.5
./configure --prefix=${HOME}/python3.7.5 --enable-loadable-sqlite-extensions --enable-shared
make
make install
```

-  --prefix参数用于指定Python安装路径，用户根据实际情况进行修改。

-  --enable-shared参数用于编译出libpython3.7m.so.1.0动态库。

-  --enable-loadable-sqlite-extensions参数用于加载libsqlite3-dev依赖。

步骤5 设置python3.7.5环境变量。

```
export LD_LIBRARY_PATH=${HOME}/python3.7.5/lib:$LD_LIBRARY_PATH
export PATH=${HOME}/python3.7.5/bin:$PATH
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

5.10 安装7.3.0 版本gcc

以下步骤请在root用户下执行。

步骤1 在服务器任意目录（如“/home”）下，执行如下命令获取gcc-7.3.0.tar.gz源码包。

wget https://repo.huaweicloud.com/gnu/gcc/gcc-7.3.0/gcc-7.3.0.tar.gz

若该命令报错，用户可单击Link手动下载并上传源码包。

步骤2 安装gcc时候会占用大量临时空间，所以先执行下面的命令清空“/tmp”目录。

rm -rf /tmp/*

步骤3 根据系统依赖包相应的在线安装方式安装依赖。

-  openEuler、CentOS、Kylin、BCLinux、UOS V20、AntOS、CTyunOS、 CULinux、Tlinux、MTOS： yum install bzip2

-  Debian、Ubuntu、veLinux： apt-get install bzip2

步骤4 编译安装gcc。

1. 进入gcc-7.3.0.tar.gz源码包所在目录，解压源码包，命令为： tar -zxvf gcc-7.3.0.tar.gz 2. 进入解压后的文件夹，执行如下命令下载gcc依赖包： cd gcc-7.3.0 ./contrib/download_prerequisites 如果执行上述命令报错，需要执行如下命令在“gcc-7.3.0/”文件夹下下载依赖包：

```
wget http://gcc.gnu.org/pub/gcc/infrastructure/gmp-6.1.0.tar.bz2
wget http://gcc.gnu.org/pub/gcc/infrastructure/mpfr-3.1.4.tar.bz2
wget http://gcc.gnu.org/pub/gcc/infrastructure/mpc-1.0.3.tar.gz
wget http://gcc.gnu.org/pub/gcc/infrastructure/isl-0.16.1.tar.bz2
下载好上述依赖包后，执行以下命令：
```

./contrib/download_prerequisites 执行上述命令若显示类似如下报错：

gmp-6.1.0.tar.bz2: FAILED sha512sum: WARNING: 1 computed checksum did NOT match error: Cannot verify integrity of possibly corrupted file gmp-6.1.0.tar.bz2 表示可能因网络原因gmp包没有下载完全，可执行rm -rf gmp-6.1.0.tar.bz2命令删除gmp包，再执行wget http://gcc.gnu.org/pub/gcc/infrastructure/gmp-6.1.0.tar.bz2命令重新下载。再执行./contrib/download_prerequisites命令。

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

5.11 查询软件包版本信息

以下操作适用于查询CANN软件包的版本信息。

-  安装Toolkit后，执行示例命令查看version字段提供的版本信息，请用户根据实际安装路径替换。<arch>表示CPU架构（aarch64或x86_64）。 cat ${HOME}/Ascend/ascend-toolkit/latest/<arch>-linux/ascend_toolkit_install.info

-  安装NNAE后，执行示例命令查看version字段提供的版本信息，请用户根据实际安装路径替换。 cat ${HOME}/Ascend/nnae/latest/ascend_nnae_install.info

-  安装NNRT后，执行示例命令查看version字段提供的版本信息，请用户根据实际安装路径替换。<arch>表示CPU架构（aarch64或x86_64）。 cat ${HOME}/Ascend/nnrt/latest/<arch>-linux/ascend_nnrt_install.info

-  安装Kernels后，执行示例命令查看version_dir字段提供的版本信息，<path>请替换为Kernels依赖的CANN软件包安装路径。 cat <path>/latest/opp_kernel/version.info

-  安装NNAL后，执行示例命令查看版本信息。

– ATB加速库： cat ${HOME}/Ascend/nnal/atb/latest/version.info

– SiP加速库： cat ${HOME}/Ascend/nnal/asdsip/latest/version.info

5.12 设置用户有效期

为保证用户的安全性，应设置用户的有效期，使用系统命令chage来设置用户的有效期。

命令为：

chage [-m mindays] [-M maxdays] [-d lastday] [-I inactive] [-E expiredate] [-W warndays] user

相关参数请参见表5-18。

表5-18 设置用户有效期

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

## 6 附录C：安装故障处理

6 附录C：安装故障处理

6.1 驱动安装出现报错

6.2 创建uid和gid为1000的驱动运行用户HwHiAiUser失败

6.3 检查源或者安装依赖时，报错“No module named 'dnf'”

6.4 安装CANN包时报错pip3：command not found

6.5 CentOS 7.6容器镜像内安装CANN包报错“which:command not found”

6.6 容器里安装CANN时报错提示“Cannot fork”

6.7 openssl-devel安装时报错提示so文件冲突

6.8 pip3安装软件包时，出现read time out报错

6.9 pip3 install scipy报错

6.10 pip3 install numpy报错

6.11 pip3 install报错“subprocess.CalledProcessError：Command '('lsb_release', '-a')' return non-zero exit status 1”

6.12 Python版本不一致导致的问题

6.13 安装时配置临时文件的路径

6.14 安装run包失败，日志中报错“usergroup=root not right！”

6.15 使用glibc 2.28版本运行业务调用malloc接口出现Core Dump问题

6.16 模型训练时报错“NotImplementedError: Cannot convert a symbolic Tensor to a numpy array”

6.17 openEuler 22.03上运行业务时，出现firewalld相关soft lockup或ksoftirqd占用 CPU过高

6.18 执行atc转换或模型训练时，报错：fatal error: 'cstdint' file not found

6.1 驱动安装出现报错

问题一

问题描述：执行命令安装驱动时报如下错误信息：

[ERROR]The list of missing tools: lspci,ifconfig

可能原因：缺少lspci和ifconfig命令工具。

解决方法：

执行如下命令进行安装。

-  openEuler、CentOS、Kylin、BCLinux、UOS V20、AntOS、CTyunOS、 CULinux、Tlinux、MTOS、Euler： yum install -y net-tools pciutils

-  Debian、Ubuntu、veLinux： apt-get install -y net-tools pciutils

说明

ifconfig命令在net-tools安装包内，lspci命令在pciutils安装包内。

问题二

问题描述：

驱动安装过程中出现类似如下报错。

```
[ERROR]Dkms install failed, details in : /var/log/ascend_seclog/ascend_install.log.
[ERROR]Driver_ko_install failed, details in : /var/log/ascend_seclog/ascend_install.log.
```

可能原因：

-  由于dkms工具问题导致驱动编译失败后残留dkms相关文件。

-  由于gcc版本原因导致驱动编译失败。

解决方法：

步骤1 进入“/var/lib/dkms”目录。

cd /var/lib/dkms

步骤2 删除“davinci_ascend”目录。

rm -rf davinci_ascend

步骤3 重新安装驱动。若依旧报错，请用户执行如下操作解决。

以编译安装gcc7.3.0版本为例，执行如下命令建立软连接控制gcc版本，其他gcc版本请根据实际安装路径进行替换。

```
1.
备份旧版本软连接。
mv /usr/bin/gcc /usr/bin/gcc.bak
mv /usr/bin/g++ /usr/bin/g++.bak
mv /usr/bin/c++ /usr/bin/c++.bak
mv /usr/bin/cc /usr/bin/cc.bak
```

2. 建立新版本软连接。 ln -s /usr/local/gcc7.3.0/bin/gcc /usr/bin/gcc ln -s /usr/local/gcc7.3.0/bin/g++ /usr/bin/g++

```
ln -s /usr/local/gcc7.3.0/bin/c++ /usr/bin/c++
ln -s /usr/local/gcc7.3.0/bin/gcc /usr/bin/cc
```

----结束

6.2 创建uid 和gid 为1000 的驱动运行用户HwHiAiUser 失败

问题描述

创建uid和gid为1000的驱动运行用户HwHiAiUser失败，回显如下：

groupadd:GID '1000' already exists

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

6.3 检查源或者安装依赖时，报错“No module named 'dnf'”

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

a. 在服务器任意目录下执行vi ~/.bashrc命令，删除Python环境变量。类似如下内容（以下仅为示例，请用户根据现场实际Python环境变量进行删除）： export LD_LIBRARY_PATH=/usr/local/python3.7.5/lib:$LD_LIBRARY_PATH export PATH=/usr/local/python3.7.5/bin:$PATH

b. 删除后，执行如下命令使其生效。 source ~/.bashrc

-  若用户是使用的export方式设置Python环境变量，该种方式设置的环境变量只在当前窗口有效，则用户重新打开另一个窗口执行yum相关命令即可。

说明

在另一个窗口执行完yum命令后，请用户注意回到之前的窗口进行操作，避免使用的 Python环境错误。

6.4 安装CANN 包时报错pip3：command not found

问题描述

安装CANN软件包的时候，报错pip3：command not found，导致安装中止。

图6-1 报错截图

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

注意如果后续您有使用环境上其他python版本的需求，则不建议将以上命令写入到 ~/.bashrc文件中。

6.5 CentOS 7.6 容器镜像内安装CANN 包报错 “which:command not found”

问题描述

在CentOS 7.6容器镜像内安装CANN软件包的时候，报错“which:command not found”，导致安装中止。

图6-2 报错截图

可能原因

CANN软件包中部分组件依赖Linux工具which进行安装，但CentOS 7.6上默认未安装 which，导致安装失败。

解决措施

执行如下命令，安装which，安装完成后继续执行CANN软件包的安装命令。

yum install -y which

6.6 容器里安装CANN 时报错提示“Cannot fork”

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

6.7 openssl-devel 安装时报错提示so 文件冲突

问题描述

运行yum install -y openssl-devel命令进行安装时，出现so文件冲突错误，如下图所示：

可能原因

原生包openssl-libs-1.1.1f-7.h1.eulerosv2r9和即将安装的openssl-SMx-libs-1.1.1f-7.eulerosv2r9包冲突。

注意：不要去强制卸载openssl-libs,因为SSL认证的服务依赖这个包，比如scp或者SSH 等服务依赖于这个包的libcrypto.so.1.1库。另外这个包丢失，会导致rpm包失效。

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

6.8 pip3 安装软件包时，出现read time out 报错

问题描述

使用pip3下载相关依赖报错，比如执行pip3 install scipy进行安装出现read time out错误，如下图所示：

可能原因

网络不稳定的情况下，下载时间长而且下载速度慢，尤其是下载numpy和scipy这种较大的包的时候socket数据通信会经常出现这个问题。

解决措施

用-i参数来指定常用的其它源，如下命令所示：

pip3 install scipy -i xxx

xxx请用户根据需求自行填写可用的源。

6.9 pip3 install scipy 报错

问题描述

安装scipy时，提示如下错误信息。

图6-3 错误信息

可能原因

报错信息提示在/usr/lib64目录下找不到lapack和blas的库，但是实际在该目录下能找到，应该是识别不到so.3的库。

解决措施

创建liblapack.so.3和libblas.so.3对应的so的软连接。

使用软件包的安装用户，执行如下命令：

```
cd /usr/lib64
ln -s libblas.so.3 libblas.so
ln -s liblapack.so.3 liblapack.so
```

6.10 pip3 install numpy 报错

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

6.11 pip3 install 报错“subprocess.CalledProcessError： Command '('lsb_release', '-a')' return non-zero exit status 1”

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

6.12 Python 版本不一致导致的问题

问题描述

普通用户下，如果用户的其他软件依赖的Python版本和我们要求的Python版本不一致，可能会出现问题。

解决措施

建议使用Python的venv。Python虚拟环境用于将软件包安装与系统隔离开来。

6.13 安装时配置临时文件的路径

因为CANN软件包安装时所需空间较大，如果安装时遇到空间不足，可以通过TMPDIR 环境变量，将解压的临时文件存放目录修改为剩余空间更大的磁盘上的目录，配置后再执行安装操作，示例命令如下:

export TMPDIR=/path/to/directory

/path/to/directory请替换为临时文件夹的路径，设置前确保路径是存在的，并且有足够的权限来创建和访问文件。如果设置为无效路径，则默认解压至$HOME下。

6.14 安装run 包失败，日志中报错“usergroup=root not right！”

问题描述

安装run包失败，日志中报错“usergroup=root not right！”。

图6-4 报错截图

可能原因

使用非root用户登录环境，切换至root用户执行安装操作时，切换后系统环境变量 USER值仍为登录环境的非root用户。

解决措施

执行如下命令，手动将USER环境变量设置为实际执行安装的用户后，再进行安装：

export USER=root

6.15 使用glibc 2.28 版本运行业务调用malloc 接口出现 Core Dump 问题

问题描述

在glibc 2.28版本的docker环境中运行视频解析、目标识别相关业务时出现Core Dump，通过排查堆栈信息，实际为调用glibc的malloc接口时出现异常，堆栈信息如下图所示。

图6-5 堆栈信息

解决措施

因glibc 2.28版本存在bug引发该问题，glibc 2.29版本现已修复，用户可以在执行业务之前，通过设置环境变量的方式修改malloc接口，配置命令如下：

export GLIBC_TUNABLES=glibc.malloc.tcache_count=0

6.16 模型训练时报错“NotImplementedError: Cannot convert a symbolic Tensor to a numpy array”

问题描述

部分模型训练时，会出现报错“NotImplementedError: Cannot convert a symbolic Tensor to a numpy array”，导致模型训练失败，报错示例如下：

图6-6 报错截图

可能原因

numpy的版本过高，不支持当前模型进行训练。

解决措施

卸载当前版本的numpy，安装1.19.5版本的numpy，重新启动训练任务。

6.17 openEuler 22.03 上运行业务时，出现firewalld 相关 soft lockup 或ksoftirqd 占用CPU 过高

问题描述

在openEuler 22.03上同时使用默认的18.09版本docker与1.0.2版本firewalld时，运行业务出现firewalld相关soft lockup或ksoftirqd占用CPU过高的情况。

查询结果如下所示：

图6-7 查询结果1

图6-8 查询结果2

可能原因

18.09版本docker基于iptables写入规则，1.0.2版本firewalld基于nftables写入规则，两者无法匹配。

解决措施

编辑“/etc/firewalld/firewalld.conf”文件，将FirewallBackend字段修改为 iptables。

6.18 执行atc 转换或模型训练时，报错：fatal error: 'cstdint' file not found

问题描述

在Ubuntu 22.04上执行atc转换命令或者在CentOS 7.6上进行模型训练时，报错：fatal error: 'cstdint' file not found。

图6-9 报错截图

可能原因一

Ubuntu 22.04环境上安装了gcc的多个版本，CCEC时，会寻找默认安装路径下高版本的gcc和包含gcc的其他工具（如devtoolset-9-gcc），但gcc高版本安装时缺失了文件，导致找不到cstdint头文件。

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

CentOS 7.6系统的默认gcc版本为4.8.5，即使用户已安装了更高版本的gcc 7.3.0，但 CCEC编译时找到了默认安装gcc 4.8.5的cstdint头文件，导致出现兼容性问题。

解决措施

执行模型训练前，配置如下环境变量（aarch64和x86_64配置相同），编译时使用符合版本要求的gcc 7.3.0头文件，都配置如下环境变量，以下配置以安装路径“/usr/local/Ascend/”、gcc 7.3.0版本为例，请根据软件包实际安装路径和gcc版本进行修改。

```
export C_INCLUDE_PATH=/usr/local/Ascend/ascend-toolkit/latest/toolkit/toolchain/hcc/aarch64-target-linux-
gnu/include/c++/7.3.0/:/usr/local/Ascend/ascend-toolkit/latest/toolkit/toolchain/hcc/aarch64-target-linux-
gnu/include/c++/7.3.0/aarch64-target-linux-gnu/
export CPLUS_INCLUDE_PATH=/usr/local/Ascend/ascend-toolkit/latest/toolkit/toolchain/hcc/aarch64-target-
linux-gnu/include/c++/7.3.0/:/usr/local/Ascend/ascend-toolkit/latest/toolkit/toolchain/hcc/aarch64-target-
linux-gnu/include/c++/7.3.0/aarch64-target-linux-gnu/
```
