import math
from nicegui import ui

# --- LOGIC SECTION ---
def get_best_move(board):
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == "":
            board[i] = "O" # AI is O
            score = minimax(board, 0, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    return move

def minimax(board, depth, is_maximizing):
    # 1. Check if the game is over
    if check_winner(board, "O"): return 10 - depth
    if check_winner(board, "X"): return depth - 10
    if " " not in board: return 0 

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, depth + 1, False)
                board[i] = " " 
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf    
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, depth + 1, True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score
    
def check_winner(board, player):
    """
    Check if given player (X or O) has won
    The board is a list of 9 strings.
    """
    winning_permutations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # Columns
        [0, 4, 8], [2, 4, 6]             # Diagonals
    ]
    
    for perm in winning_permutations:
        # If all three indices in a condition match the player, they win
        if board[perm[0]] == board[perm[1]] == board[perm[2]] == player:
            return True
    return False

def is_board_full(board):
    return " " not in board

# --- UI & INTERACTION SECTION ---
class Game:
    def __init__(self):
        self.board = [" "] * 9
        self.buttons = []
        self.status = None

    def make_move(self, i):
        if self.board[i] == " " and not self.check_game_over():
            self.update_square(i, "X")

            if not self.check_game_over():
                ui.timer(0.5, self.ai_turn, once = True)

    def ai_turn(self):
        best_score = -math.inf
        move = None 
        for i in range(9):
            if self.board[i] == " ":
                self.board[i] = "O"
                score = minimax(self.board, 0, False)
                self.board[i] = " " 
                if score > best_score:
                    best_score = score
                    move = i
        if move is not None:
            self.update_square(move, "O")
            self.check_game_over()
    
    def update_square(self, i, player):
        self.board[i] = player
        self.buttons[i].text = player
        self.buttons[i].props(f'color={"primary" if player == "X" else "negative"}')

    def check_game_over(self):
        if check_winner(self.board, "X"):
            self.status.set_text("What! You won???")
            return True
        if check_winner(self.board, "O"):
            self.status.set_text("AI wins! Feel free to try again.")
            return True
        if " " not in self.board:
            self.status.set_text("It's a Draw! Try again!")
            return True
        return False

    def reset(self):
        self.board = [" "] * 9
        for btn in self.buttons:
            btn.text = ""
            btn.props('color=grey')
        self.status.set_text("Your turn! You are X.")

# --- APP LAYOUT ---
game = Game()

with ui.column().classes('w-full items-center mt-10'):
    ui.label('Unbeatable Tic-Tac-Toe').classes('text-4xl font-bold mb-4')
    game.status = ui.label('Your turn! You are X.').classes('text-xl mb-4')

    with ui.grid(columns=3).classes('gap-2'):
        for i in range(9):
            btn = ui.button('', on_click=lambda e, idx=i: game.make_move(idx))
            btn.classes('w-24 h-24 text-2xl').props('color=grey')
            game.buttons.append(btn)

    ui.button('Reset Game', on_click=game.reset).classes('mt-8')

ui.run()
