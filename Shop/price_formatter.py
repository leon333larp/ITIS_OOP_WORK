from product import Product

class PriceFormatter:
    def format_price(self, price):
        return f'{f'{price:,.2f}'.replace(',', ' ').replace('.', ',')}\u20BD'
