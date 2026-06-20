import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("All_WEATHER_DATA")


def get_weather(city, days=3):

    url = (
        f"http://api.weatherapi.com/v1/forecast.json?"
        f"key={API_KEY}&q={city}&days={days}&aqi=yes&alerts=yes"
    )

    response = requests.get(url)

    data = response.json()

    if "error" in data:
        return None

    return {
        "city": data["location"]["name"],
        "country": data["location"]["country"],

        "temperature":
            data["current"]["temp_c"],

        "humidity":
            data["current"]["humidity"],

        "wind_speed":
            data["current"]["wind_kph"],

        "condition":
            data["current"]["condition"]["text"],

        "uv":
            data["current"]["uv"],

        "air_quality":
            data["current"]["air_quality"],

        "forecast":
            data["forecast"]["forecastday"]
    }