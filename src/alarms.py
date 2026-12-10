import datetime as dt
from main import  alarms_list

class Alarm:
    def __init__(self, alarm_time):
        self.time = alarm_time
        self.last_fired = None

def view_alarms(alarms_list: list[dict]) -> None:
    if alarms_list:
        for alarm in alarms_list:
            print(alarm)
    else:
        print("There are currently no active alarms set")

def set_alarm(alarm_input: str) -> dict | None:
    try:
        alarm = dt.datetime.strptime(alarm_input, '%H:%M').time()
        alarm_data = {}
        alarm_data["time"] = alarm
        alarm_data["last_fired"] = None
        return alarm_data
    except ValueError:
        return None

def check_alarms(alarms_list: list[dict]) -> list[dict]:
    current_time = dt.datetime.now().time()
    current_date = dt.date.today()
    fired_alarms = []
    for alarm in alarms_list:
        if current_time >= alarm["time"] and current_date != alarm["last_fired"]:
            alarm["last_fired"] = current_date
            fired_alarms.append(alarm)
    return fired_alarms
