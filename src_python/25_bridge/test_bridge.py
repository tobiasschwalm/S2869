import unittest

from bridge import Blue, Circle, Red, Square


class BridgeTest(unittest.TestCase):

    def test_circle_contains_shape_and_color(self):
        result = Circle(Red()).draw()
        self.assertIsNotNone(result)
        self.assertIn("kreis", result.lower(), f"Ergebnis soll 'Kreis' enthalten: {result}")
        self.assertIn("rot", result, f"Ergebnis soll Farbe enthalten: {result}")

    def test_square_contains_shape_and_color(self):
        result = Square(Blue()).draw()
        self.assertIsNotNone(result)
        self.assertIn("quadrat", result.lower(), f"Ergebnis soll 'Quadrat' enthalten: {result}")
        self.assertIn("blau", result, f"Ergebnis soll Farbe enthalten: {result}")

    def test_same_shape_with_different_colors_produces_different_output(self):
        self.assertNotEqual(Circle(Red()).draw(), Circle(Blue()).draw())

    def test_same_color_with_different_shapes_produces_different_output(self):
        self.assertNotEqual(Circle(Red()).draw(), Square(Red()).draw())


if __name__ == "__main__":
    unittest.main()
