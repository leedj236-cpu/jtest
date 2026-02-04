import unittest
from gugudan import get_gugudan

class TestGugudan(unittest.TestCase):
    def test_get_gugudan(self):
        result = get_gugudan()
        # Check if it starts with 2단
        self.assertIn("--- 2단 ---", result)
        # Check if it ends with 9단 results
        self.assertIn("9 x 9 = 81", result)
        # Check if it contains some intermediate values
        self.assertIn("5 x 5 = 25", result)
        self.assertIn("7 x 8 = 56", result)

        # Check number of lines approximately
        # (9 lines per dan + 2 header/newline lines) * 8 dans (2 to 9)
        lines = result.strip().split('\n')
        self.assertTrue(len(lines) >= 8 * 10)

if __name__ == "__main__":
    unittest.main()
