import unittest
from solution import trapping_rain_water_ii

class TestTrappingRainWaterII(unittest.TestCase):

    def run_test_case(self, name, height_map, expected):
        print(f"Running: {name}")
        result = trapping_rain_water_ii(height_map)
        self.assertEqual(result, expected)
        print("SUCCESS")

    def test_example_1(self):
        height_map = [
            [1, 4, 3, 1, 3, 2],
            [3, 2, 1, 3, 2, 4],
            [2, 3, 3, 2, 3, 1]
        ]
        expected = 4
        self.run_test_case("Example 1", height_map, expected)

    def test_example_2(self):
        height_map = [
            [3, 3, 3, 3, 3],
            [3, 2, 2, 2, 3],
            [3, 2, 1, 2, 3],
            [3, 2, 2, 2, 3],
            [3, 3, 3, 3, 3]
        ]
        expected = 10
        self.run_test_case("Example 2 (Bowl)", height_map, expected)
        
    def test_no_trapped_water_flat(self):
        height_map = [
            [5, 5, 5],
            [5, 5, 5]
        ]
        expected = 0
        self.run_test_case("Flat surface", height_map, expected)
        
    def test_no_trapped_water_slope(self):
        height_map = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        expected = 0
        self.run_test_case("Sloped surface", height_map, expected)
        
    def test_complex_map(self):
        height_map = [
            [12, 13, 1, 12],
            [13, 4, 13, 12],
            [13, 8, 10, 12],
            [12, 13, 12, 12],
            [13, 13, 13, 13]
        ]
        expected = 14
        self.run_test_case("Complex map", height_map, expected)
        
    def test_small_map(self):
        height_map = [[1]]
        expected = 0
        self.run_test_case("Single cell map", height_map, expected)
        
    def test_two_by_two(self):
        height_map = [
            [2, 2],
            [2, 2]
        ]
        expected = 0
        self.run_test_case("2x2 flat map", height_map, expected)

if __name__ == '__main__':
    # A simple runner to print success/failure
    try:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestTrappingRainWaterII)
        runner = unittest.TextTestRunner()
        result = runner.run(suite)
        if result.wasSuccessful():
            print("\n__SUCCESS__")
        else:
            print("\n__FAILURE__")
    except Exception as e:
        print(f"An exception occurred: {e}")
        print("\n__FAILURE__")