import requests
import json

API_KEY = "f15ff46319c3920a40e33e2f61423643"  # Replace with your OpenWeather API key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city_name):
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if response.status_code != 200:
            print("\nError:", data.get("message", "Unable to fetch weather data"))
            return

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]

        print("\nWeather Report")
        print("-" * 20)
        print(f"City: {city_name}")
        print(f"Temperature: {temperature}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {condition.capitalize()}")

    except requests.exceptions.RequestException:
        print("\nNetwork error. Please check your internet connection.")
    except KeyError:
        print("\nUnexpected data format received from API.")

def main():
    print("=== Weather Report Fetcher ===")
    city = input("Enter city name: ").strip()

    if not city:
        print("City name cannot be empty.")
        return

    get_weather(city)

if __name__ == "__main__":
    main()
