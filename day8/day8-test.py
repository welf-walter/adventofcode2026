import unittest
from day8 import parse, extend, find_password, find_password_index

example = """Seed: abcde
Password start: 60
Password length: 8"""

class TestInstruction(unittest.TestCase):

    def test_parse(self):
        (seed, pwstart, pwlen) = parse(example)
        self.assertEqual(seed, "abcde")
        self.assertEqual(pwstart, 60)
        self.assertEqual(pwlen, 8)

    def test_extend(self):
        s = "abcde"
        s = extend(s,1)
        self.assertEqual(s, "abcdea")
        s = extend(s,2)
        self.assertEqual(s, "abcdeacb")
        s = extend(s,3)
        self.assertEqual(s, "abcdeacbedc")
        s = extend(s,4)
        self.assertEqual(s, "abcdeacbedccaed")
        s = extend(s,5)
        self.assertEqual(s, "abcdeacbedccaedebcae")
        s = extend(s,6)
        self.assertEqual(s, "abcdeacbedccaedebcaecdebca")
        s = extend(s,7)
        self.assertEqual(s, "abcdeacbedccaedebcaecdebcaaccdebc")
        s = extend(s,8)
        self.assertEqual(s, "abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb")
        s = extend(s,9)
        self.assertEqual(s, "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde")
        s = extend(s,10)
        self.assertEqual(s, "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd")
        s = extend(s,11)
        self.assertEqual(s, "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc")

    def test_find_password(self):
        (seed, pwstart, pwlen) = parse(example)
        pw = find_password(seed, pwstart, pwlen)
        self.assertEqual(pw, "dceacbed")

    def test_find_password_index(self):
        (seed, pwstart, pwlen) = parse(example)
        for index in range(1,10):
            pw = find_password(seed, index+len(seed), 1)
            pwindex = find_password_index(seed, index+len(seed))
            self.assertEqual(pw, seed[pwindex-1])

if __name__ == '__main__':
    unittest.main()
