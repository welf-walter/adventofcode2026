import unittest
from day4 import generate_barcode

class TestBarcode(unittest.TestCase):

    def test_generate_barcode(self):
        barcode = generate_barcode("rgb", 10)
        self.assertEqual(barcode, "rgbrgbrgbr")

if __name__ == '__main__':
    unittest.main()
