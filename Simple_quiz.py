questions=("What is the national animal of Australia?",
           "How many continents are there in the world?",
           "What is the fourth state of matter called, after solid, liquid, and gas?",
           "What is the national flower of Japan?",
           "Who were one of the members of The Avengers?")

options=(("A:1","B:2","C:3","D:Kangaroo"),
         ("A:1","B:2","C:7","D:4"),
         ("A:1","B:2","C:plasma","D:water"),
         ("A:tom","B:cavill","C:henry","D:Blossom"),
         ("A:ALL","B:Hawkeye","C:Ironman","D:Hulk"))

answers=("D","C","C","D","A") 
guesses=[]
score=0
questions_num=0

for question in questions:
    print("-----------------------------------------")
    print(question)
    for option in options[questions_num]:
        print(option)
    
    guess=input("enter [A,B,C,D]:").upper()
    guesses.append(guess)
    if guess==answers[questions_num]:
        score+=1
        print("your answer is correct")
    else:
        print("wrong answer beepppp...........")
        print(f"{answers[questions_num]}is the correct answer")
        
    questions_num=questions_num+1

print("Your score is:",score)