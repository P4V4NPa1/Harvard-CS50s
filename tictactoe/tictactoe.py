"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    xcount = 0
    ocount = 0
    ecount = 0
    for row in board:
        for cell in row:
            if cell == X:
                xcount+=1
            if cell == O:
                ocount +=1
            if cell == EMPTY:
                ecount+=1
    if ecount == 0:
        return None
    if xcount>ocount:
        return O
    else:
        return X
    raise NotImplementedError


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    possiblePlaces = set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                possiblePlaces.add((i, j))
    return possiblePlaces
    raise NotImplementedError


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    cboard = copy.deepcopy(board)
    i,j = action
    cboard[i][j] = player(board)
    return cboard
    raise NotImplementedError


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for x in range(3):
        if board[x][0]==board[x][1] and board[x][2]==board[x][1]:
            if board[x][0]==X:
                return X
            if board[x][0]==O:
                return O
    for y in range(3):
        if board[0][y]==board[1][y] and board[2][y]==board[1][y]:
            if board[0][y]==X:
                return X
            if board[0][y]==O:
                return O
    if board[1][1]==board[2][2] and board[2][2]==board[0][0]:
        if board[0][0]==X:
                return X
        if board[0][0]==O:
                return O
    if board[2][0]==board[1][1] and board[0][2]==board[1][1]:
            if board[1][1]==X:
                    return X
            if board[1][1]==O:
                    return O
    return EMPTY
    raise NotImplementedError


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) is not None:
        return True
    if len(actions(board)) == 0:
        return True
    return False
    raise NotImplementedError


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if winner(board)==X:
        return 1
    if winner(board)==O:
        return -1
    if winner(board)==EMPTY:
        return 0
    raise NotImplementedError

def max_value(board):
    if terminal(board):
        return utility(board)
    v = float("-inf")
    for action in actions(board):
        v = max(v, min_value(result(board, action)))
    return v

def min_value(board):
    if terminal(board):
        return utility(board)
    v = float("inf")
    for action in actions(board):
        v = min(v, max_value(result(board, action)))
    return v
     
def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
         return None
    current_player = player(board)
    if current_player == X:
        bestmove = -9999
        bestAction= None
        for action in actions(board):
            move = min_value(result(board, action))
            if bestmove<move:
                bestmove = move
                bestAction = action
    else:
        bestmove = 9999
        bestAction = None
        for action in actions(board):
            move = max_value(result(board, action))
            if bestmove>move:
                bestmove = move
                bestAction = action
    return bestAction
            

    raise NotImplementedError
