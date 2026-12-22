from alarms import Alarm
import datetime as dt
import threading

class AlarmManager:
    def __init__(self, clock= dt.datetime.now):
        self.alarms: list[Alarm] = []
        self.stop_event = threading.Event()
        self.clock = clock

    def set_alarm(self, alarm_input: str) -> Alarm | None:
        if isinstance(alarm_input, str):
            try:
                alarm = Alarm(dt.datetime.strptime(alarm_input, '%H:%M').time())
                self.alarms.append(alarm)
                return alarm
            except ValueError:
                return None
        return None

    def view_alarms(self) -> None:
        if self.alarms:
            for alarm in self.alarms:
                print(alarm.time)
        else:
            print("There are currently no active alarms set")

    def check_alarms(self) -> list[Alarm]:
        current_datettime = self.clock()
        current_time = current_datettime.time()
        current_date = current_datettime.date()
        fired_alarms: list[Alarm] = []
        for alarm in self.alarms:
            if current_time >= alarm.time and current_date != alarm.last_fired:
                alarm.last_fired = current_date
                fired_alarms.append(alarm)
        return fired_alarms

    def alarm_monitor(self) -> None:
        while not self.stop_event.is_set():
            fired_alarms = self.check_alarms()
            for alarm in fired_alarms:
                print("WAKE UP! YOUR ALARM IS RINGING!")
            self.stop_event.wait(1)

    def remove_alarm(self, alarm:Alarm) -> bool:
        if alarm not in self.alarms:
            return False

        self.alarms.remove(alarm)
        return True
