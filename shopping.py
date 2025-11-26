class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name, price, qty=1):
        self.items.append([name, price, qty])

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item[1] * item[2]
        return total

    def show_cart(self):
        for item in self.items:
            print(item)


cart = ShoppingCart()
cart.add_item("Apple", 1.5, 3)
cart.add_item("Banana", 0.5, 6)

print(cart.calculate_total())
cart.show_cart()
