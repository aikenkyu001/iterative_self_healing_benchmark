import json
import collections

def word_ladder(beginWord, endWord, wordList):
  """
  Finds the length of the shortest word ladder from beginWord to endWord using words from wordList.

  Args:
    beginWord: The starting word.
    endWord: The target word.
    wordList: A list of valid words.

  Returns:
    The length of the shortest word ladder, or 0 if no ladder exists.
  """
  word_set = set(wordList)
  if endWord not in word_set:
    return json.dumps(0)
  queue = collections.deque()
  queue.append([beginWord, 1])
  visited = set([beginWord])
  while queue:
    current_pair = queue.popleft()
    current_word = current_pair[0]
    level = current_pair[1]
    if current_word == endWord:
      return json.dumps(level)
    for i in range(len(current_word)):
      for char_code in range(ord('a'), ord('z') + 1):
        next_word_list = list(current_word)
        next_word_list[i] = chr(char_code)
        next_word = "".join(next_word_list)
        if next_word in word_set and next_word not in visited:
          visited.add(next_word)
          queue.append([next_word, level + 1])
  return json.dumps(0)