import smtplib

import requests
from bs4 import BeautifulSoup

import config

PAGE_URL = "https://www.amazon.com/Instant-Pot-Duo-Evo-Plus/dp/B07W55DDFB/"
TARGET_PRICE = 100
CURRENCY = "$"
SMTP_SERVER = "smtp.mailtrap.io"
SMTP_PORT = "2525"
SENDER_NAME = "Amazon Price Tracker"
SENDER_ADDRESS = "pricetracker@mydomain.zyx"
SUBJECT_TEXT = "Amazon Price Tracker Alert"
RECEIVER_NAME = "Alert Recipient"
RECEIVER_ADDRESS = "myemail@mydomain.zyx"


def get_price():
    headers = {
        "Accept-Language": "en-US,en;q=0.9,ja-JP;q=0.8,ja;q=0.7",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/87.0.4280.141 Safari/537.36 "
    }
    response = requests.get(url=PAGE_URL, headers=headers)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    result = soup.select_one("#price_inside_buybox")
    raw_price = result.get_text()
    try:
        price_num = float(raw_price.replace("$", ""))
    except ValueError:
        return None
    else:
        return price_num


def send_email(price):
    sender = f"{SENDER_NAME} <{SENDER_ADDRESS}>"
    receiver = f"{RECEIVER_NAME} <{RECEIVER_ADDRESS}>"
    message = f"Subject: {SUBJECT_TEXT}\nTo: {receiver}\nFrom: {sender}\n\n" \
              f"The following product is now {CURRENCY}{price} (below the defined {CURRENCY}{TARGET_PRICE}).\n\n" \
              f"{PAGE_URL}"
    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(config.SMTP_LOGIN, config.SMTP_PASS)
            server.sendmail(sender, receiver, message)
    except smtplib.SMTPServerDisconnected as ex:
        print(ex)
        print("Make sure the SMTP_LOGIN and SMTP_PASS credentials have been set correctly in config.py.")
    else:
        print(f"A price alert was sent to {RECEIVER_ADDRESS}.")


current_price = get_price()

if current_price is None:
    print("Could not retrieve the current price.")
elif current_price <= float(TARGET_PRICE):
    send_email(current_price)
