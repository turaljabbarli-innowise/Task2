import numpy as np

A = np.array([[1, 2, 3],
              [4, 5, 6],
              [1, 2, 3],
              [7, 8, 9]])

result = np.unique(A, axis=0)
print(result)
