import unittest
from alarm_manager import AlarmManager
import datetime as dt



class AlarmManagerTestCase(unittest.TestCase):
    def setUp(self):
        self.alarm_manager = AlarmManager()
    def test_alarm_manager(self):
        expected_time = dt.time(7, 30)
        alarm = self.alarm_manager.set_alarm("07:30")
        self.assertIsNotNone(alarm)
        self.assertEqual(alarm.time, expected_time)
        self.assertEqual(len(self.alarm_manager.alarms), 1)

    def test_alarm_manager_fail(self):
        alarm = self.alarm_manager.set_alarm("25:90")
        self.assertIsNone(alarm)
        self.assertEqual(len(self.alarm_manager.alarms), 0)

    def test_multiple_alarms(self):
        expected_time_1 = dt.time(7, 30)
        expected_time_2 = dt.time(8, 30)
        expected_time_3 = dt.time(9, 15)
        alarm_1 = self.alarm_manager.set_alarm("07:30")
        alarm_2 = self.alarm_manager.set_alarm("08:30")
        alarm_3 = self.alarm_manager.set_alarm("09:15")
        self.assertIsNotNone(alarm_1)
        self.assertIsNotNone(alarm_2)
        self.assertIsNotNone(alarm_3)
        self.assertEqual(alarm_1.time, expected_time_1)
        self.assertEqual(alarm_2.time, expected_time_2)
        self.assertEqual(alarm_3.time, expected_time_3)
        self.assertEqual(len(self.alarm_manager.alarms), 3)
