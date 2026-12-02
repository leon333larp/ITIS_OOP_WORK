from product import Product
from cart import Cart
from price_formatter import PriceFormatter
from discounts import FixedDiscount, PercentageDiscount, PromoCodeDiscount


class Checkout:
    def __init__(self, cart, discount=None):
        if isinstance(cart, Cart):
            self.cart = cart
        else:
            raise TypeError('Некорректный тип корзины')
        if (isinstance(discount, PercentageDiscount) or
                isinstance(discount, FixedDiscount) or isinstance(discount, PromoCodeDiscount)):
            self.discount = discount
        else:
            raise TypeError('Некорректный тип скидки')

    def calculate_total(self):
        total = self.cart.get_total()
        return total
    def calculate_final_total(self):
        total = self.calculate_total()
        if self.discount is not None:
            return self.discount.apply(total)

        return total
    def checkout(self):
        total = self.calculate_total()
        final_total = self.calculate_final_total()
        amount = total - final_total
        price_fr = PriceFormatter()
        print(f'\n{'=' * 10 + 'ORDER' + '=' * 10}')
        print(f'\nТовары:')
        for item in self.cart.items:
            print(f'{item.name} (ID: {item.__product_id__}) — {price_fr.format_price(item.price)}')
        print('-' * 25)
        print(f'Исходная стоимость: {price_fr.format_price(self.cart.get_total())}')
        print(f'Скидка: {price_fr.format_price(amount)}')
        print(f'Итоговая сумма: {price_fr.format_price(final_total)}')
        print('=' * 25)