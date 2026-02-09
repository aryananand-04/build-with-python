import datetime as dt

import data_manager as dm
import flight_search as fs
import notification_manager as nm

ORIGIN_CODE = "LON"


def add_new_user():
    print("Welcome to the Flight Club.\nWe find the best flight deals and notify you by email.")
    print("What is your first name?")
    first_name = get_name()
    print("What is your last name?")
    last_name = get_name()
    while True:
        print("What is your email address?")
        email = get_email()
        print("Please enter your email address again.")
        email_check = get_email()
        if email == email_check:
            break
        print("The email addresses do not match.\nPlease try again.")
    users.add_user(first_name=first_name, last_name=last_name, email=email)
    print("You're in!\nYour email has been added. We'll notify you when we find cheap flights.")


def get_name():
    while True:
        name = input("> ")
        if name == "":
            print("Please enter a name.")
        else:
            return name


def get_email():
    while True:
        email = input("> ")
        if email == "":
            print("Please enter an email address.")
        elif email.find("@") == -1 or email.find(".") == -1:
            print("Please enter a valid email address.")
        else:
            return email


prices = dm.DataManager("prices")
users = dm.DataManager("users")
flight_search = fs.FlightSearch()
notification_manager = nm.NotificationManager()

prices_sheet = prices.get_sheet()
users_sheet = users.get_sheet()

print("Enter \"y\" to add a new user.")
choice = input("> ").lower()
if choice == "y":
    add_new_user()

for city in prices_sheet:
    if city["iataCode"] == "":
        query_result = flight_search.find_city_code(city["city"])
        city["iataCode"] = query_result[0]["code"]
        prices.update_code(city)

for city in prices_sheet:
    today = dt.datetime.now()
    tomorrow = today + dt.timedelta(days=1)
    in_six_months = today + dt.timedelta(days=(6 * 30))
    flight = flight_search.find_flights(origin=ORIGIN_CODE, destination=city["iataCode"],
                                        date_from=tomorrow.strftime("%d/%m/%Y"),
                                        date_to=in_six_months.strftime("%d/%m/%Y"))

    if flight is not None and flight.price <= city["lowestPrice"]:
        print("Sending a notification.")
        notification_manager.send_sms(flight)
        print("Sending emails to all members.")
        notification_manager.notify_users(flight, users_sheet)
