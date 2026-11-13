"""Übung: Facade."""


class WarehouseService:

    def reserve_stock(self, order_id: str) -> None:
        print(f"Lager: Bestand für Bestellung {order_id} reserviert.")


class PaymentService:

    def process_payment(self, order_id: str, amount: float) -> None:
        print(f"Zahlung: {amount} EUR für Bestellung {order_id} verarbeitet.")


class ShippingService:

    def arrange_shipment(self, order_id: str) -> None:
        print(f"Versand: Lieferung für Bestellung {order_id} beauftragt.")


class OrderProcessingFacade:

    def __init__(self) -> None:
        # TODO: Zugriff auf die Subsysteme Lager, Zahlung und Versand
        raise NotImplementedError("TODO")

    def place_order(self, order_id: str, amount: float) -> None:
        # TODO: Bestellung über die Subsysteme abwickeln
        raise NotImplementedError("TODO")


if __name__ == "__main__":
    shop = OrderProcessingFacade()
    shop.place_order("ORD-001", 149.99)
