import numpy as np

# seed=n : to repreduce same numbers (like minecraft)
rng = np.random.default_rng(seed=0)

# (high= n+1 exclusive), size(x, y): 2 dimension array
print(rng.integers(low=1, high=11, size=(3, 2)))

# random float
print(np.random.uniform(low=-1, high=1, size=(3, 2)))

# shuffle array
array = np.array([1, 2, 3, 4, 5])

rng.shuffle(array)

print(array)

# random choice
fruits = np.array(["🍊", "🍎", "🍌", "🍍", "🍉"])
fruit = rng.choice(fruits, size=(3, 3))
print(fruit)
