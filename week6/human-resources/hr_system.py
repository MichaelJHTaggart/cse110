# The program should iterate through each line of this file,
# gather the information from each field and display
# the values in this format: 
# name (ID: id_number), job_title - $salary. 
# Don't forget to convert the salary to a number 
# and display it with two decimals.

with open("hr_system.txt") as employee:
    next(employee)
    for information in employee:

        splitInformation = information.split()
        salary = float(splitInformation[3])

        if splitInformation[2] == "Engineer":
            salary += 1000

        print(f"{splitInformation[0]} (ID: {splitInformation[1]}), {splitInformation[2]} - ${salary:.2f}")