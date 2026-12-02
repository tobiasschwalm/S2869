# Tipps: Builder (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## builder.py, Klasse QueryBuilder

Vorschlag für den Konstruktor:

```python
def __init__(self, table: str) -> None:
    self._table = table
    self._conditions: list[str] = []
    self._params: list[Any] = []
    self._order: str | None = None
```

1. `where()`: Bedingung und Wert merken, `self` zurückgeben.
2. `order_by()`: Spalte merken, `self` zurückgeben.
3. `build()`: Text in fester Reihenfolge zusammensetzen: `SELECT * FROM`, dann WHERE nur bei Bedingungen (`" AND ".join(...)`), dann ORDER BY nur bei Sortierung.
4. Parameter als `tuple(...)` übergeben, damit spätere Aufrufe die gebaute `Query` nicht ändern.
