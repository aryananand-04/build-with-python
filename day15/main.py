# Coffee Machine

import art


MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

COIN_VALUES = {
    "quarter": 0.25,
    "dime": 0.1,
    "nickel": 0.05,
    "penny": 0.01,
}


def process_transaction():
    print("What would you like? (espresso/latte/cappuccino)")
    bev_choice = get_input(["espresso", "latte", "cappuccino", "off"])
    if bev_choice == "off":
        return False
    elif not enough_resources(bev_choice):
        return True

    print(f"You have selected a {bev_choice}. PLease insert ${MENU[bev_choice]['cost']}.")
    inserted_sum = get_coins()
    if inserted_sum < MENU[bev_choice]['cost']:
        print(f"Sorry, that's not enough money. ${round(inserted_sum, 2)} refunded.")
        return True

    process_money(MENU[bev_choice]['cost'])
    if inserted_sum > MENU[bev_choice]['cost']:
        print(f"Here is ${round(inserted_sum - MENU[bev_choice]['cost'], 2)} change.")
    process_resources(bev_choice)
    print(f"Here is your {bev_choice}. Enjoy!")

    return True


def print_report():
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources['milk']}ml")
    print(f"Coffee: {resources['coffee']}g")
    print(f"Money: ${resources['money']}")


def enough_resources(bev):
    for res in MENU[bev]["ingredients"]:
        if MENU[bev]["ingredients"][res] > resources[res]:
            print(f"Sorry, there is not enough {res}.")
            return False
    return True


def get_coins():
    total_coin_value = 0
    for val in COIN_VALUES:
        print(f"How many {val}s (${COIN_VALUES[val]}) would you like to insert?")
        total_coin_value += COIN_VALUES[val] * get_int()
        print(f"Total inserted: ${total_coin_value}")
    return total_coin_value


def process_resources(bev):
    for res in MENU[bev]["ingredients"]:
        resources[res] -= MENU[bev]["ingredients"][res]


def process_money(val):
    resources["money"] += val


def get_input(choices_list):
    while True:
        user_choice = input("> ").lower()
        if user_choice not in choices_list:
            formatted_choices = ""
            for i in range(len(choices_list)):
                if i == 0:
                    formatted_choices += f'"{choices_list[i]}"'
                elif i < len(choices_list) - 1:
                    formatted_choices += f', "{choices_list[i]}"'
                else:
                    formatted_choices += f' or "{choices_list[i]}"'
            print(f"Invalid choice. Please type {formatted_choices}.")
        else:
            return user_choice


def get_int():
    while True:
        input_string = input("> ")
        if not input_string.isdigit():
            print("Please enter a valid number of coins.")
        else:
            return int(input_string)


resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0,
}

machine_on = True
while machine_on:
    print(art.logo)
    print("Would you like a beverage? Type \"y\" or \"n\":")
    quit_choice = get_input(["y", "n", "report", "off"])
    if quit_choice == "report":
        print_report()
    elif quit_choice == "off":
        machine_on = False
    elif quit_choice == "n":
        break
    else:
        machine_on = process_transaction()

if not machine_on:
    print("The coffee machine is now off.")
else:
    print("Goodbye.")
