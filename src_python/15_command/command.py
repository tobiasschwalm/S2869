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
        self._receiver = receiver
        self._task = task

    def execute(self) -> None:
        # TODO: Aufgabe beim Receiver hinzufügen
        pass

    def undo(self) -> None:
        # TODO: Aufgabe beim Receiver entfernen
        pass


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


if __name__ == "__main__":
    task_list = TaskList()
    invoker = TaskManager()

    invoker.execute_command(AddTaskCommand(task_list, "Rechnung prüfen"))
    invoker.execute_command(AddTaskCommand(task_list, "Angebot erstellen"))

    print(f"Aufgaben: {task_list.get_tasks()}")

    invoker.undo_last()
    print(f"Nach Undo: {task_list.get_tasks()}")
