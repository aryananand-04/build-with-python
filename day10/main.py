# Calculator

import art


def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    return n1 / n2


def show_operations():
    line = "Available operations: "
    for key in operations:
        line += key + " "
    print(line)


def get_input(is_symbol=False):
    if is_symbol:
        while True:
            sym = input("> ")
            if sym in operations:
                return sym
            else:
                print(f"{sym} is not a valid option.")
                show_operations()
                print("Please select one of the above.")
    while True:
        num_str = input("> ")
        if num_str == "":
            print("Please enter a value.")
        elif is_float(num_str):
            return float(num_str)
        else:
            print("Please enter a number.")


def is_float(string):
    try:
        float(string)
        return True
    except ValueError:
        return False


operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

fresh_calculation = True
result = 0

while True:
    if fresh_calculation:
        print(art.logo)
        print("What's the first number?")
        num1 = get_input()
    else:
        num1 = result

    show_operations()

    print("Pick an operation from the above line:")
    symbol = get_input(is_symbol=True)

    print("What's the next number?")
    while True:
        num2 = get_input()
        if symbol == "/" and num2 == 0:
            print("You have chosen to divide by zero. Please input a non-zero number.")
        else:
            break

    result = operations[symbol](num1, num2)
    print(f"{num1} {symbol} {num2} = {result}")

    print(f"Type \"y\" to continue calculating with {result}, or type \"n\" to start a new calculation. "
          f"Anything else will exit the program.")
    choice = input("> ")
    if choice == "y":
        fresh_calculation = False
    elif choice == "n":
        fresh_calculation = True
    else:
        break

print("Goodbye.")
