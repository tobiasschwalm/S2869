"""Übung: Builder (Fluent Interface)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Person:
    name: str | None
    phone: str | None
    email: str | None

    def __repr__(self) -> str:
        return f"Person{{name='{self.name}', phone='{self.phone}', email='{self.email}'}}"


class PersonBuilder:

    def __init__(self) -> None:
        self._name: str | None = None
        self._phone: str | None = None
        self._email: str | None = None

    def name(self, name: str) -> "PersonBuilder":
        # TODO: Setzen Sie self._name und geben Sie self zurück (fluent API)
        return self

    def phone(self, phone: str) -> "PersonBuilder":
        # TODO: Setzen Sie self._phone und geben Sie self zurück (fluent API)
        return self

    def email(self, email: str) -> "PersonBuilder":
        # TODO: Setzen Sie self._email und geben Sie self zurück (fluent API)
        return self

    def build(self) -> Person:
        # TODO: Erzeugen Sie ein neues Person-Objekt mit den gesammelten Werten
        return None


if __name__ == "__main__":
    p1 = (PersonBuilder()
          .name("John")
          .phone("+49111222333")
          .build())

    p2 = (PersonBuilder()
          .name("Alice")
          .email("alice@example.com")
          .build())

    p3 = (PersonBuilder()
          .name("Bob")
          .phone("+49444555666")
          .email("bob@example.com")
          .build())

    print(p1)
    print(p2)
    print(p3)
