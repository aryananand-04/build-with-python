# SMS Rain Alert

import requests
from twilio.rest import Client
from twilio.base.exceptions import TwilioRestException

MY_LAT = 37.7550636464
MY_LONG = 14.995246019
TIME_SPAM = 12
OWM_API_URL = "https://api.openweathermap.org/data/2.5/onecall"

OWM_API_KEY = "myapikey"
TWILIO_SID = "mysid"
TWILIO_TOKEN = "mytoken"
TWILIO_NUMBER = "notmynumber"
TARGET_NUMBER = "mynumber"

params = {
    "lat": MY_LAT,
    "lon": MY_LONG,
    "exclude": "current,minutely,daily",
    "appid": OWM_API_KEY
}
response = requests.get(OWM_API_URL, params=params)
if response.status_code != 200:
    print(response.text)
    print("Make sure the OWM_API_KEY is set properly.")
    response.raise_for_status()
weather_data = response.json()["hourly"]

rainy_forecast = True
for i in range(TIME_SPAM):
    if int(weather_data[i]["weather"][0]["id"]) < 700:
        rainy_forecast = True
        break

if rainy_forecast:
    try:
        client = Client(TWILIO_SID, TWILIO_TOKEN)
        message = client.messages.create(body="It's going to rain today. Remember to bring an umbrella.",
                                         from_=TWILIO_NUMBER, to=TARGET_NUMBER)
    except TwilioRestException as ex:
        print(ex)
        print("Make sure the TWILIO_SID, TWILIO_TOKEN, TWILIO_NUMBER and TARGET_NUMBER are set properly.")
    else:
        print(message.status)
