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
        # TODO: gesammelte Werte vorbelegen
        raise NotImplementedError("TODO")

    def name(self, name: str) -> "PersonBuilder":
        # TODO: name übernehmen, Aufruf verkettbar
        raise NotImplementedError("TODO")

    def phone(self, phone: str) -> "PersonBuilder":
        # TODO: phone übernehmen, Aufruf verkettbar
        raise NotImplementedError("TODO")

    def email(self, email: str) -> "PersonBuilder":
        # TODO: email übernehmen, Aufruf verkettbar
        raise NotImplementedError("TODO")

    def build(self) -> Person:
        # TODO: Person aus den gesammelten Werten erzeugen
        raise NotImplementedError("TODO")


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
