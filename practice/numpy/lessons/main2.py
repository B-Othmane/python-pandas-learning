import numpy as np

#Scalar arithmetic ---------------------------------
array = np.array([1.5, 2.567, 3.99])

print(array + 1)
print(array - 2)
print(array * 10)
print(array / 4)

# Vectorized math functions -------------------------
print(np.sqrt(array))
print(np.round(array))

print(np.round(np.pi * array ** 2))

# Elemt-wise arithmetic -------------------------
array1 = np.array([1, 2, 3])
array2 = np.array([4, 5, 6])

print(array1 + array2)

# Comparison operators -------------------------
notes = np.array([12, 14.5, 8, 20])

print(notes == 20)
print(notes >= 12)

notes[notes < 10] = 0
print(notes)
