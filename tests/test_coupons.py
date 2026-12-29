import pytest

from shop.cart import Cart
from shop.coupons import FixedCoupon, PercentageCoupon


@pytest.mark.parametrize(
    "percent, discounted_total",
    [
        (10, 773.77),
        (0, 859.75),
    ],
    ids=["percent-in-normal-range", "percent-zero-ok"],
)
def test_percent_discount(percent, cart: Cart, discounted_total: float):
    assert PercentageCoupon(percent)(cart) == discounted_total


@pytest.mark.parametrize(
    "percent",
    [-5, 101, 150],
    ids=["negative-percent", "just-above-max", "extreme-above-max"],
)
def test_percent_out_of_range(percent):
    with pytest.raises(ValueError, match="от 0 до 100%"):
        PercentageCoupon(percent)


def test_percent_eq(cart: Cart, coupon_10_per: PercentageCoupon):
    coupon1 = coupon_10_per
    coupon2 = coupon_10_per
    coupon3 = PercentageCoupon(25)
    assert coupon1 == coupon2
    assert coupon1 != coupon3
    assert coupon_10_per != cart


def test_percent_repr(coupon_10_per: PercentageCoupon):
    assert repr(coupon_10_per) == "PercentageCoupon(10%)"


@pytest.mark.parametrize(
    "discount_amount, discounted_total",
    [
        (50, 809.75),
        (10_000, 0.0),
    ],
    ids=["amount-in-normal-range", "over-discount-ok"],
)
def test_fixed_discount(discount_amount, cart: Cart, discounted_total: float):
    result = FixedCoupon(discount_amount)(cart)
    assert result == discounted_total
    assert isinstance(result, float)


def test_fixed_validation():
    with pytest.raises(ValueError, match="должна быть больше 0"):
        FixedCoupon(-100)


def test_fixed_repr():
    assert repr(FixedCoupon(50)) == "FixedCoupon(50₽)"
