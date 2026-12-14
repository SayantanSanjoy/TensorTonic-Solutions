import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    matrix=np.asarray(A,dtype=float)

    if matrix.ndim!=2 or matrix.shape[0]!=matrix.shape[1]:
        return None
    try:
        return np.linalg.inv(matrix)
    except np.linalg.LinAlgError:
        return None
    pass