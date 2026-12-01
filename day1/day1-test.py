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

counter = Counter()

class TestCounter(unittest.TestCase):

    def test_parse(self):
        parsed1 = counter.parse("""1
2
3""")
        self.assertEqual(parsed1, [1, 2, 3])

        parsed2 = counter.parse(input)
        self.assertEqual(len(parsed2), 27-6)

    def test_count_ids(self):
        map = Counter.countIds([1,2,2,3,3,3])
        self.assertEqual(map,{1:1,2:2,3:3})

if __name__ == '__main__':
    unittest.main()