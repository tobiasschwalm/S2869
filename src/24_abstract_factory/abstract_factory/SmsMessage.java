package abstract_factory;

public class SmsMessage implements Message {

    @Override
    public String format(String content) {
        // TODO: Inhalt als SMS aufbereiten
        throw new UnsupportedOperationException("TODO");
    }
}
