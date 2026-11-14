# Tipps: Memento (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst `TextMemento.java` lesen. `TextEditor` hält den aktuellen Text, `TextMemento` speichert einen Schnappschuss, `History` verwaltet den Undo-Stack.

## TextEditor.java

1. `createMemento()`: Einen neuen `TextMemento` mit dem aktuellen `text` erzeugen.
2. `restoreMemento()`: `text` aus `memento.getContent()` wiederherstellen.

## History.java

Vorschlag für Felder und Konstruktor:

```java
import java.util.ArrayDeque;
import java.util.Deque;

private final Deque<TextMemento> stack = new ArrayDeque<>();
private final TextEditor editor;

public History(TextEditor editor) {
    this.editor = editor;
}
```

1. `save()`: Den aktuellen Zustand des Editors auf dem Stack speichern.
2. `undo()`: Falls der Stack nicht leer ist, den letzten Zustand wiederherstellen.
