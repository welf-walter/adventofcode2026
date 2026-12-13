import unittest
from functools import reduce
import day10
from day10 import parse_region, parse, move_robot_to_shelter, move_robots_to_shelter

example1 = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################"""

example2 = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""

class TestRobots(unittest.TestCase):

    def test_parse(self):
        (mymap, robots,shelter) = parse_region(example1)
        expected = list(map(lambda c:c!="#", "#.#.#.#.###.#.#####"))
        self.assertEqual(mymap[2],expected)
        self.assertEqual(robots,[(1,1), (7,1), (13,1)])
        self.assertEqual(shelter, [(5,5), (11,5), (17,5)])

    def test_move_robot_to_shelter(self):
        (mymap, robots,shelter) = parse_region(example1)
        c0 = move_robot_to_shelter(robots[0], shelter, mymap)
        self.assertEqual(c0, 8)
        c1 = move_robot_to_shelter(robots[1], shelter, mymap)
        self.assertEqual(c1, 8)
        c2 = move_robot_to_shelter(robots[2], shelter, mymap)
        self.assertEqual(c2, 12)

    def test_move_robots_to_shelter(self):
        (mymap, robots,shelter) = parse_region(example1)
        c = move_robots_to_shelter(robots, shelter, mymap)
        self.assertEqual(c, 8+8+12)
        self.assertEqual(day10.calc_region_costs((mymap, robots, shelter)), 8+8+12)

        regions = parse(example2)
        region_costs = map(day10.calc_region_costs, regions)
        self.assertEqual(reduce(lambda agg,val:agg*val, region_costs), 28*36*48)

if __name__ == '__main__':
    unittest.main()
