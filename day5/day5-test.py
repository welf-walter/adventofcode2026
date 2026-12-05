import unittest
import day5
from day5 import parse_button

class TestBarcode(unittest.TestCase):

    def test_parse(self):

        s = "[9] [*9] [/2] [1->9] [oct] [bksp]"

        b = list(map(parse_button, s.split()))
        self.assertEqual(len(b), 6)

        self.assertTrue(isinstance(b[0], day5.DigitButton))
        self.assertEqual(b[0].digit, 9)

        self.assertTrue(isinstance(b[1], day5.MulButton))
        self.assertEqual(b[1].digit, 9)

        self.assertTrue(isinstance(b[2], day5.DivButton))
        self.assertEqual(b[2].digit, 2)

        self.assertTrue(isinstance(b[3], day5.ReplButton))
        self.assertEqual(b[3].old, 1)
        self.assertEqual(b[3].new, 9)

        self.assertTrue(isinstance(b[4], day5.OctButton))

        self.assertTrue(isinstance(b[5], day5.BkspButton))

if __name__ == '__main__':
    unittest.main()
