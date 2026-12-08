import unittest
from day8 import parse, extend

example = """Seed: abcde
Password start: 60
Password length: 8"""

class TestInstruction(unittest.TestCase):

    def test_parse(self):
        (seed, pwstart, pwlen) = parse(example)
        self.assertEqual(seed, "abcde")
        self.assertEqual(pwstart, 60)
        self.assertEqual(pwlen, 8)

if __name__ == '__main__':
    unittest.main()
