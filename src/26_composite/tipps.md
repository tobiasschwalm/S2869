# Tipps: Composite (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst `FileSystemComponent.java` und `File.java` lesen. `File` ist das Blatt, `Directory` der Knoten. Ein Verzeichnis kann Dateien und weitere Verzeichnisse enthalten.

## Directory.java

Felder, Vorschlag für Konstruktor, `add()` und `remove()`:

```java
import java.util.ArrayList;
import java.util.List;

private final String name;
private final List<FileSystemComponent> children = new ArrayList<>();

public Directory(String name) {
    this.name = name;
}

public void add(FileSystemComponent component) {
    children.add(component);
}

public void remove(FileSystemComponent component) {
    children.remove(component);
}
```

1. `getSize()`: Die Größe aller Kinder summieren. Tipp: `children.stream().mapToInt(FileSystemComponent::getSize).sum()`
2. `print(String prefix)`: `prefix + "[" + name + "]"` ausgeben. Dann für jedes Kind `print(prefix + "  ")` aufrufen.
