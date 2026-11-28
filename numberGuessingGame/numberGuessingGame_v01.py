import random

print("Welcome to the Number Guessing Game.\nYou have 10 tries to guess your number.")
while True:
    try:
        maxGnbr = int(input("Enter the maximum number: "))
        minGnbr = int(input("Enter the minimum number: "))
        if maxGnbr < minGnbr:
            print("can't add a limit when the maximum number is less than the minimum number")
        else:
            Gnbr = random.randint(minGnbr,maxGnbr)
            tries = 10
            break
    except ValueError:
        print("Please enter a valid number!")
    except Exception:
        print("Something went wrong!")
while tries > 0:
    try:
        nbr = float(input(f"Guess the number (between {minGnbr} and {maxGnbr }): "))
        tries = tries - 1
        
        if nbr > maxGnbr or nbr < minGnbr:
            print(f"You guessed out the limit please try a number between {minGnbr} and {maxGnbr}")
        elif nbr == Gnbr:
            score = 10 - tries
            print(f"Congratulations! you guessed it in {10 - tries} attempts.\nThe best score is {score}.")
            break
        elif nbr > Gnbr:
            print("Too high! Try again!")
        elif nbr < Gnbr:
            print("Too low! Try again!")

        if tries == 1:
            print("That is your last chance!")
        elif tries == 0:
            print(f"Oops! Your tries was end.\nThe number was {Gnbr}.")

    except ValueError:
         print("Please enter a valid number!")
    except Exception:
        print("Something went wrong!")