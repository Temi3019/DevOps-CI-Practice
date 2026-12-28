
import unittest

from app import greet, calculate_price


class TestApplication(unittest.TestCase):

    def test_greeting(self):
        result = greet("Lateef")
        self.assertEqual(
            result,
            "Hello, Lateef! Welcome to DevOps."
        )

    def test_calculate_price(self):
        result = calculate_price(5000000, 500000)
        self.assertEqual(result, 5500000)


if __name__ == "__main__":
    unittest.main()

