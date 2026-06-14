import requests

WRITE_API_KEY = "P8BADFPA5HM7XRQU"

URL = "https://api.thingspeak.com/update"


def send_to_thingspeak(data):

    status_map = {
        "Good": 1,
        "Moderate": 2,
        "Poor": 3,
        "Hazardous": 4
    }

    alert_map = {
        "Safe": 0,
        "Monitor": 1,
        "Warning": 2,
        "Emergency": 3
    }

    payload = {
        "api_key": WRITE_API_KEY,
        "field1": data["aqi"],
        "field2": data["temperature"],
        "field3": data["humidity"],
        "field4": status_map.get(data["status"], 0),
        "field5": alert_map.get(data["alert"], 0)
    }

    try:

        response = requests.get(
            URL,
            params=payload,
            timeout=10
        )

        if response.status_code == 200:
            print("ThingSpeak Updated Successfully")

        else:
            print(
                f"ThingSpeak Error: {response.status_code}"
            )

    except Exception as e:
        print(
            f"ThingSpeak Connection Error: {e}"
        )