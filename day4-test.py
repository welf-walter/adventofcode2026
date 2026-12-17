import unittest
from day4 import generate_barcode, barcode_matches, find_minimal_instruction, find_matching_instruction

class TestBarcode(unittest.TestCase):

    def test_generate_barcode(self):
        barcode = generate_barcode("rgb", 10)
        self.assertEqual(barcode, "rgbrgbrgbr")

    def test_barcode_matches(self):
        self.assertTrue(barcode_matches("vrv", "?rv"))
        self.assertFalse(barcode_matches("vrv", "orv"))
        self.assertTrue(barcode_matches("ovyvoovy", "o??v???y"))
        self.assertFalse(barcode_matches("ovyvoovo", "o??v???y"))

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

    def test_find_matching_instruction(self):
        self.assertEqual(find_matching_instruction(2, "orv"), None)
        self.assertEqual(find_matching_instruction(3, "orv"), "orv")
        self.assertEqual(find_matching_instruction(1, "vrv"), None)
        self.assertEqual(find_matching_instruction(2, "vrv"), "vr")
        self.assertEqual(find_matching_instruction(1, "rrr"), "r")
        self.assertEqual(find_matching_instruction(2, "rrr"), "rr")
        self.assertEqual(find_matching_instruction(1, "?rv"), None)
        self.assertEqual(find_matching_instruction(2, "?rv"), "vr")


if __name__ == '__main__':
    unittest.main()
