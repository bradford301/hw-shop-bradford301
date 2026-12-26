from shop.cart import Cart
from shop.products import Product

class PercentageCoupon:
  def __init__(self, percent: float):
    if not 0 <= percent <= 100:
      raise ValueError(f"Скидка должна быть от 0 до 100%")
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
      raise ValueError(f"Сумма скидки должна быть больше 0")
    self.amount = amount
  def __call__(self, cart: Cart) -> float:
    to_be_paid = max(0, cart.total - self.amount)
    return round(to_be_paid, 2)
  def __eq__(self, other: "FixedCoupon") -> bool:
    if not isinstance(other, FixedCoupon):
      return NotImplemented
    return self.amount == other.amount
  def __repr__(self)->str:
    return f"FixedCoupon({self.amount}₽)"

# if __name__ == "__main__":
#     c10 = PercentageCoupon(10)
#     cart = Cart()
#     cart += Product("чай", 149.5, 2)
#     cart += Product("сыр", 320.0, 1)
#     cart += Product("кофе", 80.25, 3)
#
#     discounted_total = c10(cart)
#     print(discounted_total)

