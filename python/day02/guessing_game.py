import random

number = random.randint(1, 100)
guess = -1
attempts = 0
MAX_ATTEMPTS = 7

while number != guess and attempts < MAX_ATTEMPTS:
            guess = int(input(f"guess a number (1, 100) (maximum 7 guesses is allowed ({attempts + 1}/{MAX_ATTEMPTS})): "))
            attempts += 1

            
            if guess < number and attempts < 7:
                  print("Wrong guess!\nChoose a BIGGER number!")

            elif guess > number and attempts < 7:
                  print("Wrong guess!\nChoose a SMALLER number!")

if number == guess:
      print(f"You win in {attempts} attempts")
else:
      print(f"You LOST, you hit the MAXIMUM attempts, the number was {number}")