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
        self._warehouse = WarehouseService()
        self._payment = PaymentService()
        self._shipping = ShippingService()

    def place_order(self, order_id: str, amount: float) -> None:
        # TODO: 1. Bestand im Lager reservieren
        # TODO: 2. Zahlung verarbeiten
        # TODO: 3. Versand beauftragen
        pass


if __name__ == "__main__":
    shop = OrderProcessingFacade()
    shop.place_order("ORD-001", 149.99)
