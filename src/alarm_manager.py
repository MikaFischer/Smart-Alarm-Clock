from alarms import Alarm
import datetime as dt
import threading
from weather import retrieve_weather_data

class AlarmManager:
    def __init__(self, clock= dt.datetime.now):
        self.alarms: list[Alarm] = []
        self.stop_event = threading.Event()
        self.clock = clock

    def set_alarm(self, alarm_input: str) -> Alarm | None:
        current_datetime = self.clock()
        current_time = current_datetime.time()
        current_date = current_datetime.date()
        if not isinstance(alarm_input, str):
            return None
        try:
            alarm = Alarm(dt.datetime.strptime(alarm_input, '%H:%M').time())
            if alarm.time >= current_time:
                alarm.next_fire_date = current_date
            else:
                alarm.next_fire_date = current_date + dt.timedelta(days=1)
            self.alarms.append(alarm)
            return alarm
        except ValueError:
            return None

    def view_alarms(self) -> None:
        if self.alarms:
            for alarm in self.alarms:
                print(alarm.time)
        else:
            print("There are currently no active alarms set")

    def check_alarms(self) -> list[tuple[Alarm, dt.date]]:
        current_datetime = self.clock()
        current_time = current_datetime.time()
        current_date = current_datetime.date()
        fired_alarms: list[tuple[Alarm, dt.date]] = []
        for alarm in self.alarms:
            if current_time >= alarm.time and current_date == alarm.next_fire_date:
                alarm.next_fire_date = current_date + dt.timedelta(days=1)
                fired_alarms.append((alarm, current_date))
        return fired_alarms

    def alarm_monitor(self) -> None:
        while not self.stop_event.is_set():
            fired_alarms = self.check_alarms()
            for alarm, current_date in fired_alarms:
                print("WAKE UP! YOUR ALARM IS RINGING!")
                weather_data = retrieve_weather_data(alarm, current_date)
                if weather_data is not None:
                    print(f"""Weather forecast:
                    Temperature: {weather_data['temperature']} °C
                    Feels like: {weather_data['apparent_temperature']} °C
                    Precipitation probability: {weather_data['precipitation_probability']}%
                    Precipitation: {weather_data['precipitation']} mm""")
                else:
                    print("Weather forecast unavailable.")
            self.stop_event.wait(1)

    def remove_alarm(self, alarm: Alarm) -> bool:
        if alarm not in self.alarms:
            return False

        self.alarms.remove(alarm)
        return True
