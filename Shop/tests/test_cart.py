from Shop.cart import Cart
from Shop.product import Product

cart = Cart()
item1 = Product('Apple', 100, 3)
item2 = Product('Orange', 200, 2)
item3 = Product('Juice', 50, 1)

assert cart.items == []
assert cart.is_empty() == "Корзина пуста"