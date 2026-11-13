package composite;

public class Directory implements FileSystemComponent {

    // TODO: Name und enthaltene Elemente halten

    public Directory(String name) {
        // TODO: Verzeichnis anlegen
        throw new UnsupportedOperationException("TODO");
    }

    public void add(FileSystemComponent component) {
        // TODO: Element aufnehmen
        throw new UnsupportedOperationException("TODO");
    }

    public void remove(FileSystemComponent component) {
        // TODO: Element entfernen
        throw new UnsupportedOperationException("TODO");
    }

    @Override
    public int getSize() {
        // TODO: Gesamtgröße des Verzeichnisses
        throw new UnsupportedOperationException("TODO");
    }

    @Override
    public void print(String prefix) {
        // TODO: Verzeichnis mit seinem Inhalt als Baum ausgeben
        throw new UnsupportedOperationException("TODO");
    }
}
