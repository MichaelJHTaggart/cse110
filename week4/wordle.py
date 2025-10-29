# instead of one word I put in a way to have multiple words that are chosen from at random

import random

secretWords = ["computer", "fascinating", "silly"]

num = random.randint(0, 2)

userGuess = ""
guessCounter = 0
response = ""

print("")
print("Welcome to the Wordle guessing game!")

for letter in secretWords[num]:
    response += "_ "

secretWordLength = len(secretWords[num])

for i, word in enumerate(secretWords):
    if i == num:
        while userGuess != word:
            print(response)
            response = ""
            guessCounter = guessCounter + 1
            userGuess = input("What is your guess? ")
            if len(userGuess) != secretWordLength:
                print(f"Your guess must be {secretWordLength} letters long.")
                print("")
                
            for j, letter in enumerate(userGuess):
                if j < secretWordLength:
                    if letter == word[j]:
                        response = response + letter.upper()
                    elif letter in word:
                        response = response + letter.lower()
                    else:
                        response = response + " _ "
                else:
                    response = response + ""

print("Congratulations! You guessed it!")
print(f"It took you {guessCounter} guesses.")