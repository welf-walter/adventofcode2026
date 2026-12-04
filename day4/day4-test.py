import unittest
from day4 import generate_barcode, barcode_matches, find_minimal_instruction

class TestBarcode(unittest.TestCase):

    def test_generate_barcode(self):
        barcode = generate_barcode("rgb", 10)
        self.assertEqual(barcode, "rgbrgbrgbr")

    def test_barcode_matches(self):
        self.assertEqual(barcode_matches("vrv", "?rv"),(True,3))
        self.assertEqual(barcode_matches("vrv", "orv"),(False,0))
        self.assertEqual(barcode_matches("oro", "orv"),(False,2))
        self.assertEqual(barcode_matches("ovyvoovy", "o??v???y"),(True,8))
        self.assertEqual(barcode_matches("ovyvoovo", "o??v???y"),(False,7))

    def test_find_minimal_instruction(self):
        self.assertEqual(find_minimal_instruction("orv"), "orv")
        self.assertEqual(find_minimal_instruction("vrv"), "vr")
        self.assertEqual(find_minimal_instruction("rrr"), "r")
        self.assertEqual(find_minimal_instruction("?rv"), "vr")

        self.assertEqual(find_minimal_instruction("rgbrgbrgbr"), "rgb")
        self.assertEqual(len(find_minimal_instruction("o??v???y")), 5)
        self.assertEqual(len(find_minimal_instruction("??bg?v??")), 4)
        self.assertEqual(find_minimal_instruction("??b?????"), "b")
        self.assertEqual(find_minimal_instruction("???"), "r")


if __name__ == '__main__':
    unittest.main()
