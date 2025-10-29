import random

keep_playing = "yes"

while keep_playing == "yes":

    int_num = random.randint(1,10)

    print("I'm thinking of a number between 1 and 10.")
    print("Can you guess what it is?")

    userGuess = 1
    guessCounter = 1

    while userGuess != int_num:
        userGuess = int(input("What number do you think it is? "))

        if userGuess == int_num:
            print("You guessed it!")
        elif userGuess < int_num:
            print("You need to guess a higher number.")
            guessCounter = guessCounter + 1
        elif userGuess > int_num:
            print("You need to guess a lower number.")
            guessCounter = guessCounter + 1
    print(f"It took {guessCounter} guesses!")
    print()
    keep_playing = input("Would you like to play again (yes/no)? ")

print("Thank you for playing. Goodbye.")