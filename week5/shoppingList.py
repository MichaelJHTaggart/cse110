shoppingList = []
item = ""

while item != "end":
    item = input("What are you getting for your shopping? ")    

    if item != "end":
        shoppingList.append(item)

for item in range(len(shoppingList)):
    print(f"{item}: {shoppingList[item]}")