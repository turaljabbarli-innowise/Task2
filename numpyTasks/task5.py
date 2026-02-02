import numpy as np

A = np.array([[1, 1, 1],
              [2, 2, 3],
              [4, 4, 4],
              [5, 6, 7]])

results = []

for row in A:
    if not (row == row[0]).all():
        results.append(row)

print(results)
