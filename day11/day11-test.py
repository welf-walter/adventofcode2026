import unittest
from day11 import Instruction, Condition

example = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""

class TestInstruction(unittest.TestCase):

    def test_parse(self):
        lines = example.split("\n")
        for line in lines:
            #print(line)
            Instruction.parse(line)

        i0 = Instruction.parse(lines[0])
        self.assertEqual(i0, Instruction(False, 48, Condition(Condition.IS_LOWER, 460)))
        i1 = Instruction.parse(lines[1])
        self.assertEqual(i1, Instruction(True, 1538, None))

    def test_execute(self):
        i1 = Instruction.parse("acc = acc + 10 if acc < 100")
        self.assertEqual(i1.execute(90), 100)
        self.assertEqual(i1.execute(100), 100)

        lines = example.split("\n")
        instructions = list(map(Instruction.parse,lines))

        acc = 2026
        for i in instructions:
            acc = i.execute(acc)
        self.assertEqual(acc, 3545)

    def test_execute_inverse(self):
        i0a = Instruction.parse("acc = acc + 10")
        self.assertEqual(i0a.execute_inverse(100), [90])

        i0b = Instruction.parse("acc = 10 - acc")
        self.assertEqual(i0b.execute_inverse(100), [-90])

        i1 = Instruction.parse("acc = acc + 10 if acc < 100")
        self.assertEqual(i1.execute_inverse(100), [90, 100])

        lines = example.split("\n")
        instructions = list(map(Instruction.parse,lines))

        acc = 2026
        for i in instructions:
            acc = i.execute(acc)
        self.assertEqual(acc, 3545)


    def test_part2(self):
        lines = example.split("\n")
        instructions = list(map(Instruction.parse,lines))

        locations2026 = list()
        for start in range(1000):
            acc = start
            for i in instructions:
                acc = i.execute(acc)
            if acc == 2026:
                #print(start)
                locations2026.append(start)

        expected2026 = [412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
            448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
            478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507
        ]
        self.assertEqual(locations2026, expected2026)


if __name__ == '__main__':
    unittest.main()
