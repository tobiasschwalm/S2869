# Tipps: Adapter (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Ausgangslage

Das neue System erwartet das Interface `PaymentProvider` mit `pay(PaymentRequest)`. Das vorhandene `LegacyPaymentGateway` bietet nur `processPayment(double, String)`. Der Legacy-Code darf nicht verändert werden.

## PaymentAdapter.java

Vorschlag: das Altsystem als Feld anbinden; der Konstruktor bleibt dann leer:

```java
private LegacyPaymentGateway legacy = new LegacyPaymentGateway();
```

`pay()`:

1. Betrag und Order-ID aus dem `PaymentRequest` auslesen.
2. Die Methode des Legacy-Systems mit den passenden Parametern aufrufen.
