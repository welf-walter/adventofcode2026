import unittest
from day9 import add_traces

example = """...#..
......
F...F.
L..7..
......
...#.."""

class TestInstruction(unittest.TestCase):

    def test_add_lines(self):
        mainboard0 = example.split("\n")
        mainboard1 = add_traces(mainboard0)
        #print("\n".join(mainboard1))
        mainboard1exp = """F.7#F7
L.....
F..JF.
L..7..
F.....
L.J#LJ""".split("\n")
        self.assertEqual(mainboard1, mainboard1exp)
        mainboard2 = add_traces(mainboard1)
        mainboard2exp = """F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ""".split("\n")
        self.assertEqual(mainboard1, mainboard1exp)
        #print("\n".join(mainboard2))
        mainboard3 = add_traces(mainboard2)
        self.assertEqual(mainboard3, mainboard2)

if __name__ == '__main__':
    unittest.main()
