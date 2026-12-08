import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    x=np.asarray(x,dtype=int)
    pmf=[]
    for i in x:
        if i==0:
            pmf.append(1-p)
        elif i==1:
            pmf.append(p)
        else:
            pmf.append(0)
    return {
        "pmf":pmf,
        "mean":p,
        "variance":p*(1-p)
    }
    pass