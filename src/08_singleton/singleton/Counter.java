package singleton;

// TODO: Sicherstellen, dass es genau eine Instanz von Counter gibt
public class Counter {

    private int value;

    Counter() {
        value = 0;
    }

    public static Counter getInstance() {
        // TODO: die einzige Instanz liefern
        throw new UnsupportedOperationException("TODO");
    }

    public void increment() {
        value++;
    }

    public int getValue() {
        return value;
    }

}
