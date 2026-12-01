import numpy as np

products = ['Mouse',
            'Keyboard',
            'Monitor',
            'GPU',
            'PS']

columns = ['price', 'quantity', 'weight']

array = np.array([[25.5,  10, 1.2],
                  [40.0,   5, 2.5],
                  [12.0,  20, 0.5],
                  [80.0,   3, 4.0],
                  [15.5,  12, 0.8]])

print(f"Shape = {array.shape}")
print(f"Dimensions = {array.ndim}")
print(f"Size = {array.size}")
print(f"Data type = {array.dtype}")

print(f"Price column: {array[: ,0]}")

print(f"Quantity column: {array[: ,1]}")

print(f"Last 3 products: {array[2:5]}")

print(f"Average price is ${np.mean(array[: ,0])}")

print(f"Total quantity is {np.sum(array[: ,1])}")

print(f"Most expansive product: {products[np.argmax(array[: ,0])]}")

print(f"Cheapest product: {products[np.argmin(array[: ,0])]}")
