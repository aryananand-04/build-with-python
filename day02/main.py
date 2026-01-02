# Tip Calculator

print("Welcome to the tip calculator!")

bill_amount = ""
tip_percent = ""
num_people = ""

while True:
    print("What was the total bill amount?")
    bill_amount = input("> $")
    try:
        float(bill_amount)
        if float(bill_amount) < 0:
            print("Bill amount can't be negative. Please enter a valid amount.")
        else:
            break
    except ValueError:
        print("Please enter a valid number.")

valid_tips = ["10", "12", "15"]
while True:
    print("What percentage tip would you like to leave? 10, 12, or 15?")
    tip_percent = input("> ")
    if tip_percent not in valid_tips:
        print("Please enter 10, 12 or 15.")
    else:
        break

while True:
    print("How many people are splitting the bill?")
    num_people = input("> ")
    if not num_people.isdigit() or num_people == "0":
        print("Please enter a valid number of people (1,2,3, etc.)")
    else:
        break

total_bill = float(bill_amount) * (1 + int(tip_percent) / 100)
split_bill = round(total_bill / int(num_people), 2)

print(f"Each person should pay: ${split_bill}")
