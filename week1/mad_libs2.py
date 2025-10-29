# I added green highlighted words for the user inputs when they read the story.
# I also added a little more to the story
print("")
print("Type the requested word and then hit enter. Once completed your story will be generated.")
print("Enjoy!")
print("")

adjective_1 = input("Enter an adjective: ")
animal_1 = input("Enter an animal: ")
verb_1 = input("Enter a verb: ")
exclamation_1 = input("Enter an exclamation: ")
verb_2 = input("Enter a verb: ")
verb_3 = input("Enter a verb: ")
animal_2 = input("Enter an animal (plural): ")
adjective_2 = input("Enter an adjective: ")
adjective_3 = input("Enter an adjective: ")
part_of_the_body_0 = input("Enter a part of the body (plural): ")

def green(text): return "\033[92m" + text + "\033[0m"

print(f"The other day, I was really in trouble. It all started when I saw a very")
print(f"{green(adjective_1.lower())} {green(animal_1.lower())} {green(verb_1.lower())} down the hallway. \"{green(exclamation_1.title())}!\" I yelled. But all")
print(f"I could think to do was to {green(verb_2.lower())} over and over. Miraculously,")
print(f"that caused it to stop, but not before it tried to {green(verb_3.lower())}")
print(f"right in front of my family.")
print(f"Also, in my wild animals such as {green(animal_2.lower())}.")
print(f"They look very {green(adjective_2.lower())}, but if you make them {green(adjective_3.lower())}, they might bite your {green(part_of_the_body_0.lower())}.")