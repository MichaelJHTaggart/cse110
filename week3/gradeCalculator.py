# Program Requirements
# Write a program that determines the letter grade for a course according to the following scale:
# A >= 90
# B >= 80
# C >= 70
# D >= 60
# F < 60

# Also, display a message to the user telling them if they passed the course or not (passing the course requires at least 70%).

# Enhancement
# Add to your code the ability to include a "+" or "-" next to the letter grade, such as B+ or A-. For each grade, you'll know it is a "+" if the last digit is >= 7. You'll know it is a minus if the last digit is < 3 and otherwise it has no sign. Also, keep in mind, there is no A+ and no F+ or F- grades.


percentage = int(input("What is the percentage of the grade? "))
remainder = percentage % 10

letter_grade = ""
letter_grade_A = "A"
letter_grade_B = "B"
letter_grade_C = "C"
letter_grade_D = "D"
letter_grade_F = "F"
plus = "+"
minus = "-"


if percentage >= 90:
    letter_grade = letter_grade_A
    if remainder < 3:
        letter_grade = letter_grade + minus
        print(f"Congratulations! You passed the course with an {letter_grade}.")
    else:
        print(f"Congratulations! You passed the course with an {letter_grade}.")
elif percentage >= 80:
    letter_grade = letter_grade_B
    if remainder >= 7:
        letter_grade = letter_grade + plus
        print(f"Congratulations! You passed the course with an {letter_grade}.")
    elif remainder < 3:
        letter_grade = letter_grade + minus
        print(f"Congratulations! You passed the course with an {letter_grade}.")
    else:
        print(f"Congratulations! You passed the course with an {letter_grade}.")
elif percentage >= 70:
    letter_grade = letter_grade_C
    if remainder >= 7:
        letter_grade = letter_grade + plus
        print(f"Congratulations! You passed the course with an {letter_grade}.")
    elif remainder < 3:
        letter_grade = letter_grade + minus
        print(f"Congratulations! You passed the course with an {letter_grade}.")
    else:
        print(f"Congratulations! You passed the course with an {letter_grade}.")
elif percentage >= 60:
    letter_grade = letter_grade_D
    if remainder >= 7:
        letter_grade = letter_grade + plus
        print(f"I am sorry, you did not pass the class with a {letter_grade}.")
    elif remainder < 3:
        letter_grade = letter_grade + minus
        print(f"I am sorry, you did not pass the class with a {letter_grade}.")
    else:
        print(f"I am sorry, you did not pass the class with a {letter_grade}.")
elif percentage < 60:
    letter_grade = letter_grade_F
    print(f"I am sorry, you did not pass the class with a {letter_grade}.")
        