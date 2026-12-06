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
        self.assertEqual(lights, set(range(1,10)))
        self.assertEqual(len(connections), 12)
        self.assertEqual(connections[8], (9,2))
        self.assertEqual(connections[9], (9,4))

    def test_count_neighbours(self):
        (lights, connections) = parse_manual(manual)
        n = day6.count_neighbours(lights,connections)
        self.assertEqual(n[4], day6.Edge)
        self.assertEqual(n[1], day6.Border)
        self.assertEqual(n[6], day6.Inside)

    def test_get_border_lights(self):
        (lights, connections) = parse_manual(manual)
        n = day6.count_neighbours(lights,connections)
        borders = day6.get_border_lights(connections, n)
        self.assertEqual(borders, {4,9,2,1,5,3,8,7})

if __name__ == '__main__':
    unittest.main()
