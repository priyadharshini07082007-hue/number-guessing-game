import random

number = random.randint(1, 100)

while True:
    guess = int(input("Enter a number (1-100): "))

    if guess == number:
        print("Congratulations! You guessed correctly.")
        break
    elif guess < number:
        print("Too low!")
    else:
        print("Too high!")
