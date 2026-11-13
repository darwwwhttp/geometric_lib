import unittest
import math
from circle import area, perimeter


class CircleTestCase(unittest.TestCase):

    def test_area(self):
        result = area(3)
        self.assertAlmostEqual(result, 9 * math.pi)

    def test_perimeter(self):
        result = perimeter(3)
        self.assertAlmostEqual(result, 6 * math.pi)

    def test_zero_area(self):
        result = area(0)
        self.assertEqual(result, 0)

    def test_zero_perimeter(self):
        result = perimeter(0)
        self.assertEqual(result, 0)
