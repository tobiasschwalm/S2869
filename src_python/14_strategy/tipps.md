# Tipps: Strategy (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Ausgangslage

`Order` kennt nur die Schnittstelle `DiscountStrategy`, nicht die konkreten Implementierungen.

## strategy.py, Klasse Order

Vorschlag für Konstruktor und Setter:

```python
def __init__(self) -> None:
    self._discount_strategy: DiscountStrategy | None = None

def set_discount_strategy(self, strategy: DiscountStrategy) -> None:
    self._discount_strategy = strategy
```

`get_total()`: An `self._discount_strategy.apply(value)` delegieren.

## Klasse PercentageDiscount

Vorschlag für den Konstruktor:

```python
def __init__(self, percentage: float) -> None:
    self._percentage = percentage
```

`apply()`: Den Preis nach prozentualem Rabatt berechnen. Formel: `value * (1.0 - self._percentage / 100)`

## Klasse NoDiscount

`apply()`: Den Wert unverändert zurückgeben.
