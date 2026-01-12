# Guess the Number

import random

import art


def play(a, b, diff, cheat_mode):
    secret_num = random.randint(a, b + 1)
    if cheat_mode:
        print(f"*******************\n"
              f"CHEAT MODE ENABLED:\n"
              f"The number is {secret_num}\n"
              f"*******************")
    lives = diff
    is_game_over = False
    won = False
    while not is_game_over:
        if lives == 1:
            print(f"You have {lives} attempt remaining to guess the number.")
        else:
            print(f"You have {lives} attempts remaining to guess the number.")
        guess = get_integer(a, b)
        if guess == secret_num:
            won = True
            is_game_over = True
            print(f"Correct! The number was {secret_num}.")
        elif guess > secret_num:
            lives -= 1
            print("Too high!")
        elif guess < secret_num:
            lives -= 1
            print("Too low!")
        if lives == 0:
            is_game_over = True
            print("No more attempts left.")
    if won:
        print("\nYou win.\n")
    else:
        print("\nYou lose.\n")


def choose_difficulty(att_dict):
    choices_list = []
    for key in att_dict:
        choices_list.append(f"\"{key}\"")
    print(f"Choose a difficulty. Type {' or '.join(choices_list)}:")
    while True:
        diff_choice = input("> ").lower()
        if diff_choice in att_dict:
            break
        print(f"Invalid option. Please choose {' or '.join(choices_list)}.")
    return att_dict[diff_choice]


def get_integer(a, b):
    print("Make a guess:")
    while True:
        guess_str = input("> ")
        try:
            guess_int = int(guess_str)
            if not (a <= guess_int <= b):
                print(f"Please enter an integer between {a} and {b}.")
            else:
                return guess_int
        except ValueError:
            print("Please enter an integer.")


while True:
    num_from = -50
    num_to = 50
    attempts_dict = {
        "easy": 10,
        "hard": 5,
        "extreme": 3,
    }
    testing_mode = False

    print(art.logo)
    print("Welcome to the Number Guessing Game!\n")
    print(f"I'm thinking of a number between {num_from} and {num_to}.")
    attempts = choose_difficulty(attempts_dict)

    play(num_from, num_to, attempts, testing_mode)

    print("Enter \"y\" to play again, or anything else to quit.")
    quit_choice = input("> ")
    if quit_choice != "y":
        break
    print("\n" * 100)

print("Thanks for playing.")
