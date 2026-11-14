# Tipps: Template Method (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Ausgangslage

Der Ablauf ist für jedes Format gleich: Daten lesen, formatieren, ausgeben. Nur die Schritte Formatieren und Ausgeben unterscheiden sich je Format.

## ReportExporter.java

Vorschlag für `export()`:

```java
public final void export() {
    List<String> data = readData();
    String formatted = formatData(data);
    writeOutput(formatted);
}
```

## PdfReportExporter.java

1. `formatData()`: Daten mit Zeilenumbrüchen und dem Prefix `"[PDF] "` zusammenführen.
2. `writeOutput()`: Ausgabe auf der Konsole mit dem Hinweis `"Schreibe PDF:"` ausgeben.

## CsvReportExporter.java

1. `formatData()`: Daten als kommaseparierte Zeile zusammenführen.
2. `writeOutput()`: Ausgabe auf der Konsole mit dem Hinweis `"Schreibe CSV:"` ausgeben.
