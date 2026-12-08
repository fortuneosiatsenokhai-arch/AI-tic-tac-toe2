import random
board=[" "," "," ",
       " "," "," ",
       " "," "," ",]

def draw_board():
    print()
    print(" "+ board[0] +" | " + board[1] + " | " + board[2])
    print("---+---+---")
    print(" "+ board[3] +" | " + board[4] + " | " + board[5])
    print("---+---+---")
    print(" "+ board[6] +" | " + board[7] + " | " + board[8])
    print()

def check_winner(player):
    winning_positions=[
        [0, 1, 2],[3, 4, 5],[6, 7, 8],
        [0, 3, 6],[1, 4, 7],[2, 5, 8],
        [0, 4, 8],[2, 4, 6]
    ]
    for position in winning_positions:
        if(board[position[0]]==player and
            board[position[1]]==player and
            board[position[2]]==player):
            return True
    return False

def player_move():
    while True:
        try:
            move = int(input("Choose a position (1-9): "))
            if move < 1 or move > 9:
                print("Choose a number between 1 and 9.")
            elif board[move - 1] != " ":
                print("That position is already taken!")
            else:
                board[move - 1] = "X"
                break
        except ValueError:
            print("Please enter a valid number.")

def computer_move():
    print("computer Thinking....")
    available_positions=[]
    for i in range (9):
        if board[i]==" ":
            available_positions.append(i)
    move = random.choice(available_positions)
    board[move]="O"
    print("Computer chose position", move + 1)

def play_game():
    print("WELCOME TO TIC TAC TOE!")
    print("You are X and the computer is O.")

    draw_board()
    while True:
        player_move()
        draw_board()

        if check_winner("X"):
            print("Congratulations! You won!")
            break

        computer_move()
        draw_board()

        if check_winner("0"):
            print("Computer wins! Better luck next time.")
            break

        if " " not in board:
            print("It's a draw!")
            break

play_game()