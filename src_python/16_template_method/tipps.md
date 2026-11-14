# Tipps: Template Method (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Ausgangslage

Der Ablauf ist für jedes Format gleich: Daten lesen, formatieren, ausgeben. Nur die Schritte Formatieren und Ausgeben unterscheiden sich je Format.

## template_method.py, Klasse ReportExporter

Vorschlag für `export()`:

```python
@final
def export(self) -> None:
    data = self._read_data()
    formatted = self._format_data(data)
    self._write_output(formatted)
```

## Klasse PdfReportExporter

1. `_format_data()`: Daten mit Zeilenumbrüchen und dem Prefix `"[PDF] "` zusammenführen.
2. `_write_output()`: Ausgabe auf der Konsole mit dem Hinweis `"Schreibe PDF:"` ausgeben.

## Klasse CsvReportExporter

1. `_format_data()`: Daten als kommaseparierte Zeile zusammenführen.
2. `_write_output()`: Ausgabe auf der Konsole mit dem Hinweis `"Schreibe CSV:"` ausgeben.
