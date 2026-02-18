import unittest
from solution import Solution

class TestWordSearchII(unittest.TestCase):

    def run_test_case(self, name, board, words, expected):
        print(f"Running: {name}")
        solution = Solution()
        result = solution.word_search_ii(board, words)
        # Compare as sets to ignore order
        self.assertEqual(set(result), set(expected))
        print("SUCCESS")

    def test_example_1(self):
        board = [
            ["o", "a", "a", "n"],
            ["e", "t", "a", "e"],
            ["i", "h", "k", "r"],
            ["i", "f", "l", "v"]
        ]
        words = ["oath", "pea", "eat", "rain"]
        expected = ["eat", "oath"]
        self.run_test_case("Example 1", board, words, expected)

    def test_example_2(self):
        board = [
            ["a", "b"],
            ["c", "d"]
        ]
        words = ["abcb"]
        expected = []
        self.run_test_case("Example 2 (No match)", board, words, expected)
        
    def test_multiple_matches_from_same_path(self):
        board = [
            ["a", "p", "p"],
            ["l", "e", "l"],
            ["s", "e", "e"]
        ]
        words = ["app", "apple", "see"]
        expected = ["app", "apple", "see"]
        self.run_test_case("Multiple matches from same path", board, words, expected)

    def test_no_reuse_of_cell(self):
        board = [
            ["a", "b", "c"],
            ["d", "e", "f"],
            ["g", "h", "i"]
        ]
        words = ["abef", "aei"] # "aei" should not be possible if "e" can't be reused
        expected = ["abef"]
        self.run_test_case("No reuse of a cell in a word", board, words, expected)
        
    def test_empty_board_or_words(self):
        self.run_test_case("Empty words list", [["a"]], [], [])
        self.run_test_case("Empty board", [], ["a"], [])

    def test_complex_board(self):
        board = [
            ['b', 'a', 'a', 'b', 'a', 'b'],
            ['a', 'b', 'a', 'a', 'a', 'a'],
            ['a', 'b', 'a', 'a', 'b', 'b'],
            ['a', 'b', 'a', 'b', 'b', 'a'],
            ['a', 'a', 'b', 'b', 'a', 'b'],
            ['a', 'a', 'b', 'b', 'b', 'a'],
            ['a', 'a', 'b', 'a', 'a', 'b']
        ]
        words = ["aabbbb", "bbaabbb", "ababab", "bababa", "aaabbb", "bbb", "baa", "aaa", "aba", "baa", "baba", "bb", "ba", "b"]
        expected = ["aba", "ababab", "aaabbb", "baa", "baba", "b", "bb", "bbaabbb", "aabbbb", "aaa", "ba", "bbb", "bababa"]
        self.run_test_case("Complex board", board, words, expected)


if __name__ == '__main__':
    # A simple runner to print success/failure
    try:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestWordSearchII)
        runner = unittest.TextTestRunner()
        result = runner.run(suite)
        if result.wasSuccessful():
            print("\n__SUCCESS__")
        else:
            print("\n__FAILURE__")
    except Exception as e:
        print(f"An exception occurred: {e}")
        print("\n__FAILURE__")