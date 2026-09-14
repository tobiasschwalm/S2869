import io
import unittest
from contextlib import redirect_stdout

from adapter import PaymentAdapter, PaymentProvider, PaymentRequest


def capture(func) -> str:
    buf = io.StringIO()
    with redirect_stdout(buf):
        func()
    return buf.getvalue()


class AdapterTest(unittest.TestCase):

    def test_output_contains_order_id(self):
        out = capture(lambda: PaymentAdapter().pay(PaymentRequest(99.90, "ORD-042")))
        self.assertIn("ORD-042", out, f"Bestellnummer fehlt in: {out}")

    def test_output_contains_amount(self):
        out = capture(lambda: PaymentAdapter().pay(PaymentRequest(99.90, "ORD-042")))
        self.assertIn("99", out, f"Betrag fehlt in: {out}")

    def test_different_calls_pass_correct_values(self):
        out = capture(lambda: PaymentAdapter().pay(PaymentRequest(249.0, "ORD-007")))
        self.assertIn("ORD-007", out, f"Bestellnummer ORD-007 fehlt in: {out}")
        self.assertIn("249", out, f"Betrag 249 fehlt in: {out}")

    def test_implements_payment_provider(self):
        self.assertIsInstance(PaymentAdapter(), PaymentProvider)


if __name__ == "__main__":
    unittest.main()
