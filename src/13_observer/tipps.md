# Tipps: Observer (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Ausgangslage

Die Dienste (Lager, E-Mail-Service, Buchhaltung) kennen `Order` nicht und implementieren nur das Interface `Observer`. `Order` kennt umgekehrt nur dieses Interface.

## Order.java

Vorschlag für die Liste der Beobachter:

```java
import java.util.ArrayList;
import java.util.List;

private List<Observer> observers = new ArrayList<>();
```

Vorschlag für die Aufteilung: `setStatus()` ruft eine private Hilfsmethode auf:

```java
private void notifyObservers() {
    // Alle Observer benachrichtigen (update() aufrufen)
}

public void setStatus(OrderStatus status) {
    this.status = status;
    notifyObservers();
}
```

1. `attach(Observer)`: Observer zur Liste hinzufügen.
2. `detach(Observer)`: Observer aus der Liste entfernen.
3. `notifyObservers()`: Alle Observer benachrichtigen, also für jeden `update()` aufrufen.
