import random
print()
print("welcome to the game snack, water, gun")
print()
w=input("press enter to start the game")
print()
def computer1():
    computer=random.choice(["Snack","Water","Gun"]).lower()
    print("Choose any one - Snack, Water, Gun")
    print()
    user=input("Enter your choice:").lower()
    print()
    print("Compuert's choice -",computer)
    print()
    if(user==computer):
     print("Game tie")
    elif(user=="snack" and computer=="water") or (user=="water" and computer=="gun") or (user=="gun" and computer=="snack"):
     print("You Win!")
    else:
     print("Computer win!")

def user():
    
    user1=input("Enter the choice of user1: ").lower()
    print()
    user2=input("Enter the choice of user2:").lower()
    print()
    if(user1==user2):
     print("Game tie")
    
    elif(user1=="snack" and user2=="water") or (user1=="water" and user2=="gun") or (user1=="gun" and user2=="snack"):
     print("user1 Win!")
    else:
     print("user2 win!")

p=int(input("enter the player 1 or 2: "))

if(p>2):
      print()
      print("not allowed more then 2 players")
elif(p==1):
    print()
    computer1() 
else:
    print()
    user()
    