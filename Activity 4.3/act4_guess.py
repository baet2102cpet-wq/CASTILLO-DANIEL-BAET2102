#DANIEL IVAN CASTILLO
#BAET 2102
#GUESSING GAME

target = 27
attempt_count = 0
solved = False

while not solved:
    guess = int(input("Guess: "))
    attempt_count += 1

    if guess == target:
        solved = True
        print("Correct! You got it in", attempt_count, "tries.")
    elif guess < target:
        print("Too low")
    else:
        print("Too high")
