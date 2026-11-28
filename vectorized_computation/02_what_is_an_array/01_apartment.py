"""
1D array: an apartment.
"""

import numpy as np

# An apartment is rooms in a line. One axis: walk from room to room.
# also known as VECTOR
apartment = np.array([1, 2, 3])

print(f"Value stored inside this array: {apartment}")
print(f"Number of dimensions of this array: {apartment.ndim}")
