package factory_method;

public class EmailNotificationSender extends NotificationSender {

    @Override
    protected Notification createNotification() {
        // TODO: Benachrichtigung per E-Mail
        throw new UnsupportedOperationException("TODO");
    }
}
