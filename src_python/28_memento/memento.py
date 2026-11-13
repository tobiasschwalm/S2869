"""Übung: Memento."""


class TextMemento:

    def __init__(self, content: str) -> None:
        self._content = content

    def get_content(self) -> str:
        return self._content


class TextEditor:

    def __init__(self) -> None:
        self._text = ""

    def set_text(self, text: str) -> None:
        self._text = text

    def get_text(self) -> str:
        return self._text

    def create_memento(self) -> TextMemento:
        # TODO: Schnappschuss des Zustands erzeugen
        raise NotImplementedError("TODO")

    def restore_memento(self, memento: TextMemento) -> None:
        # TODO: Zustand aus dem Schnappschuss übernehmen
        raise NotImplementedError("TODO")


class History:

    def __init__(self, editor: TextEditor) -> None:
        # TODO: Editor und gesicherte Zustände halten
        raise NotImplementedError("TODO")

    def save(self) -> None:
        # TODO: aktuellen Zustand des Editors sichern
        raise NotImplementedError("TODO")

    def undo(self) -> None:
        # TODO: zuletzt gesicherten Zustand wiederherstellen
        raise NotImplementedError("TODO")


if __name__ == "__main__":
    editor = TextEditor()
    history = History(editor)

    editor.set_text("Erster Entwurf")
    history.save()

    editor.set_text("Zweiter Entwurf")
    history.save()

    editor.set_text("Dritter Entwurf")
    print(f"Aktuell:    {editor.get_text()}")  # Dritter Entwurf

    history.undo()
    print(f"Nach Undo:  {editor.get_text()}")  # Zweiter Entwurf

    history.undo()
    print(f"Nach Undo:  {editor.get_text()}")  # Erster Entwurf
