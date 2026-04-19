import random
#● ┌ ─ ┐ │ └ ┘

 "┌─────────┐"
 "│         │"
 "│         │"
 "│         │"
 "└─────────┘"

dice_art={
    1:("┌─────────┐",
       "│         │",
       "│    ●    │",
       "│         │",
       "└─────────┘"),
    2:("┌─────────┐",
       "│         │",
       "│   ● ●   │",
       "│         │",
       "└─────────┘"),
    3:("┌─────────┐",
       "│         │",
       "│   ●●●   │",
       "│         │",
       "└─────────┘"),
    4:("┌─────────┐",
       "│         │",
       "│   ● ●   │",
       "│   ● ●   │",
       "└─────────┘"),
    5:("┌─────────┐",
       "│    ●    │",
       "│   ● ●   │",
       "│   ● ●   │",
       "└─────────┘"),
    6:("┌─────────┐",
       "│   ● ●   │",
       "│   ● ●   │",
       "│   ● ●   │",
       "└─────────┘")
}
dice=[]
total=0

number=int(input("How many dice do you want?: "))

for die in range(number):
    dice.append(random.randint(1,6))

for die in range(number):
    for line in dice_art.get(dice[die]):
        print(line)


for die in dice:
    total+=die

print(total)
