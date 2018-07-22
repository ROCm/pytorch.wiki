**Using the Docker Image:**


**Using the HIP Tracer:**

The HIP Software Stack provides relevant traces for HIP API calls. This provides a simple way to see what's going on under the hood in the HIP stack while debugging PyTorch ROCm.

`HIP_TRACE_API=1 HIP_PRINT_ENV=1 HIP_DB=1 python`

**Example output:**
![](https://image.ibb.co/mjG06y/Screen_Shot_2018_07_20_at_2_53_57_PM.png)

**API_TRACE MACRO**
![](https://image.ibb.co/cYWYRy/Screen_Shot_2018_07_20_at_1_52_28_PM.png)

**Example usage for HIP_INIT_API**
![](https://image.ibb.co/kKjbeJ/Screen_Shot_2018_07_20_at_1_49_27_PM.png)

**Both of these variables are implicitly declared during the preprocessing stage:**

\_\_VA_ARGS\_\_ the variadic arguments from the HIP_INIT_API call.

\_\_func\_\_ holds the name of the current function in string form.
