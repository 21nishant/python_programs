import random

options=("rock","paper","scissors")

player=None
computer=random.choice(options)
running= True
while running:
        
        player=None
        computer=random.choice(options)

        while player not in options:
            player=input("Enter your choice (rock,paper,scissors):")

        print(f"Your:{player}")
        print(f"Opponent:{computer}")

        if player==computer:
            print("It is a tie")

        elif player=="rock" and computer=="scissors":
            print("You win")

        elif player=="scissors" and computer=="paper":
            print("You win")

        elif player=="paper" and computer=="scissors":
            print("You win")

        else:
            print("You Lose")

        play_again=input("Do yo wanna play again (Y or N):").upper()
        if not play_again=="Y":
             running=False

print("Thanks For Playing")
             