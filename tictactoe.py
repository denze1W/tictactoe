def reset_game(): # Function to reset the game state
    global board, step, step2
    board = [' '] * 9
    step = []
    step2 = []


board = [' '] * 9
def print_board(board): # Function to print the game board
    print(f' {board[0]} | {board[1]} | {board[2]} ')
    print('---+---+---')
    print(f' {board[3]} | {board[4]} | {board[5]} ')
    print('---+---+---')
    print(f' {board[6]} | {board[7]} | {board[8]} ')

step = []
step2 = []

def process(symbol): # Function to process a player's move
    while True: # Loop until a valid move is made
        try: 
            move = int(input('Choose your move (1-9): '))
        except ValueError:
            print("Please enter a number.")
            continue
        if move in range(1, 10) and board[move - 1] == ' ':
            board[move - 1] = symbol
            print_board(board)
            return move - 1  # Returning index
        else:
            print("Invalid move. Try again.")
            continue
            


  



wins = [(0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)] # Winning combinations



def game(): # Main game function
    print ('Welcome to Tic-Tac-Toe!')
    print ('"X" goes first. Choose a position from 1 to 9 as below:')
    start = input('Start the game? (y/n): ').strip().lower()
    while start not in ['y' , 'n']:
        print("Please enter 'y' or 'n'.")
        start = input('Start the game? (y/n): ').strip().lower()
    if start == 'n':
            print('Goodbye!')
            return        
    elif start == 'y':                           
        replay = None
        while True:
            reset_game() # Reset board and move history
            game_over = False # Game over flag
            print_board(board)
            print('X starts!') 
            while not game_over: # Game loop                              
                move1 = process('X') 
                step.append(move1) 

                for win in wins:      
                    if all(pos in step for pos in win):
                        print('X wins!')
                        replay = input('Do you want to play again? ').strip().lower()
                        game_over = True
                        break
                     
                if ' ' not in board:
                    print("It's a draw!")
                    replay = input('Do you want to play again? ').strip().lower()
                    game_over = True
                    break
                if game_over:
                    break
                move2 = process('O')
                step2.append(move2)

                for win in wins:
                    if all(pos in step2 for pos in win):
                        print('O wins!')
                        replay = input('Do you want to play again? ').strip().lower()
                        game_over = True
                        break
                if ' ' not in board:
                    print("It's a draw!")
                    replay = input('Do you want to play again? ').strip().lower()
                    game_over = True
                    break
                if game_over:
                    break               

            while replay not in ('y', 'n'):
                replay = input("Please enter 'y' or 'n': ").strip().lower()
            if replay == 'y':                                                                              
                    continue                    
            elif replay == 'n':
                    print('Thank you for playing!')
                    return

if __name__ == "__main__":
    game()
              