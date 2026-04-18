import random

lowest_num=1
highest_num=1000
answer=random.randint(lowest_num,highest_num)

guesses=0

is_running=True

print("Welcome to python number guessing game")
print(f"select a number between {lowest_num} and {highest_num}")

while is_running:

    guess=input("Enter your guess:")

    if guess.isdigit():
        guess=int(guess)
        guesses+=1


        if guess<lowest_num or guess>highest_num:
            print("Out of range")
            print(f"Please select a number between {lowest_num} and {highest_num}")

        elif guess<answer:
            print("the number is higher than that")

        elif guess>answer:
            print("the number is lower than that")
        else:
            print(f"The answer was {answer}!!!!Correct!!!!")
            print(f"the number of guesses were:{guesses}")
            is_running=False



    else:
        print("Invalid Guess")
        print(f"Select a number between {lowest_num} and {highest_num}")

 