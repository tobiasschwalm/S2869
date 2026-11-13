package observer;

public class Order {

    private OrderStatus status;

    // TODO: registrierte Beobachter verwalten

    public void attach(Observer observer) {
        // TODO: Beobachter registrieren
        throw new UnsupportedOperationException("TODO");
    }

    public void detach(Observer observer) {
        // TODO: Beobachter abmelden
        throw new UnsupportedOperationException("TODO");
    }

    public void setStatus(OrderStatus status) {
        this.status = status;
        // TODO: alle registrierten Beobachter über den neuen Status informieren
        throw new UnsupportedOperationException("TODO");
    }

    public OrderStatus getStatus() {
        return status;
    }
}
