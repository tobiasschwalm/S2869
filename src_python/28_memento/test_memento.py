import unittest

from memento import History, TextEditor


class MementoTest(unittest.TestCase):

    def test_create_memento_snapshots_current_text(self):
        editor = TextEditor()
        editor.set_text("Hallo")
        m = editor.create_memento()
        self.assertIsNotNone(m)
        self.assertEqual("Hallo", m.get_content())

    def test_restore_memento_restores_text(self):
        editor = TextEditor()
        editor.set_text("Original")
        m = editor.create_memento()
        editor.set_text("Geändert")
        editor.restore_memento(m)
        self.assertEqual("Original", editor.get_text())

    def test_history_undo_restores_previous_state(self):
        editor = TextEditor()
        history = History(editor)

        editor.set_text("v1")
        history.save()
        editor.set_text("v2")
        history.save()
        editor.set_text("v3")

        history.undo()
        self.assertEqual("v2", editor.get_text())

        history.undo()
        self.assertEqual("v1", editor.get_text())

    def test_undo_with_empty_history_does_nothing(self):
        editor = TextEditor()
        history = History(editor)
        editor.set_text("unveraendert")
        history.undo()
        self.assertEqual("unveraendert", editor.get_text())


if __name__ == "__main__":
    unittest.main()
