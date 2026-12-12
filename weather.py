import requests

def get_weather(city):
    try:
        response = requests.get(
            f"https://wttr.in/{city}",
            params={"format": "j1"},
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        current = data["current_condition"][0]

        return (
            f"Weather in {city.title()}\n"
            f"Temperature: {current['temp_C']}°C\n"
            f"Condition: {current['weatherDesc'][0]['value']}\n"
            f"Humidity: {current['humidity']}%\n"
            f"Wind Speed: {current['windspeedKmph']} km/h"
        )

    except Exception:
        return "Unable to fetch weather information."