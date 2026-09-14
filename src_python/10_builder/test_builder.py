import unittest

from builder import PersonBuilder


class PersonBuilderTest(unittest.TestCase):

    def test_builds_complete_object(self):
        p = (PersonBuilder()
             .name("Alice")
             .phone("+49111222333")
             .email("alice@example.com")
             .build())
        self.assertIsNotNone(p)
        self.assertEqual("Alice", p.name)
        self.assertEqual("+49111222333", p.phone)
        self.assertEqual("alice@example.com", p.email)

    def test_builds_without_optional_phone(self):
        p = PersonBuilder().name("Bob").email("bob@example.com").build()
        self.assertEqual("Bob", p.name)
        self.assertIsNone(p.phone)
        self.assertEqual("bob@example.com", p.email)

    def test_fluent_setters_return_self(self):
        b = PersonBuilder()
        self.assertIs(b, b.name("X"))
        self.assertIs(b, b.phone("+49000"))
        self.assertIs(b, b.email("x@x.de"))

    def test_independent_builder_instances_are_different_objects(self):
        a = PersonBuilder().name("A").build()
        b = PersonBuilder().name("B").build()
        self.assertIsNot(a, b)
        self.assertEqual("A", a.name)
        self.assertEqual("B", b.name)


if __name__ == "__main__":
    unittest.main()
