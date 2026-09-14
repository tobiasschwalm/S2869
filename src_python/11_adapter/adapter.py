"""Übung: Adapter."""

from abc import ABC, abstractmethod


class PaymentRequest:

    def __init__(self, amount: float, order_id: str) -> None:
        self.amount = amount
        self.order_id = order_id


class PaymentProvider(ABC):

    @abstractmethod
    def pay(self, request: PaymentRequest) -> None: ...


class LegacyPaymentGateway:

    def process_payment(self, amount: float, reference: str) -> None:
        print(f"Legacy-System: Zahlung {amount} EUR mit Referenz {reference} ausgeführt.")


class PaymentAdapter(PaymentProvider):

    def __init__(self) -> None:
        self._legacy = LegacyPaymentGateway()

    def pay(self, request: PaymentRequest) -> None:
        # TODO: Werte aus dem PaymentRequest entnehmen und
        #       die Methode des Legacy-Systems aufrufen
        pass


if __name__ == "__main__":
    provider: PaymentProvider = PaymentAdapter()
    provider.pay(PaymentRequest(99.90, "ORD-042"))
