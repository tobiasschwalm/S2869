import io
import unittest
from contextlib import redirect_stdout

from facade import OrderProcessingFacade


def capture(func) -> str:
    buf = io.StringIO()
    with redirect_stdout(buf):
        func()
    return buf.getvalue()


def pos(text: str, needle: str) -> int:
    return text.lower().find(needle.lower())


class FacadeTest(unittest.TestCase):

    def test_warehouse_service_is_called(self):
        out = capture(lambda: OrderProcessingFacade().place_order("ORD-001", 149.99))
        self.assertTrue("lager" in out.lower() or "reserv" in out.lower(),
                        f"WarehouseService nicht aufgerufen. Ausgabe: {out}")

    def test_payment_service_is_called(self):
        out = capture(lambda: OrderProcessingFacade().place_order("ORD-001", 149.99))
        self.assertTrue("149" in out or "zahl" in out.lower(),
                        f"PaymentService nicht aufgerufen. Ausgabe: {out}")

    def test_shipping_service_is_called(self):
        out = capture(lambda: OrderProcessingFacade().place_order("ORD-001", 149.99))
        self.assertTrue("versand" in out.lower() or "lieferung" in out.lower(),
                        f"ShippingService nicht aufgerufen. Ausgabe: {out}")

    def test_services_are_called_in_correct_order(self):
        out = capture(lambda: OrderProcessingFacade().place_order("ORD-001", 149.99))
        w = max(pos(out, "lager"), pos(out, "reserv"))
        p = max(pos(out, "149"), pos(out, "zahl"))
        s = max(pos(out, "versand"), pos(out, "lieferung"))
        self.assertTrue(w >= 0 and p >= 0 and s >= 0 and w < p < s,
                        "Reihenfolge Lager -> Zahlung -> Versand nicht eingehalten")


if __name__ == "__main__":
    unittest.main()
