# Tipps: Facade (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Ausgangslage

Eine Bestellung wird über drei unabhängige Dienste abgewickelt: Lager (`WarehouseService`), Zahlung (`PaymentService`) und Versand (`ShippingService`). Die `OrderProcessingFacade` bietet dem Client einen einzigen Einstiegspunkt.

## OrderProcessingFacade.java

Vorschlag für den Zugriff auf die Subsysteme:

```java
private WarehouseService warehouse = new WarehouseService();
private PaymentService payment = new PaymentService();
private ShippingService shipping = new ShippingService();
```

`placeOrder()` in dieser Reihenfolge:

1. Bestand im Lager reservieren
2. Zahlung verarbeiten
3. Versand beauftragen
