import math as Math

def poisson_pmf_cdf(lam: float, k: int) -> dict:

    pmf=(Math.exp(-lam)*(lam)**k)/Math.factorial(k)
    cmf=0

    for i in range(k+1):
        cmf+=(Math.exp(-lam)*(lam)**i)/Math.factorial(i)

    return{
        'pmf':float(pmf),
        'cdf':float(cmf)
    }
    pass