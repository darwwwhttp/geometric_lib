import unittest
from square import area, perimeter


class SquareTestCase(unittest.TestCase):

    def test_area(self):
        result = area(5)
        self.assertEqual(result, 25)

    def test_perimeter(self):
        result = perimeter(5)
        self.assertEqual(result, 20)

    def test_zero_area(self):
        result = area(0)
        self.assertEqual(result, 0)

    def test_zero_perimeter(self):
        result = perimeter(0)
        self.assertEqual(result, 0)
