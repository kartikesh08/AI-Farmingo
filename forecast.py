import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")


def get_forecast(city):

    url = (
        f"https://api.openweathermap.org/data/2.5/forecast?"
        f"q={city}&appid={API_KEY}&units=metric"
    )

    response = requests.get(url)

    data = response.json()

    if str(data.get("cod")) != "200":
        print(data)
        return None

    forecast = []

    # First 10 intervals (~30 hours)
    for item in data["list"][:10]:

        forecast.append(
            {
                "datetime": item["dt_txt"],
                "temperature": item["main"]["temp"],
                "humidity": item["main"]["humidity"],
                "condition": item["weather"][0]["description"],
                "wind_speed": item["wind"]["speed"]
            }
        )

    return forecast