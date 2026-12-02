package composite;

import java.util.List;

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
    public List<String> lines() {
        // TODO: eigene Zeile, darunter die eingerückten Zeilen aller Kinder
        throw new UnsupportedOperationException("TODO");
    }

    // Vorgegeben: rückt jede Zeile um zwei Leerzeichen ein
    private static List<String> indent(List<String> lines) {
        return lines.stream().map(line -> "  " + line).toList();
    }
}
