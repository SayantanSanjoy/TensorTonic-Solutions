import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    x=np.asarray(x,dtype=float)
    x_bar=np.mean(x,axis=0)
    n=x.size
    sum=0

    for i in range(n):
        sum+=(x[i]-x_bar)**2
    s=np.sqrt(sum/(n-1))

    denom=s/np.sqrt(n)
    t=(x_bar-mu0)/denom

    return float(t)
    pass