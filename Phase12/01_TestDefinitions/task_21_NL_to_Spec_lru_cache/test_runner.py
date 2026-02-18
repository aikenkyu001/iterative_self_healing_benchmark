import unittest
from solution import LRUCache

class TestLRUCache(unittest.TestCase):

    def test_basic_operations(self):
        print("Running: Basic Operations")
        cache = LRUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)
        self.assertEqual(cache.get(1), 1)
        cache.put(3, 3)  # evicts key 2
        self.assertEqual(cache.get(2), -1)
        cache.put(4, 4)  # evicts key 1
        self.assertEqual(cache.get(1), -1)
        self.assertEqual(cache.get(3), 3)
        self.assertEqual(cache.get(4), 4)
        print("SUCCESS")

    def test_update_value_and_usage(self):
        print("Running: Update Value and Usage")
        cache = LRUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)
        self.assertEqual(cache.get(1), 1) # 1 is now most recently used
        cache.put(2, 22) # update value of 2, 2 is now most recently used
        self.assertEqual(cache.get(2), 22)
        cache.put(3, 3) # evicts key 1 (least recently used)
        self.assertEqual(cache.get(1), -1)
        self.assertEqual(cache.get(2), 22)
        self.assertEqual(cache.get(3), 3)
        print("SUCCESS")

    def test_capacity_one(self):
        print("Running: Capacity One")
        cache = LRUCache(1)
        cache.put(1, 1)
        self.assertEqual(cache.get(1), 1)
        cache.put(2, 2) # evicts 1
        self.assertEqual(cache.get(1), -1)
        self.assertEqual(cache.get(2), 2)
        print("SUCCESS")
        
    def test_get_nonexistent(self):
        print("Running: Get Nonexistent")
        cache = LRUCache(2)
        cache.put(1, 1)
        self.assertEqual(cache.get(2), -1)
        print("SUCCESS")

if __name__ == '__main__':
    # A simple runner to print success/failure
    try:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestLRUCache)
        runner = unittest.TextTestRunner()
        result = runner.run(suite)
        if result.wasSuccessful():
            print("\n__SUCCESS__")
        else:
            print("\n__FAILURE__")
    except Exception as e:
        print(f"An exception occurred: {e}")
        print("\n__FAILURE__")