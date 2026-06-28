from product import Product


class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, name):
        self.products = [p for p in self.products if p.name != name]

    def display_products(self):
        print("Available products:")
        for product in self.products:
            product.display_info()

    def total_inventory_value(self):
        total = sum(p.price * p.quantity for p in self.products)
        print(f"Total inventory value: {total}")
        return total
