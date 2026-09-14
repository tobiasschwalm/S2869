"""Übung: Template Method."""

from abc import ABC, abstractmethod
from typing import final


class ReportExporter(ABC):

    # @final wie Javas "final": Subklassen dürfen das Skelett nicht verändern
    @final
    def export(self) -> None:
        data = self._read_data()
        formatted = self._format_data(data)
        self._write_output(formatted)

    def _read_data(self) -> list[str]:
        return ["Umsatz: 12.400 EUR", "Bestellungen: 87", "Retouren: 3"]

    @abstractmethod
    def _format_data(self, data: list[str]) -> str: ...

    @abstractmethod
    def _write_output(self, content: str) -> None: ...


class PdfReportExporter(ReportExporter):

    def _format_data(self, data: list[str]) -> str:
        # TODO: Daten mit Zeilenumbrüchen und dem Prefix "[PDF] " zusammenführen
        return None

    def _write_output(self, content: str) -> None:
        # TODO: Ausgabe auf der Konsole mit dem Hinweis "Schreibe PDF:" ausgeben
        pass


class CsvReportExporter(ReportExporter):

    def _format_data(self, data: list[str]) -> str:
        # TODO: Daten als kommaseparierte Zeile zusammenführen
        return None

    def _write_output(self, content: str) -> None:
        # TODO: Ausgabe auf der Konsole mit dem Hinweis "Schreibe CSV:" ausgeben
        pass


if __name__ == "__main__":
    exporter: ReportExporter = PdfReportExporter()
    exporter.export()

    print("---")

    exporter = CsvReportExporter()
    exporter.export()
