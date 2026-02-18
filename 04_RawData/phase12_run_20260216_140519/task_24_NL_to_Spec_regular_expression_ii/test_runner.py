import unittest
from solution import regex_match

class TestRegexMatch(unittest.TestCase):

    def run_test_case(self, name, s, p, expected):
        print(f"Running: {name}")
        result = regex_match(s, p)
        self.assertEqual(result, expected)
        print("SUCCESS")

    def test_simple_matches(self):
        self.run_test_case("Exact match", "aa", "aa", True)
        self.run_test_case("Simple mismatch", "aa", "a", False)
        
    def test_dot_character(self):
        self.run_test_case("Dot matches any char", "ab", ".b", True)
        self.run_test_case("Dot matches any char 2", "ac", "a.", True)
        self.run_test_case("Multiple dots", "abc", "...", True)
        self.run_test_case("Dot mismatch", "a", ".b", False)

    def test_star_character_zero_or_more(self):
        self.run_test_case("Star for zero occurrences", "aab", "c*a*b", True)
        self.run_test_case("Star for multiple occurrences", "aa", "a*", True)
        self.run_test_case("Star with dot", "ab", ".*", True)
        self.run_test_case("Star with dot 2", "mississippi", "mis*is*ip*.", True)
        self.run_test_case("Star at beginning", "a", "*a", False) # Invalid pattern, but should handle gracefully
        
    def test_complex_cases(self):
        self.run_test_case("Complex 1", "mississippi", "mis*is*ip*.", True)
        self.run_test_case("Complex 2", "ab", ".*c", False)
        self.run_test_case("Complex 3", "aaa", "a*a", True)
        self.run_test_case("Complex 4", "aaa", "ab*a*c*a", True)

    def test_empty_strings_and_patterns(self):
        self.run_test_case("Empty string, empty pattern", "", "", True)
        self.run_test_case("Empty string, non-empty pattern", "", "a*", True)
        self.run_test_case("Empty string, non-empty pattern false", "", "a", False)
        self.run_test_case("Non-empty string, empty pattern", "a", "", False)
        self.run_test_case("Empty string, complex pattern", "", ".*", True)

if __name__ == '__main__':
    # A simple runner to print success/failure
    try:
        suite = unittest.TestLoader().loadTestsFromTestCase(TestRegexMatch)
        runner = unittest.TextTestRunner()
        result = runner.run(suite)
        if result.wasSuccessful():
            print("\n__SUCCESS__")
        else:
            print("\n__FAILURE__")
    except Exception as e:
        print(f"An exception occurred: {e}")
        print("\n__FAILURE__")