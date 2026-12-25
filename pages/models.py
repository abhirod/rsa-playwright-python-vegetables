from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class CartItem:
    name: str
    qty: int
    price: int
    total: int
