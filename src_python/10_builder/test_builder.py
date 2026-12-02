import unittest

from builder import QueryBuilder


class QueryBuilderTest(unittest.TestCase):

    def test_without_filter_has_no_where(self):
        query = QueryBuilder("users").build()
        self.assertEqual("SELECT * FROM users", query.sql)
        self.assertEqual((), query.params)

    def test_single_filter(self):
        query = QueryBuilder("users").where("role = ?", "ADMIN").build()
        self.assertEqual("SELECT * FROM users WHERE role = ?", query.sql)
        self.assertEqual(("ADMIN",), query.params)

    def test_two_filters_are_joined_with_and(self):
        query = (QueryBuilder("users")
                 .where("role = ?", "ADMIN")
                 .where("age >= ?", 18)
                 .build())
        self.assertEqual("SELECT * FROM users WHERE role = ? AND age >= ?", query.sql)
        self.assertEqual(("ADMIN", 18), query.params)

    def test_order_by_without_filter(self):
        query = QueryBuilder("users").order_by("name").build()
        self.assertEqual("SELECT * FROM users ORDER BY name", query.sql)

    def test_order_by_stays_at_the_end(self):
        query = (QueryBuilder("users")
                 .order_by("name")
                 .where("role = ?", "ADMIN")
                 .build())
        self.assertEqual("SELECT * FROM users WHERE role = ? ORDER BY name", query.sql)
        self.assertEqual(("ADMIN",), query.params)

    def test_steps_return_same_builder(self):
        builder = QueryBuilder("users")
        self.assertIs(builder, builder.where("role = ?", "ADMIN"))
        self.assertIs(builder, builder.order_by("name"))

    def test_later_steps_do_not_change_built_query(self):
        builder = QueryBuilder("users").where("role = ?", "ADMIN")
        first = builder.build()
        builder.where("age >= ?", 18)
        builder.build()
        self.assertEqual("SELECT * FROM users WHERE role = ?", first.sql)
        self.assertEqual(("ADMIN",), first.params)


if __name__ == "__main__":
    unittest.main()
