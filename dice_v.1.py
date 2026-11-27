import random
#loop
#random
#character or string
total_rolls = 0
while True:
    choose = input("Roll the dice? (y/n)? ").lower()
    if choose == "y":
        baseNbr = 0
        nbrTurns = int(input("how many dice you want to roll? "))
        while baseNbr < nbrTurns:
            baseNbr = baseNbr + 1
            x = random.randint(1, 6)
            y = random.randint(1, 6)
            print(f"({x},{y})")
            total_rolls = total_rolls + 1
        print(f"Rolling {total_rolls} times")
    elif choose == "n":
        print("Thank for playing！")
        break
    else :
        print("Invalid choice!")
