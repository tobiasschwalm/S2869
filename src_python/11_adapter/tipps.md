# Tipps: Adapter (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Ausgangslage

Das neue System erwartet die Schnittstelle `PaymentProvider` mit `pay(request)`. Das vorhandene `LegacyPaymentGateway` bietet nur seine eigene Methode mit Betrag und Referenz. Der Legacy-Code darf nicht verändert werden.

## adapter.py, Klasse PaymentAdapter

Vorschlag für den Konstruktor:

```python
def __init__(self) -> None:
    self._legacy = LegacyPaymentGateway()
```

`pay()`:

1. Betrag und Order-ID aus dem `PaymentRequest` entnehmen.
2. Die Methode des Legacy-Systems mit den passenden Parametern aufrufen.
