class Item:
    def __init__(self, title, year):
        self.title = title
        self.year = year

class Book(Item):
    def __init__(self, title, author, year):
        super().__init__(title, year)
        self.author = author

    def details(self):
        return f"Book: {self.title} by {self.author} ({self.year})"

class Magazine(Item):
    def __init__(self, title, year, issue):
        super().__init__(title, year)
        self.issue = issue

    def details(self):
        return f"Magazine: {self.title}, Issue {self.issue} ({self.year})"

class DVD(Item):
    def __init__(self, title, year, duration):
        super().__init__(title, year)
        self.duration = duration

    def details(self):
        return f"DVD: {self.title}, {self.duration} mins ({self.year})"

collection = [Book("1984","Orwell",1949), Magazine("NatGeo",2021,5), DVD("Inception",2010,148)]
for item in collection:
     print(item.details())