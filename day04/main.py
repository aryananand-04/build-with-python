# Rock Paper Scissors

import random


rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

shapes = [rock, paper, scissors]

print("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.")
valid_options = ["0", "1", "2"]
while True:
    player_input = input("> ")
    if player_input not in valid_options:
        print("Invalid choice. Type 0 for Rock, 1 for Paper or 2 for Scissors.")
    else:
        break

player_choice = int(player_input)
print(shapes[player_choice])

computer_choice = random.randint(0, 2)
print("Computer chose:")
print(shapes[computer_choice])

if player_choice == computer_choice:
    print("It's a tie.")
elif (player_choice == 0 and computer_choice == 2) or\
        (player_choice == 1 and computer_choice == 0) or\
        (player_choice == 2 and computer_choice == 1):
    print("You win.")
else:
    print("You lose.")
