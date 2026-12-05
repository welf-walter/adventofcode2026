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

    def test_push(self):
        s = "[3] [*11] [/7] [1->8] [0->8] [oct] [bksp]"

        b = list(map(parse_button, s.split()))

        self.assertEqual(b[0].push(0), 3)
        self.assertEqual(b[0].push(3), 33)
        self.assertEqual(b[1].push(0), 0)
        self.assertEqual(b[1].push(123), 1353)
        self.assertEqual(b[2].push(118), 16)
        self.assertEqual(b[2].push(16), 2)
        self.assertEqual(b[3].push(101), 808)
        self.assertEqual(b[4].push(0), 8)
        self.assertEqual(b[5].push(123), 173)
        self.assertEqual(b[5].push(173), 255)
        self.assertEqual(b[6].push(26), 2)
        self.assertEqual(b[6].push(2), 0)

    def test_push_any_three_buttons(self):
        s = "[9] [*9] [/2] [1->9] [oct] [bksp]"
        buttons = list(map(parse_button, s.split()))
        displays = day5.push_any_three_buttons(buttons)
        self.assertEqual(displays, [0,1,2,4,5,8,9,11,13,36,40,49,81,89,99,119,121,143,729,819,891,999])

    def test_push_any_buttons(self):
        s = "[9] [*9] [/2] [1->9] [oct] [bksp]"
        buttons = list(map(parse_button, s.split()))
        displays = day5.push_any_buttons(buttons)
        self.assertEqual(sum(displays), 35332647)


if __name__ == '__main__':
    unittest.main()
