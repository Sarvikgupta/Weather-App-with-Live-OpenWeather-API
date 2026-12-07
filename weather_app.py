import requests
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


def get_current_weather(city):
    """Fetch current weather information."""

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.HTTPError:
        if response.status_code == 404:
            print("City not found. Please enter a valid city name.")
        elif response.status_code == 401:
            print("Invalid API key. Please check your API key.")
        else:
            print("Weather service error:", response.status_code)

    except requests.exceptions.RequestException as error:
        print("Network error:", error)

    return None


def get_weather_forecast(city):
    """Fetch five-day weather forecast."""

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            FORECAST_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        print("Unable to fetch forecast:", error)

    return None


def display_current_weather(data):
    """Display current weather details."""

    if not data:
        return

    print("\n========== CURRENT WEATHER ==========")
    print("City:", data["name"])
    print("Country:", data["sys"]["country"])
    print("Temperature:", data["main"]["temp"], "°C")
    print("Feels Like:", data["main"]["feels_like"], "°C")
    print("Humidity:", data["main"]["humidity"], "%")
    print("Pressure:", data["main"]["pressure"], "hPa")
    print("Weather:", data["weather"][0]["description"].title())
    print("Wind Speed:", data["wind"]["speed"], "m/s")
    print("=====================================")


def display_forecast(data):
    """Display five-day weather forecast."""

    if not data:
        return

    print("\n========== FIVE-DAY FORECAST ==========")

    displayed_dates = set()

    for item in data["list"]:

        date = item["dt_txt"].split(" ")[0]

        if date not in displayed_dates:
            displayed_dates.add(date)

            temperature = item["main"]["temp"]
            description = item["weather"][0]["description"].title()

            print("\nDate:", date)
            print("Temperature:", temperature, "°C")
            print("Weather:", description)

    print("\n=======================================")


def main():
    """Main application."""

    print("================================")
    print("       WEATHER APPLICATION")
    print("================================")

    if not API_KEY:
        print("API key not found!")
        print("Please check your .env file.")
        return

    while True:

        print("\n1. Check Current Weather")
        print("2. Check Five-Day Forecast")
        print("3. Check Both")
        print("4. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "4":
            print("Thank you for using Weather App!")
            break

        elif choice in ["1", "2", "3"]:

            city = input("Enter city name: ").strip()

            if not city:
                print("City name cannot be empty!")
                continue

            if choice == "1":
                weather = get_current_weather(city)
                display_current_weather(weather)

            elif choice == "2":
                forecast = get_weather_forecast(city)
                display_forecast(forecast)

            elif choice == "3":
                weather = get_current_weather(city)
                display_current_weather(weather)

                forecast = get_weather_forecast(city)
                display_forecast(forecast)

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()