import heapq
import json

def safe_get_2d(list_, r, c, default):
    return (list_[r][c] if r < len(list_) and c < len(list_[r]) else default)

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

def trie_mark_as_not_end_of_word(node):
    node['$'] = False

def word_search_ii(board, words):
    rows = len(board)
    cols = len(board[0])
    result = []
    trie = make_trie()
    for word in words:
        trie_insert(trie, word)

    def backtrack(r, c, node, path):
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        char = board[r][c]
        curr_node = trie_get_child(node, char)
        if curr_node is None:
            return
        path += char
        if trie_is_end_of_word(curr_node):
            if path not in result:
                result.append(path)
            trie_mark_as_not_end_of_word(curr_node)
        original_char = board[r][c]
        board[r][c] = '#'
        backtrack(r + 1, c, curr_node, path)
        backtrack(r - 1, c, curr_node, path)
        backtrack(r, c + 1, curr_node, path)
        backtrack(r, c - 1, curr_node, path)
        board[r][c] = original_char

    for r in range(rows):
        for c in range(cols):
            backtrack(r, c, trie, "")
    return json.dumps(result)