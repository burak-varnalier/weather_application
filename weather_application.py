import requests
from datetime import datetime

API_KEY = "API_KEY"

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def convert_time(timestamp):
    return datetime.fromtimestamp(timestamp).strftime("%H:%M")


def get_weather(city):

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "en"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        print("\n" + "=" * 50)
        print(f"City                 : {data['name']}")
        print(f"Country              : {data['sys']['country']}")
        print("=" * 50)

        print(f"Weather              : {data['weather'][0]['description'].title()}")
        print(f"Temperature          : {data['main']['temp']} °C")
        print(f"Feels Like           : {data['main']['feels_like']} °C")
        print(f"Maximum Temperature  : {data['main']['temp_max']} °C")
        print(f"Minimum Temperature  : {data['main']['temp_min']} °C")
        print(f"Humidity             : {data['main']['humidity']}%")
        print(f"Pressure             : {data['main']['pressure']} hPa")
        print(f"Wind Speed           : {data['wind']['speed']} m/s")
        print(f"Sunrise              : {convert_time(data['sys']['sunrise'])}")
        print(f"Sunset               : {convert_time(data['sys']['sunset'])}")

        print("=" * 50)

    except requests.exceptions.HTTPError:

        if response.status_code == 404:
            print("Error: City not found.")

        elif response.status_code == 401:
            print("Error: Invalid API key.")

        else:
            print("Error: Unexpected server response.")

    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect to the Internet.")

    except requests.exceptions.Timeout:
        print("Error: The request timed out.")

    except Exception as error:
        print("An unexpected error occurred:", error)


def main():

    print("=" * 50)
    print("           WEATHER APPLICATION")
    print("=" * 50)

    while True:

        city = input("\nEnter a city (Press q to quit): ").strip()

        if city.lower() == "q":
            print("Program terminated.")
            break

        if not city:
            print("Error: Empty input is not allowed.")
            continue

        get_weather(city)


if __name__ == "__main__":
    main()