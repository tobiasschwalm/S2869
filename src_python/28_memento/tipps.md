# Tipps: Memento (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst die Klasse `TextMemento` lesen. `TextEditor` hält den aktuellen Text, `TextMemento` speichert einen Schnappschuss, `History` verwaltet den Undo-Stack.

## memento.py, Klasse TextEditor

1. `create_memento()`: Einen neuen `TextMemento` mit dem aktuellen Text erzeugen.
2. `restore_memento()`: Den Text aus `memento.get_content()` wiederherstellen.

## Klasse History

Vorschlag für den Konstruktor:

```python
def __init__(self, editor: TextEditor) -> None:
    self._editor = editor
    self._stack: list[TextMemento] = []
```

1. `save()`: Den aktuellen Zustand des Editors auf dem Stack speichern.
2. `undo()`: Falls der Stack nicht leer ist, den letzten Zustand wiederherstellen.
