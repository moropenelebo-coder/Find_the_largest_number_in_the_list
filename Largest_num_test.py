import unittest

# Function to test
def largest_num(numbers):
    return max(numbers)


class TestLargestNum(unittest.TestCase):

    # Test 1: Normal ascending list
    def test_normal_list(self):
        self.assertEqual(largest_num([1, 2, 3, 4, 5]), 5)

    # Test 2: Unordered list
    def test_unordered_list(self):
        self.assertEqual(largest_num([10, 3, 99, 25]), 99)

    # Test 3: Negative numbers
    def test_negative_numbers(self):
        self.assertEqual(largest_num([-10, -5, -1, -20]), -1)

    # Test 4: Single element list
    def test_single_element(self):
        self.assertEqual(largest_num([42]), 42)

    # Test 5: Mixed positive and negative numbers
    def test_mixed_numbers(self):
        self.assertEqual(largest_num([-10, 0, 5, 3, -2]), 5)


if __name__ == "__main__":
    unittest.main()