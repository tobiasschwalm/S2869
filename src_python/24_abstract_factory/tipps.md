# Tipps: Abstract Factory (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst die Klassen `ChannelFactory`, `Message` und `Sender` lesen. Die E-Mail-Familie (`EmailChannelFactory`, `EmailMessage`, `EmailSender`) ist fertig und dient als Beispiel.

## abstract_factory.py, Klasse SmsMessage

`format()`: Rückgabe: `"SMS: " + content`

## Klasse SmsSender

`send()`: Ausgabe auf der Konsole: `"SMS an " + to + ": " + message`

## Klasse SmsChannelFactory

1. `create_message()`: Eine neue `SmsMessage` zurückgeben.
2. `create_sender()`: Einen neuen `SmsSender` zurückgeben.
