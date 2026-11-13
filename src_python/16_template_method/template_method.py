"""Übung: Template Method."""

from abc import ABC, abstractmethod
from typing import final


class ReportExporter(ABC):

    # @final wie Javas "final": Subklassen dürfen das Skelett nicht verändern
    @final
    def export(self) -> None:
        # TODO: Exportablauf aus den Einzelschritten zusammensetzen
        raise NotImplementedError("TODO")

    def _read_data(self) -> list[str]:
        return ["Umsatz: 12.400 EUR", "Bestellungen: 87", "Retouren: 3"]

    @abstractmethod
    def _format_data(self, data: list[str]) -> str: ...

    @abstractmethod
    def _write_output(self, content: str) -> None: ...


class PdfReportExporter(ReportExporter):

    def _format_data(self, data: list[str]) -> str:
        # TODO: PDF-Format: je Eintrag eine Zeile mit Präfix "[PDF] "
        raise NotImplementedError("TODO")

    def _write_output(self, content: str) -> None:
        # TODO: auf der Konsole ausgeben, eingeleitet mit "Schreibe PDF:"
        raise NotImplementedError("TODO")


class CsvReportExporter(ReportExporter):

    def _format_data(self, data: list[str]) -> str:
        # TODO: CSV-Format: alle Einträge in einer Zeile, durch Komma getrennt
        raise NotImplementedError("TODO")

    def _write_output(self, content: str) -> None:
        # TODO: auf der Konsole ausgeben, eingeleitet mit "Schreibe CSV:"
        raise NotImplementedError("TODO")


if __name__ == "__main__":
    exporter: ReportExporter = PdfReportExporter()
    exporter.export()

    print("---")

    exporter = CsvReportExporter()
    exporter.export()
