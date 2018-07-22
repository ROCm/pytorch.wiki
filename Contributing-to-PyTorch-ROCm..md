1) Use this Docker Container: 
2) 

In general, you'll want to 


**Using the HIP Tracer:**

The HIP Software Stack provides relevant traces for all HIP API calls. This provides a simple way to see what's going on under the hood in the HIP stack while debugging PyTorch ROCm.

HIP_TRACE_API=1 HIP_PRINT_ENV=1 HIP_DB=1 python

API_TRACE MACRO Expression.
![](https://image.ibb.co/cYWYRy/Screen_Shot_2018_07_20_at_1_52_28_PM.png)

Example usage of the API_TRACE Macro for the hip initialization API call.
![](https://image.ibb.co/kKjbeJ/Screen_Shot_2018_07_20_at_1_49_27_PM.png)
