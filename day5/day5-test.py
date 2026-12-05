import unittest
import day5
from day5 import parse_button

class TestBarcode(unittest.TestCase):

    def test_parse(self):
        b1 = parse_button("[9]")
        self.assertTrue(isinstance(b1, day5.DigitButton))
        self.assertEqual(b1.digit, 9)

        b2 = parse_button("[*9]")
        self.assertTrue(isinstance(b2, day5.MulButton))
        self.assertEqual(b2.digit, 9)

        b3 = parse_button("[/2]")
        self.assertTrue(isinstance(b3, day5.DivButton))
        self.assertEqual(b3.digit, 2)

        b4 = parse_button("[1->9]")
        self.assertTrue(isinstance(b4, day5.ReplButton))
        self.assertEqual(b4.old, 1)
        self.assertEqual(b4.new, 9)

        b5 = parse_button("[oct]")
        self.assertTrue(isinstance(b5, day5.OctButton))

        b6 = parse_button("[bksp]")
        self.assertTrue(isinstance(b6, day5.BkspButton))

if __name__ == '__main__':
    unittest.main()
