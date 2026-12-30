from alarms import Alarm
import datetime as dt
import threading
from weather import retrieve_weather_data
from queue import Queue

class AlarmManager:
    def __init__(self, clock= dt.datetime.now):
        self.alarms: list[Alarm] = []
        self.stop_event = threading.Event()
        self.clock = clock
        self.notification_queue = Queue()

    def get_current_date_and_time(self) -> tuple[dt.date, dt.time]:
        current_datetime = self.clock()
        return current_datetime.date(), current_datetime.time()

    def set_alarm(self, alarm_input: str) -> Alarm | None:
        current_date, current_time = self.get_current_date_and_time()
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
        current_date, current_time = self.get_current_date_and_time()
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

                weather_data = retrieve_weather_data(alarm, current_date)
                self.notification_queue.put((alarm, current_date, weather_data))
            self.stop_event.wait(1)

    def remove_alarm(self, alarm: Alarm) -> bool:
        if alarm not in self.alarms:
            return False

        self.alarms.remove(alarm)
        return True

    def update_missed_alarms(self) -> None:
        current_date, current_time = self.get_current_date_and_time()
        for alarm in self.alarms:
            if alarm.next_fire_date < current_date:
                alarm.next_fire_date = current_date + dt.timedelta(days=1)
            if alarm.next_fire_date == current_date and alarm.time < current_time:
                alarm.next_fire_date = current_date + dt.timedelta(days=1)
