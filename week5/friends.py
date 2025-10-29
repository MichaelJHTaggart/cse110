namesOfFriends = []
name = ""

while name != "end":
    name = input("What is the name of your friend? ")
    
    if name != "end":
        namesOfFriends.append(name)


for name in namesOfFriends:
    print(name)