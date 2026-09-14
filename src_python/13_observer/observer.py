"""Übung: Observer."""

from abc import ABC, abstractmethod
from enum import Enum


class OrderStatus(Enum):
    BEZAHLT = "BEZAHLT"
    VERSANDT = "VERSANDT"
    GELIEFERT = "GELIEFERT"

    def __str__(self) -> str:
        return self.value


class Observer(ABC):

    @abstractmethod
    def update(self, status: OrderStatus) -> None: ...


class Order:

    def __init__(self) -> None:
        self._observers: list[Observer] = []
        self._status: OrderStatus | None = None

    def attach(self, observer: Observer) -> None:
        # TODO: Observer zur Liste hinzufügen
        pass

    def detach(self, observer: Observer) -> None:
        # TODO: Observer aus der Liste entfernen
        pass

    def _notify_observers(self) -> None:
        # TODO: Alle Observer benachrichtigen (update() aufrufen)
        pass

    def set_status(self, status: OrderStatus) -> None:
        self._status = status
        self._notify_observers()

    def get_status(self) -> OrderStatus | None:
        return self._status


class WarehouseService(Observer):

    def update(self, status: OrderStatus) -> None:
        print(f"Lager: Bestellstatus geändert zu '{status}' – Bestand prüfen.")


class EmailService(Observer):

    def update(self, status: OrderStatus) -> None:
        print(f"E-Mail: Kundenbenachrichtigung für Status '{status}' versenden.")


class AccountingService(Observer):

    def update(self, status: OrderStatus) -> None:
        print(f"Buchhaltung: Statusänderung '{status}' buchen.")


if __name__ == "__main__":
    order = Order()

    order.attach(WarehouseService())
    order.attach(EmailService())
    order.attach(AccountingService())

    order.set_status(OrderStatus.BEZAHLT)
    order.set_status(OrderStatus.VERSANDT)
