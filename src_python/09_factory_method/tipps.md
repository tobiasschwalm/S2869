# Tipps: Factory Method (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst die Klasse `NotificationSender` lesen. `notify_customer()` ruft intern `_create_notification()` auf und sendet. Jede Unterklasse entscheidet, welches konkrete Objekt erzeugt wird.

## Klasse NotificationSender

Vorschlag für `notify_customer()`:

```python
@final
def notify_customer(self, recipient: str, message: str) -> None:
    notification = self._create_notification()
    notification.send(recipient, message)
```

## Klasse EmailNotificationSender

`_create_notification()`: Eine neue `EmailNotification` zurückgeben.

## Klasse SmsNotificationSender

`_create_notification()`: Eine neue `SmsNotification` zurückgeben.
