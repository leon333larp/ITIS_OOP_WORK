from Shop.product import Product
import pytest

def test_type_error():
    with pytest.raises(TypeError):
        Product('', 100, 22)
    with pytest.raises(TypeError):
        Product(' ', 100, 22)
    with pytest.raises(TypeError):
        Product('Apple', '100', 22)
    with pytest.raises(TypeError):
        Product('Apple', -100, 22)