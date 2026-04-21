import random

def spin_row():
    symbols=["🍒", "🍉","🍋", "🔔" ,"⭐"]
    results=[]
    for symbol in range(3):
        results.append(random.choice(symbols))
    return results

def print_row(row):
    print("*************")
    print(" | ".join(row))
    print("*************")

def get_payout(row,bet):
    if row[0]==row[1]==row[2]:
        if row[0]=='🍒':
            return bet*3
        elif row[0]=='🍉':
            return bet*4
        elif row[0]=='🍋':
            return bet*2
        elif row[0]=='🔔':
            return bet*5
        elif row[0]=='⭐':
            return bet*10

    return 0
        
        

def main():
    balance=100
    print("------**********-------")
    print("Welocme to python slots")
    print("Symbols:🍒 🍉 🍋 🔔 ⭐")
    print("------**********-------")

    while balance>0:
        print(f"Current balance:${balance}")

        bet=input("Enter your bet amount:")

        if not bet.isdigit():
            print("Please enter a valid amount")
            continue
        bet=int(bet)

        if bet>balance:
            print("Insufficient Funds")
            continue
        if bet<=0:
            print("Bet should be greater than 0")

        balance-=bet

        row= spin_row()
        print("Spinning............ \n   ")
        print_row(row)

        payout=get_payout(row,bet)
        if payout>0:
            print(f"hurray!You won ${payout}")
        else:
            print("You lost this round")

        balance+=payout

        play_again=input("Do you want to spin again?(Y or N)").upper()
        if play_again!='Y':
            break
    print("************************")
    print(f"Game Over!Your balance is ${balance}")
    print("************************")


if __name__=='__main__':
    main()