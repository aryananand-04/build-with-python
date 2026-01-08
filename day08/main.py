# Caesar Cipher

import art


def caesar(cipher_text, shift_amount, cipher_direction):
    if shift_amount > len(alphabet):
        shift_amount = shift_amount % len(alphabet)
    if cipher_direction == "decode":
        shift_amount = len(alphabet) - shift_amount
    output_text = ""
    for char in cipher_text:
        if char in alphabet:
            original_index = alphabet.index(char)
            new_index = original_index + shift_amount
            if new_index > len(alphabet) - 1:
                new_index -= len(alphabet)
            output_text += alphabet[new_index]
        else:
            output_text += char
    return output_text


alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
            'v', 'w', 'x', 'y', 'z']

print(art.logo)

while True:
    print("Type \"encode\" to encrypt, type \"decode\" to decrypt:")
    direction = ""
    while True:
        direction = input("> ").lower()
        if direction == "encode" or direction == "decode":
            break
        else:
            print("Invalid choice. Please enter \"encode\" or \"decode\".")
    print("Type your message:")
    text = input("> ").lower()

    print("Type the shift number:")
    shift = 0
    while True:
        shift_str = input("> ")
        if shift_str.isdigit():
            shift = int(shift_str)
            if shift % len(alphabet) == 0:
                print(f"Invalid choice. Shifting by {shift} would result in an identical message.")
            else:
                break
        else:
            print("Invalid choice. Please enter a positive integer.")

    result = caesar(cipher_text=text, shift_amount=shift, cipher_direction=direction)

    print(f"The message \"{text}\" {direction}d using a shift of {shift} is \"{result}\".")

    print("Type \"yes\" if you want to go again. Otherwise type \"no\".")
    choice = input("> ").lower()
    if choice == "no":
        break

print("Goodbye.")
