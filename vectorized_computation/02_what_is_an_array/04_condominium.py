"""
4D array: a condominium.
"""

import numpy as np

# A condominium is several buildings on the same grounds.
# Axis 0: buildings. Axis 1: floors. Axis 2: apartments. Axis 3: rooms.
# Also known as TENSOR
condominium = np.arange(1, 25).reshape(2, 2, 2, 3)

print(f"Value stored inside this array: {condominium}")
print(f"Number of dimensions of this array: {condominium.ndim}")
