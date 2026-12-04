import unittest

from src.validation import validate_total


class TestInvoiceValidation(unittest.TestCase):

    def test_valid_invoice(self):
        result = validate_total(2, 1000, 360, 2360)
        self.assertEqual(result, "Valid")

    def test_incorrect_invoice(self):
        result = validate_total(2, 1000, 360, 2500)
        self.assertEqual(result, "Needs Review")


if __name__ == "__main__":
    unittest.main()