import io
import unittest
from contextlib import redirect_stdout

from abstract_factory import (
    EmailChannelFactory,
    EmailMessage,
    EmailSender,
    SmsChannelFactory,
    SmsMessage,
    SmsSender,
)


def capture(func) -> str:
    buf = io.StringIO()
    with redirect_stdout(buf):
        func()
    return buf.getvalue()


class AbstractFactoryTest(unittest.TestCase):

    def test_sms_message_formats_content(self):
        msg = SmsMessage()
        self.assertIsNotNone(msg.format("Hallo"), "format() darf nicht None zurückgeben")
        self.assertIn("Hallo", msg.format("Hallo"), f"Inhalt fehlt in: {msg.format('Hallo')}")

    def test_sms_sender_outputs_recipient_and_message(self):
        out = capture(lambda: SmsSender().send("+49123", "Test"))
        self.assertIn("+49123", out, f"Empfänger fehlt in: {out}")
        self.assertIn("Test", out, f"Nachricht fehlt in: {out}")

    def test_sms_factory_returns_correct_types(self):
        factory = SmsChannelFactory()
        self.assertIsInstance(factory.create_message(), SmsMessage)
        self.assertIsInstance(factory.create_sender(), SmsSender)

    def test_email_factory_returns_correct_types(self):
        factory = EmailChannelFactory()
        self.assertIsInstance(factory.create_message(), EmailMessage)
        self.assertIsInstance(factory.create_sender(), EmailSender)


if __name__ == "__main__":
    unittest.main()
