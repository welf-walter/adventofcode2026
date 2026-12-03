import unittest
from day3 import Tree, parse_forest

class TestTree(unittest.TestCase):

    def test_parse_forest(self):
        forest = parse_forest("""#...#
.....
.....
.....
#...#""")
        
        self.assertEqual(forest, [(0,0), (4,0), (0,4), (4,4)])

if __name__ == '__main__':
    unittest.main()