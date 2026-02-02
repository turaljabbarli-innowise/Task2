import numpy as np

A = np.array([[9, 3, 9],
              [4, 5, 6],
              [1, 5, 9],
              [2, 6, 3],
              [5, 9, 9],
              [1, 3, 9],
              [4, 4, 1],
              [1, 8, 3]])


B = np.array([[1, 2],
              [3, 6]])

for row_a in A:
    matches_all = True

    for row_b in B:
        if not np.isin(row_a, row_b).any():
            matches_all = False
            break

    if matches_all:
        print(f"{row_a} contains elements from all rows of B")
