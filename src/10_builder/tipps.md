# Tipps: Builder (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## PersonBuilder.java

Vorschlag für die Felder der gesammelten Werte:

```java
private String name;
private String phone;
private String email;
```

Alle Felder sind optional.

1. `name(String name)`: Das Attribut `name` setzen und `this` zurückgeben (fluent API).
2. `phone(String phone)`: Das Attribut `phone` setzen und `this` zurückgeben (fluent API).
3. `email(String email)`: Das Attribut `email` setzen und `this` zurückgeben (fluent API).
4. `build()`: Ein neues `Person`-Objekt mit den gesammelten Werten erzeugen.
