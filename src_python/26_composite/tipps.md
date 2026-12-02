# Tipps: Composite (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst die Klassen `FileSystemComponent` und `File` lesen. `File` ist das Blatt, `Directory` das Kompositum. Ein Verzeichnis kann Dateien und weitere Verzeichnisse enthalten.

## composite.py, Klasse Directory

Instanzattribute, Konstruktor, `add()` und `remove()` als Vorschlag:

```python
def __init__(self, name: str) -> None:
    self._name = name
    self._children: list[FileSystemComponent] = []

def add(self, component: FileSystemComponent) -> None:
    self._children.append(component)

def remove(self, component: FileSystemComponent) -> None:
    self._children.remove(component)
```

1. Größe (`get_size()`): die Größe aller Kinder summieren. Tipp: `sum(child.get_size() for child in self._children)`
2. Zeilen (`lines()`): zuerst die eigene Zeile `[Name]`, dann die mit `_indent` eingerückten Zeilen jedes Kindes anhängen.
3. Einrückung: Jede Ebene rückt einmal ein, einen Zähler braucht es nicht. `docs` liefert `[Dokumente]`, `  readme.txt (10 KB)` und `  notes.txt (20 KB)`; `root` rückt diese Zeilen noch einmal ein, also steht `readme.txt` dort mit vier Leerzeichen.
