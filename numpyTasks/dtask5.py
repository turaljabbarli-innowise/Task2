import numpy as np


X = np.array([[0, 0],
              [1, 1]])

Y = np.array([[1, 0],
              [0, 1],
              [2, 2]])

def euclidean_vec(X, Y):
    X_sq = np.sum(X ** 2, axis=1).reshape(-1, 1)
    Y_sq = np.sum(Y ** 2, axis=1).reshape(1, -1)
    XY = X @ Y.T
    return np.sqrt(X_sq + Y_sq - 2 * XY)

print(euclidean_vec(X, Y))
