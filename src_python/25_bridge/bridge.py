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
        self.color = color

    @abstractmethod
    def draw(self) -> str: ...


class Circle(Shape):

    def draw(self) -> str:
        # TODO: Geben Sie zurück: f"Kreis in {self.color.fill()}"
        return None


class Square(Shape):

    def draw(self) -> str:
        # TODO: Geben Sie zurück: f"Quadrat in {self.color.fill()}"
        return None


if __name__ == "__main__":
    shapes: list[Shape] = [
        Circle(Red()),
        Circle(Blue()),
        Square(Red()),
        Square(Blue()),
    ]
    for shape in shapes:
        print(shape.draw())
