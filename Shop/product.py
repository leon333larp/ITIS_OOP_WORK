class Product:
    def __init__(self, name, price, product_id):
        if isinstance(name, str) == False or name.strip() == '':
            raise TypeError('Недопустимое значение для названия продукта')
        if isinstance(price, str) == True or str(price).strip() == '' or price < 0:
            raise TypeError('Недопустимое значение цены')
        else:
            self.name = name
            self.price = price
            self.__product_id__ = product_id
    def __str__(self):
        return f'Наименование - {self.name}\nЦена - {self.price}\nАйди - {self.__product_id__}'