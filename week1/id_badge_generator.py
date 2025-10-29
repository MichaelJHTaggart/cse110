"""
write a program that will create a properly formatted ID badge.

Program Requirements
Write a program to prompt the user for the following:

First name

Last name

Email Address

Phone Number

Job Title

ID Number

Then you should display the information back in this format:

Note that the square brackets [] indicate a value coming from the user and should not be displayed.


----------------------------------------
[LAST NAME], [first name]
[Job title]
ID: [id number]

[email address]
[phone number]
----------------------------------------
In addition to the spacing and punctuation shown above, you must implement the following requirements:

The last name should be converted from whatever the user types to be displayed in ALL CAPS.

The job title should be displayed so that the first letter is capitalized.

The email address should be displayed in all lowercase.

"""

firstName = input("What is your first name? ")
lastName = input("What is your last name? ")
email = input("What is your email? ")
phone = input("What is your phone number? ")
jobTitle = input("What is your job title? ")
idNumber = input("What is your ID Number? ")

print(f"The ID Card is:")
print(f"----------------------------------------")
print(f"{lastName.upper()}, {firstName}")
print(f"{jobTitle.title()}")
print(f"ID: {idNumber}")
print()
print(email.lower())
print(phone)
print(f"----------------------------------------")