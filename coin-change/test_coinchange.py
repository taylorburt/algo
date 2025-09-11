import unittest
from coinchange import num_coins, min_coins

class TestCoinChange(unittest.TestCase):
    def test_num_coins_exact_coin(self):
        """Test when amount can be made with a single coin"""
        self.assertEqual(num_coins(25, [25, 10, 5, 1]), 1)  # Single quarter
        self.assertEqual(num_coins(10, [25, 10, 5, 1]), 1)  # Single dime
        self.assertEqual(num_coins(5, [25, 10, 5, 1]), 1)   # Single nickel
        self.assertEqual(num_coins(1, [25, 10, 5, 1]), 1)   # Single penny

    def test_num_coins_multiple_coins(self):
        """Test when multiple coins are needed"""
        self.assertEqual(num_coins(41, [25, 10, 5, 1]), 4)  # 1x25 + 1x10 + 1x5 + 1x1 = 4 coins
        self.assertEqual(num_coins(31, [25, 10, 5, 1]), 3)  # 1x25 + 1x5 + 1x1 = 3 coins
        self.assertEqual(num_coins(99, [25, 10, 5, 1]), 9)  # 3x25 + 2x10 + 4x1 = 9 coins

    def test_num_coins_zero_amount(self):
        """Test with zero amount"""
        self.assertEqual(num_coins(0, [25, 10, 5, 1]), 0)

    def test_min_coins_optimal_solution(self):
        """Test finding the minimum number of coins"""
        self.assertEqual(min_coins(31), 3)  # 1x25 + 1x5 + 1x1 = 3 coins
        self.assertEqual(min_coins(76), 4)  # 3x25 + 1x1 = 4 coins
        self.assertEqual(min_coins(41), 4)  # 1x25 + 1x10 + 1x5 + 1x1 = 4 coins

    def test_min_coins_edge_cases(self):
        """Test edge cases"""
        self.assertEqual(min_coins(0), 1)      # Edge case: zero amount
        self.assertEqual(min_coins(1), 1)      # Single penny
        self.assertEqual(min_coins(25), 1)     # Single quarter
        self.assertEqual(min_coins(26), 2)     # 1x25 + 1x1 = 2 coins

if __name__ == '__main__':
    unittest.main()
