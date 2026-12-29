class Cart:
    def __init__(self):
        self.products = []

    def __iadd__(self, product):
        self.products.append(product)
        return self

    def __len__(self) -> int:
        return len(self.products)

    def __getitem__(self, i: int):
        return self.products[i]

    def __contains__(self, name: str) -> bool:
        return name in [product.name for product in self.products]

    def __bool__(self) -> bool:
        return len(self.products) > 0

    def __iter__(self):
        current = 0
        last = len(self.products) - 1
        while current <= last:
            yield self.products[current]
            current += 1

    @property
    def total(self) -> float:
        return sum(product.total for product in self.products)
