from utils import PLAYER_X, PLAYER_O, EMPTY, DRAW

class Board:
    def __init__(self):
        self.grid = [[EMPTY for _ in range(3)] for _ in range(3)]
        
    def make_move(self, r, c, player):
        if self.grid[r][c] == EMPTY:
            self.grid[r][c] = player
            return True
        return False

    def is_full(self):
        for row in self.grid:
            if EMPTY in row:
                return False
        return True

    def get_winner(self):
        for r in range(3):
            if self.grid[r][0] == self.grid[r][1] == self.grid[r][2] != EMPTY:
                return self.grid[r][0], [(r, 0), (r, 1), (r, 2)]
        
        for c in range(3):
            if self.grid[0][c] == self.grid[1][c] == self.grid[2][c] != EMPTY:
                return self.grid[0][c], [(0, c), (1, c), (2, c)]
                
        if self.grid[0][0] == self.grid[1][1] == self.grid[2][2] != EMPTY:
            return self.grid[0][0], [(0, 0), (1, 1), (2, 2)]
            
        if self.grid[0][2] == self.grid[1][1] == self.grid[2][0] != EMPTY:
            return self.grid[0][2], [(0, 2), (1, 1), (2, 0)]
            
        if self.is_full():
            return DRAW, []
            
        return None, []
        
    def reset(self):
        self.grid = [[EMPTY for _ in range(3)] for _ in range(3)]
