import numpy as np

x = np.array([1, 2, 2, 4])
y = np.array([4, 2, 1, 2])

def same_multiset_vec(x, y):
    return np.array_equal(np.sort(x), np.sort(y))
