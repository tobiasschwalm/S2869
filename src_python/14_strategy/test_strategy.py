import unittest

from strategy import NoDiscount, Order, PercentageDiscount


class StrategyTest(unittest.TestCase):

    def test_no_discount_returns_value_unchanged(self):
        nd = NoDiscount()
        self.assertAlmostEqual(100.0, nd.apply(100.0))
        self.assertAlmostEqual(0.0, nd.apply(0.0))
        self.assertAlmostEqual(55.5, nd.apply(55.5))

    def test_percentage_discount_calculates_correctly(self):
        self.assertAlmostEqual(80.0, PercentageDiscount(20).apply(100.0))
        self.assertAlmostEqual(85.0, PercentageDiscount(15).apply(100.0))
        self.assertAlmostEqual(50.0, PercentageDiscount(50).apply(100.0))
        self.assertAlmostEqual(0.0, PercentageDiscount(100).apply(100.0))

    def test_order_delegates_to_strategy(self):
        order = Order()
        order.set_discount_strategy(NoDiscount())
        self.assertAlmostEqual(100.0, order.get_total(100.0))

        order.set_discount_strategy(PercentageDiscount(20))
        self.assertAlmostEqual(80.0, order.get_total(100.0))

    def test_strategy_can_be_changed_at_runtime(self):
        order = Order()
        order.set_discount_strategy(PercentageDiscount(20))
        self.assertAlmostEqual(80.0, order.get_total(100.0))

        order.set_discount_strategy(PercentageDiscount(15))
        self.assertAlmostEqual(85.0, order.get_total(100.0))


if __name__ == "__main__":
    unittest.main()
