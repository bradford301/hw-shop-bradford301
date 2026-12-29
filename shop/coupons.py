from shop.cart import Cart


class PercentageCoupon:
    def __init__(self, percent: float):
        if not 0 <= percent <= 100:
            raise ValueError("Скидка должна быть от 0 до 100%")
        self.percent = percent

    def __call__(self, cart: Cart) -> float:
        discount = cart.total * (1 - self.percent / 100)
        return round(discount, 2)

    def __eq__(self, other: "PercentageCoupon") -> bool:
        if not isinstance(other, PercentageCoupon):
            return NotImplemented
        return self.percent == other.percent

    def __repr__(self) -> str:
        return f"PercentageCoupon({self.percent}%)"


class FixedCoupon:
    def __init__(self, amount: float):
        if amount < 0:
            raise ValueError("Сумма скидки должна быть больше 0")
        self.amount = amount

    def __call__(self, cart: Cart) -> float:
        to_be_paid = max(0.0, cart.total - self.amount)
        return round(to_be_paid, 2)

    def __eq__(self, other: "FixedCoupon") -> bool:
        if not isinstance(other, FixedCoupon):
            return NotImplemented
        return self.amount == other.amount

    def __repr__(self) -> str:
        return f"FixedCoupon({self.amount}₽)"
