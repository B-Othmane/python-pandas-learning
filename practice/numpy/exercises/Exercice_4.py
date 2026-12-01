import numpy as np

# catergories
prices = np.array([
    [20, 50, 100],  # store 1
    [15, 80, 120],  # store 2
    [30, 40, 200],  # store 3
], dtype=float)

prices += prices * 0.05
print(prices)

prices -= 5
print(prices)

discounts = np.array([1.10, 0.90, 1.20])

new_prices = prices * discounts
print(new_prices)

prices2 = np.where(prices < 180, prices, 180).copy()
print(prices2)
