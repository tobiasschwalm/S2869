# Tipps: Factory Method (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst `NotificationSender.java` lesen. `notifyCustomer()` ruft intern `createNotification()` auf und sendet. Jede Unterklasse entscheidet, welches konkrete Objekt erzeugt wird.

## NotificationSender.java

Vorschlag für `notifyCustomer()`:

```java
public final void notifyCustomer(String recipient, String message) {
    Notification notification = createNotification();
    notification.send(recipient, message);
}
```

## EmailNotificationSender.java

`createNotification()`: Eine neue `EmailNotification` zurückgeben.

## SmsNotificationSender.java

`createNotification()`: Eine neue `SmsNotification` zurückgeben.
