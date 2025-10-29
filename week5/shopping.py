# Additionally I made it so negative numbers couldn't be attempted to be deleted from the cart

user_input = None
user_items = []
user_prices = []

print("")
print("Welcome to the Shopping Cart Program!")

while user_input != 5:
    print("-----------------------------------------")
    print("Please select one of the following")
    print("Menu:")
    print(f"1. Add a new item")
    print(f"2. Display the contents of the shopping cart")
    print(f"3. Remove an item")
    print(f"4. Compute the total")
    print(f"5. Quit")

    print("")

    user_input = int(input("Please enter an action: "))

    if user_input == 1:
        user_item = input("What is the name of the item? ")
        user_price = float(input("What is the price of the item? "))

        user_items.append(user_item)
        user_prices.append(user_price)

    if user_input == 2:
        print("The contents of the shopping cart are:")
        for item in range(len(user_items)):
            print(f"{item + 1}. {user_items[item]} - ${user_prices[item]}")

    if user_input == 3:
        print("The contents of the shopping cart are:")
        for item in range(len(user_items)):
            print(f"{item + 1}. {user_items[item]} - ${user_prices[item]}")
        
        user_deletion = int(input("Which item would you like to remove? "))
        
        if user_deletion > 0 and user_deletion < len(user_items):
            del user_items[user_deletion - 1]
            del user_prices[user_deletion - 1]
            print("Item removed.")
        else:
            print("Sorry, that is not a valid item number.")

    if user_input == 4:
        print(f"The total price of the items in the shopping cart is ${sum(user_prices)}")
            

    if user_input == 5:
        print("Thank you. Goodbye.")