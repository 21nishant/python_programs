

menu={"pizza": 3.00,
      "burger": 4.00,
      "popcorn": 5.00,
      "nachos": 4.25,
      "water": 1.00,
      "soda": 2.00,}

order=[]
total=0

print("-----------------------MENU---------------------------")
for  key,value in menu.items():
    print(f"{key:8}:${value:.2f}")

print("---------------------------------------")



while True:
    food=input("select an item (q to quit):").lower()
    if food=="q":
        break
    elif menu.get(food) is not None:
        order.append(food)
print("------------your order----------------")
for food in order:
    total=total+menu.get(food)
    print(food)

print()
print(f"total is :{total:.2f}")