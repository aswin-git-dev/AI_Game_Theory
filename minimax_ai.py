import random
from utils import EMPTY, DRAW

def get_best_move(board, ai_player, human_player):
    best_score = -float('inf')
    best_move = None
    
    for r in range(3):
        for c in range(3):
            if board.grid[r][c] == EMPTY:
                board.grid[r][c] = ai_player
                score = minimax(board, 0, False, ai_player, human_player)
                board.grid[r][c] = EMPTY
                
                if score > best_score:
                    best_score = score
                    best_move = (r, c)
                    
    return best_move

def minimax(board, depth, is_maximizing, ai_player, human_player):
    winner, _ = board.get_winner()
    
    if winner == ai_player:
        return 10 - depth
    elif winner == human_player:
        return depth - 10
    elif winner == DRAW:
        return 0
        
    if is_maximizing:
        best_score = -float('inf')
        for r in range(3):
            for c in range(3):
                if board.grid[r][c] == EMPTY:
                    board.grid[r][c] = ai_player
                    score = minimax(board, depth + 1, False, ai_player, human_player)
                    board.grid[r][c] = EMPTY
                    best_score = max(best_score, score)
        return best_score
        
    else:
        best_score = float('inf')
        for r in range(3):
            for c in range(3):
                if board.grid[r][c] == EMPTY:
                    board.grid[r][c] = human_player
                    score = minimax(board, depth + 1, True, ai_player, human_player)
                    board.grid[r][c] = EMPTY
                    best_score = min(best_score, score)
        return best_score

def get_random_move(board):
    empty_cells = [(r, c) for r in range(3) for c in range(3) if board.grid[r][c] == EMPTY]
    return random.choice(empty_cells) if empty_cells else None
