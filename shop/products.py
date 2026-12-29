from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price: float
    quantity: int = 1

    def __post_init__(self):
        if self.price < 0:
            raise ValueError(f"Цена не может быть меньше 0: {self.name} {self.price}")
        if self.quantity < 0:
            raise ValueError(
                f"Количество не может быть меньше 0: {self.name} {self.quantity}"
            )

    @property
    def total(self) -> float:
        return self.price * self.quantity
