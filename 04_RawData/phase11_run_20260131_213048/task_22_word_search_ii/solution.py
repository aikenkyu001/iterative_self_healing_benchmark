import json
from collections import defaultdict
import heapq

class Node:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children if children is not None else []

def make_trie():
    return defaultdict(dict)

def trie_insert(trie, word):
    node = trie
    for char in word:
        if char not in node:
            node[char] = make_trie()
        node = node[char]
    node['$'] = True

def trie_get_child(node, char):
    return node.get(char, None)

def trie_is_end_of_word(node):
    return '$' in node and node['$']

def word_search_ii(board, words):
    rows = len(board)
    cols = len(board[0])
    result = []
    trie = make_trie()
    for word in words:
        trie_insert(trie, word)

    def backtrack(r, c, node, path):
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return None
        char = board[r][c]
        curr_node = trie_get_child(node, char)
        if curr_node is None:
            return None
        path += str(char)

        if trie_is_end_of_word(curr_node):
            result.append(path)
            trie_mark_as_not_end_of_word(curr_node)
        else:
            board[r][c] = '#'
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                backtrack(nr, nc, curr_node, path)
            board[r][c] = char

    for r in range(rows):
        for c in range(cols):
            backtrack(r, c, trie, '')
    return json.dumps(result)