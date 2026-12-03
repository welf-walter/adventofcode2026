import unittest
from day3 import Tree, parse_forest, has_forest_square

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
        self.assertEqual(has_forest_square(forest, (0,0),(3,4)), False )


if __name__ == '__main__':
    unittest.main()