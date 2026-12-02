package composite;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
import java.util.List;

class CompositeTest {

    @Test void emptyDirectoryHasSizeZero() {
        assertEquals(0, new Directory("leer").getSize());
    }

    @Test void directoryAggregatesFileSizes() {
        Directory dir = new Directory("d");
        dir.add(new File("a.txt", 100));
        dir.add(new File("b.txt", 200));
        assertEquals(300, dir.getSize());
    }

    @Test void nestedDirectoriesAggregateRecursively() {
        Directory inner = new Directory("inner");
        inner.add(new File("x.txt", 50));
        Directory outer = new Directory("outer");
        outer.add(inner);
        outer.add(new File("y.txt", 150));
        assertEquals(200, outer.getSize());
    }

    @Test void removedChildNoLongerCounts() {
        Directory dir = new Directory("d");
        File a = new File("a.txt", 100);
        dir.add(a);
        dir.add(new File("b.txt", 200));
        dir.remove(a);
        assertEquals(200, dir.getSize());
    }

    @Test void linesShowDirectoryAndIndentedFile() {
        Directory dir = new Directory("mydir");
        dir.add(new File("f.txt", 10));
        assertEquals(List.of("[mydir]", "  f.txt (10 KB)"), dir.lines());
    }

    @Test void nestedLinesAreIndentedPerLevel() {
        Directory inner = new Directory("inner");
        inner.add(new File("x.txt", 50));
        Directory outer = new Directory("outer");
        outer.add(inner);
        outer.add(new File("y.txt", 150));
        assertEquals(List.of(
                "[outer]",
                "  [inner]",
                "    x.txt (50 KB)",
                "  y.txt (150 KB)"), outer.lines());
    }
}
