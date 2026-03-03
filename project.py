# Tic Tac Toe Game (2 Players)

# Create empty board
board = [" " for i in range(9)]


# Function to print board
def display_board():
    print("\n")
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print("\n")


# Function to check win
def check_win(player):
    win_positions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]  # diagonals
    ]

    for pos in win_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]] == player:
            return True
    return False


# Function to check tie
def check_tie():
    return " " not in board


# Player symbol choice
player1 = input("Player 1 choose X or O: ").upper()
if player1 == "X":
    player2 = "O"
else:
    player2 = "X"

current_player = player1

# Game loop
while True:
    display_board()

    move = int(input(f"Player {current_player}, enter position (1-9): ")) - 1

    if board[move] != " ":
        print("Position already taken! Try again.")
        continue

    board[move] = current_player

    # Check win
    if check_win(current_player):
        display_board()
        print(f"Player {current_player} wins!")
        break

    # Check tie
    if check_tie():
        display_board()
        print("It's a tie!")
        break

    # Switch player
    if current_player == player1:
        current_player = player2
    else:
        current_player = player1