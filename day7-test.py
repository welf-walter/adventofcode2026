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
        lines = example.split("\n")
        self.assertEqual(parse(lines[0]), AbsoluteInstruction("A", 10606, 13707))
        self.assertEqual(parse(lines[1]), RelativeInstruction("B", +17, -161, "A"))
        self.assertEqual(parse(lines[2]), RelativeInstruction("C", -91, +60, "D"))
        self.assertEqual(parse(lines[3]), AbsoluteInstruction("E", 10379, 13888))
        self.assertEqual(parse(lines[4]), RelativeInstruction("G", 0, 0, "H"))
        self.assertEqual(parse(lines[5]), BetweenInstruction("SHOVEL", "F", "C"))
        self.assertEqual(parse(lines[6]), AbsoluteInstruction("F", 9960, 13817))
        self.assertEqual(parse(lines[7]), BetweenInstruction("D", "E", "B"))

        instructions = day7.parse_all(example)
        self.assertEqual(parse(lines[4]), instructions["G"])

    def test_coordinates(self):
        instructions = day7.parse_all(example)
        mem = day7.Memory()
        self.assertEqual(instructions["A"].coordinates(mem, instructions), (10606,13707))
        self.assertEqual(instructions["B"].coordinates(mem, instructions), (10623,13546))
        self.assertEqual(instructions["SHOVEL"].coordinates(mem, instructions), (10185,13797))

if __name__ == '__main__':
    unittest.main()
