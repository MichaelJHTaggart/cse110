people = [
    "Stephanie 36",
    "John 29",
    "Emily 24",
    "Gretchen 54",
    "Noah 12",
    "Penelope 32",
    "Michael 2",
    "Jacob 10"
]

# try building for a single pass
youngest_age = 999
youngest_name = ""


for f in people:
    parts = personage.split()
    
    name = parts[0]
    age = float(parts[1])

    if age < youngest_age:
    
        youngest_age = age
        youngest_name = name


print(f"The youngest person is: {youngest_name} with an age of {youngest_age}")