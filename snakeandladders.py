import random #to generate random dice rolls
# Snakes and Ladders Game
class SnakesAndLaddersGame:
    def __init__(self):
        """Initialize the game with board configuration"""
        self.FINAL_POSITION = 100
        self.BOARD_SIZE = 10
        
        # Define snakes: {head: tail}       
        # key = snake head position, value = snake tail position

        self.snakes = {
            17: 4,
            54: 31,
            62: 19,
            87: 24,
            93: 73,
            99: 79
        }
        
        # Define ladders: {bottom: top}
        # key = ladder bottom position, value = ladder top position

        self.ladders = {
            2: 38,
            7: 14,
            15: 26,
            21: 42,
            28: 84,
            51: 67,
            78: 98,
            86: 91
        }
        
        self.players = {} # player_name: position
        self.current_player = 0 # index of current player
        self.turn_count = 0     # total turns taken
    
    def display_welcome(self):
        """Display welcome message and rules"""
        print("Welcome to Snake and Ladder Game")
        print("\nRules:")
        print("1. Initially all players are at starting position (0)")
        print("2. Take turns to roll the dice")
        print("3. Land on ladder bottom  climb to top")
        print("4. Land on snake head  slide down to tail")
        print("5. First to reach position 100 wins!")
        print("6. Press Enter to roll the dice")
        
    
    def setup_players(self):
        """Setup game players"""
        print("Enter player names :\n")
        
        # Get two player names
        for i in range(2):
            while True:
                name = input("Enter Player " + str(i+1) + " name: ").strip()
                # Validate name uniqueness
                if name and name not in self.players:
                    self.players[name] = 0 # start position
                    break
                elif name in self.players:
                    print("Name already taken! Please enter a different name.")
                else:
                    print("Please enter a valid name.")
       # Store player names list 
        self.player_names = list(self.players.keys())
        print("\nGame started with: " + " vs ".join(self.player_names) + "\n")
    
    def roll_dice(self):
        """Roll the dice and return value between 1 and 6"""
        return random.randint(1, 6)
    
    def move_player(self, player_name, dice_value):
        """Move player based on dice roll"""
        current_pos = self.players[player_name]
        new_pos = current_pos + dice_value
        
        # Check if player overshoots the final position
        if new_pos > self.FINAL_POSITION:
            print("  [WARNING] Rolled too high! " + player_name + " stays at position " + str(current_pos))
            return current_pos
        
        return new_pos
    
    #check for snakes or ladders
    def check_snake_or_ladder(self, position):
        """Check if position has snake or ladder and return final position"""
        if position in self.snakes:
            snake_tail = self.snakes[position]
            print(" Oh no! Snake at position " + str(position) + "! Slide down to " + str(snake_tail))
            return snake_tail
        
        elif position in self.ladders:
            ladder_top = self.ladders[position]
            print(" Great! Ladder at position " + str(position) + "! Climb up to " + str(ladder_top))
            return ladder_top
       
       # No snake or ladder 
        return position
    
    def get_position(self, player_name):
        """Get current position of player"""
        return self.players[player_name]
    
    def display_board_simple(self):
        """Display simplified board state"""
       
        print("Current Positions:")
        for name in self.player_names:
            pos = self.players[name]
            print("  " + name + ": " + str(pos) + "/100")

    
    def play_turn(self, player_name):
        """Execute a single player's turn"""
        print("Turn: " + player_name)
        print("Current Position: " + str(self.get_position(player_name)))
        
        
        input("Press Enter to roll the dice...")
        
        # Roll dice
        dice_value = self.roll_dice()
        print("Dice rolled: " + str(dice_value))
        
        # Move player
        new_position = self.move_player(player_name, dice_value)
        
        # Check for snake or ladder
        final_position = self.check_snake_or_ladder(new_position)
        
        # Update player position
        self.players[player_name] = final_position
        
        print("Player moved to position " + str(final_position) + "\n")
        
        # Check if player won
        if final_position == self.FINAL_POSITION:
            return True
        
        return False
    
    def play(self):
        """Main game loop ,handles turns and checks for winner"""
        self.display_welcome()
        self.setup_players()
        
        winner = None
        
        # Game loop
        while winner is None:
            # Current player takes a turn
            current_player_name = self.player_names[self.current_player]
            won = self.play_turn(current_player_name)
            
            if won:
                winner = current_player_name
                break
            
            # Display board status
            self.display_board_simple()
            
            # Switch to next player
            self.current_player = (self.current_player + 1) % 2
            self.turn_count += 1
        
        # Declare winner
        self.display_winner(winner)
    
    def display_winner(self, winner):
        """Display winner message"""
        print("GAME OVER!")
        print("Congratulations " + winner + "!")
        print("You reached position 100 and won the game!")
        



# Main Game Execution

if __name__ == "__main__":
    game = SnakesAndLaddersGame()
    game.play()