# Tipps: Visitor (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst `HtmlExporter.java` als Beispiel lesen. Die Exporter geben das Dokument unterschiedlich aus, ohne dass die Element-Klassen dafür geändert werden.

## TextElement.java und ImageElement.java

Vorschlag für `accept()` in beiden Klassen:

```java
@Override
public void accept(ExportVisitor visitor) {
    visitor.visit(this);
}
```

## MarkdownExporter.java

1. `visit(TextElement)`: `element.content` direkt ausgeben.
2. `visit(ImageElement)`: Ausgabe: `"![" + element.src + "](" + element.src + ")"`
