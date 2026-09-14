import unittest

from factory_method import (
    EmailNotification,
    EmailNotificationSender,
    SmsNotification,
    SmsNotificationSender,
)


class FactoryMethodTest(unittest.TestCase):

    def test_email_sender_creates_email_notification(self):
        sender = EmailNotificationSender()
        n = sender._create_notification()
        self.assertIsNotNone(n, "_create_notification() darf nicht None zurückgeben")
        self.assertIsInstance(n, EmailNotification)

    def test_sms_sender_creates_sms_notification(self):
        sender = SmsNotificationSender()
        n = sender._create_notification()
        self.assertIsNotNone(n, "_create_notification() darf nicht None zurückgeben")
        self.assertIsInstance(n, SmsNotification)

    def test_senders_return_distinct_types(self):
        self.assertNotIsInstance(EmailNotificationSender()._create_notification(), SmsNotification)
        self.assertNotIsInstance(SmsNotificationSender()._create_notification(), EmailNotification)

    def test_notify_customer_runs_without_exception(self):
        EmailNotificationSender().notify_customer("test@test.de", "Hallo")
        SmsNotificationSender().notify_customer("+491234", "Hallo")


if __name__ == "__main__":
    unittest.main()
