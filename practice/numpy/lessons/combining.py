import numpy as np

# concatenate() -----------------------------------------------------------------
# 1D arrays
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

result = np.concatenate((a, b))
print(result)

# 2D arrays
c = np.array([[1, 2],
              [3, 4]])

d = np.array([[5, 6],
              [7, 8]])

# add rows: axis=0, add columns: axis=1
result1 = np.concatenate((c, d), axis=0)
result2 = np.concatenate((c, d), axis=1)

print(result1)
print(result2)

# vstack : vertical stack (arrays on top or each others) --------------------------
e = np.array([1, 2, 3])
f = np.array([4, 5, 6])

result3 = np.vstack((e, f))
print(result3)

# hstack : horizontal stack (arrays next to each others) --------------------------
# example 1:
g = np.array([1, 2, 3])
h = np.array([4, 5, 6])

result4 = np.hstack((a, b))
print(result4)

# example 2:
a = np.array([[1, 3],
              [2, 4]])

b = np.array([[5],
              [6]])

result = np.hstack((a, b))
print(result)
