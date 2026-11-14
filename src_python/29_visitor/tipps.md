# Tipps: Visitor (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst die Klasse `HtmlExporter` als Beispiel lesen. Die Exporter geben das Dokument unterschiedlich aus, ohne dass die Element-Klassen dafür geändert werden.

## visitor.py, Klassen TextElement und ImageElement

Vorschlag für `accept()` in beiden Klassen:

```python
# TextElement
def accept(self, visitor: ExportVisitor) -> None:
    visitor.visit_text(self)

# ImageElement
def accept(self, visitor: ExportVisitor) -> None:
    visitor.visit_image(self)
```

## Klasse MarkdownExporter

1. `visit_text()`: `element.content` direkt ausgeben.
2. `visit_image()`: Ausgabe: `f"![{element.src}]({element.src})"`
