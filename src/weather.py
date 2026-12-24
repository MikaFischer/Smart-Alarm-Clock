import urllib.request
import json
from alarms import Alarm
import datetime as dt



alarm_time = "2026-12-25T07:30"
time_index = weather_data["hourly"]["time"].index(alarm_time)




print(weather_data)

def retrieve_weather_data(alarm: Alarm) -> dict[str, float] | None:
    correct_index = None
    url = "https://api.open-meteo.com/v1/forecast?latitude=52.0115&longitude=4.7106&hourly=temperature_2m,apparent_temperature,precipitation_probability,precipitation&models=knmi_seamless&timezone=Europe/Amsterdam&forecast_days=1"
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            weather_data = json.load(response)
            alarm_datetime = dt.datetime.combine(
                alarm.next_fire_date,
                alarm.time
            )
    except urllib.error.URLError:
        print("Couldn't reach the server")
        return None
    except TimeoutError:
        print("Couldn't reach the server in time")
        return None
    except json.JSONDecodeError:
        print("Couldn't retrieve correct data from the server")
        return None
    for index, time_string in enumerate(weather_data["hourly"]["time"]):
        time = dt.datetime.strptime(time_string, "%Y-%m-%dT%H:%M")
        if time <= alarm_datetime:
            correct_index = index
    if correct_index is not None:
        weather_dict = {}
        weather_dict["temperature"] = weather_data["hourly"]["temperature_2m"][correct_index]
        weather_dict["apparent_temperature"] = weather_data["hourly"]["apparent_temperature"][correct_index]
        weather_dict["precipitation_probability"] = weather_data["hourly"]["precipitation_probability"][correct_index]
        weather_dict["precipitation"] = weather_data["hourly"]["precipitation"][correct_index]
        return weather_dict
    return None
