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
    return '$' in node

def boggle_solver(board, dictionary):
    rows = len(board)
    cols = len(board[0])
    result = []
    trie = make_trie()
    
    for word in dictionary:
        trie_insert(trie, word)
    
    visited = [[False]*cols for _ in range(rows)]
    
    def backtrack(r, c, node, path, visited):
        if (r < 0 or r >= rows or c < 0 or c >= cols or visited[r][c]):
            return None
        
        char = board[r][c]
        curr_node = trie_get_child(node, char)
        if not curr_node:
            return None
        
        path += str(char)
        
        if trie_is_end_of_word(curr_node):
            result.append(path)
        
        visited[r][c] = True
        
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]:
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols):
                backtrack(nr, nc, curr_node, path, visited)
        
        visited[r][c] = False
    
    for r in range(rows):
        for c in range(cols):
            backtrack(r, c, trie, '', visited)
    
    return json.dumps(list(set(result)))