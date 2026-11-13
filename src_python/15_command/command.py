"""Übung: Command (mit Undo-Historie)."""

from abc import ABC, abstractmethod


class Command(ABC):

    @abstractmethod
    def execute(self) -> None: ...

    @abstractmethod
    def undo(self) -> None: ...


class TaskList:

    def __init__(self) -> None:
        self._tasks: list[str] = []

    def add_task(self, task: str) -> None:
        self._tasks.append(task)
        print(f"Aufgabe hinzugefügt: {task}")

    def remove_task(self, task: str) -> None:
        self._tasks.remove(task)
        print(f"Aufgabe entfernt: {task}")

    def get_tasks(self) -> list[str]:
        return self._tasks


class AddTaskCommand(Command):

    def __init__(self, receiver: TaskList, task: str) -> None:
        # TODO: alles merken, was für Ausführen und Rückgängigmachen nötig ist
        raise NotImplementedError("TODO")

    def execute(self) -> None:
        # TODO: Aufgabe anlegen
        raise NotImplementedError("TODO")

    def undo(self) -> None:
        # TODO: Wirkung von execute() zurücknehmen
        raise NotImplementedError("TODO")


class TaskManager:

    def __init__(self) -> None:
        # TODO: ausgeführte Befehle für Undo festhalten
        raise NotImplementedError("TODO")

    def execute_command(self, command: Command) -> None:
        # TODO: Befehl ausführen
        raise NotImplementedError("TODO")

    def undo_last(self) -> None:
        # TODO: zuletzt ausgeführten Befehl rückgängig machen
        raise NotImplementedError("TODO")


if __name__ == "__main__":
    task_list = TaskList()
    invoker = TaskManager()

    invoker.execute_command(AddTaskCommand(task_list, "Rechnung prüfen"))
    invoker.execute_command(AddTaskCommand(task_list, "Angebot erstellen"))

    print(f"Aufgaben: {task_list.get_tasks()}")

    invoker.undo_last()
    print(f"Nach Undo: {task_list.get_tasks()}")
