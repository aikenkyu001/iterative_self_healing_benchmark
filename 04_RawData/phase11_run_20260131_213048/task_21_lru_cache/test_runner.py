import sys
import json

try:
    from solution import lru_cache
except ImportError:
    def lru_cache(capacity):
        print("FAILURE: Function 'lru_cache' not found.", file=sys.stderr)
        # Return a dummy implementation that always returns -1 for get, and None for put.
        class DummyLRU:
            def get(self, key): return -1
            def put(self, key, value): pass
        return DummyLRU()

def run_tests():
    # Helper to create and interact with the LRU cache
    def create_lru_cache_instance(capacity):
        # lru_cache function returns a list like [["get", get_func], ["put", put_func]]
        # We need to extract these
        funcs_list = lru_cache(capacity)
        lru_instance = {}
        for item in funcs_list:
            if item[0] == "get":
                lru_instance["get"] = item[1]
            elif item[0] == "put":
                lru_instance["put"] = item[1]
        return lru_instance

    test_cases = [
        {
            "name": "Basic LRU Operations",
            "capacity": 2,
            "actions": [
                {"op": "put", "key": 1, "value": 1},
                {"op": "put", "key": 2, "value": 2},
                {"op": "get", "key": 1, "expected": 1},  # returns 1
                {"op": "put", "key": 3, "value": 3},  # LRU key 2 is evicted
                {"op": "get", "key": 2, "expected": -1}, # returns -1 (not found)
                {"op": "put", "key": 4, "value": 4},  # LRU key 1 is evicted
                {"op": "get", "key": 1, "expected": -1}, # returns -1 (not found)
                {"op": "get", "key": 3, "expected": 3},  # returns 3
                {"op": "get", "key": 4, "expected": 4}   # returns 4
            ]
        },
        {
            "name": "Update Existing Key",
            "capacity": 2,
            "actions": [
                {"op": "put", "key": 1, "value": 1},
                {"op": "put", "key": 2, "value": 2},
                {"op": "put", "key": 1, "value": 10}, # Update key 1, moves to front
                {"op": "put", "key": 3, "value": 3},  # LRU key 2 is evicted
                {"op": "get", "key": 2, "expected": -1}, # returns -1
                {"op": "get", "key": 1, "expected": 10}  # returns 10
            ]
        },
        {
            "name": "Capacity 1",
            "capacity": 1,
            "actions": [
                {"op": "put", "key": 1, "value": 100},
                {"op": "get", "key": 1, "expected": 100},
                {"op": "put", "key": 2, "value": 200}, # Evicts key 1
                {"op": "get", "key": 1, "expected": -1},
                {"op": "get", "key": 2, "expected": 200}
            ]
        },
        {
            "name": "Get moves to front",
            "capacity": 3,
            "actions": [
                {"op": "put", "key": 1, "value": 10},
                {"op": "put", "key": 2, "value": 20},
                {"op": "put", "key": 3, "value": 30},
                {"op": "get", "key": 1, "expected": 10}, # Key 1 moves to front
                {"op": "put", "key": 4, "value": 40}, # LRU key 2 is evicted
                {"op": "get", "key": 2, "expected": -1},
                {"op": "get", "key": 3, "expected": 30},
                {"op": "get", "key": 1, "expected": 10}
            ]
        }
    ]

    all_passed = True
    for test in test_cases:
        sys.stdout.write(f"Running test: {test['name']}\n")
        lru = create_lru_cache_instance(test["capacity"])
        if not lru:
            all_passed = False
            sys.stdout.write("FAILURE: LRU instance not created.\n")
            break

        current_test_passed = True
        for action in test["actions"]:
            if action["op"] == "put":
                lru["put"](action["key"], action["value"])
            elif action["op"] == "get":
                actual = lru["get"](action["key"])
                if actual != action["expected"]:
                    current_test_passed = False
                    sys.stdout.write(f"FAILURE: Test '{test['name']}' failed for get({action['key']}). Expected {action['expected']}, got {actual}\n")
                    all_passed = False
                    break
        if not current_test_passed:
            break
    
    if all_passed:
        sys.stdout.write("SUCCESS\n")
    else:
        sys.stdout.write("FAILURE\n")

if __name__ == "__main__":
    run_tests()
