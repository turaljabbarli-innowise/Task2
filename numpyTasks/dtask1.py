import numpy as np

X = np.array([[1, 0, 1],
              [2, 0, 2],
              [3, 0, 3],
              [4, 4, 4]])

def product_diag_vec(X):
    diag = np.diag(X)
    return np.prod(diag[diag != 0])
