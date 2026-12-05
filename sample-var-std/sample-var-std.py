import numpy as np

def sample_var_std(x: list) -> dict:
    x=np.asarray(x,dtype=float)
    mean=np.mean(x)
    n=len(x)
    sum=0
    for i in range (n):
        sum+=(x[i]-mean)**2
    var=sum/(n-1)
    std=float(np.sqrt(var))

    return{
        "variance":var,
        "standard_deviation":std
    }
    pass