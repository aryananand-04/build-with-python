# Password Generator

import random


letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
           'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
           'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
print("How many letters would you like in your password?")
num_letters = int(input("> "))
print("How many symbols would you like?")
num_symbols = int(input("> "))
print("How many numbers would you like?")
num_numbers = int(input("> "))

hard_level = True

char_slots = []

if num_letters > 0:
    for i in range(num_letters):
        char_slots.append("l")

if num_symbols > 0:
    for i in range(num_symbols):
        char_slots.append("s")

if num_numbers > 0:
    for i in range(num_numbers):
        char_slots.append("n")

if hard_level:
    random.shuffle(char_slots)

password = ""
for slot in char_slots:
    if slot == "l":
        password += random.choice(letters)
    elif slot == "s":
        password += random.choice(symbols)
    elif slot == "n":
        password += random.choice(numbers)

if len(password) > 0:
    print(f"Here is your password: {password}")
else:
    print("You need to choose at least 1 character to generate a password.")
