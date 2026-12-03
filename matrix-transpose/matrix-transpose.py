import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    r = len(A)
    c = len(A[0])

    result = np.zeros((c,r), dtype=int)
    for i in range(r):
        for j in range(c):
            result[j][i] = A[i][j]

    return result
    pass
