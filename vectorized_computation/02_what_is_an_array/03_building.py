"""
3D array: a building.
"""

import numpy as np

# A building stacks floors. The new axis is up and down.
# Axis 0: floors. Axis 1: apartments. Axis 2: rooms.
# Also known as TENSOR
building = np.array([
    [
        [1, 2, 3],
        [4, 5, 6],
    ],
    [
        [7, 8, 9],
        [10, 11, 12],
    ],
])

print(f"Value stored inside this array: {building}")
print(f"Number of dimensions of this array: {building.ndim}")
