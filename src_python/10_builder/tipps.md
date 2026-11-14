# Tipps: Builder (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## builder.py, Klasse PersonBuilder

Vorschlag für den Konstruktor:

```python
def __init__(self) -> None:
    self._name: str | None = None
    self._phone: str | None = None
    self._email: str | None = None
```

Alle Felder sind optional.

1. `name()`: `self._name` setzen und `self` zurückgeben (fluent API).
2. `phone()`: `self._phone` setzen und `self` zurückgeben (fluent API).
3. `email()`: `self._email` setzen und `self` zurückgeben (fluent API).
4. `build()`: Ein neues `Person`-Objekt mit den gesammelten Werten erzeugen.
