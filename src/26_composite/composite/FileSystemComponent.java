package composite;

import java.util.List;

public interface FileSystemComponent {

    int getSize();

    // Zeilen der Baumansicht, die erste Zeile ist das Element selbst
    List<String> lines();

    default void print() {
        lines().forEach(System.out::println);
    }
}
