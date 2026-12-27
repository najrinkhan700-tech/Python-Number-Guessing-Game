import random

number = random.randint(1, 100)
attempts = 0

print("Guess the number between 1 and 100")

while True:
    if attempts == 10:
          print("you lose...")
          break
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < number:
            print("Too low!")
    elif guess > number:
            print("Too high!")
    else:
        print(f"Correct! You guessed in {attempts} attempts")
        break