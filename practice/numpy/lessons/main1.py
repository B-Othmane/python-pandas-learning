import numpy as np

# 1 DIMENSION ARRAY ---------------------------------------------------------
num_list = np.array([1, 2 ,3, 4])

num_list *= 5

print(num_list)

# MULTIDIMENSION DIMENSION ARRAY ---------------------------------------------
array = np.array([[['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']],
                 [['J', 'K', 'L'], ['M', 'N', 'O'], ['P', 'Q', 'R']],
                 [['S', 'T', 'U'], ['V', 'W', 'X'], ['Y', 'Z', ' ']]])

word = array[0, 2, 1] + array[1, 1, 2]

print(word)

# SLICING array[start:end:step] (end+1 exclusive) ------------------------------------
numbers = np.array([[1, 2, 3, 4],
                   [5, 6, 7, 8],
                   [9, 10, 11, 12],
                   [13, 14, 15, 16]])

# ROWS
print(numbers[0:4:2])

# COLUMNS
print(numbers[::, 1:3])
