import json
from collections import deque

def make_set(somelist):
    return set(somelist)

def set_contains(a, b):
    return b in a

def set_add(a, b):
    a.add(b)

def make_queue():
    return deque()

def enqueue(q, i):
    q.append(i)

def dequeue(q):
    return q.popleft()

def queue_is_empty(q):
    return not q

def string_to_list(s):
    return list(s)

def list_to_string(l):
    return "".join(l)

def char_code(c):
    return ord(c)

def code_char(c):
    return chr(c)

def set_element(l, i, v):
    l[i] = v

def word_ladder(beginWord, endWord, wordList):
    word_set = make_set(wordList)
    if not set_contains(word_set, endWord):
        return json.dumps(0)
    queue = make_queue()
    enqueue(queue, [beginWord, 1])
    visited = make_set([beginWord])
    while not queue_is_empty(queue):
        current_pair = dequeue(queue)
        current_word = current_pair[0]
        level = current_pair[1]
        if current_word == endWord:
            return json.dumps(level)
        for i in range(len(current_word)):
            for char_code_val in range(ord('a'), ord('z') + 1):
                next_word_list = list(current_word)
                set_element(next_word_list, i, chr(char_code_val))
                next_word = "".join(next_word_list)
                if set_contains(word_set, next_word) and not set_contains(visited, next_word):
                    set_add(visited, next_word)
                    enqueue(queue, [next_word, level + 1])
    return json.dumps(0)