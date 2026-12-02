from product import Product
from cart import Cart
from price_formatter import PriceFormatter
from discounts import FixedDiscount, PercentageDiscount, PromoCodeDiscount
from checkout import Checkout



apple = Product('Яблоко', 100, 2)
juice = Product('Сок', 100, 3)
cheese = Product('Сыр', 250, 4)
lavash = Product('Лаваш', 80, 5)
ham = Product('Ветчина', 180, 6)


cart = Cart()

cart.add_product(apple)
cart.add_product(juice)
cart.add_product(cheese)
cart.add_product(lavash)
cart.add_product(ham)

price_fr = PriceFormatter()
print('========== PRICE FORMATTER ==========')
print(price_fr.format_price(1500))
print(price_fr.format_price(250.5))

print('\n========== PRODUCTS ==========')
for item in cart.items:
    print(item)

print('\n========== CART ==========')
print(f'Общая стоимость: {price_fr.format_price(cart.get_total())}')
print(f'Корзина пуста: {cart.is_empty()}')

cart.remove_product(juice)
print('\nПосле удаления juice:')
print(f'Общая стоимость: {price_fr.format_price(cart.get_total())}')

cart.add_product(juice)

discount1 = FixedDiscount(30)
discount2 = PercentageDiscount(15)
discount3 = PromoCodeDiscount('STUDENT', 20)

print('\n========== FIXED DISCOUNT ==========')
checkout1 = Checkout(cart, discount1)
checkout1.checkout()

print('\n========== PERCENTAGE DISCOUNT ==========')
checkout2 = Checkout(cart, discount2)
checkout2.checkout()

checkout3 = Checkout(cart, discount3)
checkout3.checkout()

print(cart.is_empty())
cart.clear()
print('\n========== CLEAR CART ==========')
print(cart.is_empty())
