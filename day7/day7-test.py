import unittest
import day7
from day7 import Instruction, AbsoluteInstruction, RelativeInstruction, BetweenInstruction
from day7 import parse

example = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

class TestInstruction(unittest.TestCase):

    def test_parse(self):
        self.assertTrue(AbsoluteInstruction("A", 10606, 13707) == AbsoluteInstruction("A", 10606, 13707))
        self.assertEqual(AbsoluteInstruction("A", 10606, 13707), AbsoluteInstruction("A", 10606, 13707))

        lines = example.split("\n")
        print(parse(lines[0]))
        self.assertTrue(parse(lines[0]) == AbsoluteInstruction("A", 10606, 13707))
        self.assertEqual(parse(lines[0]), AbsoluteInstruction("A", 10606, 13707))
        self.assertEqual(parse(lines[1]), RelativeInstruction("B", +17, -161, "A"))
        self.assertEqual(parse(lines[2]), RelativeInstruction("C", -91, +60, "D"))
        self.assertEqual(parse(lines[3]), AbsoluteInstruction("E", 10379, 13888))
        self.assertEqual(parse(lines[4]), RelativeInstruction("G", 0, 0, "H"))
        self.assertEqual(parse(lines[5]), BetweenInstruction("SHOVEL", "F", "C"))
        self.assertEqual(parse(lines[6]), AbsoluteInstruction("F", 9960, 13817))
        self.assertEqual(parse(lines[7]), BetweenInstruction("D", "E", "B"))

if __name__ == '__main__':
    unittest.main()
