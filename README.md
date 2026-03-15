# Tic Tac Toe using Game Theory (Minimax AI)

This project is a fully-featured **Tic Tac Toe** game implemented in Python with a graphical interface. It introduces Game Theory optimization, demonstrating how algorithms predict and analyze optimal moves in finite, perfect-information zero-sum games.

## Features Added
- **Human vs Human (PvP)** & **Human vs AI (PvE)** modes.
- Configurable **Minimax "Hard" Difficulty** and Random "Easy" Difficulty.
- Fully working scoreboard parsing games iteratively.
- Clickable Tkinter interface.
- Post-match highlighting of winning rows/columns/diagonals.

## Installation & Execution

To run the project locally, ensure you have Python 3 installed. No external dependencies are needed, as Tkinter is typically shipped with Python natively.

1. Navigate to this directory via terminal:
```bash
cd "d:/sem 6/AI/AI PROJECT/TicTacToe_GameTheory"
```
2. Execute the python game:
```bash
python main.py
```

## Game Theory Concepts Utilized

### 1. Minimax Algorithm
The heart of the AI's "Hard Mode" uses the **Minimax Algorithm**, an integral part of decision theory applied in Game Theory. It simulates all potential paths a match could take down to terminal states (win, loss, or draw).
Because Tic Tac Toe features "perfect information" (meaning no elements of chance apply once a move is made, unlike poker) and represents a "zero-sum" environment (any advantage one player gains means the other loses mathematically), Minimax can map out the entire decision tree.

### 2. Game Tree & State Nodes
The algorithm looks at every empty cell and envisions future game states. It creates a **Game Tree**:
- Node: A distinct arrangement of Xs, Os, and blank elements.
- Edge: A decision mapping transitions between nodes. 
Because the grid contains at maximum 9 squares, the entire sequence maxes at roughly 9 factorial (9! ~ $3.6 \times 10^5$) nodes. Given overlapping boards and early terminations, practical valid configurations are around 5,478.

### 3. Evaluation Function & Optimal Strategy
Minimax works recursively by shifting evaluation limits:
- When it's the AI's turn, it's the "Maximizer," striving towards terminal nodes scored highly `(+10)`.
- When simulating the human opponent's response, it's the "Minimizer," striving recursively for `(-10)`.
Additionally, the algorithm is modified using a `depth` variable. An evaluation output of `10 - depth` ensures the algorithm strictly prioritizes winning in fewer steps and losing in maximum steps over an arbitrary delay.

### 4. Complexity
- **Time Complexity:** $O(b^d)$ where *b* is the branching factor (available squares remaining) bounding toward $O(9!)$. In practice, because it analyzes such a tiny possibility space, it runs iteratively instantly.
- **Space Complexity:** $O(d)$ where space relies purely on recursive trace stack length, evaluating to maximum 9 arrays.

## Gameplay Example

* Start game set to `Human vs AI` and `Hard` setting.
* Human plays `X` in Center `(1,1)`.
* Minimax maps Game Tree, realizes responding optimally avoids a fork play, and plays `O` in Top-Left `(0,0)`.
* Regardless of subsequent plays, AI identifies unloseable vectors forcing either an eventual draw or capitalizing upon a human misplay utilizing recursive foresight.

## Module Structure Recap
- `main.py` -> Encapsulates GUI, states, event handlers
- `game_board.py` -> Independent array validation and state detection 
- `minimax_ai.py` -> Game theory iteration utilizing recursion loops
- `utils.py` -> Immutable helper settings
