from alarm_storage import load_alarms, save_alarms
from alarms import Alarm
import unittest
import json
import datetime as dt
import tempfile
import os

class AlarmStorageTestCase(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.alarm_file = os.path.join(self.temp_dir.name, "alarms.json")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_alarms(self):
        test_alarms = [
            {
                "time": "07:30",
                "next_fire_date": "2026-12-23"
            },
            {
                "time": "19:50",
                "next_fire_date": "2026-12-24"
            }
        ]
        with open(self.alarm_file, "w") as save_file:
            json.dump(test_alarms, save_file, indent=4)
        loaded_alarms = load_alarms(self.alarm_file)
        self.assertEqual(len(loaded_alarms), 2)
        self.assertEqual(loaded_alarms[0].time, dt.time(7, 30))
        self.assertEqual(loaded_alarms[0].next_fire_date, dt.date(2026, 12, 23))
        self.assertEqual(loaded_alarms[1].time, dt.time(19, 50))
        self.assertEqual(loaded_alarms[1].next_fire_date, dt.date(2026, 12, 24))

    def test_save_alarms(self):
        alarm_1 = Alarm(dt.time(7, 30))
        alarm_1.next_fire_date = dt.date(2026, 12, 23)
        alarm_2 = Alarm(dt.time(9, 15))
        alarm_2.next_fire_date = dt.date(2026, 12, 28)
        alarms = [alarm_1, alarm_2]
        save_alarms(alarms, self.alarm_file)
        with open(self.alarm_file, "r") as save_file:
            saved_alarms = json.load(save_file)
        self.assertEqual(len(saved_alarms), 2)
        self.assertEqual(saved_alarms[0]["time"], "07:30")
        self.assertEqual(saved_alarms[0]["next_fire_date"], "2026-12-23")
        self.assertEqual(saved_alarms[1]["time"], "09:15")
        self.assertEqual(saved_alarms[1]["next_fire_date"], "2026-12-28")

    def test_load_alarms_no_json(self):
        loaded_alarms = load_alarms(self.alarm_file)
        self.assertEqual(loaded_alarms, [])
        self.assertFalse(os.path.exists(self.alarm_file))

    def test_load_alarms_empty_json(self):
        with open(self.alarm_file, "w") as save_file:
            pass
        loaded_alarms = load_alarms(self.alarm_file)
        self.assertEqual(loaded_alarms, [])

    def test_load_alarms_invalid_json(self):
        with open(self.alarm_file, "w") as save_file:
            save_file.write("Invalid JSON!")
        loaded_alarms = load_alarms(self.alarm_file)
        self.assertEqual(loaded_alarms, [])
