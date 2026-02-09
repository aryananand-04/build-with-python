import requests

import config
import flight_data as fd

KIWI_API_URL = "http://tequila-api.kiwi.com"
LOCALE = "en-US"
NIGHTS_FROM = 7
NIGHTS_TO = 28
CURRENCY = "GBP"


class FlightSearch:

    def __init__(self):
        self.api_url = KIWI_API_URL
        self.locale = LOCALE
        self.headers = {
            "apikey": config.KIWI_API_KEY
        }

    def find_city_code(self, name):
        query_url = f"{self.api_url}/locations/query"
        params = {
            "term": name,
            "locale": self.locale,
            "location_types": "city",
            "active_only": True
        }
        response = requests.get(url=query_url, params=params, headers=self.headers)
        response.raise_for_status()
        return response.json()["locations"]

    def find_flights(self, origin, destination, date_from, date_to):
        search_url = f"{self.api_url}/v2/search"
        params = {
            "fly_from": origin,
            "fly_to": destination,
            "date_from": date_from,
            "date_to": date_to,
            "nights_in_dst_from": NIGHTS_FROM,
            "nights_in_dst_to": NIGHTS_TO,
            "flight_type": "round",
            "curr": CURRENCY,
            "one_for_city": 1,
            "max_stopovers": 0
        }
        response = requests.get(url=search_url, params=params, headers=self.headers)
        response.raise_for_status()
        try:
            data = response.json()["data"][0]
        except IndexError:
            params["max_stopovers"] = 1
            response = requests.get(url=search_url, params=params, headers=self.headers)
            try:
                data = response.json()["data"][0]
            except IndexError:
                print(f"No flight found even with a stopover.")
                return None
            else:
                flight = fd.FlightData(
                    origin_city=data["route"][0]["cityFrom"],
                    origin_airport=data["route"][0]["flyFrom"],
                    destination_city=data["route"][0]["cityTo"],
                    destination_airport=data["route"][0]["flyTo"],
                    leave_date=data["route"][0]["local_departure"].split("T")[0],
                    return_date=data["route"][1]["local_departure"].split("T")[0],
                    price=data["price"],
                    stopovers=1,
                    via_city=data["route"][0]["cityTo"]
                )
                print(f"Found a flight to {flight.destination_city} for {flight.price} {CURRENCY} with a stopover.")
                return flight
        else:
            flight = fd.FlightData(
                origin_city=data["route"][0]["cityFrom"],
                origin_airport=data["route"][0]["flyFrom"],
                destination_city=data["route"][0]["cityTo"],
                destination_airport=data["route"][0]["flyTo"],
                leave_date=data["route"][0]["local_departure"].split("T")[0],
                return_date=data["route"][1]["local_departure"].split("T")[0],
                price=data["price"]
            )
            print(f"Found a direct flight to {flight.destination_city} for {flight.price} {CURRENCY}.")
            return flight
