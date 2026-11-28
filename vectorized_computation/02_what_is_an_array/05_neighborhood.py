"""
5D array: a neighborhood.
"""

import numpy as np

# A neighborhood is several condominiums along the same streets.
# Axis 0: condominiums. Axis 1: buildings. Axis 2: floors.
# Axis 3: apartments. Axis 4: rooms.
# Also known as TENSOR
neighborhood = np.arange(1, 49).reshape(2, 2, 2, 2, 3)

print(f"Value stored inside this array: {neighborhood}")
print(f"Number of dimensions of this array: {neighborhood.ndim}")