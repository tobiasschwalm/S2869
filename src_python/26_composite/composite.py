"""Übung: Composite."""

from abc import ABC, abstractmethod


class FileSystemComponent(ABC):

    @abstractmethod
    def get_size(self) -> int: ...

    @abstractmethod
    def print(self, prefix: str) -> None: ...


class File(FileSystemComponent):

    def __init__(self, name: str, size: int) -> None:
        self._name = name
        self._size = size

    def get_size(self) -> int:
        return self._size

    def print(self, prefix: str) -> None:
        print(f"{prefix}{self._name} ({self._size} KB)")


class Directory(FileSystemComponent):

    def __init__(self, name: str) -> None:
        self._name = name
        self._children: list[FileSystemComponent] = []

    def add(self, component: FileSystemComponent) -> None:
        self._children.append(component)

    def remove(self, component: FileSystemComponent) -> None:
        self._children.remove(component)

    def get_size(self) -> int:
        # TODO: Summieren Sie die Größe aller Kinder
        #       Tipp: sum(child.get_size() for child in self._children)
        return 0

    def print(self, prefix: str) -> None:
        # TODO: Geben Sie f"{prefix}[{self._name}]" aus,
        #       dann rufen Sie für jedes Kind print(prefix + "  ") auf
        pass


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

    root.print("")
    print(f"Gesamtgröße: {root.get_size()} KB")
