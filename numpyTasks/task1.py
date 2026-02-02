import numpy as np

arr = np.random.randint(0, 10, size=10)
print(arr)
mask = (arr > 3) & (arr < 8)
arr[mask] *= -1
print(arr)
