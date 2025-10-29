loanSize = int(input("On a rating from 1–10 how large is the loan? "))
creditHistory = int(input("On a rating from 1-10 good is your credit history? "))
income = int(input("On a rating from 1-10 how high is your income? "))
downPayment = int(input("On a rating from 1-10 how large is your down payment? "))

giveLoan = False

if loanSize >= 5:
    if creditHistory >= 7 and income >= 7:
        giveLoan = True
    elif (creditHistory >= 7 or income >= 7) and downPayment >= 5:
        giveLoan = True
    else:
        giveLoan = False
elif loanSize < 5:
    if creditHistory < 4:
        giveLoan = False
    elif income >= 7 or downPayment >= 7:
        giveLoan = True
    elif income >= 4 and downPayment >= 4:
        giveLoan = True
    else:
        giveLoan = False
    
if giveLoan: 
    print("Decision: yes")
else:
    print("Decision: no")