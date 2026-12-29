from alarms import Alarm
import json
import datetime as dt

def save_alarms(alarms: list[Alarm], file_path: str = "alarms.json") -> None:
    saved_alarms = []
    for alarm in alarms:
        saved_alarm = {}
        saved_alarm["time"] = alarm.time.strftime("%H:%M")
        saved_alarm["next_fire_date"] = alarm.next_fire_date.isoformat()
        saved_alarms.append(saved_alarm)
    with open(file_path, "w") as save_file:
        json.dump(saved_alarms, save_file, indent=4)

def load_alarms(file_path: str = "alarms.json") -> list[Alarm]:
    alarms = []
    try:
        with open(file_path, "r") as save_file:
            file_content = save_file.read()
            saved_alarms = []
            if file_content.strip():
                saved_alarms = json.loads(file_content)
    except FileNotFoundError:
        return alarms
    except json.JSONDecodeError:
        print("Warning: Alarm file contains invalid JSON.")
        return alarms
    for alarm in saved_alarms:
        alarm_time = dt.datetime.strptime(alarm["time"], "%H:%M").time()
        next_fire_date = dt.date.fromisoformat(alarm["next_fire_date"])
        new_alarm = Alarm(alarm_time)
        new_alarm.next_fire_date = next_fire_date
        alarms.append(new_alarm)
    return alarms
