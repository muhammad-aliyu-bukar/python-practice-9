class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def final_price(self):
        return self.price

class Food(Product):
    def final_price(self):
        return self.price * 0.9

class Clothing(Product):
    def final_price(self):
        if self.price > 100:
            return self.price * 0.8
        return self.price

class Electronics(Product):
    def final_price(self):
        return self.price * 0.95

items = [Food("Apple", 50), Clothing("Shirt", 120), Electronics("Phone", 500)]
for i in items:
    print(i.name, i.final_price())