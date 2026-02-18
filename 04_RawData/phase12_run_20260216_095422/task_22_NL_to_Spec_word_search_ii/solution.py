import collections
from typing import List

class TrieNode:
    def __init__(self):
        self.children = collections.defaultdict(TrieNode)
        self.word = None  # Stores the word if this node is the end of a word

class Solution:
    def word_search_ii(self, board: List[List[str]], words: List[str]) -> List[str]:
        # 1. Trie Initialization and Building
        trie_root = TrieNode()
        for word in words:
            current_node = trie_root
            for char in word:
                current_node = current_node.children[char]
            current_node.word = word # Mark the end of a word

        # 2. Result Set
        result_words = set()

        # 3. Board Dimensions
        num_rows = len(board)
        num_cols = len(board[0])

        # 4. DFS Helper Function
        def dfs(row: int, col: int, current_trie_node: TrieNode):
            # Boundary and Visited Checks
            if not (0 <= row < num_rows and 0 <= col < num_cols) or board[row][col] == '#':
                return

            char = board[row][col]
            if char not in current_trie_node.children:
                return
            
            next_trie_node = current_trie_node.children[char]

            # Word Found Check
            if next_trie_node.word:
                result_words.add(next_trie_node.word)
                next_trie_node.word = None # Avoid duplicates by marking as found
            
            # Mark Visited (in-place modification)
            original_char = board[row][col]
            board[row][col] = '#'

            # Recursive Calls (Explore Neighbors)
            dfs(row + 1, col, next_trie_node)
            dfs(row - 1, col, next_trie_node)
            dfs(row, col + 1, next_trie_node)
            dfs(row, col - 1, next_trie_node)
            
            # Backtrack (Restore State)
            board[row][col] = original_char

        # 5. Main DFS Loop
        for r in range(num_rows):
            for c in range(num_cols):
                dfs(r, c, trie_root)
        
        # 6. Return
        return list(result_words)