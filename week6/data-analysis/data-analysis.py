# User can type in a country and see the minimum (with year), maximum (with year), and average life expectancy for that country.

lowest_life_expectancy_entity = ""
lowest_life_expectancy_code = ""
lowest_life_expectancy_year = ""
lowest_life_expectancy = 9999

lowest_life_expectancy_entity2 = ""
lowest_life_expectancy_code2 = ""
lowest_life_expectancy_year2 = ""
lowest_life_expectancy2 = 9999

lowest_life_expectancy_entity3 = ""
lowest_life_expectancy_code3 = ""
lowest_life_expectancy_year3 = ""
lowest_life_expectancy3 = 9999

highest_life_expectancy_entity = ""
highest_life_expectancy_code = ""
highest_life_expectancy_year = ""
highest_life_expectancy = 0

highest_life_expectancy_entity2 = ""
highest_life_expectancy_code2 = ""
highest_life_expectancy_year2 = ""
highest_life_expectancy2 = 0

highest_life_expectancy_entity3 = ""
highest_life_expectancy_code3 = ""
highest_life_expectancy_year3 = ""
highest_life_expectancy3 = 0

with open("life-expectancy.csv") as life_expectancy:
    next(life_expectancy)

    for line in life_expectancy:
        
        clean_line = line.strip()
        
        part = clean_line.split(",")

        life_expectancy_years = float(part[3])

        if life_expectancy_years < lowest_life_expectancy:
            lowest_life_expectancy_entity = part[0]
            lowest_life_expectancy_code = part[1]
            lowest_life_expectancy_year = part[2]
            lowest_life_expectancy = life_expectancy_years
        
        if life_expectancy_years > highest_life_expectancy:
            highest_life_expectancy_entity = part [0]
            highest_life_expectancy_code = part[1]
            highest_life_expectancy_year = part[2]
            highest_life_expectancy = life_expectancy_years
        

print(f"The highest life expectancy is in the country {highest_life_expectancy_entity}, in the year {highest_life_expectancy_year}, with a the amount of year expected being {highest_life_expectancy:.2f}")
print(f"The lowest life expectancy is in the country {lowest_life_expectancy_entity}, in the year {lowest_life_expectancy_year}, with a the amount of year expected being {lowest_life_expectancy:.2f}")    

whatYear = input("What year would you like to know the average life expectancy across all available data? ")
average = 0
average2 = 0
count = 0
count2 = 0

with open("life-expectancy.csv") as life_expectancy:
    next(life_expectancy)

    for line in life_expectancy:
        
        clean_line = line.strip()
        
        part = clean_line.split(",")

        if part[2] == whatYear:
            life_expectancy_years = float(part[3])

            average += life_expectancy_years
            count += 1

total_average = average/count
print(f"Average Life Expectancy for the year {whatYear}: {total_average:.2f}")

with open("life-expectancy.csv") as life_expectancy:
    next(life_expectancy)

    for line in life_expectancy:
        
        clean_line = line.strip()
        
        part = clean_line.split(",")



        if part[2] == whatYear:
            if life_expectancy_years < lowest_life_expectancy2:
                lowest_life_expectancy_entity2 = part[0]
                lowest_life_expectancy_code2 = part[1]
                lowest_life_expectancy_year2 = part[2]
                lowest_life_expectancy2 = life_expectancy_years
            
            if life_expectancy_years > highest_life_expectancy2:
                highest_life_expectancy_entity2 = part [0]
                highest_life_expectancy_code2 = part[1]
                highest_life_expectancy_year2 = part[2]
                highest_life_expectancy2 = life_expectancy_years
            life_expectancy_years = float(part[3])
            average2 += life_expectancy_years
            count2 += 1
    total_average2 = average2/count2

print(f"The highest life expectancy in the year {whatYear} was in the country {highest_life_expectancy_entity2} with a the amount of year expected being {highest_life_expectancy2:.2f}")
print(f"The lowest life expectancy in the year {whatYear} was in the country {lowest_life_expectancy_entity2} with a the amount of year expected being {lowest_life_expectancy2:.2f}")

whatCountry = input("What country would you like to observe? ")

with open("life-expectancy.csv") as life_expectancy:
    next(life_expectancy)

    for line in life_expectancy:
        
        clean_line = line.strip()
        
        part = clean_line.split(",")

        life_expectancy_years = float(part[3])

        if part[0].lower() == whatCountry.lower():
            if life_expectancy_years < lowest_life_expectancy3:
                lowest_life_expectancy_entity3 = part[0]
                lowest_life_expectancy_code3 = part[1]
                lowest_life_expectancy_year3 = part[2]
                lowest_life_expectancy3 = life_expectancy_years
            
            if life_expectancy_years > highest_life_expectancy3:
                highest_life_expectancy_entity3 = part [0]
                highest_life_expectancy_code3 = part[1]
                highest_life_expectancy_year3 = part[2]
                highest_life_expectancy3 = life_expectancy_years

print(f"The country {whatCountry} had its highest life expectancy in the year {highest_life_expectancy_year3} of {highest_life_expectancy3:.2f} years")
print(f"The country {whatCountry} had its lowest life expectancy in the year {lowest_life_expectancy_year3} of {lowest_life_expectancy3:.2f} years")
print(f"The country {whatCountry} has an average life expectancy of {total_average2}")