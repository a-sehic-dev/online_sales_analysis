from product import Product
from product_manager import ProductManager
from cart import Cart
import random

manager = ProductManager()

manager.add_product(Product("Laptop", 1200, 5))
manager.add_product(Product("Phone", 800, 10))
manager.add_product(Product("Headphones", 150, 20))

manager.display_products()
manager.total_inventory_value()

cart = Cart()
for product in random.sample(manager.products, 3):
    cart.add_to_cart(product)

cart.display_cart()
