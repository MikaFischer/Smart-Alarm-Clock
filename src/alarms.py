import datetime as dt

class Alarm:
    def __init__(self, alarm_time):
        self.time = alarm_time
        self.last_fired = None
