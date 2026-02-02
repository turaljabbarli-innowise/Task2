import numpy as np

x = np.array([6, 2, 0, 3, 0, 0, 5, 7, 0])

def max_after_zero_vec(x):
    mask = x[:-1] == 0
    return x[1:][mask].max()

print(max_after_zero_vec(x))
