"""
0D array: a room.
"""

import numpy as np

# A room holds one value. There is no hallway to walk.
# also known as SCALAR
room = np.array(1)

print(f"Value stored inside this array: {room}")
print(f"Number of dimensions of this array: {room.ndim}")