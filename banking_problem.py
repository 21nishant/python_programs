def show_balance(balance):
    print(f"Your balance is Rs {balance:.3f}")

def deposit():
    amount=float(input("Enter the amount of money you want to deposit:"))

    if amount<0:
        print("enter a valid amount")
    else:
        return amount

def withdraw(balance):
    amount=float(input("enter the amount you want to withdraw:"))

    if amount<0:
        print("enter a valid amount")
        return 0
    elif amount>balance:
        print("Your balance is low")
        return 0
    else:
        return amount

def main():

    balance=0
    is_running=True

    while is_running:
        print("Banking Program")
        print("----------------------------")
        print("1.Show Balance")
        print("2.Deposit")
        print("3.Withdraw")
        print("4.Exit")

        choice=input("Enter your choice(1-4):")

        if choice=='1':
            show_balance(balance)
        elif choice=='2':
            balance=balance+deposit()
        elif choice=='3':
            balance=balance-withdraw(balance)
        elif choice=='4':
            is_running=False
        else:
            print("Enter a valid input!!!")

    print("Have a nice day!")

if __name__=='__main__':
    main()

