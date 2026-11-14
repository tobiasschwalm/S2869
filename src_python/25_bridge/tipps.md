# Tipps: Bridge (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst die Klassen `Shape` und `Color` lesen. `Shape` ist die Abstraktion, `Color` die Implementierung. Die Form hält eine Farbe, statt für jede Kombination eine Unterklasse anzulegen.

## bridge.py, Klasse Shape

Vorschlag für den Konstruktor:

```python
def __init__(self, color: Color) -> None:
    self.color = color
```

## Klasse Circle

`draw()`: Rückgabe: `f"Kreis in {self.color.fill()}"`

## Klasse Square

`draw()`: Rückgabe: `f"Quadrat in {self.color.fill()}"`
