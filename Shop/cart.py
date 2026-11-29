from product import Product

class Cart:
    def __init__(self):
        self.items = []

    def add_product(self, product):
        if not isinstance(product, Product):
            raise TypeError('Ошибка типа продукта')
        else:
            self.items.append(product)

    def remove_product(self, product):
        if not isinstance(product, Product):
            raise TypeError('Ошибка типа продукта')
        if product not in self.items:
            return f'Товара нет в корзине'
        else:
            self.items.remove(product)

    def get_total(self):
        total = 0
        for item in self.items:
            total += item.price
        if total == 0:
            return f'Добавьте товары в корзину'
        return f'Итоговая сумма: {total:,.2f}'

    def clear(self):
        self.items = []

    def is_empty(self):
        if len(self.items) == 0:
            return f'Корзина пуста'
        else:
            return f'В корзине есть товары'