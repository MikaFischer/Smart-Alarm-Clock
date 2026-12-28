import urllib.request
import json
from alarms import Alarm
import datetime as dt

def retrieve_weather_data(alarm: Alarm) -> dict[str, float] | None:
    required_keys = ["time","temperature_2m", "apparent_temperature", "precipitation_probability", "precipitation"]
    correct_index = None
    alarm_date = alarm.next_fire_date.isoformat()
    url = f"https://api.open-meteo.com/v1/forecast?latitude=52.0115&longitude=4.7106&hourly=temperature_2m,apparent_temperature,precipitation_probability,precipitation&models=knmi_seamless&timezone=Europe/Amsterdam&start_date={alarm_date}&end_date={alarm_date}"
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            weather_data = json.load(response)
            alarm_datetime = dt.datetime.combine(
                alarm.next_fire_date,
                alarm.time
            )
    except urllib.error.HTTPError:
        print("HTTP Error")
        return None
    except urllib.error.URLError:
        print("Couldn't reach the server")
        return None
    except TimeoutError:
        print("Couldn't reach the server in time")
        return None
    except json.JSONDecodeError:
        print("Couldn't retrieve correct data from the server")
        return None

    hourly_data = weather_data.get("hourly")
    if hourly_data is None:
        print("Weather data is missing")
        return None
    if not all(key in hourly_data for key in required_keys):
        print("Not all weather data was retrieved")
        return None

    for index, time_string in enumerate(hourly_data["time"]):
        time = dt.datetime.strptime(time_string, "%Y-%m-%dT%H:%M")
        if time <= alarm_datetime:
            correct_index = index
    if correct_index is not None:
        weather_dict = {}
        weather_dict["temperature"] = hourly_data["temperature_2m"][correct_index]
        weather_dict["apparent_temperature"] = hourly_data["apparent_temperature"][correct_index]
        weather_dict["precipitation_probability"] = hourly_data["precipitation_probability"][correct_index]
        weather_dict["precipitation"] = hourly_data["precipitation"][correct_index]
        return weather_dict
    return None
