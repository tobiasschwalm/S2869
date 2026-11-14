# Tipps: Strategy (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Ausgangslage

`Order` kennt nur das Interface `DiscountStrategy`, nicht die konkreten Implementierungen.

## Order.java

Vorschlag für Feld und Setter:

```java
private DiscountStrategy discountStrategy;

public void setDiscountStrategy(DiscountStrategy discountStrategy) {
    this.discountStrategy = discountStrategy;
}
```

`getTotal()`: An `discountStrategy.apply(value)` delegieren.

## PercentageDiscount.java

Vorschlag für Feld und Konstruktor:

```java
private final double percentage;

public PercentageDiscount(double percentage) {
    this.percentage = percentage;
}
```

`apply()`: Den Preis nach prozentualem Rabatt berechnen. Formel: `value * (1.0 - percentage / 100)`

## NoDiscount.java

`apply()`: Den Wert unverändert zurückgeben.
