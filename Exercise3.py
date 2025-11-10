class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def total_pay(self):
        return self.salary + self.bonus

class Developer(Employee):
    def __init__(self, name, salary, overtime_hours, overtime_rate):
        super().__init__(name, salary)
        self.overtime_hours = overtime_hours
        self.overtime_rate = overtime_rate

    def total_pay(self):
        return self.salary + (self.overtime_hours * self.overtime_rate)


staff = [Manager("Alice", 5000, 1000),
        Developer("Bob", 4000, 10, 50)]
for e in staff:
    print(e.name, e.total_pay())