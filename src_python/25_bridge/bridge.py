"""Übung: Bridge."""

from abc import ABC, abstractmethod


class Color(ABC):

    @abstractmethod
    def fill(self) -> str: ...


class Red(Color):

    def fill(self) -> str:
        return "rot"


class Blue(Color):

    def fill(self) -> str:
        return "blau"


class Shape(ABC):

    def __init__(self, color: Color) -> None:
        # TODO: Verbindung zur Farbe halten
        raise NotImplementedError("TODO")

    @abstractmethod
    def draw(self) -> str: ...


class Circle(Shape):

    def draw(self) -> str:
        # TODO: Form mit ihrer Farbe beschreiben
        raise NotImplementedError("TODO")


class Square(Shape):

    def draw(self) -> str:
        # TODO: Form mit ihrer Farbe beschreiben
        raise NotImplementedError("TODO")


if __name__ == "__main__":
    shapes: list[Shape] = [
        Circle(Red()),
        Circle(Blue()),
        Square(Red()),
        Square(Blue()),
    ]
    for shape in shapes:
        print(shape.draw())
