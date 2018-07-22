1) Use this Docker Container: 
2) 

In general, you'll want to 


**Using the HIP Tracer:**
The HIP Software Stack comes with API Tracing functionality, allowing all API calls to be displayed within stdout (in our case the Python Interpreter Console).

HIP_TRACE_API=1 HIP_PRINT_ENV=1 HIP_DB=1 python

You can see how HIP supports this functionality by looking at the API_TRACE MACRO Expression.
![](https://image.ibb.co/cYWYRy/Screen_Shot_2018_07_20_at_1_52_28_PM.png)
