# Tipps: Abstract Factory (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst `ChannelFactory.java`, `Message.java` und `Sender.java` lesen. Die E-Mail-Familie (`EmailChannelFactory`, `EmailMessage`, `EmailSender`) ist fertig und dient als Beispiel.

## SmsMessage.java

`format()`: Rückgabe: `"SMS: " + content`

## SmsSender.java

`send()`: Ausgabe auf der Konsole: `"SMS an " + to + ": " + message`

## SmsChannelFactory.java

1. `createMessage()`: Eine neue `SmsMessage` zurückgeben.
2. `createSender()`: Einen neuen `SmsSender` zurückgeben.
