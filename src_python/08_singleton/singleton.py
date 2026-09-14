"""Übung: Singleton."""


class Counter:

    # TODO: Deklarieren Sie eine Klassenvariable _instance (Startwert None)
    _instance = None

    def __init__(self) -> None:
        # TODO: Werfen Sie RuntimeError("Singleton: get_instance() verwenden"),
        #       falls bereits eine Instanz existiert
        #       (Pythons Ersatz für einen privaten Konstruktor)
        self._value = 0
        if Counter._instance is not None:
            raise RuntimeError("Singleton: get_instance() verwenden")

    # TODO: Implementieren Sie get_instance() mit Lazy Initialization
    #       Falls _instance None ist -> neue Instanz erzeugen und speichern
    #       Anschließend _instance zurückgeben
    @classmethod
    def get_instance(cls) -> "Counter":
        if Counter._instance is None:
            Counter._instance = Counter()
        return Counter._instance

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
