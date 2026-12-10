import random

number = random.randint(1, 10)
print("I am thinking of a number from 1 to 10.")

while True:
    guess = int(input("Your guess: "))
    if guess == number:
        print("Correct! You win!")
        break
    elif guess < number:
        print("Too low, try again.")
    else:
        print("Too high, try again.")
