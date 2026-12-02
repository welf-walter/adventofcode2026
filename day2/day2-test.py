import unittest
from day2 import Color, color_at_position, goto, run_program, reorder_program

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

    def test_run_program(self):
        self.assertEqual(run_program("roygbv"), 11)
        self.assertEqual(run_program("vbgyor"), 30)
        self.assertEqual(run_program("vvvvvv"), 35)

    def test_reorder_program(self):
        self.assertEqual(reorder_program("rybryb"), 32)
        self.assertEqual(reorder_program("vrvbvg"), 33)
        self.assertEqual(reorder_program("groovyyoyo"), 55)
        self.assertEqual(reorder_program("roygbvroygbvroygbv"), 103)

if __name__ == '__main__':
    unittest.main()