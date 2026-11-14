# Tipps: Singleton (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## singleton.py, Klasse Counter

1. Eine Klassenvariable `_instance` mit dem Startwert `None` deklarieren.

2. In `__init__` den Fehler `RuntimeError("Singleton: get_instance() verwenden")` werfen, falls bereits eine Instanz existiert. Das ist Pythons Ersatz für einen privaten Konstruktor.

3. `get_instance()` mit Lazy Initialization implementieren:
   - Falls `_instance` den Wert `None` hat, eine neue Instanz erzeugen und speichern.
   - Anschließend `_instance` zurückgeben.
