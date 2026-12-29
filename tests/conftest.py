import pytest

from shop import Cart, PercentageCoupon, Product


@pytest.fixture
def cart() -> Cart:
    cart = Cart()
    cart += Product("чай", 149.5, 2)
    cart += Product("сыр", 320.0, 1)
    cart += Product("кофе", 80.25, 3)
    return cart


@pytest.fixture
def coupon_10_per() -> PercentageCoupon:
    coupon_10_per = PercentageCoupon(10)
    return coupon_10_per
