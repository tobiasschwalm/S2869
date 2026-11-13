package abstract_factory;

public class SmsChannelFactory implements ChannelFactory {

    @Override
    public Message createMessage() {
        // TODO: Nachricht der SMS-Familie
        throw new UnsupportedOperationException("TODO");
    }

    @Override
    public Sender createSender() {
        // TODO: Versand der SMS-Familie
        throw new UnsupportedOperationException("TODO");
    }
}
