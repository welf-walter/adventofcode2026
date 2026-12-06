import unittest
import day6
from day6 import parse_manual

manual = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

class TestBarcode(unittest.TestCase):

    def test_parse(self):

        (lights, connections) = parse_manual(manual)
        self.assertEqual(lights, list(range(1,10)))
        self.assertEqual(len(connections), 12)
        self.assertEqual(connections[8], (9,2))
        self.assertEqual(connections[9], (9,4))

if __name__ == '__main__':
    unittest.main()
