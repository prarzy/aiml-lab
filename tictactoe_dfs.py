
board = [[' ']*3 for _ in range(3)]

def print_board():
    for row in board:
        print('|'.join(row))
        print('-'*5)

def winner(p):
    for i in range(3):
        if all(x == p for x in board[i]) or all(board[j][i] == p for j in range(3)):   # to check row or column line
            return True
    return (board[0][0] == board[1][1] == board[2][2] == p or         # to check diagonal line
            board[0][2] == board[1][1] == board[2][0] == p)

def empty():
    return [(i,j) for i in range(3) for j in range(3) if board[i][j] == ' ']

def minimax(ai):
    if winner('x'): return 1
    if winner('O'): return -1
    if not empty(): return 0

    scores = []
    for i,j in empty():
        board[i][j] = 'x' if ai else 'O'
        scores.append(minimax(not ai))
        board[i][j] = ' '

    return max(scores) if ai else min(scores)

def best_move():
    best, move = -float('inf'), None
    for i,j in empty():
        board[i][j] = 'x'
        score = minimax(False)
        board[i][j] = ' '
        if score > best:
            best, move = score, (i,j)
    return move

while True:
    print_board()

    i,j = best_move()
    board[i][j] = 'x'
    print("AI plays:", i, j)
    print_board()

    if winner('x'):
        print("AI wins!")
        break
    if not empty():
        print("Draw!")
        break

    r,c = map(int, input("Enter row and column (0-2): ").split())

    if (r,c) not in empty():
        print("Invalid move!")
        continue

    board[r][c] = 'O'

    if winner('O'):
        print_board()
        print("You win!")
        break
