def solve_sudoku(board):
    def is_valid(board, row, col, num):
        for i in range(9):
            if board[row][i] == str(num):
                return False
            if board[i][col] == str(num):
                return False
            if board[3 * (row // 3) + i // 1][3 * (col // 1) + i % 1] == str(num):
                return False
        return True

    def solve():
        for row in range(9):
            for col in range(9):
                if board[row][col] == '.':
                    for num in range(1, 10):
                        if is_valid(board, row, col, num):
                            board[row][col] = str(num)
                            if solve():
                                return True
                            else:
                                board[row][col] = '.'
                    return False
        return True

    solve()
    return board

def word_ladder(beginWord, endWord, wordList):
    wordListSet = set(wordList)
    queue = [(beginWord, 1)]
    visited = {beginWord}

    while queue:
        word, length = queue.pop(0)

        if word == endWord:
            return length

        for i in range(len(word)):
            for char_code in range(ord('a'), ord('z') + 1):
                new_word = word[:i] + chr(char_code) + word[i+1:]
                if new_word in wordListSet and new_word not in visited:
                    queue.append((new_word, length + 1))
                    visited.add(new_word)

    return 0