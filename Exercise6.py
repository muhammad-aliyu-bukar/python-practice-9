class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, grades):
        super().__init__(name, age)
        self.grades = grades

    def info(self):
        avg = sum(self.grades)/len(self.grades)
        return f"{self.name}, {self.age} years old, Average grade: {avg:.1f}"

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def info(self):
        return f"{self.name}, {self.age} years old, teaches {self.subject}"

members = [Student("Ali", 20, [80,90,70]), Teacher("Sara", 40, "Math")]
for m in members:
    print(m.info())