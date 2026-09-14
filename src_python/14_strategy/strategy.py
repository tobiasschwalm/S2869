"""Übung: Strategy."""

from abc import ABC, abstractmethod


class DiscountStrategy(ABC):

    @abstractmethod
    def apply(self, value: float) -> float: ...


class NoDiscount(DiscountStrategy):

    def apply(self, value: float) -> float:
        # TODO: Geben Sie den Wert unverändert zurück
        return 0


class PercentageDiscount(DiscountStrategy):

    def __init__(self, percentage: float) -> None:
        self._percentage = percentage

    def apply(self, value: float) -> float:
        # TODO: Berechnen Sie den Preis nach prozentualem Rabatt
        #       Formel: value * (1.0 - self._percentage / 100)
        return 0


class Order:

    def __init__(self) -> None:
        self._discount_strategy: DiscountStrategy | None = None

    def set_discount_strategy(self, strategy: DiscountStrategy) -> None:
        self._discount_strategy = strategy

    def get_total(self, value: float) -> float:
        # TODO: Delegieren Sie an self._discount_strategy.apply(value)
        return 0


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
