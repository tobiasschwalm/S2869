package memento;

public class TextEditor {

    private String text = "";

    public void setText(String text) {
        this.text = text;
    }

    public String getText() {
        return text;
    }

    public TextMemento createMemento() {
        // TODO: Schnappschuss des Zustands erzeugen
        throw new UnsupportedOperationException("TODO");
    }

    public void restoreMemento(TextMemento memento) {
        // TODO: Zustand aus dem Schnappschuss übernehmen
        throw new UnsupportedOperationException("TODO");
    }
}
