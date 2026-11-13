"""Übung: Abstract Factory."""

from abc import ABC, abstractmethod


class Message(ABC):

    @abstractmethod
    def format(self, content: str) -> str: ...


class Sender(ABC):

    @abstractmethod
    def send(self, to: str, message: str) -> None: ...


class ChannelFactory(ABC):

    @abstractmethod
    def create_message(self) -> Message: ...

    @abstractmethod
    def create_sender(self) -> Sender: ...


class EmailMessage(Message):

    def format(self, content: str) -> str:
        return f"Betreff: Benachrichtigung\n\n{content}"


class EmailSender(Sender):

    def send(self, to: str, message: str) -> None:
        print(f"E-Mail an {to}:\n{message}")


class EmailChannelFactory(ChannelFactory):

    def create_message(self) -> Message:
        return EmailMessage()

    def create_sender(self) -> Sender:
        return EmailSender()


class SmsMessage(Message):

    def format(self, content: str) -> str:
        # TODO: Inhalt als SMS aufbereiten
        raise NotImplementedError("TODO")


class SmsSender(Sender):

    def send(self, to: str, message: str) -> None:
        # TODO: SMS an den Empfänger auf der Konsole ausgeben
        raise NotImplementedError("TODO")


class SmsChannelFactory(ChannelFactory):

    def create_message(self) -> Message:
        # TODO: Nachricht der SMS-Familie
        raise NotImplementedError("TODO")

    def create_sender(self) -> Sender:
        # TODO: Versand der SMS-Familie
        raise NotImplementedError("TODO")


def send_notification(factory: ChannelFactory, to: str, content: str) -> None:
    message = factory.create_message()
    sender = factory.create_sender()
    sender.send(to, message.format(content))


if __name__ == "__main__":
    send_notification(EmailChannelFactory(), "kunde@beispiel.de", "Ihre Bestellung ist eingetroffen.")
    send_notification(SmsChannelFactory(), "+49123456789", "Ihre Bestellung ist eingetroffen.")
