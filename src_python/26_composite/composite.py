"""Übung: Composite."""

from abc import ABC, abstractmethod


class FileSystemComponent(ABC):

    @abstractmethod
    def get_size(self) -> int: ...

    @abstractmethod
    def lines(self) -> list[str]:
        """Zeilen der Baumansicht, die erste Zeile ist das Element selbst."""

    def print(self) -> None:
        for line in self.lines():
            print(line)


class File(FileSystemComponent):

    def __init__(self, name: str, size: int) -> None:
        self._name = name
        self._size = size

    def get_size(self) -> int:
        return self._size

    def lines(self) -> list[str]:
        return [f"{self._name} ({self._size} KB)"]


def _indent(lines: list[str]) -> list[str]:
    """Vorgegeben: rückt jede Zeile um zwei Leerzeichen ein."""
    return ["  " + line for line in lines]


class Directory(FileSystemComponent):

    def __init__(self, name: str) -> None:
        # TODO: Name und enthaltene Elemente halten
        raise NotImplementedError("TODO")

    def add(self, component: FileSystemComponent) -> None:
        # TODO: Element aufnehmen
        raise NotImplementedError("TODO")

    def remove(self, component: FileSystemComponent) -> None:
        # TODO: Element entfernen
        raise NotImplementedError("TODO")

    def get_size(self) -> int:
        # TODO: Gesamtgröße des Verzeichnisses
        raise NotImplementedError("TODO")

    def lines(self) -> list[str]:
        # TODO: eigene Zeile, darunter die eingerückten Zeilen aller Kinder
        raise NotImplementedError("TODO")


if __name__ == "__main__":
    readme = File("readme.txt", 10)
    photo = File("photo.jpg", 500)
    notes = File("notes.txt", 20)

    docs = Directory("Dokumente")
    docs.add(readme)
    docs.add(notes)

    root = Directory("root")
    root.add(docs)
    root.add(photo)

    root.print()
    print(f"Gesamtgröße: {root.get_size()} KB")
