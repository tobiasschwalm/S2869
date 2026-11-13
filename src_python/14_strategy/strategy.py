"""Übung: Strategy."""

from abc import ABC, abstractmethod


class DiscountStrategy(ABC):

    @abstractmethod
    def apply(self, value: float) -> float: ...


class NoDiscount(DiscountStrategy):

    def apply(self, value: float) -> float:
        # TODO: Strategie ohne Rabatt
        raise NotImplementedError("TODO")


class PercentageDiscount(DiscountStrategy):

    def __init__(self, percentage: float) -> None:
        # TODO: Rabattsatz in Prozent übernehmen
        raise NotImplementedError("TODO")

    def apply(self, value: float) -> float:
        # TODO: Rabatt prozentual vom Preis abziehen
        raise NotImplementedError("TODO")


class Order:

    def __init__(self) -> None:
        # TODO: Rabattstrategie halten
        raise NotImplementedError("TODO")

    def set_discount_strategy(self, strategy: DiscountStrategy) -> None:
        # TODO: Rabattstrategie austauschen
        raise NotImplementedError("TODO")

    def get_total(self, value: float) -> float:
        # TODO: Endpreis mit der aktuellen Rabattstrategie berechnen
        raise NotImplementedError("TODO")


if __name__ == "__main__":
    order = Order()
    original_price = 100.0

    order.set_discount_strategy(PercentageDiscount(20))
    print(f"20% Rabatt: {original_price:.1f} -> {order.get_total(original_price):.1f}")
    # Erwartet: 80.0

    order.set_discount_strategy(NoDiscount())
    print(f"Kein Rabatt: {original_price:.1f} -> {order.get_total(original_price):.1f}")
    # Erwartet: 100.0

    order.set_discount_strategy(PercentageDiscount(15))
    print(f"Sommer-Sale (15%): {original_price:.1f} -> {order.get_total(original_price):.1f}")
    # Erwartet: 85.0
