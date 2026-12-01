from abc import ABC, abstractmethod


class Discount(ABC):
    @abstractmethod
    def apply(self, price):
        pass


class PercentageDiscount(Discount):
    def __init__(self, percent):
        if not isinstance(percent, (int, float)) or isinstance(percent, bool):
            raise TypeError('Размер скидки должен быть числом')
        if percent < 0 or percent > 100:
            raise ValueError('Скидка должна быть от 0 до 100')
        self.percent = percent

    def apply(self, price):
        return price * (1 - self.percent / 100)


class FixedDiscount(Discount):
    def __init__(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError('Размер скидки должен быть числом')
        if amount < 0:
            raise ValueError('Скидка не может быть отрицательной')
        self.amount = amount

    def apply(self, price):
        return max(0, price - self.amount)


class PromoCodeDiscount(Discount):
    def __init__(self, code, percent):
        if not isinstance(percent, (int, float)) or isinstance(percent, bool):
            raise TypeError('Размер скидки должен быть числом')
        if percent < 0 or percent > 100:
            raise ValueError('Скидка должна быть от 0 до 100')

        self.code = code.strip().upper()
        self.percent = percent

    def apply(self, price):
        if self.code == 'STUDENT':
            return price * (1 - self.percent / 100)
        return price
