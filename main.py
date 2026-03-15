import tkinter as tk
from tkinter import messagebox
from game_board import Board
from minimax_ai import get_best_move, get_random_move
from utils import PLAYER_X, PLAYER_O, EMPTY, DRAW, MODE_PVP, MODE_PVE, DIFF_EASY, DIFF_HARD

class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe - Game Theory")
        self.root.geometry("400x550")
        self.root.resizable(False, False)
        
        self.board = Board()
        self.current_player = PLAYER_X
        self.scores = {PLAYER_X: 0, PLAYER_O: 0, DRAW: 0}
        
        self.mode_var = tk.StringVar(value=MODE_PVE)
        self.diff_var = tk.StringVar(value=DIFF_HARD)
        
        self.create_widgets()
        self.update_status()

    def create_widgets(self):
        settings_frame = tk.Frame(self.root, pady=10)
        settings_frame.pack(fill=tk.X)
        
        mode_menu = tk.OptionMenu(settings_frame, self.mode_var, MODE_PVP, MODE_PVE, command=self.reset_game)
        mode_menu.config(font=("Arial", 10))
        mode_menu.pack(side=tk.LEFT, padx=10)
        
        diff_menu = tk.OptionMenu(settings_frame, self.diff_var, DIFF_EASY, DIFF_HARD, command=self.reset_game)
        diff_menu.config(font=("Arial", 10))
        diff_menu.pack(side=tk.LEFT, padx=10)
        
        score_frame = tk.Frame(self.root, pady=5)
        score_frame.pack(fill=tk.X)
        
        self.score_label = tk.Label(score_frame, text="", font=("Arial", 12))
        self.score_label.pack()
        self.update_scoreboard()
        
        self.status_label = tk.Label(self.root, text="", font=("Arial", 14, "bold"), pady=10)
        self.status_label.pack()
        
        self.grid_frame = tk.Frame(self.root, bg="black")
        self.grid_frame.pack(pady=10)
        
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        for r in range(3):
            for c in range(3):
                btn = tk.Button(self.grid_frame, text="", font=("Arial", 36, "bold"), width=3, height=1,
                                command=lambda req_r=r, req_c=c: self.on_cell_click(req_r, req_c))
                btn.grid(row=r, column=c, padx=1, pady=1)
                self.buttons[r][c] = btn
                
        bottom_frame = tk.Frame(self.root, pady=10)
        bottom_frame.pack(fill=tk.X)
        
        reset_btn = tk.Button(bottom_frame, text="Restart Game", font=("Arial", 12), command=self.reset_game)
        reset_btn.pack()

    def update_scoreboard(self):
        self.score_label.config(
            text=f"Score - Player X: {self.scores[PLAYER_X]} | Player O: {self.scores[PLAYER_O]} | Draws: {self.scores[DRAW]}"
        )

    def update_status(self):
        self.status_label.config(text=f"Current Turn: {self.current_player}")

    def on_cell_click(self, r, c):
        if self.board.grid[r][c] != EMPTY:
            return 
            
        winner, _ = self.board.get_winner()
        if winner:
            return 
            
        self.board.make_move(r, c, self.current_player)
        self.update_ui()
        
        if self.check_game_over():
            return
            
        self.current_player = PLAYER_O if self.current_player == PLAYER_X else PLAYER_X
        self.update_status()
        
        if self.mode_var.get() == MODE_PVE and self.current_player == PLAYER_O:
            self.root.after(200, self.ai_move)

    def ai_move(self):
        winner, _ = self.board.get_winner()
        if winner:
            return
            
        move = None
        if self.diff_var.get() == DIFF_HARD:
            move = get_best_move(self.board, ai_player=PLAYER_O, human_player=PLAYER_X)
        else:
            move = get_random_move(self.board)
            
        if move:
            r, c = move
            self.board.make_move(r, c, self.current_player)
            self.update_ui()
            
            if self.check_game_over():
                return
                
            self.current_player = PLAYER_X
            self.update_status()

    def update_ui(self):
        for r in range(3):
            for c in range(3):
                val = self.board.grid[r][c]
                color = "blue" if val == PLAYER_X else "red" if val == PLAYER_O else "black"
                self.buttons[r][c].config(text=val, fg=color)

    def check_game_over(self):
        winner, combo = self.board.get_winner()
        if winner:
            if winner == DRAW:
                self.status_label.config(text="Game Over! It's a Draw!")
                self.scores[DRAW] += 1
            else:
                self.status_label.config(text=f"Game Over! Player {winner} Wins!")
                self.scores[winner] += 1
                
                for r, c in combo:
                    self.buttons[r][c].config(bg="#FFF68F")
            
            self.update_scoreboard()
            return True
        return False

    def reset_game(self, *args):
        self.board.reset()
        self.current_player = PLAYER_X
        
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(text="", bg="SystemButtonFace")
                
        self.update_ui()
        self.update_status()

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeApp(root)
    root.mainloop()
