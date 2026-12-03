import unittest
from day3 import parse_forest, has_forest_square, count_squares
from day3 import has_forest_rotated_square, count_rotated_squares

class TestTree(unittest.TestCase):

    def test_parse_forest(self):
        forest = parse_forest("""#...#
.....
.....
.....
#...#""")
        
        self.assertEqual(forest, {(0,0), (4,0), (0,4), (4,4)})

    def test_has_forest_square(self):
        forest = parse_forest("""#...#
.....
.....
.....
#...#""")
        self.assertEqual(has_forest_square(forest, (0,0),(4,4)), True )
        self.assertEqual(has_forest_square(forest, (0,0),(3,3)), False )

    def test_count_squares(self):
        forest1 = parse_forest("""#...#
.....
.....
.....
#...#""")
        self.assertEqual(count_squares(forest1), 1)

        forest2 = parse_forest(""".#..#
.....
.....
.#..#
.....""")
        self.assertEqual(count_squares(forest2), 1)

        forest3 = parse_forest(""".....
.....
.##..
.##..
.....""")
        self.assertEqual(count_squares(forest3), 1)

        forest4 = parse_forest("""#.###
.##.#
##.##
.#.#.
.##.#""")
        self.assertEqual(count_squares(forest4), 1)

        forest5 = parse_forest("""#..#
.##.
.##.
#..#""")
        self.assertEqual(count_squares(forest5), 2)

        forest6 = parse_forest("""#...#
.....
..#.#
.....
#.#.#""")
        self.assertEqual(count_squares(forest6), 2)

        forest7 = parse_forest("""#...#..
.......
..#...#
.......
#...#..
.......
..#...#""")
        self.assertEqual(count_squares(forest7), 2)

        forest8 = parse_forest(""".##..
.##.#
.....
#.##.
..##.""")
        self.assertEqual(count_squares(forest8), 2)

        forest9 = parse_forest("""#.#.#
.....
#.#.#
.....
#.#.#""")
        self.assertEqual(count_squares(forest9), 5)

        forest10 = parse_forest("""#####
#####
#####
#####
#####""")
        self.assertEqual(count_squares(forest10), 30)

    def test_has_forest_rotated_square(self):
        forest = parse_forest(""".#...
....#
.....
#....
...#.""")
        self.assertEqual(has_forest_rotated_square(forest,(1,0),(4,0)),False)
        self.assertEqual(has_forest_rotated_square(forest,(1,0),(4,1)),True)

    def test_count_rotated_squares(self):
        forest1 = parse_forest("""#...#
.....
.....
.....
#...#""")
        self.assertEqual(count_rotated_squares(forest1), 1)

        forest2 = parse_forest(""".#...
....#
.....
#....
...#.""")
        self.assertEqual(count_rotated_squares(forest2), 1)

        forest3 = parse_forest("""..#..
.....
#...#
.....
..#..""")
        self.assertEqual(count_rotated_squares(forest3), 1)

        forest4 = parse_forest("""....#..
.......
#......
.......
......#
.......
..#....""")
        self.assertEqual(count_rotated_squares(forest4), 1)

        forest5 = parse_forest("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""")
        self.assertEqual(count_rotated_squares(forest5), 6)

        forest6 = parse_forest("""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""")
        self.assertEqual(count_rotated_squares(forest6), 6)

        forest7 = parse_forest("""#.###
.##.#
##.##
.#.#.
.##.#""")
        self.assertEqual(count_rotated_squares(forest7), 5)

        forest8 = parse_forest("""#######
#######
#######
#######
#######
#######
#######""")
        self.assertEqual(count_rotated_squares(forest8), 196)



if __name__ == '__main__':
    unittest.main()