import numpy as np

# BRAODCASTING: shape if one is 1 or they match
array1 = np.array([[1, 2, 3, 4],
                   [5, 6, 7, 8],
                   [9, 10, 11, 12],
                   [13, 14, 15, 16]])

array2 = np.array([[1], [2], [3], [4]])

print(array1.shape)
print(array2.shape)

print(array1 * array2)

# -------------------------------------------------

num1 = np.array([[1, 2, 4, 5, 6, 7, 8, 9, 10]])
num2 = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])

print(num1.shape)
print(num2.shape)

print(num1 * num2)
