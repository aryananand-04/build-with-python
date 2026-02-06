# Habit Tracking

import datetime as dt

import requests

import config

PIXELA_API_URL = "https://pixe.la/v1/users"
new_user = True


def create_user():
    params = {
        "token": config.PIXELA_TOKEN,
        "username": config.PIXELA_USERNAME,
        "agreeTermsOfService": "yes",
        "notMinor": "yes",
        "thanksCode": "ThisIsThanksCode"
    }
    response = requests.post(url=PIXELA_API_URL, json=params)
    print(response.text)


def create_graph():
    graph_url = f"{PIXELA_API_URL}/{config.PIXELA_USERNAME}/graphs"
    params = {
        "token": config.PIXELA_TOKEN,
        "username": config.PIXELA_USERNAME,
        "id": "graph1",
        "name": "Cycling Graph",
        "unit": "Km",
        "type": "float",
        "color": "ajisai"
    }
    headers = {
        "X-USER-TOKEN": config.PIXELA_TOKEN
    }
    response = requests.post(url=graph_url, json=params, headers=headers)
    print(response.text)


def add_value(quantity):
    graph_url = f"{PIXELA_API_URL}/{config.PIXELA_USERNAME}/graphs/graph1"
    params = {
        "date": dt.datetime.today().strftime("%Y%m%d"),
        "quantity": str(quantity)
    }
    headers = {
        "X-USER-TOKEN": config.PIXELA_TOKEN
    }
    response = requests.post(url=graph_url, json=params, headers=headers)
    print(response.text)


def update_value(date, quantity):
    value_url = f"{PIXELA_API_URL}/{config.PIXELA_USERNAME}/graphs/graph1/{date}"
    params = {
        "quantity": str(quantity)
    }
    headers = {
        "X-USER-TOKEN": config.PIXELA_TOKEN
    }
    response = requests.put(url=value_url, json=params, headers=headers)
    print(response.text)


def delete_value(date):
    value_url = f"{PIXELA_API_URL}/{config.PIXELA_USERNAME}/graphs/graph1/{date}"
    headers = {
        "X-USER-TOKEN": config.PIXELA_TOKEN
    }
    response = requests.delete(url=value_url, headers=headers)
    print(response.text)


if new_user:
    create_user()
    create_graph()
else:
    print("How many Kms did you cycle today?")
    while True:
        raw_input = input("> ")
        try:
            float_input = float(raw_input)
        except ValueError:
            print("Please enter a number value.")
        else:
            break

    add_value(float_input)
