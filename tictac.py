board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
current_player = "X"


def check_winner():
    # All possible winning combinations
    win_combos = [
        [0, 1, 2],  # Top row
        [3, 4, 5],  # Middle row
        [6, 7, 8],  # Bottom row
        [0, 3, 6],  # Left column
        [1, 4, 7],  # Middle column
        [2, 5, 8],  # Right column
        [0, 4, 8],  # Diagonal 1
        [2, 4, 6]   # Diagonal 2
    ]
    
    # Check each combination
    for combo in win_combos:
        a, b, c = combo
        if board[a] == board[b] == board[c]:
            return board[a]  # Return 'X' or 'O'

    return None

def show_board():
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--+---+--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--+---+--")
    print(f"{board[6]} | {board[7]} | {board[8]}")

while True:
    show_board()
    move = int(input(f"Player {current_player}, choose a position: "))
    move = move-1 #Because a list starts at 0
    if board[move] != "X" and board[move] != "O":
        board[move] = current_player
    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"
    
    winner = check_winner()
    if winner:
        show_board()
        print(f"Player {winner} wins!")
        break

    flag_draw = True
    for place in board:
        if place != "X" and place != "O":
            flag_draw = False
    
    if flag_draw == True:
        show_board()
        print("It’s a draw!")
        break