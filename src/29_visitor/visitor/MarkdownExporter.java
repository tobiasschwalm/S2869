package visitor;

public class MarkdownExporter implements ExportVisitor {

    @Override
    public void visit(TextElement element) {
        // TODO: Text als Markdown ausgeben
        throw new UnsupportedOperationException("TODO");
    }

    @Override
    public void visit(ImageElement element) {
        // TODO: Bild als Markdown ausgeben
        throw new UnsupportedOperationException("TODO");
    }
}
