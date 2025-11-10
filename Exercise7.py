class Vehicle:
    def __init__(self, make, year):
        self.make = make
        self.year = year

class Car(Vehicle):
    def __init__(self, make, year, doors):
        super().__init__(make, year)
        self.doors = doors

    def describe(self):
        return f"Car: {self.make}, {self.year}, {self.doors} doors"

class Truck(Vehicle):
    def __init__(self, make, year, capacity):
        super().__init__(make, year)
        self.capacity = capacity

    def describe(self):
        return f"Truck: {self.make}, {self.year}, capacity {self.capacity}kg"

fleet = [Car("Toyota", 2020, 4), Truck("Ford", 2018, 2000)]
for v in fleet:
     print(v.describe())