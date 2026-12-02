package composite;

import java.util.List;

public class File implements FileSystemComponent {

    private final String name;
    private final int    size;

    public File(String name, int size) {
        this.name = name;
        this.size = size;
    }

    @Override
    public int getSize() {
        return size;
    }

    @Override
    public List<String> lines() {
        return List.of(name + " (" + size + " KB)");
    }
}
