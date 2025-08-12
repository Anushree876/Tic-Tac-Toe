def board(cells,player):
    print()
    print(f"{cells[0]}  | {cells[1]} | {cells[2]}")
    print("---|---|---")
    print(f"{cells[3]}  | {cells[4]} | {cells[5]}")
    print("---|---|---")
    print(f"{cells[6]}  | {cells[7]} | {cells[8]}")
    print()



def ask_chance(player):
    while True:
        try:
            choice=int(input(f"Player {player} , choose the position:"))
            if choice < 1 or choice > 9 :
                print("Invalid input.Choose a number from 1 to 9.")
                continue
            return choice -1
        except ValueError:
            print("Invalid input . Enter a number.")
    


def check_winner(cells,player):
    winning_combination=[
        [0,1,2],
        [3,4,5],
        [6,7,8],
        [0,3,6],
        [1,4,7],
        [2,5,8],
        [0,4,8],
        [2,4,6]
    ]
    for combo in winning_combination:
        if cells[combo[0]] == cells[combo[1]] == cells[combo[2]] ==player :
            return True
    return False
    

winner_declared=False
current_player="#"
moves=0
board_cells=['1','2','3','4','5','6','7','8','9']
board(board_cells,current_player)

while not winner_declared and moves < 9:

    choice=ask_chance(current_player)
    if board_cells[choice] in ['#','@']:
        print(f"That spot is already occupied.Try again")
        continue

    board_cells[choice] =current_player
    board(board_cells,current_player)
    moves += 1

    if check_winner(board_cells,current_player):
        print(f"Player {current_player} wins !")
        winner_declared=True
    else:
        current_player='@' if current_player=='#' else '#'

if not winner_declared:
    print("It' a draw")