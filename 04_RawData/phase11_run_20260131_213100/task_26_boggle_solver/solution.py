import heapq
import json

def safe_get_2d(list_, r, c, default):
    if r < len(list_) and c < len(list_[r]):
        return list_[r][c]
    else:
        return default

def pq_push(pq, item):
    heapq.heappush(pq, item)

def pq_pop(pq):
    return heapq.heappop(pq)

def pq_is_empty(pq):
    return not pq

class Node:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children if children is not None else []

def make_trie():
    return {}

def trie_insert(trie, word):
    node = trie
    for char in word:
        if char not in node:
            node[char] = {}
        node = node[char]
    node['$'] = True

def trie_get_child(node, char):
    return node.get(char, None)

def trie_is_end_of_word(node):
    return '$' in node

def boggle_solver(board, dictionary):
    rows = len(board)
    cols = len(board[0])
    result = []
    trie = make_trie()
    for word in dictionary:
        trie_insert(trie, word)

    def backtrack(r, c, node, path, visited):
        if r < 0 or r >= rows or c < 0 or c >= cols or visited[r][c]:
            return

        char = board[r][c]
        curr_node = trie_get_child(node, char)
        if curr_node is None:
            return

        path += char
        if trie_is_end_of_word(curr_node):
            result.append(path)

        visited[r][c] = True

        backtrack(r + 1, c, curr_node, path, visited)
        backtrack(r - 1, c, curr_node, path, visited)
        backtrack(r, c + 1, curr_node, path, visited)
        backtrack(r, c - 1, curr_node, path, visited)
        backtrack(r + 1, c + 1, curr_node, path, visited)
        backtrack(r + 1, c - 1, curr_node, path, visited)
        backtrack(r - 1, c + 1, curr_node, path, visited)
        backtrack(r - 1, c - 1, curr_node, path, visited)

        visited[r][c] = False

    for r in range(rows):
        for c in range(cols):
            visited = [[False for _ in range(cols)] for _ in range(rows)]
            backtrack(r, c, trie, "", visited)

    return json.dumps(list(set(result)))