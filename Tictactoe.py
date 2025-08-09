board = ["-", "-", "-",
          "-", "-", "-",
          "-", "-", "-"]
current_player = "X"
winner = None
gamerunning = True
def print_board():
    print(board[0] + "|" + board[1] + "|" + board[2])
    print(board[3] + "|" + board[4] + "|" + board[5])
    print(board[6] + "|" + board[7] + "|" + board[8])   
def player_input(board):
    player = int(input("Enter a number between 1-9: ")) 
    if player >= 1 and player <= 9 and board[player - 1] == "-":
        board[player - 1] = current_player
    else:
        print("player already occupied the spot")
while gamerunning:
    print_board()
    player_input(board)
    if board[0] == board[1] == board[2] != "-" or \
       board[3] == board[4] == board[5] != "-" or \
       board[6] == board[7] == board[8] != "-" or \
       board[0] == board[3] == board[6] != "-" or \
       board[1] == board[4] == board[7] != "-" or \
       board[2] == board[5] == board[8] != "-" or \
       board[0] == board[4] == board[8] != "-" or \
       board[2] == board[4] == board[6] != "-":
        winner = current_player
        gamerunning = False
    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"
    if winner is not None:
        print_board()
        print("The winner is " + winner + "!")
