# Tipps: Observer (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Ausgangslage

Die Dienste (Lager, E-Mail-Service, Buchhaltung) kennen `Order` nicht und implementieren nur die Schnittstelle `Observer`. `Order` kennt umgekehrt nur diese Schnittstelle.

## observer.py, Klasse Order

Vorschlag für die Liste der Beobachter im Konstruktor:

```python
def __init__(self) -> None:
    self._observers: list[Observer] = []
    self._status: OrderStatus | None = None
```

Vorschlag für die Aufteilung: `set_status()` ruft eine Hilfsmethode auf:

```python
def _notify_observers(self) -> None:
    # Alle Observer benachrichtigen (update() aufrufen)
    pass

def set_status(self, status: OrderStatus) -> None:
    self._status = status
    self._notify_observers()
```

1. `attach()`: Observer zur Liste hinzufügen.
2. `detach()`: Observer aus der Liste entfernen.
3. `_notify_observers()`: Alle Observer benachrichtigen, also für jeden `update()` aufrufen.
