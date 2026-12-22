import datetime as dt

class Alarm:
    def __init__(self, alarm_time: dt.time):
        self.time = alarm_time
        self.next_fire_date: dt.date | None = None
