import unittest
from day2 import Color, color_at_position, goto

class TestColor(unittest.TestCase):

    def test_color_at_position(self):
        self.assertEqual(color_at_position(1), Color.ORANGE)
        self.assertEqual(color_at_position(10), Color.BLUE)

    def test_goto(self):
        pos = 0
        pos = goto(pos, Color.ORANGE)
        self.assertEqual(pos, 1)
        pos = goto(pos, Color.BLUE)
        self.assertEqual(pos, 1+3)
        pos = goto(pos, Color.BLUE)
        self.assertEqual(pos, 1+3+6)
        pos = goto(pos, Color.VIOLET)
        self.assertEqual(pos, 1+3+6+1)
        pos = goto(pos, Color.BLUE)
        self.assertEqual(pos, 1+3+6+1+5)

if __name__ == '__main__':
    unittest.main()