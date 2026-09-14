import io
import unittest
from contextlib import redirect_stdout

from template_method import CsvReportExporter, PdfReportExporter


def capture(func) -> str:
    buf = io.StringIO()
    with redirect_stdout(buf):
        func()
    return buf.getvalue()


class TemplateMethodTest(unittest.TestCase):

    def test_csv_output_contains_header(self):
        out = capture(lambda: CsvReportExporter().export())
        self.assertIn("Schreibe CSV:", out, f"Fehlender Header: {out}")

    def test_csv_format_uses_comma_separator(self):
        out = capture(lambda: CsvReportExporter().export())
        self.assertIn(",", out, f"Kein Komma-Trennzeichen: {out}")

    def test_csv_contains_all_data_values(self):
        out = capture(lambda: CsvReportExporter().export())
        self.assertTrue("Umsatz" in out and "Bestellungen" in out and "Retouren" in out,
                        f"Datenwerte fehlen: {out}")

    def test_pdf_output_contains_header(self):
        out = capture(lambda: PdfReportExporter().export())
        self.assertIn("Schreibe PDF:", out, f"Fehlender Header: {out}")

    def test_pdf_format_uses_pdf_prefix(self):
        out = capture(lambda: PdfReportExporter().export())
        self.assertIn("[PDF]", out, f"Kein [PDF]-Prefix: {out}")

    def test_pdf_does_not_use_csv_comma_separator(self):
        out = capture(lambda: PdfReportExporter().export())
        self.assertNotIn("Umsatz: 12.400 EUR,", out, "PDF enthält CSV-Komma")


if __name__ == "__main__":
    unittest.main()
