import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    x=np.asarray(X,dtype=int)
    mean=np.mean(x,axis=0)
    x_centered=x-mean
    cov=np.dot(x_centered.T,x_centered)/(x.shape[0]-1)

    standard_deviation=np.sqrt(np.diag(cov))
    denom=np.outer(standard_deviation,standard_deviation)

    with np.errstate(divide="ignore",invalid="ignore"):
        return cov/denom
    pass