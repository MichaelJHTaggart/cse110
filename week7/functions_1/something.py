
def display_regular(string):
    print(f"{string}")

def display_uppercase(string):
    print(f"{string.upper()}")  

def display_lowercase(string):
    print(f"{string.lower()}")

user_input = input("Type a message: ")

display_regular(user_input)
display_uppercase(user_input)
display_lowercase(user_input)