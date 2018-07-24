# **Quick Start Guide**

**Note: Please have ROCm 1.8.2 installed on your system.**

**Setting up PyTorch ROCm**
1) **Docker:** Download the Docker Image.
2) **Git Pull:** If necessary, git pull the latest version of PyTorch.
3) **Transpile Source:** Invoke the transpiler **transpile.py**

You should see PyTorch installing from the **pytorch_amd** folder, which contains the CUDA -> HIP transpiled code.

**Developer Flow**

4) Make changes to the PyTorch source code in /root/pytorch.
5) Invoke the CUDA->HIP Invoke the transpiler again "transpile.py"
6) Navigate to the /root/pytorch_amd directory, and as usual, run "python setup.py install"

** ROCm GDB: **
https://github.com/RadeonOpenCompute/ROCm-Debugger

**The HIP API Tracer:**

The HIP Software Stack provides informative traces for HIP API invocations. This provides a simple way to see what's going on under the hood in the HIP stack while debugging PyTorch ROCm.
Note: Usage of "HIP_LAUNCH_BLOCKING=1" runs kernels synchronously, creating a more clear stack trace.

`HIP_LAUNCH_BLOCKING=1 HIP_TRACE_API=1 HIP_PRINT_ENV=1 HIP_DB=1 python`

**Example output:**
![](https://image.ibb.co/mjG06y/Screen_Shot_2018_07_20_at_2_53_57_PM.png)

**API_TRACE MACRO**
![](https://image.ibb.co/cYWYRy/Screen_Shot_2018_07_20_at_1_52_28_PM.png)

**Example usage for HIP_INIT_API**
![](https://image.ibb.co/kKjbeJ/Screen_Shot_2018_07_20_at_1_49_27_PM.png)

**Both of these variables are implicitly declared during the preprocessing stage:**

\_\_VA_ARGS\_\_ the variadic arguments from the HIP_INIT_API call.

\_\_func\_\_ holds the name of the current function in string form.
