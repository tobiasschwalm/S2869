import io
import unittest
from contextlib import redirect_stdout

from composite import Directory, File


def capture(func) -> str:
    buf = io.StringIO()
    with redirect_stdout(buf):
        func()
    return buf.getvalue()


class CompositeTest(unittest.TestCase):

    def test_empty_directory_has_size_zero(self):
        self.assertEqual(0, Directory("leer").get_size())

    def test_directory_aggregates_file_sizes(self):
        directory = Directory("d")
        directory.add(File("a.txt", 100))
        directory.add(File("b.txt", 200))
        self.assertEqual(300, directory.get_size())

    def test_nested_directories_aggregate_recursively(self):
        inner = Directory("inner")
        inner.add(File("x.txt", 50))
        outer = Directory("outer")
        outer.add(inner)
        outer.add(File("y.txt", 150))
        self.assertEqual(200, outer.get_size())

    def test_print_outputs_directory_and_file_names(self):
        directory = Directory("mydir")
        directory.add(File("f.txt", 10))
        out = capture(lambda: directory.print(""))
        self.assertIn("mydir", out, f"Verzeichnisname fehlt in: {out}")
        self.assertIn("f.txt", out, f"Dateiname fehlt in: {out}")


if __name__ == "__main__":
    unittest.main()
