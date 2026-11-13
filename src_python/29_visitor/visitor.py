"""Übung: Visitor.

Hinweis: Java nutzt überladene visit()-Methoden; Python kennt keine
Methodenüberladung, daher heißen die Methoden visit_text und visit_image.
"""

from abc import ABC, abstractmethod


class ExportVisitor(ABC):

    @abstractmethod
    def visit_text(self, element: "TextElement") -> None: ...

    @abstractmethod
    def visit_image(self, element: "ImageElement") -> None: ...


class DocumentElement(ABC):

    @abstractmethod
    def accept(self, visitor: ExportVisitor) -> None: ...


class TextElement(DocumentElement):

    def __init__(self, content: str) -> None:
        self.content = content

    def accept(self, visitor: ExportVisitor) -> None:
        # TODO: Element dem Besucher übergeben
        raise NotImplementedError("TODO")


class ImageElement(DocumentElement):

    def __init__(self, src: str) -> None:
        self.src = src

    def accept(self, visitor: ExportVisitor) -> None:
        # TODO: Element dem Besucher übergeben
        raise NotImplementedError("TODO")


class HtmlExporter(ExportVisitor):

    def visit_text(self, element: TextElement) -> None:
        print(f"<p>{element.content}</p>")

    def visit_image(self, element: ImageElement) -> None:
        print(f"<img src='{element.src}'/>")


class MarkdownExporter(ExportVisitor):

    def visit_text(self, element: TextElement) -> None:
        # TODO: Text als Markdown ausgeben
        raise NotImplementedError("TODO")

    def visit_image(self, element: ImageElement) -> None:
        # TODO: Bild als Markdown ausgeben
        raise NotImplementedError("TODO")


if __name__ == "__main__":
    document: list[DocumentElement] = [
        TextElement("Willkommen im Handbuch"),
        ImageElement("logo.png"),
        TextElement("Erste Schritte"),
    ]

    print("=== HTML ===")
    html = HtmlExporter()
    for element in document:
        element.accept(html)

    print("\n=== Markdown ===")
    md = MarkdownExporter()
    for element in document:
        element.accept(md)
