"""
Write a program that does the following:

Prompt the user for their age. Convert it to a number, add one to it, and tell them how old they will be on their next birthday.

Prompt the user for the number of egg cartons they have. Assume each carton holds 12 eggs, multiply their number by 12, and display the total number of eggs.

Prompt the user for a number of cookies and a number of people. Then, divide the number of cookies by the number of people to determine how many cookies each person gets.

Here is an example of the tasks when run:


How old are you? 25
On your next birthday, you will be 26

How many egg cartons do you have? 3
You have 36 eggs

How many cookies do you have? 18
How many people are there? 8
Each person may have 2.25 cookies

"""

print()
print(f"------------------------------------------------------")
age = int(input(f"What is your age? "))
age = age + 1
print(f"You're going to be {age} years old on your next birthday...")
print(f"   how the year's go by... ")
print(f"        *wistful look at the setting sun*")

sunset_art = r"""
    *   .   *    *
      /   \
 *  /       \ *
  /           \
 -------------------
"""

print(sunset_art)

print(f"------------------------------------------------------")
print()
print(f"How many egg cartons do you have right now?")
print(f".....")
print(f"No, this isn't a prank call...")
print(f"Just type how many egg cartons you have right now.")
eggs = int(input(f"I need it for a homework assignment: "))
print(f"------------------------------------------------------")

eggs = eggs * 12
print()
print(f"Well, this obviously means you have a total number of {eggs} eggs.")
print(f"...")
print(f"What do you mean the egg cartons aren't full?")
print(f"Well, at the very least this means you have the POTENTIAL to have {eggs} eggs in your egg cartons.")
print(f"------------------------------------------------------")

print()
cookies = int(input(f"How many cookies do you have? "))
print(f"------------------------------------------------------")
print()
print(f"Great!")
print(f"Now, how many people do you have?")
print(f"What? No, I don't mean TIED UP IN YOUR BASEMENT!")
people = int(input(f"How many people do you HAVE... Like at your party or something: "))
print(f"------------------------------------------------------")

print()
print(f"Great! So that means each person gets about {float(cookies/people)} cookies.")