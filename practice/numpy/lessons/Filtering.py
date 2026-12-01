import numpy as np

ages = np.array([[12, 31, 19, 15, 32],
                 [15, 60, 18, 17, 90]])

teens = ages[ages < 18]
elderly = ages[ages >= 60]

# and = &, or = | ------------------
adults = ages[(ages >= 18) & (ages < 60)]

evens = ages[ages % 2 == 0]
odds = ages[ages % 2 != 0]

# WHERE : (condition, array name, filler)
adults2 = np.where(ages >= 18, ages, -1)

print(teens)
print(adults)
print(elderly)
print(evens)
print(odds)
print(adults2)
