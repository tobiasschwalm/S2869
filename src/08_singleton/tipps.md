# Tipps: Singleton (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Counter.java

1. Eine private statische Instanzvariable vom Typ `Counter` deklarieren:

   ```java
   private static Counter instance;
   ```

2. Den Konstruktor privat machen (Stichwort: `private Counter()`).

3. `getInstance()` mit Lazy Initialization implementieren:
   - Falls `instance == null` ist, eine neue Instanz erzeugen und in `instance` speichern.
   - Anschließend `instance` zurückgeben.
