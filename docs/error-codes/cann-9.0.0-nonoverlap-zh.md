# CANN 9.0.0 Non-Overlapping Error & Warning Codes (EI HCCL / EZ / EC / EB / EG / W*) (ZH)

> Version: `CANN 9.0.0 Commercial` | Sections: 13 | Source: https://www.hiascend.com/document/canncommercial/llms.txt

## Table of Contents

1. CANN E7xxxx (1 codes: E76002)
2. CANN E8xxxx (1 codes: E80001)
3. CANN E9xxxx (1 codes: E9**)
4. CANN EBxxxx (6 codes: EB0000, EB0500, EB1000, EB3000, EB4000, EB9000)
5. CANN ECxxxx (14 codes: EC0000, EC0001, EC0002, EC0003, EC0004, EC0005, EC0006, EC0007, EC0008, EC0009, EC0010, EC0011, EC0012, EC0013)
6. CANN EDxxxx (3 codes: ED0000, ED0001, ED0002)
7. CANN EExxxx (1 codes: EE1008)
8. CANN EFxxxx (3 codes: EF0000, EF0001, EF0003)
9. CANN EGxxxx (10 codes: EG0000, EG0001, EG0002, EG0004, EG0010, EG0011, EG0012, EG0013, EG2000, EG2001)
10. CANN EIxxxx (20 codes: EI0001, EI0002, EI0003, EI0004, EI0005, EI0006, EI0007, EI0008, EI0009, EI0010, EI0011, EI0012, EI0013, EI0014, EI0015, EI0016, EI0017, EI0018, EI0019, EI0020)
11. CANN EZxxxx (12 codes: EZ0001, EZ0002, EZ0003, EZ0004, EZ0005, EZ0006, EZ0007, EZ0501, EZ3002, EZ3003, EZ9010, EZ9903)
12. CANN WFxxxx (3 codes: WF0000, WF0001, WF0002)
13. CANN WGxxxx (1 codes: WG0000)

---

## CANN E7xxxx Error / Warning Codes (1)

### E76002 ONNX_Model_Data_Error

###### Symptom

No ONNX parser is registered for optype [%s].

###### Possible Cause

No parser is registered for the optype in ONNX model conversion.

###### Solution

Submit an issue to request for support at https://gitee.com/ascend, or remove this type of operators from your model.

---

## CANN E8xxxx Error / Warning Codes (1)

### E80001 Invalid_Config_Value

###### Symptom

The %s information is missing in the %s configuration file of OPP package

###### Solution

Try to reinstall the OPP package.

---

## CANN E9xxxx Error / Warning Codes (1)

### E*9*** Inner Error

