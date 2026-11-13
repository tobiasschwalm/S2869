package abstract_factory;

public class SmsSender implements Sender {

    @Override
    public void send(String to, String message) {
        // TODO: SMS an den Empfänger auf der Konsole ausgeben
        throw new UnsupportedOperationException("TODO");
    }
}
