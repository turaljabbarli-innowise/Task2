import numpy as np

arr = np.random.randint(0, 10, size=10)
print(arr)
mask = arr.max()
print(mask)
arr[arr == mask] = 0
print(arr)
