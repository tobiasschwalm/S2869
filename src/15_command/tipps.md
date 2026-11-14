# Tipps: Command (Java)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst `Command.java` und `TaskList.java` lesen. `TaskList` ist der Receiver, `TaskManager` der Invoker.

## AddTaskCommand.java

Vorschlag für Felder und Konstruktor:

```java
private TaskList receiver;
private String task;

public AddTaskCommand(TaskList receiver, String task) {
    this.receiver = receiver;
    this.task = task;
}
```

1. `execute()`: Aufgabe beim Receiver hinzufügen.
2. `undo()`: Aufgabe beim Receiver entfernen.

## TaskManager.java

Vorschlag für die vollständige Klasse:

```java
import java.util.ArrayDeque;
import java.util.Deque;

public class TaskManager {

    private Deque<Command> history = new ArrayDeque<>();

    public void executeCommand(Command command) {
        command.execute();
        history.push(command);
    }

    public void undoLast() {
        if (!history.isEmpty()) {
            history.pop().undo();
        } else {
            System.out.println("Nichts rückgängig zu machen.");
        }
    }
}
```
