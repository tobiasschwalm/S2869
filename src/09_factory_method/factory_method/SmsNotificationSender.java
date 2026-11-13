package factory_method;

public class SmsNotificationSender extends NotificationSender {

    @Override
    protected Notification createNotification() {
        // TODO: Benachrichtigung per SMS
        throw new UnsupportedOperationException("TODO");
    }

}
