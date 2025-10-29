# Added a friendly receipt response at the end since I visualized this as a receipt.

print()
price_of_child_meal = float(input("How much is the child meal? "))
price_of_adult_meal = float(input("How much is the adult meal? "))
number_of_child_meals = int(input("How many children meals would you like? "))
number_of_adult_meals = int(input("How many adult meals would you like? "))

child_subtotal = price_of_child_meal * number_of_child_meals
adult_subtotal = price_of_adult_meal * number_of_adult_meals
meal_subtotal = child_subtotal + adult_subtotal

print()
print(f"Your subtotal is ${meal_subtotal:,.2f}")
print()
sales_tax_percentage = float(input("What is the sales tax as a percentage? "))

computed_sales_tax = meal_subtotal * (sales_tax_percentage / 100)
computed_total_price = meal_subtotal + computed_sales_tax

print()
print(f"Sales Tax: ${computed_sales_tax:,.2f}")
print(f"Total Price: ${computed_total_price:,.2f}")
print()

payment_amount = float(input("What is the payment amount? "))
change_to_be_returned = payment_amount - computed_total_price
print(f"Change: ${change_to_be_returned:,.2f}")
print("-----------------------------------")
print()
print("Thank you for visiting the lucky duckling!")
print("We hope our service was as good as...")
print("....it's quacked up to be!")
print()

