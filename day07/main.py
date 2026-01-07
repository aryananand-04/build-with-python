# Hangman

import hangman_art as art
import hangman_words as words
import random


def get_guess():
    while True:
        guess = input("Guess a letter: ").lower()
        if guess in guessed_letters:
            print(f"You have already guessed the letter \"{guess}\".")
        elif guess not in alphabet:
            print("The guess has to be a single letter. Please try again.")
        else:
            return guess


alphabet = list("abcdefghijklmnopqrstuvwxyz")
guessed_letters = []

chosen_word = list(random.choice(words.word_list))
display = []
for i in range(len(chosen_word)):
    display.append("_")

game_over = False
is_winner = False
lives = len(art.stages) - 1

print(art.logo)
print(f"Pssst, the solution is \"{''.join(chosen_word)}\".")

while not game_over:
    guess = get_guess()

    guessed_letters.append(guess)

    correct_guess = False
    for i in range(len(chosen_word)):
        if chosen_word[i] == guess:
            display[i] = guess
            correct_guess = True

    if correct_guess:
        if display.count("_") == 0:
            is_winner = True
            game_over = True
    else:
        print(f"The letter \"{guess}\" is not in the word. You lose a life.")
        lives -= 1
        if lives == 0:
            game_over = True

    print(" ".join(display))
    print(art.stages[lives])

if is_winner:
    print("You win!")
else:
    print("Game over.")
