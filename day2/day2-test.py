import unittest
from day2 import Color, color_at_position

class TestColor(unittest.TestCase):

    def test_color_at_position(self):
        self.assertEqual(color_at_position(1), Color.ORANGE)
        self.assertEqual(color_at_position(10), Color.BLUE)

if __name__ == '__main__':
    unittest.main()