# Tipps: Bridge (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst `Shape.java` und `Color.java` lesen. `Shape` ist die Abstraktion, `Color` die Implementierung. Die Form hält eine Farbe, statt für jede Kombination eine Unterklasse anzulegen.

## Shape.java

Vorschlag für Feld und Konstruktor:

```java
protected final Color color;

public Shape(Color color) {
    this.color = color;
}
```

## Circle.java

`draw()`: Rückgabe: `"Kreis in " + color.fill()`

## Square.java

`draw()`: Rückgabe: `"Quadrat in " + color.fill()`
