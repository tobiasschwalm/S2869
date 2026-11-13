package command;

public class AddTaskCommand implements Command {

    public AddTaskCommand(TaskList receiver, String task) {
        // TODO: alles merken, was für Ausführen und Rückgängigmachen nötig ist
        throw new UnsupportedOperationException("TODO");
    }

    @Override
    public void execute() {
        // TODO: Aufgabe anlegen
        throw new UnsupportedOperationException("TODO");
    }

    @Override
    public void undo() {
        // TODO: Wirkung von execute() zurücknehmen
        throw new UnsupportedOperationException("TODO");
    }
}
