"""Übung: Singleton."""


class Counter:

    # TODO: Sicherstellen, dass es genau eine Instanz von Counter gibt

    def __init__(self) -> None:
        # TODO: weitere direkte Instanziierung mit RuntimeError abweisen
        raise NotImplementedError("TODO")
        self._value = 0

    @classmethod
    def get_instance(cls) -> "Counter":
        # TODO: die einzige Instanz liefern
        raise NotImplementedError("TODO")

    def increment(self) -> None:
        self._value += 1

    def get_value(self) -> int:
        return self._value


if __name__ == "__main__":
    c1 = Counter.get_instance()
    c2 = Counter.get_instance()

    c1.increment()
    c1.increment()
    c2.increment()

    print(f"Wert:          {c1.get_value()}")  # Erwartet: 3
    print(f"Selbe Instanz: {c1 is c2}")        # Erwartet: True
