from shop.cart import Cart
from shop.coupons import PercentageCoupon


class Receipt:
    def __init__(self, cart: Cart, coupon: PercentageCoupon = None):
        self.cart = cart
        self.coupon = coupon

    def __str__(self):
        header = f"{'Товар':<12}{'Кол-во':>6}{'Сумма':>12}\n"
        positions = ""
        for product in self.cart.products:
            positions += (
                f"{product.name:<12}{product.quantity:>6}{product.total:>12.2f}\n"
            )
        separator = f"{'_' * 30}\n"
        amount = f"{'Итого:':<18}{self.cart.total:>12.2f}\n"
        disc_value = ""
        amount_due = ""
        if self.coupon:
            if isinstance(self.coupon, PercentageCoupon):
                label = f"Скидка {self.coupon.percent}%:"
            else:
                label = f"Скидка {self.coupon.amount}₽:"
            to_pay = self.coupon(self.cart)
            disc_value = f"{label:<18}{to_pay - self.cart.total:>12.2f}\n"
            amount_due = f"{'К оплате:':<18}{to_pay:>12.2f}"
        return header + positions + separator + amount + disc_value + amount_due

    def __len__(self) -> int:
        positions = [product for product in self.cart.products]
        return len(positions)
