import unittest
from day10 import parse

example1 = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################"""

class TestRobots(unittest.TestCase):

    def test_parse(self):
        (mymap, robots,shelter) = parse(example1)
        expected = list(map(lambda c:c!="#", "#.#.#.#.###.#.#####"))
        self.assertEqual(mymap[2],expected)
        self.assertEqual(robots,[(1,1), (7,1), (13,1)])
        self.assertEqual(shelter, [(5,5), (11,5), (17,5)])

if __name__ == '__main__':
    unittest.main()
