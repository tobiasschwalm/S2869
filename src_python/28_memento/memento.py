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
        # TODO: Erzeugen Sie einen neuen TextMemento mit dem aktuellen Text
        return None

    def restore_memento(self, memento: TextMemento) -> None:
        # TODO: Stellen Sie den Text aus memento.get_content() wieder her
        pass


class History:

    def __init__(self, editor: TextEditor) -> None:
        self._editor = editor
        self._stack: list[TextMemento] = []

    def save(self) -> None:
        # TODO: Speichern Sie den aktuellen Zustand des Editors auf dem Stack
        pass

    def undo(self) -> None:
        # TODO: Falls der Stack nicht leer ist, stellen Sie den letzten Zustand wieder her
        pass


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
