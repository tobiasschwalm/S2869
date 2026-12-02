# Tipps: Builder (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## QueryBuilder.java

Vorschlag für die Felder:

```java
private final String table;
private final List<String> conditions = new ArrayList<>();
private final List<Object> params = new ArrayList<>();
private String order;
```

Imports: `java.util.ArrayList` und `java.util.List`.

1. `where(condition, value)`: Bedingung und Wert merken, `this` zurückgeben.
2. `orderBy(column)`: Spalte merken, `this` zurückgeben.
3. `build()`: Text in fester Reihenfolge zusammensetzen: `SELECT * FROM`, dann WHERE nur bei Bedingungen (`String.join(" AND ", ...)`), dann ORDER BY nur bei Sortierung.
4. Parameter mit `List.copyOf(...)` übergeben, damit spätere Aufrufe die gebaute `Query` nicht ändern.
