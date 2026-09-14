import io
import unittest
from contextlib import redirect_stdout

from command import AddTaskCommand, TaskList, TaskManager


class CommandTest(unittest.TestCase):

    def test_execute_adds_task_to_list(self):
        receiver = TaskList()
        with redirect_stdout(io.StringIO()):
            AddTaskCommand(receiver, "Aufgabe A").execute()
        self.assertIn("Aufgabe A", receiver.get_tasks())
        self.assertEqual(1, len(receiver.get_tasks()))

    def test_undo_removes_task_from_list(self):
        receiver = TaskList()
        cmd = AddTaskCommand(receiver, "Aufgabe A")
        with redirect_stdout(io.StringIO()):
            cmd.execute()
            cmd.undo()
        self.assertNotIn("Aufgabe A", receiver.get_tasks())
        self.assertEqual(0, len(receiver.get_tasks()))

    def test_task_manager_executes_commands(self):
        task_list = TaskList()
        manager = TaskManager()
        with redirect_stdout(io.StringIO()):
            manager.execute_command(AddTaskCommand(task_list, "Task 1"))
            manager.execute_command(AddTaskCommand(task_list, "Task 2"))
        self.assertEqual(2, len(task_list.get_tasks()))

    def test_task_manager_undoes_last_command(self):
        task_list = TaskList()
        manager = TaskManager()
        with redirect_stdout(io.StringIO()):
            manager.execute_command(AddTaskCommand(task_list, "Task 1"))
            manager.execute_command(AddTaskCommand(task_list, "Task 2"))
            manager.undo_last()
        self.assertEqual(1, len(task_list.get_tasks()))
        self.assertIn("Task 1", task_list.get_tasks())
        self.assertNotIn("Task 2", task_list.get_tasks())


if __name__ == "__main__":
    unittest.main()
