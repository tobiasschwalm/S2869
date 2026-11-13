package factory_method;

public abstract class NotificationSender {

    public final void notifyCustomer(String recipient, String message) {
        // TODO: passende Benachrichtigung erzeugen und versenden
        throw new UnsupportedOperationException("TODO");
    }

    protected abstract Notification createNotification();
}
