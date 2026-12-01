class Car:

    num_car = 0

    def __init__(self, model, year, colour, for_sale):
        self.model = model
        self.year = year
        self.colour = colour
        self.for_sale = for_sale
        Car.num_car += 1

    def drive(self):
        print(f"You are driving the {self.colour} {self.model}")

    def park(self):
        print(f"You parked the {self.model}")


car1 = Car("Ferrari", 1999, "red", False)
car2 = Car("Golf", 2015, "black", True)
car3 = Car("Dacia", 2026, "white", True)
car4 = Car("Bugatti", 2019, "blue", False)


print(f"I have {Car.num_car} cars")
