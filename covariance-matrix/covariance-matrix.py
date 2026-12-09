import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    X=np.asarray(X,dtype=float)
    mean=np.mean(X,axis=0)
    X_centered=X-mean
    result=np.dot(X_centered.T,X_centered)/(X.shape[0]-1)

    return result
    pass