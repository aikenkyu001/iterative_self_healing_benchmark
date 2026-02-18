import json

def run_tests():
    test_cases = [
        ([], {"A": [], "B": []}),
        ([1], {"A": [1], "B": []}),
        ([1, 2, 3], {"A": [1], "B": [2, 3]}),
        ([1, 2, 3, 4, 5, 6], {"A": [1, 4, 5, 6], "B": [2, 3]}),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], {"A": [1, 4, 5, 6], "B": [2, 3, 7, 8, 9, 10]}),
        ([0] * 15, {"A": [0,0,0,0,0,0,0,0,0], "B": [0,0,0,0,0,0]}),
        (list(range(20)), {"A": [0,3,4,5,10,11,12,13,14], "B": [1,2,6,7,8,9,15,16,17,18,19]})
    ]

    results = []
    for i, (input_list, expected_dict) in enumerate(test_cases):
        try:
            # The generated function returns a JSON string
            json_output = alternating_subsequence_processor(input_list)
            actual_dict = json.loads(json_output)
            
            # Sort lists for comparison to ignore order differences within A and B
            actual_dict['A'].sort()
            actual_dict['B'].sort()
            expected_dict['A'].sort()
            expected_dict['B'].sort()

            passed = (actual_dict == expected_dict)
            results.append({
                "test_case": i,
                "input": input_list,
                "expected": expected_dict,
                "actual": actual_dict,
                "passed": passed,
                "error": None
            })
        except Exception as e:
            results.append({
                "test_case": i,
                "input": input_list,
                "expected": expected_dict,
                "actual": None,
                "passed": False,
                "error": str(e)
            })
    
    all_passed = all(r["passed"] for r in results)
    
    if all_passed:
        print("SUCCESS")
    else:
        print("FAILURE")
        # Find the first failed test case and print its details in a machine-readable format
        for r in results:
            if not r['passed']:
                print(f"__FAILED_TEST_INPUT__:{json.dumps(r['input'])}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(r['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{json.dumps(r['actual'])}")
                break # Only print the first failure


if __name__ == "__main__":
    run_tests()
