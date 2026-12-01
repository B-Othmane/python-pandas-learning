import math

class Animal():
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

class Predator(Animal):
    def hunt(self):
        print(f"{self.name} is hunting")

class Prey(Animal):
    def flee(self):
            print(f"{self.name} is fleeing")

class Lion(Predator):
    pass

class Dear(Prey):
    pass

class Fish(Predator, Prey):
    pass

lion1 = Lion("King")
dear1 = Dear("Jack")
fish1 = Fish("Nemo")

fish1.eat()


#________________________________________________
class Shape():
    pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        super().__init__()

    def area(self):
        return math.pi * self.radius * self.radius

class Triangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
        super().__init__()

    def area(self):
        return self.width * self.height * 0.5

class Pizza(Circle):
    def __init__(self, topping, radius):
        self.topping = topping
        super().__init__(radius)

shapes = [Circle(3), Triangle(3, 5), Pizza("tuna", 3)]

for shape in shapes:
    print(f"{shape.area(): .2f} cm^2")
