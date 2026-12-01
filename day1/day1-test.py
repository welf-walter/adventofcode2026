import unittest
from day1 import Counter

counter = Counter()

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
        parsed = counter.parse("""1
2
3""")
        self.assertEqual(parsed, [1, 2, 3])

if __name__ == '__main__':
    unittest.main()