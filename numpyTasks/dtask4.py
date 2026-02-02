import numpy as np

x = np.array([2, 2, 2, 3, 3, 3, 5])

def rle_vec(x):
    changes = np.where(x[1:] != x[:-1])[0] + 1
    indices = np.concatenate([[0], changes, [len(x)]])
    values = x[indices[:-1]]
    counts = np.diff(indices)
    return values, counts

print(rle_vec(x))
