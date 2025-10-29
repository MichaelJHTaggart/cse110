with open("books.txt") as f:
    for line in f:
        print(f"{line.strip()}")