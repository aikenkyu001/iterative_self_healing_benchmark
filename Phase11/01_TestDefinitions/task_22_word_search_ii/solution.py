import json

# --- Trie functions ---
def make_trie():
    return {}

def trie_insert(trie, word):
    node = trie
    for char in word:
        if not any(key == char for key in node.keys()):
            node[char] = {}
        node = node[char]
    node['$'] = True

def trie_get_child(node, char):
    return node.get(char, None)

def trie_is_end_of_word(node):
    return '$' in node and node['$']

def trie_mark_as_not_end_of_word(node):
    node['$'] = False

# --- Word Search II function ---
def word_search_ii(board, words):
    rows = len(board)
    cols = len(board[0])
    result = []
    trie = make_trie()

    for word in words:
        trie_insert(trie, word)

    def backtrack(r, c, node, path):
        if (r < 0 or r >= rows or c < 0 or c >= cols):
            return None  # Out of bounds
        
        char = board[r][c]
        
        curr_node = trie_get_child(node, char)

        if curr_node is None:
            return None  # Not in trie
        
        path += str(char)

        if trie_is_end_of_word(curr_node):
            result.append(path)
            trie_mark_as_not_end_of_word(curr_node)
        
        # Mark current cell as visited
        original_char = board[r][c]
        board[r][c] = '#'

        # Explore neighbors
        backtrack(r + 1, c, curr_node, path)
        backtrack(r - 1, c, curr_node, path)
        backtrack(r, c + 1, curr_node, path)
        backtrack(r, c - 1, curr_node, path)

        # Unmark current cell
        board[r][c] = original_char

    for r in range(rows):
        for c in range(cols):
            backtrack(r, c, trie, "")

    return json.dumps(result)