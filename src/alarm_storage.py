from alarms import Alarm
import json
import datetime as dt

def save_alarms(alarms: list[Alarm]) -> None:
    saved_alarms = []
    for alarm in alarms:
        saved_alarm = {}
        saved_alarm["time"] = alarm.time.strftime("%H:%M")
        saved_alarm["next_fire_date"] = alarm.next_fire_date.isoformat()
        saved_alarms.append(saved_alarm)
    with open("alarms.json", "w") as save_file:
        json.dump(saved_alarms, save_file, indent=4)
