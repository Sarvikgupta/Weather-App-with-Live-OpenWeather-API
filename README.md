# Weather App with Live OpenWeather API

## About
A Python-based Weather App that fetches real-time weather information and a five-day forecast for a selected city using the OpenWeather API.

## Features
- Check current weather.
- View five-day weather forecast.
- Display temperature, feels-like temperature, humidity, pressure, weather conditions and wind speed.
- Check current weather and forecast together.
- Handle API errors and invalid city names.

## Technologies Used
- Python
- Requests
- OpenWeather API
- Python-dotenv

## Installation
Install the required packages:

```bash
pip install requests python-dotenv
```

## API Key Setup
1. Create a free account on OpenWeather.
2. Generate an API key.
3. Create a `.env` file in the project folder.
4. Add your key:

```text
OPENWEATHER_KEY=your_api_key_here
```

5. Keep `.env` private. Never upload your API key to GitHub.

## Run the Project

```bash
python weather_app.py
```
