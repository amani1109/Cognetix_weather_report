The Weather Report Fetcher is a Python console-based application that retrieves real-time weather data using the OpenWeather API.
It allows users to enter a city name and displays essential weather details such as temperature, humidity, and current weather conditions.

## This project demonstrates:

  API integration
  JSON data handling
  Error handling
  Console-based user interaction

## Features
  Fetches real-time weather data

## Displays:
  Temperature (°C)
  Humidity (%)
  Weather condition (e.g., Clear, Clouds, Rain)

## Handles:
  Invalid city names
  Network/API errors gracefully
  Simple command-line interface

## Technologies Used
  Python 3

## requests library
  json module
  OpenWeather API

## API Setup Instructions
  Visit the OpenWeather website:
  https://openweathermap.org/api
  Create a free account and generate an API Key.

## Open the Python script (weather_fetcher.py) and replace with your actual API key.:
  API_KEY = "your_api_key_here"

## Install the required library using:
  pip install requests

## How to Run the Program
  Clone or download the project files.
  Open a terminal in the project directory.

## Run the script:
  python weather_fetcher.py
  Enter the name of a city when prompted.

## Sample Input & Output
## Input:
  Enter city name: London
## Output:
Weather Report for London
-------------------------
Temperature: 18°C
Humidity: 65%
Condition: Clouds
