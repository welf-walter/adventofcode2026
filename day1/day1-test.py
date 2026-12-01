import unittest
from day1 import Counter

input = '''57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76'''

class TestCounter(unittest.TestCase):

    def test_parse(self):
        parsed1 = Counter.parse("""1
2
3""")
        self.assertEqual(parsed1, [1, 2, 3])

        parsed2 = Counter.parse(input)
        self.assertEqual(len(parsed2), 27-6)

    def test_count_ids(self):
        map = Counter.countIds([1,2,2,3,3,3])
        self.assertEqual(map,{1:1,2:2,3:3})

    def test_getThreeMostCommonIds(self):
        (a,b,c) = Counter.getThreeMostCommonIds([1,2,2,3,3,3,4,4,4,4,4,4,5])
        self.assertEqual((a,b,c), (4,3,2))

        (a,b,c) = Counter.getThreeMostCommonIds(Counter.parse(input))
        self.assertEqual(sorted((a,b,c)), sorted((76, 57, 43)))

    def test_getThreeLeastCommonIds(self):
        (a,b,c) = Counter.getThreeLeastCommonIds([1,2,2,3,3,3,4,4,4,4,4,4,5])
        self.assertEqual((a,b,c), (1,5,2))

        (a,b,c) = Counter.getThreeLeastCommonIds(Counter.parse(input))
        self.assertEqual(sorted((a,b,c)), sorted((45, 78, 55)))


if __name__ == '__main__':
    unittest.main()