import numpy as np

grid_a, grid_b = np.meshgrid([1,2],[3,4])

a = grid_a.ravel()
b = grid_b.ravel()

c = np.column_stack([a, b])
print(c)