E*9***表示系统内部错误码，请根据报错信息进行问题排查。如果问题仍然存在，请联系技术支持。您可以获取日志后单击Link(https://www.hiascend.com/support)联系技术支持。

各模块内部错误码如下（模块的介绍请参见使用说明）：

- E19999
- EK9999
- EO9999
- EZ9999

---

## CANN EBxxxx Error / Warning Codes (6)

### EB0000 Compilation_Error

###### Symptom

Failed to compile the operator. Reason:%s, %s

###### Possible Cause

The IR is invalid.

###### Solution

Check that the Compute and Schedule APIs are used correctly. For details, see the TBE Custom Operator Developer Guide. If the error persists, contact Huawei technical support.

### EB0500 Compilation_Error

###### Symptom

Compiler Error check failed. Reason: %s

###### Possible Cause

Please analyze reason according to the ErrMessage.

###### Solution

Please modify the configuration according to the ErrMessage.

### EB1000 Compilation_Error_Invalid_Primitives

###### Symptom

Primitives check failed. Reason: %s

###### Possible Cause

1. The Primitives are not properly used or not aligned.
2. Incorrect parameter types are used.
3. The correct primitive is not punched on the corresponding axis.

###### Solution

Check the schedule and compute statements to ensure that the schedule is correct.

### EB3000 Compilation_Error

###### Symptom

Memory allocation check failed. Reason: %s

###### Possible Cause

The allocated memory is out of the allowed range.

###### Solution

Check whether the size of the specified memory is incorrectly calculated.

### EB4000 Compilation_Error_Invalid_Emit_Insn

###### Symptom

Insn check failed. Reason: %s

###### Possible Cause

The command parameter is incorrect.

###### Solution

Check whether the offset address of the instruction map is aligned and whether the correct instruction is selected.

### EB9000 Compilation_Error

###### Symptom

Compiler Error check failed. Reason: %s

###### Possible Cause

The IR is invalid.

###### Solution

N/A

---

## CANN ECxxxx Error / Warning Codes (14)

### EC0000 Communication_Error

###### Symptom

Failed to connect the remote device IP: %s, port: %s.

###### Solution

1. Check the IP and port values in the config.json file in the ${install_path}/python/site-packages/auto_tune/estimate/python/ directory.
2. Check whether the remote device is normal.

### EC0001 Permission_Error

###### Symptom

User %s failed to log in to the remote device.

###### Solution

Check the username or password in the config.json file in the ${install_path}/python/site-packages/auto_tune/estimate/python/ directory.

### EC0002 Directory_Operation_Error

###### Symptom

Remote mount path %s does not exist.

###### Solution

Try again with a valid NFS mount path.

### EC0003 File_Operation_Error_File_Not_Exist

###### Symptom

File tss/bin/kernel_perf_comm does not exist in remote mount path %s.

###### Possible Cause

N/A

###### Solution

N/A

### EC0004 Permission_Error

###### Symptom

The permissions for tss/bin or tss/bin/kernel_perf_comm in the remote mount path %s are insufficient.

###### Solution

1. Check that the current user has the "rwx" permissions for tss/bin and tss/bin/kernel_perf_comm.
2. Check that the current user is the root user.

### EC0005 Invalid_Argument

###### Symptom

Value for parameter --soc_version is invalid or the config.json is not set correctly.

###### Possible Cause

The SoC version does not match the device or the config.json is not set correctly.

###### Solution

N/A

### EC0006 Directory_Operation_Error

###### Symptom

Directory operation failed. Reason: %s.

###### Possible Cause

N/A

###### Solution

N/A

### EC0007 Config_Error_Invalid_Environment_Variable

###### Symptom

The environment variable argument is invalid. Value %s for environment variable %s must be less than %s.

###### Possible Cause

N/A

###### Solution

N/A

### EC0008 Config_Error_Invalid_Environment_Variable

###### Symptom

Environment variable %s is not set. Use bash command env to check whether the environment variable is missing, and then use the export command to set it correctly.

###### Possible Cause

N/A

###### Solution

N/A

### EC0009 Resource_Error

###### Symptom

Computing resources are insufficient. Reason: %s.

###### Possible Cause

1. Memory resources are insufficient.
2. The number of file handles exceeds the limit.

###### Solution

1. Check whether the memory usage reaches the upper limit.
2. Check whether the file handle usage reaches the system limit.

### EC0010 Environment_Error_Import_Python_Module_Failed

###### Symptom

Failed to import Python module %s.

###### Possible Cause

N/A

###### Solution

Check that all required components are properly installed and the specified Python path matches the Python installation directory. If the path does not match the directory, run set_env.sh in the installation package.

### EC0011 Permission_Error_User_Denied

###### Symptom

The permissions for current user in the custom strategy path %s are insufficient.

###### Possible Cause

N/A

###### Solution

Check that the current user has the \"rwx\" permissions in the custom strategy file path or check that the current user is the root user.

### EC0012 Config_Error_Invalid_Environment_Variable

###### Symptom

Value %s for environment variable %s is invalid.

###### Possible Cause

N/A

###### Solution

Reset the environment variable by referring to the product documentation.

### EC0013 File_Operation_Error

###### Symptom

File operation failed under %s. Reason: %s.

###### Solution

NA

---

## CANN EDxxxx Error / Warning Codes (3)

### ED0000 Communication_Error

###### Symptom

Failed to obtain the basic information about the remote device.

###### Solution

Check that the device is operating normally.

### ED0001 Invalid_Argument

###### Symptom

Value %s for parameter --soc_version is invalid. Reason: The SoC version does not match device %s.

###### Solution

N/A

### ED0002 Config_Error_Invalid_Environment_Variable

###### Symptom

The environment variable argument is invalid. Value %s for environment variable %s must be less than %s.

###### Solution

N/A

---

## CANN EExxxx Error / Warning Codes (1)

### EE1008 Execution_Error_Load_OP_Kernel

###### Symptom

OP kernel loading failed. Reason: %s.

###### Solution

NA

---

## CANN EFxxxx Error / Warning Codes (3)

### EF0000 Directory_Operation_Error_Open_Failed

###### Symptom

Failed to open the directory where repository file %s is located with read, write and execute permissions.

###### Solution

Check the existence and permissions of the directory. If the directory does not exist, create one with read, write and execute permissions.

### EF0001 Invalid_Argument_SOC_Version

###### Symptom

soc_version %s is invalid. AOE SGAT is not supported on current platform.

###### Solution

N/A

### EF0003 Config_Error_Invalid_Environment_Variable

###### Symptom

The environment variable argument is invalid. Value %s for environment variable %s must be %s.

###### Solution

N/A

---

## CANN EGxxxx Error / Warning Codes (10)

### EG0000 Invalid_Argument_Command

###### Symptom

The command line argument is invalid. Reason: %s.

###### Solution

Run the aoe -h command to view the usage. For more details, refer to AOE Tool User Guide.

### EG0001 Config_Error

###### Symptom

The configuration argument is invalid. Reason: %s.

###### Solution

N/A

### EG0002 Config_Error_Invalid_Environment_Variable

###### Symptom

The environment variable argument is invalid. Reason: %s.

###### Solution

N/A

### EG0004 Invalid_Argument_Command

###### Symptom

The command line argument is invalid. Reason: %s.

###### Solution

For more details, refer to "AOE Tool User Guide".

### EG0010 Directory_Operation_Error

###### Symptom

Directory operation failed. Reason: %s.

###### Solution

N/A

### EG0011 File_Operation_Error

###### Symptom

File operation failed. Reason: %s.

###### Solution

N/A

### EG0012 Environment_Error

###### Symptom

Component loading failed. Reason: %s.

###### Solution

N/A

### EG0013 Invalid_Argument_Device_ID

###### Symptom

Device operation failed. Reason: %s.

###### Solution

N/A

### EG2000 Communication_Error

###### Symptom

Network communication failed. Reason: %s.

###### Solution

N/A

### EG2001 Permission_Error_Private_Key_Certificate_Verify_Failed

###### Symptom

Verification of the private key or certificates failed. Reason: %s.

###### Solution

N/A

---

## CANN EIxxxx Error / Warning Codes (20)

### EI0001 Config_Error_Invalid_Environment_Variable

###### Symptom

Value %s for environment variable [%s] is invalid. Expected value: %s.

###### Solution

N/A

### EI0002 Communication_Error_Timeout

###### Symptom

An timeout occurs when the Notify register waits for execution. Waiting peer end: %s; task information: %s; communication operator information: %s; communicator: %s.

###### Possible Cause

1. An exception occurs during the execution on some NPUs in the cluster. As a result, collective communication operation failed.

2. The execution speed on some NPU in the cluster is too slow to complete a communication operation within the timeout interval. (The default timeout interval is 1800s, You can set the interval by using HCCL_EXEC_TIMEOUT.)

3. The number of training samples of each NPU is inconsistent.

4. Packet loss or other connectivity problems occur on the communication link.

###### Solution

1. If this error is reported on part of these ranks, check other ranks to see whether other errors have been reported earlier.

2. If this error is reported for all ranks, check whether the error reporting time is consistent (the maximum difference must not exceed 1800s). If not, locate the cause or set the HCCL_EXEC_TIMEOUT environment variable to a larger value.

3. Ensure that the number of training samples of each NPU is consistent.

4. Check whether the completion queue element (CQE) of the error exists in the plog(grep -rn 'error cqe'). If so, check the network connection status. For details about the troubleshooting method, search for the keyword \"EI0002\" on https://www.hiascend.com/en/document/.

### EI0003 Invalid_Argument_Collective_Communication_Operator

###### Symptom

Failed to verify parameters of operator %s (operator name). Value %s for parameter %s is invalid. The expected value is %s.

###### Solution

N/A

### EI0004 File_Operation_Error_Parse

###### Symptom

Failed to parse the ranktable file %s. Reason: %s

###### Solution

N/A

### EI0005 Invalid_Argument

###### Symptom

The arguments for collective communication are inconsistent between ranks, ccl_op %s, group %s, parameter %s, local end %s, remote end %s.

###### Solution

N/A

### EI0006 Communication_Error_Get_Socket

###### Symptom

Getting socket times out. Reason: %s

###### Solution

N/A

### EI0007 Resource_Error

###### Symptom

Failed to allocate resource %s with info %s. Reason: Resources are exhausted.

###### Solution

N/A

### EI0008 Package_Error_Incorrect_HCCL_Version

###### Symptom

The HCCL versions are inconsistent. The local version is %s, while the remote version is %s.

###### Solution

Install the same HCCL version.

### EI0009 Communication_Error_Initialize_Transport

###### Symptom

Device %s transport init error. Reason: %s.

###### Solution

Use the following hccn_tool commands to check whether the port link is down. (The scope of i represents the number of NPUs of each node. 8 is used as an example.) 1. for i in {0..7}; do hccn_tool -i $i -optical -g; done | grep present: Check whether the optical module is in position. 2. for i in {0..7}; do hccn_tool -i $i -ip -g; done. Check whether the IP address is configured. 3. for i in {0..7}; do hccn_tool -i $i -lldp -g: Check whether the switch is connected.

### EI0010 Communication_Error_P2P

###### Symptom

P2P communication failed. Reason: %s

###### Solution

Ensure that the NPU card is normal and entering environment variables 'export HCCL_INTRA_ROCE_ENABLE=1'.

### EI0011 Resource_Error_Insufficient_Device_Memory

###### Symptom

Failed to allocate [%s] bytes of NPU memory.

###### Possible Cause

Allocation failure due to insufficient NPU memory.

###### Solution

Stop unnecessary processes and ensure the required memory is available.

### EI0012 Execution_Error_SDMA

###### Symptom

SDMA memory copy task exception occurred. Remote rank: [%s]. Base information: [%s]. Task information: [%s]. Communicator information: [%s].

###### Possible Cause

1. Network connection exception occurred during the SDMA task execution.

2. The peer process exits abnormally.

3. The input or output memory address is not allocated, the actual allocated size is smaller than the input data size, or the memory is freed before the operator execution is complete.

###### Solution

1. Check whether the network link is abnormal during the execution.

2. Check whether a process in the cluster exits before an error is reported. If yes, locate the cause of the process exit.

3. Check whether the size of the input/output memory passed to the communication operator meets the expectation, and whether the input/output memory or communicator is freed or destroyed before the operator execution is complete.

### EI0013 Execution_Error_ROCE_CQE

###### Symptom

An error CQE occurred during operator execution. Local information: server %s, device ID %s, device IP %s. Peer information: server %s, device ID %s, device IP %s.

###### Possible Cause

1. The network between two devices is abnormal. For example, the network port is intermittently disconnected.

2. The peer process exits abnormally in advance. As a result, the local end cannot receive the response from the peer end.

###### Solution

1. Check whether the network devices between the two ends are abnormal.

2. Check whether the peer process exits first. If yes, check the cause of the process exit.

### EI0014 Config_Error_Ranktable

###### Symptom

Value %s for ranktable variable %s is invalid. Expected value: %s.

###### Possible Cause

Failed to verify the content of the ranktable file, possibly due to inconsistency between the file content and the actual device information.

###### Solution

Try again with a valid cluster configuration in the ranktable file. Ensure that the configuration matches the operating environment.

### EI0015 Communication_Error_Ranktable_Detect

###### Symptom

Failed to collect cluster information of the communicator based on rootInfo detection. Reason: %s.

###### Solution

1. Check whether all ranks in the communicator have delivered the communicator creation interface.

2. Check the connectivity between the host networks of all nodes and the server node.

3. Check whether the HCCL_SOCKET_IFNAME environment variable of all nodes is correctly configured.

4. Increase the timeout by configuring the HCCL_CONNECT_TIMEOUT environment variable.

### EI0016 Config_Error

###### Symptom

Value %s for config %s is invalid. Expected value: %s.

###### Solution

N/A

### EI0017 Config_Error_Ranktable

###### Symptom

Config %s is missing in the ranktable file.

###### Solution

N/A

### EI0018 Execution_Error_UB_CQE

###### Symptom

An error CQE occurred during operator execution. Local information: server %s, device ID %s, device IP %s. Peer information: server %s, device ID %s, device IP %s.

###### Possible Cause

1. The network between two devices is abnormal. For example, the network port is intermittently disconnected.

2. The peer process exits unexpectedly in advance. As a result, the local end cannot receive the response from the peer end.

3.The hardware of the HBM or UB chip processing module of either device is abnormal.

###### Solution

1. Check whether the network devices between the two ends are abnormal. Generally, packet loss occurs due to intermittent disconnection of the port. If the ping test fails, check whether the port is linkdown or the network configuration is incorrect.

2. Check whether the peer process exits first. If yes, check the reason why the process exit.

3.Use the RAS fault check mechanism to check whether the hardware of the HBM or UB chip processing module of either device is abnormal.If the hardware is abnormal, contact Huawei technical support.

### EI0019 Communication_Error_Bind_IP_Port

###### Symptom

Failed to enable listening for the host network adapter socket. Reason: %s

###### Solution

1. Check whether this port has been occupied by another process. If yes, you can make adjustment using the environment variable HCCL_IF_BASE_PORT and use sysctl -w net.ipv4.ip_local_reserved_ports=****-**** to adjust the scope of reserved ports.

2. Check whether the service process is started multiple times on a device during this service.

### EI0020 Communication_Error_Bind_IP_Port

###### Symptom

Failed to enable listening for the host network adapter socket. Reason: %s

###### Solution

Check whether the single-card multi-process scenario is used. If yes, configure the port number using the environment variable HCCL_NPU_SOCKET_PORT_RANGE.

---

## CANN EZxxxx Error / Warning Codes (12)

### EZ0001 Invalid_Input_Shape

###### Symptom

OP[%s] %sth input has incorrect shape[: %s], it should be[: %s].

###### Solution

1. Check whether the input shape is correct.
2. Dump GE Graph, find error node in graph and check the shape.
  如何获取GE Graph以及GE Graph的详细介绍，请参见《ATC离线模型编译工具(https://www.hiascend.com/document/detail/zh/canncommercial/900/devaids/atctool/atlasatc_16_0001.html)》中的“参考 > dump图详细信息(https://www.hiascend.com/document/detail/zh/canncommercial/900/devaids/atctool/atlasatc_16_0115.html)”章节。

### EZ0002 Invalid_Attr

###### Symptom

OP[%s] attr[: %s], has incorrect value[: %s], it should be[: %s].

###### Solution

Check the value of the attribute in this api.

### EZ0003 Invalid_Attr_Size

###### Symptom

OP[%s] attr[: %s], has incorrect size[: %s], it should be[: %s].

###### Solution

Check the size of the attribute in this api.

### EZ0004 Invalid_Input

###### Symptom

OP[%s] get [%s] failed.

###### Solution

1. Check the input information of the operator.
2. Dump GE Graph and check the input in graph.
  如何获取GE Graph以及GE Graph的详细介绍，请参见《ATC离线模型编译工具(https://www.hiascend.com/document/detail/zh/canncommercial/900/devaids/atctool/atlasatc_16_0001.html)》中的“参考 > dump图详细信息(https://www.hiascend.com/document/detail/zh/canncommercial/900/devaids/atctool/atlasatc_16_0115.html)”章节。

### EZ0005 Invalid_Input_ShapeSize

###### Symptom

OP[%s] %sth input has incorrect shape size[: %s], it should be[: %s].

###### Solution

1. Check input dimensions.
2. Dump GE Graph, find error node in graph and check input dimension.
  如何获取GE Graph以及GE Graph的详细介绍，请参见《ATC离线模型编译工具(https://www.hiascend.com/document/detail/zh/canncommercial/900/devaids/atctool/atlasatc_16_0001.html)》中的“参考 > dump图详细信息(https://www.hiascend.com/document/detail/zh/canncommercial/900/devaids/atctool/atlasatc_16_0115.html)”章节。

### EZ0006 Invalid_Input_Format

###### Symptom

OP[%s] %s has incorrect format[: %s], it should be %s.

###### Solution

1. Check input format.
2. Dump GE Graph, find error node in graph and check input format.
  如何获取GE Graph以及GE Graph的详细介绍，请参见《ATC离线模型编译工具(https://www.hiascend.com/document/detail/zh/canncommercial/900/devaids/atctool/atlasatc_16_0001.html)》中的“参考 > dump图详细信息(https://www.hiascend.com/document/detail/zh/canncommercial/900/devaids/atctool/atlasatc_16_0115.html)”章节。

### EZ0007 Invalid_Input_Dtype

###### Symptom

OP[%s] %s has incorrect dtype[: %s], it should be %s.

###### Solution

1. Check input dtype.
2. Dump GE Graph, find error node in graph and check input dtype.
  如何获取GE Graph以及GE Graph的详细介绍，请参见《ATC离线模型编译工具(https://www.hiascend.com/document/detail/zh/canncommercial/900/devaids/atctool/atlasatc_16_0001.html)》中的“参考 > dump图详细信息(https://www.hiascend.com/document/detail/zh/canncommercial/900/devaids/atctool/atlasatc_16_0115.html)”章节。

### EZ0501 Unsupported_Operator

###### Symptom

IR for Op [%s, optype [%s]], is not registered.

###### Possible Cause

IR for the operator type is not registered.

###### Solution

Submit an issue to request for support at https://gitee.com/ascend, or remove this type of operators from your model.

### EZ3002 Unsupported_Operator

###### Symptom

Optype [%s] of Ops kernel [%s] is unsupported. Reason: %s.

###### Possible Cause

The operator type is unsupported in the operator information library due to specification mismatch.

###### Solution

Submit an issue to request for support at https://gitee.com/ascend, or remove this type of operators from your model.

### EZ3003 Unsupported_Operator

###### Symptom

No supported Ops kernel and engine are found for [%s], optype [%s].

###### Possible Cause

The operator is not supported by the system. Therefore, no hit is found in any operator information library.

###### Solution

1. Check that the OPP component is installed properly.
2. Submit an issue to request for the support of this operator type.

### EZ9010 Unsupported_Operator

###### Symptom

No parser is registered for Op [%s, optype [%s]].

###### Possible Cause

No parser is registered for the operator type.

###### Solution

Submit an issue to request for support at https://www.hiascend.com/support.

### EZ9903 AclNN_Runtime_Error

###### Symptom

The error information is not fixed. Check the error information according to the specific prompt.

###### Solution

In this scenario, collect the plog when the fault occurs and locate the fault based on the plog.

---

## CANN WFxxxx Error / Warning Codes (3)

### WF0000 File_Operation_Error

###### Symptom

Failed to open config file [%s].

###### Solution

Check whether the config file exists according to the file path, whether the file is in Json format, and whether the user has the read permission.

### WF0001 Invalid_Config_Value

###### Symptom

Value [%s] for key [%s] is invalid. The value must be in the range of [%s].

###### Solution

N/A

### WF0002 Model_Performance_Not_Optimal

###### Symptom

Model performance may not be optimal due to changes in UB fusion.

###### Solution

Re-tune the subgraphs with AOE SGAT.

---

## CANN WGxxxx Error / Warning Codes (1)

### WG0000 Resource_Error_Insufficient_Host_Memory

###### Symptom

Memory check failed. Reason: %s.

###### Solution

N/A
