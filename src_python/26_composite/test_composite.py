import unittest

from composite import Directory, File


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

    def test_removed_child_no_longer_counts(self):
        directory = Directory("d")
        a = File("a.txt", 100)
        directory.add(a)
        directory.add(File("b.txt", 200))
        directory.remove(a)
        self.assertEqual(200, directory.get_size())

    def test_lines_show_directory_and_indented_file(self):
        directory = Directory("mydir")
        directory.add(File("f.txt", 10))
        self.assertEqual(["[mydir]", "  f.txt (10 KB)"], directory.lines())

    def test_nested_lines_are_indented_per_level(self):
        inner = Directory("inner")
        inner.add(File("x.txt", 50))
        outer = Directory("outer")
        outer.add(inner)
        outer.add(File("y.txt", 150))
        self.assertEqual([
            "[outer]",
            "  [inner]",
            "    x.txt (50 KB)",
            "  y.txt (150 KB)",
        ], outer.lines())


if __name__ == "__main__":
    unittest.main()
