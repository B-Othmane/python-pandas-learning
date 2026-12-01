import product as p

def add_product():
    id = p.Product.id
    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    quantity = int(input("Enter product quantity: "))

    product = p.Product(id, name, price, quantity)

    return product

shelf = []

fill_shelf = -1
while fill_shelf != 0:
    fill_shelf = int(input("1 to add product. 0 to quit: "))

    item = add_product()
    shelf.append(item)


for item in shelf:
    print(item.id, item.name, item.price, item.quantity)
