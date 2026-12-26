from shop.cart import Cart
from shop.products import Product


def test_cart_starts_empty():
    cart = Cart()
    assert len(cart) == 0
    assert bool(cart) is False


def test_cart_iadd_and_len():
    cart = Cart()
    cart += Product("чай", 149.5, 2)
    cart += Product("кофе", 80.25, 3)
    assert len(cart) == 2


def test_cart_getitem(cart):
    assert cart[0].name == "чай"


def test_cart_contains(cart):
    assert "чай" in cart
    assert "хлеб" not in cart


def test_cart_bool_after_add():
    cart = Cart()
    cart += Product("чай", 149.5, 2)
    assert bool(cart) is True


def test_cart_iter_order(cart):
    product_names = [product.name for product in cart]
    assert product_names == ["чай", "сыр", "кофе"]


def test_cart_total(cart):
    assert cart.total == 859.75


class TestCartContains:
    def test_cart_contains_product(self, cart):
        assert "чай" in cart

    def test_cart_does_not_contains_product(self, cart):
        assert "хлеб" not in cart

    def test_cart_contains_product_with_exact_name(self, cart):
        assert "Чай" not in cart
