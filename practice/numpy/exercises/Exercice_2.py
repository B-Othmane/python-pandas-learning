import numpy as np

array = np.arange(1, 25)

print(f"Original shape {array}")
print(f"Shape = {array.shape}")

array = array.reshape(6, 4)
print(f"New shape 1 {array}")
print(f"Shape = {array.shape}")

array = array.reshape(3, 8)
print(f"New shape 2 {array}")
print(f"Shape = {array.shape}")


array = array.reshape(4, -1)
print(f"Another New shape {array}")
print(f"Shape = {array.shape}")


array2 = array.T
print(f"New array {array2}")
print(f"Shape = {array2.shape}")

array3 = array2.reshape(24, )
print(f"Flattened back: {array3}")

# Why can it become `(6,4)` but not `(5,5)`?
# Because 6 * 4 = 24 but 5 * 5 != 24 (24 is the original shape)
