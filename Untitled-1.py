import random

def get_board_map():
    # Defines the special squares on a 100-tile board
    # Keys are starting tiles, values are destination tiles
    return {
        # Ladders
        3: 22, 5: 8, 11: 26, 20: 29, 
        27: 46, 51: 67, 71: 92, 78: 80,
        # Snakes
        17: 4, 19: 7, 21: 9, 28: 10,
        54: 34, 62: 19, 64: 60, 87: 36,
        93: 73, 95: 75, 98: 79
    }

def process_move(current_pos, roll, target, board):
    # Calculates movement and applies snake/ladder effects
    new_pos = current_pos + roll
    
    if new_pos > target:
        print("Roll exceeds 100. Turn skipped.")
        return current_pos
    
    if new_pos in board:
        destination = board[new_pos]
        if destination > new_pos:
            print(f"Landed on {new_pos}. Ladder! Climb to {destination}.")
        else:
            print(f"Landed on {new_pos}. Snake! Slide to {destination}.")
        return destination
    
    return new_pos

def play_game():
    position = 0
    target = 100
    board = get_board_map()
    
    print("Game Start: Reach 100 to win.")
    
    while position < target:
        input("Press Enter to roll the die...")
        roll = random.randint(1, 6)
        print(f"You rolled a {roll}.")
        
        position = process_move(position, roll, target, board)
        print(f"Position: {position}")
        
    print("Game Over: You reached 100!")

if __name__ == "__main__":
    play_game()