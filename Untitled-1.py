import random

# Dictionary representing the board's shortcuts
SNAKES = {17: 7, 54: 34, 62: 19, 98: 79}
LADDERS = {3: 38, 24: 60, 42: 68, 71: 91}

def roll_dice():
    """Simulates rolling a 6-sided dice."""
    return random.randint(1, 6)

def check_snakes_and_ladders(position):
    """Checks if the player or computer landed on a snake or a ladder."""
    if position in SNAKES:
        print(f"Oh no! Bitten by a snake! Slither down to {SNAKES[position]}.")
        return SNAKES[position]
    elif position in LADDERS:
        print(f"Woohoo! Found a ladder! Climb up to {LADDERS[position]}.")
        return LADDERS[position]
    return position

def play_turn(player_name, current_position, is_computer=False):
    """Handles a single turn for either the player or the computer."""
    if is_computer:
        print(f"\nComputer's turn...")
    else:
        input(f"\nYour turn. Press Enter to roll the dice...")
    
    dice_value = roll_dice()
    print(f"{player_name} rolled a {dice_value}!")
    
    new_position = current_position + dice_value
    
    # Check if the move exceeds the winning square (100)
    if new_position > 100:
        print(f"Oops! Exact number needed to win. {player_name} stays at {current_position}.")
        return current_position
    
    print(f"Moved from {current_position} to {new_position}.")
    
    # Check for snakes or ladders
    new_position = check_snakes_and_ladders(new_position)
    
    return new_position

def start_game():
    """Main function to run the game logic."""
   
    print("      Welcome to Snakes and Ladders     ")
    
    
    player_name = input("Enter your name: ")
    computer_name = "Computer"
    
    player_pos = 0
    computer_pos = 0
    
    while player_pos < 100 and computer_pos < 100:
        # Human Player Turn

        player_pos = play_turn(player_name, player_pos, is_computer=False)
        print(f"{player_name} is now at position {player_pos}")
        if player_pos == 100:
            print(f"\nCONGRATULATIONS! {player_name} wins the game!")
            break
            
        # Computer Turn
        computer_pos = play_turn(computer_name, computer_pos, is_computer=True)
        print(f"{computer_name} is now at position {computer_pos}")
        if computer_pos == 100:
            print(f"\nGame Over! {computer_name} wins the game!")
            break

# Run the game
if __name__ == "__main__":
    start_game()