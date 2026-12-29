from shop.coupons import FixedCoupon
from shop.receipt import Receipt


def test_receipt_len(cart):
    assert len(Receipt(cart)) == 3


def test_receipt_full(cart, coupon_10_per):
    receipt = str(Receipt(cart, coupon_10_per))
    product_names = [product.name for product in cart]
    assert "Итого" in receipt
    assert "Скидка" in receipt
    assert "К оплате" in receipt
    assert all(name in receipt for name in product_names)


def test_receipt_no_coupon(cart):
    receipt = str(Receipt(cart))
    assert "Итого" in receipt
    assert "К оплате" not in receipt


def test_receipt_amounts(cart, coupon_10_per):
    receipt = str(Receipt(cart, coupon_10_per))
    assert "859.75" in receipt
    assert "773.77" in receipt


def test_receipt_with_fix_coupon(cart):
    coupon_50_fix = FixedCoupon(50)
    receipt = str(Receipt(cart, coupon_50_fix))
    assert "К оплате" in receipt
    assert "809.75" in receipt
