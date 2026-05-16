import random

### GUESS THE SECRET NUMBER



# The computer will choose a random number between 1 and 100, and the user will have to guess it within five attempts. 
# After each guess, the computer will tell the user if the secret number is higher or lower than the guess.

secret_number = random.randint(1, 100)
attempt_count = 0
max_attempts = 5
guessed = False

while not guessed and attempt_count < max_attempts:
    user_input = input("Enter a number from 1 to 100: ")
    number = int(user_input)

    if number == secret_number:
        print("Congratulations, you guessed it!")
        guessed = True
    elif number < secret_number:
        print("The secret number is higher")
    else:
        print("The secret number is lower")

    attempt_count += 1

if not attempt_count < max_attempts:
    print("Game over, you couldn't guess within five attempts")



# What is the best strategy?



# Strategy 1: always pick the midpoint of the remaining range (binary search)

# Demo:
print("""
Strategy 1
""")
secret_number_1 = random.randint(1, 100)
attempts_1 = 0
max_attempts = 5
guessed_1 = False
low_1 = 1
high_1 = 100

while not guessed_1 and attempts_1 < max_attempts:
    guess_1 = low_1 + (high_1 - low_1) / 2
    print(int(guess_1))

    if int(guess_1) == secret_number_1:
        print("Congratulations, you guessed it!")
        guessed_1 = True
    elif int(guess_1) < secret_number_1:
        print("The secret number is higher")
        low_1 = guess_1
    else:
        print("The secret number is lower")
        high_1 = guess_1
    attempts_1 += 1

if not attempts_1 < max_attempts:
    print("Game over, the secret number was:", secret_number_1)

print("""
Results over 1,000,000 runs:""")

successes_1 = 0
for i in range(1, 1000001):
    secret_i = random.randint(1, 100)
    attempts_i = 0
    max_attempts = 5
    guessed_i = False
    low_i = 1
    high_i = 100

    while not guessed_i and attempts_i < max_attempts:
        guess_i = low_i + (high_i - low_i) / 2
        if int(guess_i) == secret_i:
            guessed_i = True
            successes_1 += 1
        elif int(guess_i) < secret_i:
            low_i = guess_i
        else:
            high_i = guess_i
        attempts_i += 1

    if i == 1000000:
        print("Strategy 1 wins:", successes_1)
        print("Strategy 1 losses:", i - successes_1)
        print(f"success rate: {successes_1 / i:.2%}")




# Strategy 2: pick a random number within the remaining range

# Demo:
print("""
Strategy 2
""")
secret_number_2 = random.randint(1, 100)
attempts_2 = 0
max_attempts = 5
guessed_2 = False
low = 1
high = 100

while not guessed_2 and attempts_2 < max_attempts:
    guess_2 = random.randint(low, high)
    print(guess_2)

    if guess_2 == secret_number_2:
        print("Congratulations, you guessed it!")
        guessed_2 = True
    elif guess_2 < secret_number_2:
        print("The secret number is higher")
        low = guess_2
    else:
        print("The secret number is lower")
        high = guess_2
    attempts_2 += 1

if not attempts_2 < max_attempts:
    print("Game over, the secret number was:", secret_number_2)

print("""
Results over 1,000,000 runs:""")

successes_2 = 0
for j in range(1, 1000001):
    secret_j = random.randint(1, 100)
    attempts_j = 0
    max_attempts = 5
    guessed_j = False
    low_j = 1
    high_j = 100

    while not guessed_j and attempts_j < max_attempts:
        guess_j = random.randint(low_j, high_j)
        if guess_j == secret_j:
            guessed_j = True
            successes_2 += 1
        elif guess_j < secret_j:
            low_j = guess_j
        else:
            high_j = guess_j
        attempts_j += 1

    if j == 1000000:
        print("Strategy 2 wins:", successes_2)
        print("Strategy 2 losses:", j - successes_2)
        print(f"success rate: {successes_2 / j:.2%}")
