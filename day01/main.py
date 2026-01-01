# Band Name Generator

print("Welcome to the Band Name Generator.")

hometown = ""
pet_name = ""

while hometown == "":
    hometown = input("What's the name of the city you grew up in?\n> ")
    if hometown == "":
        print("You haven't entered anything. Please try again.")

while pet_name == "":
    pet_name = input("What's your pet's name?\n> ")
    if pet_name == "":
        print("You haven't entered anything. Please try again.")

print(f"Your band name could be {hometown} {pet_name}.")
