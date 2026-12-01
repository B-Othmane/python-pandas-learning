def calculate_bill(costumer, *prices, **options):

    subtotal = 0
    for price in prices:
        subtotal += price

    discount_amount = (subtotal * options.get("discount", 0)) / 100
    after_discount = subtotal - discount_amount
    tax_amount = (after_discount * options.get("tax", 0)) / 100
    service_amount = (after_discount * options.get("service", 0)) / 100
    total = after_discount + tax_amount + service_amount

    result = f"""
                Costumer : {costumer}
                Subtotal : {subtotal:.2f}{options.get("currency","MAD")}
                Discount : {discount_amount:.2f}{options.get("currency", "MAD")}
                Tax      : {tax_amount:.2f}{options.get("currency", "MAD")}
                Service. : {service_amount:.2f}{options.get("currency", "MAD")}
                Total    : {total:.2f}{options.get("currency", "MAD")}
                """
    return result

#name = "Othmane"
#prices = (100, 200, 4, 400.34, 1000)
#options = {"discount" : 35,
#            "tax" : 20,
#            "service" : 80,
#            "currency" : "USD"}

name = input("Enter customer name: ").capitalize()
while name.isalpha() == False:
    name = input("Enter customer name: ").capitalize()

items_num = int(input("How many items?: "))
prices = []
for i in range(items_num):
    price = float(input(f"Enter the price of item {i+1}: "))
    prices.append(price)

discount = float(input("Enter dicount amount: "))
while discount > 100 or discount < 0:
    discount = float(input("Enter dicount amount: "))

tax = float(input("Enter tax amount: "))
while tax < 0:
    tax = float(input("Enter tax amount: "))

service = float(input("Enter service amount: "))
while service < 0:
    service = float(input("Enter service amount: "))

currency = input("Enter the currency: ").upper()
while currency.isalpha() == False:
    currency = input("Enter the currency: ").upper()


options = {"discount" : discount,
            "tax" : tax,
            "service" : service ,
            "currency" : currency}


result = calculate_bill(name, *prices, **options)
print(result)
