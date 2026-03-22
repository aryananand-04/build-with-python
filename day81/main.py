MC_CHART = "morse_code_chart.txt"


def load_chart():
    with open(file=MC_CHART, mode="r", encoding="utf-8") as f:
        mc_dict = {line.split(" ")[0]: line.split(" ")[1].strip("\n") for line in f.readlines()}
    return mc_dict


def get_input():
    while True:
        print("Please enter the text to convert:")
        raw_input = input("> ").lower()

        if raw_input == "":
            print("Please enter some text.")
        else:
            return raw_input


def main():
    morse_chart = load_chart()
    print("Welcome to the Morse code converter.\n")

    while True:
        input_text = get_input()
        converted_text = ""

        for char in input_text:
            if char in morse_chart:
                converted_text += morse_chart[char] + " "

        if len(converted_text) > 0:
            print(f"Your input in morse code: {converted_text}")
        else:
            print("The input did not contain any convertible character.")

        print("Do you want to convert something else? (y/n)")
        if input("> ").lower() == "n":
            break

    print("Goodbye.")


if __name__ == "__main__":
    main()
