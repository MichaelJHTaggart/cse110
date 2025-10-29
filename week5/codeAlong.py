list_of_numbers = []
user_input = None

while user_input != 0:

    user_input = int(input("Enter in a number: "))

    if input != 0:
        list_of_numbers.append(user_input)

total = sum(list_of_numbers)
average = sum(list_of_numbers)/(len(list_of_numbers)-1)
maximum = max(list_of_numbers)  

positive_list_of_numbers = []

for number in list_of_numbers:
    if number > 0:
        positive_list_of_numbers.append(number)

smallest_number = min(positive_list_of_numbers)

print(f"The sum is: {total}")
print(f"The average is: {average}")
print(f"The largest number is: {maximum}")
print(f"The smallest positive number is: {smallest_number}")