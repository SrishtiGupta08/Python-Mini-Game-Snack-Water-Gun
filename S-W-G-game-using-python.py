import random   # Import random module to generate computer's choice
print()

print("welcome to the game snack, water, gun")
print()

w=input("press enter to start the game")   # Start the game when user presses Enter
print()

# Function for single-player mode (User vs Computer)
def computer1():
    
    computer=random.choice(["Snack","Water","Gun"]).lower()  # Randomly select computer's choice

    print("Choose any one - Snack, Water, Gun")
    print()
    
    user=input("Enter your choice:").lower()  # Take user's choice
    print()
    
    print("Compuert's choice -",computer)  # Display computer's choice
    print()
    
     # Check if both choices are the same
    if(user==computer):
     print("Game tie")
        
     # Winning conditions for the user
    elif(user=="snack" and computer=="water") or (user=="water" and computer=="gun") or (user=="gun" and computer=="snack"):
     print("You Win!")

    # If user does not win, computer wins
    else:
     print("Computer win!")

# Function for two-player mode
def user():
    
    user1=input("Enter the choice of user1: ").lower()   # Take user1's choice
    print()
    
    user2=input("Enter the choice of user2:").lower()   # Take user2's choice
    print()

    # Check if both users choose the same option
    if(user1==user2):
     print("Game tie")

     # Winning conditions for user1
    elif(user1=="snack" and user2=="water") or (user1=="water" and user2=="gun") or (user1=="gun" and user2=="snack"):
     print("user1 Win!")

    # Otherwise user2 wins
    else:
     print("user2 win!")

# Ask user to choose number of players
p=int(input("enter the player 1 or 2: "))

# More than 2 players are not allowed
if(p>2):
      print()
      print("more then 2 players are not allowed")

# Start single-player mode
elif(p==1):
    print()
    computer1() 

# Start two-player mode
else:
    print()
    user()
    
