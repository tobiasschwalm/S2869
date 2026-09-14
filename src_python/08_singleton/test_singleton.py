import unittest

from singleton import Counter


class SingletonTest(unittest.TestCase):

    def test_instance_is_not_none(self):
        self.assertIsNotNone(Counter.get_instance())

    def test_always_returns_same_instance(self):
        self.assertIs(Counter.get_instance(), Counter.get_instance())

    def test_shared_state_between_references(self):
        a = Counter.get_instance()
        b = Counter.get_instance()
        before = a.get_value()
        a.increment()
        a.increment()
        b.increment()
        self.assertEqual(before + 3, b.get_value())

    def test_constructor_is_guarded(self):
        Counter.get_instance()
        with self.assertRaises(RuntimeError, msg="Direkte Instanziierung muss RuntimeError werfen"):
            Counter()


if __name__ == "__main__":
    unittest.main()
