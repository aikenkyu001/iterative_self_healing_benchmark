import json

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class BoggleSolver:
    def __init__(self, board, dictionary):
        self.board = board
        self.rows = len(board)
        self.cols = len(board[0]) if self.rows > 0 else 0
        self.root = TrieNode()
        for word in dictionary:
            self._insert_word(word)
        self.result = set()

    def _insert_word(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def _dfs(self, r, c, node, current_word, visited):
        if r < 0 or r >= self.rows or c < 0 or c >= self.cols or visited[r][c]:
            return
        char = self.board[r][c]
        if char not in node.children:
            return
        visited[r][c] = True
        node = node.children[char]
        current_word += char
        if node.is_end_of_word:
            self.result.add(current_word)
        for dr, dc in [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.rows and 0 <= nc < self.cols:
                self._dfs(nr, nc, node, current_word, visited)
        visited[r][c] = False

    def solve(self):
        if not self.board:
            return []
        for r in range(self.rows):
            for c in range(self.cols):
                visited = [[False] * self.cols for _ in range(self.rows)]
                self._dfs(r, c, self.root, "", visited)
        return list(self.result)

def boggle_solver(board: list[list[str]], dictionary: list[str]) -> str:
    solver = BoggleSolver(board, dictionary)
    found_words = solver.solve()
    return json.dumps(found_words)