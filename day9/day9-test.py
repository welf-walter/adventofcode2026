import unittest
from day9 import add_traces, add_all_traces, calculate_costs

example = """...#..
......
F...F.
L..7..
......
...#.."""

class TestInstruction(unittest.TestCase):

    def test_add_lines(self):
        mainboard0 = example.split("\n")
        (mainboard1, _) = add_traces(mainboard0)
        #print("\n".join(mainboard1))
        mainboard1exp = """F.7#F7
L.....
F..JF.
L..7..
F.....
L.J#LJ""".split("\n")
        self.assertEqual(mainboard1, mainboard1exp)
        (mainboard2, _) = add_traces(mainboard1)
        mainboard2exp = """F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ""".split("\n")
        self.assertEqual(mainboard2, mainboard2exp)
        #print("\n".join(mainboard2))
        (mainboard3, changes) = add_traces(mainboard2)
        self.assertEqual(mainboard3, mainboard2)
        self.assertEqual(changes, 0)

    def test_calculate_costs(self):
        costs1 = calculate_costs("""F-7
|#|
L-J""".split("\n"))
        self.assertEqual(costs1, 50104)

        mb2 = add_all_traces("""..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........""".split("\n"))
        #print("\n".join(mb2))
        self.assertEqual(mb2, """F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J""".split("\n"))
        costs2 = calculate_costs(mb2)
        self.assertEqual(costs2, 1853455)

if __name__ == '__main__':
    unittest.main()
