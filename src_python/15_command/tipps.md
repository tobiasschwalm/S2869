# Tipps: Command (Python)

Optionale Hilfestellung: erst nachlesen, wenn es mit `aufgabe.pdf` und den Tests nicht weitergeht, und dann nur den fehlenden Abschnitt.

## Reihenfolge

Zuerst die Klassen `Command` und `TaskList` lesen. `TaskList` ist der Receiver, `TaskManager` der Invoker.

## command.py, Klasse AddTaskCommand

Vorschlag für den Konstruktor:

```python
def __init__(self, receiver: TaskList, task: str) -> None:
    self._receiver = receiver
    self._task = task
```

1. `execute()`: Aufgabe beim Receiver hinzufügen.
2. `undo()`: Aufgabe beim Receiver entfernen.

## Klasse TaskManager

Vorschlag für die vollständige Klasse:

```python
class TaskManager:

    def __init__(self) -> None:
        self._history: list[Command] = []

    def execute_command(self, command: Command) -> None:
        command.execute()
        self._history.append(command)

    def undo_last(self) -> None:
        if self._history:
            self._history.pop().undo()
        else:
            print("Nichts rückgängig zu machen.")
```
