import io
import unittest
from contextlib import redirect_stdout

from visitor import HtmlExporter, ImageElement, MarkdownExporter, TextElement


def capture(func) -> str:
    buf = io.StringIO()
    with redirect_stdout(buf):
        func()
    return buf.getvalue()


class VisitorTest(unittest.TestCase):

    def test_markdown_exporter_outputs_text_content(self):
        out = capture(lambda: TextElement("Hallo").accept(MarkdownExporter()))
        self.assertIn("Hallo", out, f"Text fehlt in: {out}")

    def test_markdown_exporter_formats_image(self):
        out = capture(lambda: ImageElement("bild.png").accept(MarkdownExporter()))
        self.assertIn("bild.png", out, f"Bildpfad fehlt in: {out}")
        self.assertIn("![", out, f"Markdown-Bildsyntax '![' fehlt in: {out}")

    def test_html_exporter_formats_text_as_paragraph(self):
        out = capture(lambda: TextElement("Test").accept(HtmlExporter()))
        self.assertIn("<p>", out, f"p-Tag fehlt: {out}")
        self.assertIn("Test", out, f"Inhalt fehlt: {out}")

    def test_html_exporter_formats_image_as_img_tag(self):
        out = capture(lambda: ImageElement("foto.jpg").accept(HtmlExporter()))
        self.assertIn("<img", out, f"img-Tag fehlt: {out}")
        self.assertIn("foto.jpg", out, f"Bildpfad fehlt: {out}")


if __name__ == "__main__":
    unittest.main()
