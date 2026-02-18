import collections
import json

def word_ladder(beginWord, endWord, wordList):
    word_set = set(wordList)
    if endWord not in word_set:
        return json.dumps(0)
    
    queue = collections.deque([(beginWord, 1)])
    visited = {beginWord}
    
    while queue:
        current_word, level = queue.popleft()
        
        if current_word == endWord:
            return json.dumps(level)
        
        for i in range(len(current_word)):
            for char_code in range(ord('a'), ord('z') + 1):
                next_word_list = list(current_word)
                next_word_list[i] = chr(char_code)
                next_word = "".join(next_word_list)
                
                if next_word in word_set and next_word not in visited:
                    visited.add(next_word)
                    queue.append((next_word, level + 1))
    
    return json.dumps(0)