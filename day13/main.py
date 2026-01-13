# Debugging


def my_function():
    for i in range(1, 21):
        if i == 20:
            print("You got it")


my_function()

print()

from random import choice

dice_imgs = ["❶", "❷", "❸", "❹", "❺", "❻"]
print(choice(dice_imgs))

print()

year_str = input("What's your year of birth? ")
try:
    year = int(year_str)
    if 1980 < year < 1994:
        print("You are a millennial.")
    elif year >= 1994:
        print("You are a Gen Z.")
except ValueError:
    print("You did not enter a valid value.")

print()

age_str = input("How old are you? ")
try:
    age = int(age_str)
    if age >= 18:
        print(f"You can drive at age {age}.")
except ValueError:
    print("You did not enter a valid value.")

print()

pages = int(input("Number of pages: "))
word_per_page = int(input("Number of words per page: "))
total_words = pages * word_per_page
print(total_words)

print()


def mutate(a_list):
    b_list = []
    for item in a_list:
        new_item = item * 2
        b_list.append(new_item)
    print(b_list)


mutate([1, 2, 3, 5, 8, 13])
