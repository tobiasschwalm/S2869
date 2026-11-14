# Tipps: Facade (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Ausgangslage

Eine Bestellung wird über drei unabhängige Dienste abgewickelt: Lager (`WarehouseService`), Zahlung (`PaymentService`) und Versand (`ShippingService`). Die `OrderProcessingFacade` bietet dem Client einen einzigen Einstiegspunkt.

## facade.py, Klasse OrderProcessingFacade

Vorschlag für den Konstruktor:

```python
def __init__(self) -> None:
    self._warehouse = WarehouseService()
    self._payment = PaymentService()
    self._shipping = ShippingService()
```

`place_order()` in dieser Reihenfolge:

1. Bestand im Lager reservieren
2. Zahlung verarbeiten
3. Versand beauftragen
