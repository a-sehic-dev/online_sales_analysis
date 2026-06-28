from product import Product
from product_manager import ProductManager
from cart import Cart
import random

manager = ProductManager()

manager.add_product(Product("Gaming Laptop", 1500, 3))
manager.add_product(Product("Smartphone", 900, 8))
manager.add_product(Product("Wireless Headphones", 200, 15))

cart = Cart()
for product in random.sample(manager.products, 3):
    cart.add_to_cart(product)

cart.display_cart()
