import numpy as np

a = np.zeros((3, 4))
print(a)

b = np.ones((2, 5))
print(b)

# build array filled of value of choice np.full(shape, value) ---------------
c = np.full((3, 3), 7)
print(c)

# np.arange(start, end+1, step) ----------------------------------------------
d = np.arange(0, 21, 3)
print(d)

# 5 evenly spaced numbers between 0 and 10 ------------------------------------
e = np.linspace(0, 10, 5)
print(e)

# RESHAPE ---------------------------------------------------------------------
# reshape: reshape(n, n) only works if n * n == original shape (3 * 4 = 12)
f = np.arange(12)
print(f.reshape(3, 4))

# the -1 trick (numpy calculates the -1 value for u)
g = np.arange(12)
h = g.reshape(3, -1)
print(h)

# TRANSPOSE : swap rows and columns array.T -------------------------------------
i = np.array([[1, 2, 3],
              [4, 5, 6]])
j = i.T
print(j)

# sort --------------------------------------------------------------------------
scores = np.array([12, 18, 9, 20, 15])

# lowest to highest
sorted_scores = np.sort(scores)
print(sorted_scores)

# highest to lowes
sorted_scores = np.sort(scores)[::-1]
print(sorted_scores)

# argsort: get the order of the indexes that would sort this array ---------------
students = ["Sara", "Ali", "Adam", "Lina"]
averages = np.array([15.2, 12.7, 18.1, 16.4])

sorted_averages = np.sort(averages)
print(sorted_averages)

indexes = np.argsort(averages)
print(indexes)

# COPY (numpy considers b a view to a, any changes to b will also affect a)
# b = a.copy() to have a separate variable
a = np.array([10, 20, 30, 40, 50])

b = a[1:4].copy()

b[0] = 999

print(a)
print(b)
