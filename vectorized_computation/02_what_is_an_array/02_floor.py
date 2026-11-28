"""
2D array: a floor.
"""

import numpy as np

# A floor places apartments side by side.
# Each row is an apartment. Each column is a room inside it.
# Also known as MATRIX
floor = np.array([
    [1, 2, 3],
    [4, 5, 6],
])

print(f"Value stored inside this array: {floor}")
print(f"Number of dimensions of this array: {floor.ndim}")
