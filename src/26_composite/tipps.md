# Tipps: Composite (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst `FileSystemComponent.java` und `File.java` lesen. `File` ist das Blatt, `Directory` das Kompositum. Ein Verzeichnis kann Dateien und weitere Verzeichnisse enthalten.

## Directory.java

Membervariablen, Konstruktor, `add()` und `remove()` als Vorschlag:

Oben in der Datei: `import java.util.ArrayList;` (`List` ist schon importiert).

```java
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

1. Größe (`getSize()`): die Größe aller Kinder summieren. Tipp: `children.stream().mapToInt(FileSystemComponent::getSize).sum()`
2. Zeilen (`lines()`): zuerst die eigene Zeile `[Name]`, dann die mit `indent` eingerückten Zeilen jedes Kindes anhängen.
3. Einrückung: Jede Ebene rückt einmal ein, einen Zähler braucht es nicht. `docs` liefert `[Dokumente]`, `  readme.txt (10 KB)` und `  notes.txt (20 KB)`; `root` rückt diese Zeilen noch einmal ein, also steht `readme.txt` dort mit vier Leerzeichen.
