"""Übung: Factory Method."""

from abc import ABC, abstractmethod
from typing import final


class Notification(ABC):

    @abstractmethod
    def send(self, recipient: str, message: str) -> None: ...


class EmailNotification(Notification):

    def send(self, recipient: str, message: str) -> None:
        print(f"E-Mail an {recipient}: {message}")


class SmsNotification(Notification):

    def send(self, recipient: str, message: str) -> None:
        print(f"SMS an {recipient}: {message}")


class NotificationSender(ABC):

    @final
    def notify_customer(self, recipient: str, message: str) -> None:
        notification = self._create_notification()
        notification.send(recipient, message)

    @abstractmethod
    def _create_notification(self) -> Notification: ...


class EmailNotificationSender(NotificationSender):

    def _create_notification(self) -> Notification:
        # TODO: Geben Sie eine neue EmailNotification zurück
        return None


class SmsNotificationSender(NotificationSender):

    def _create_notification(self) -> Notification:
        # TODO: Geben Sie eine neue SmsNotification zurück
        return None


if __name__ == "__main__":
    email_sender = EmailNotificationSender()
    email_sender.notify_customer("kunde@beispiel.de", "Ihre Bestellung wurde versandt.")

    sms_sender = SmsNotificationSender()
    sms_sender.notify_customer("+49123456789", "Ihre Bestellung wurde versandt.")
