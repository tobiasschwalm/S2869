# Tipps: Composite (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst die Klassen `FileSystemComponent` und `File` lesen. `File` ist das Blatt, `Directory` der Knoten. Ein Verzeichnis kann Dateien und weitere Verzeichnisse enthalten.

## composite.py, Klasse Directory

Vorschlag für Konstruktor, `add()` und `remove()`:

```python
def __init__(self, name: str) -> None:
    self._name = name
    self._children: list[FileSystemComponent] = []

def add(self, component: FileSystemComponent) -> None:
    self._children.append(component)

def remove(self, component: FileSystemComponent) -> None:
    self._children.remove(component)
```

1. `get_size()`: Die Größe aller Kinder summieren. Tipp: `sum(child.get_size() for child in self._children)`
2. `print(prefix)`: `f"{prefix}[{self._name}]"` ausgeben. Dann für jedes Kind `print(prefix + "  ")` aufrufen.
