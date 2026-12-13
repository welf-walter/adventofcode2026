import unittest
from day12 import Room, parse

example = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##"""

class TestRoom(unittest.TestCase):

    def test_parse(self):
        rooms = parse(example)
        self.assertEqual(len(rooms), 4)
        self.assertEqual(list(rooms), list("Tt92"))
        self.assertEqual(rooms["2"].recursive[1], list("222t2"))
        self.assertEqual(rooms["2"].mundane[1], [False, True, True, False, False]) # "#..##"


if __name__ == '__main__':
    unittest.main()
