favoriteLetter = input("What is your favorite letter master? ").lower()
programmedWord = "Commitment"

for i, letter in enumerate(programmedWord):
    if letter == favoriteLetter:
        print(f"_", end="")
    else:
        print(f"{letter.lower()}", end="")
print()