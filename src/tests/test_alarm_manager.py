import unittest
from alarm_manager import AlarmManager
from alarms import Alarm
import datetime as dt
from unittest.mock import patch

class AlarmManagerTestCase(unittest.TestCase):
    def setUp(self):
        self.current_datetime = dt.datetime(2026, 12, 22, 7, 30)
        self.alarm_manager = AlarmManager(self.fake_clock)

    def fake_clock(self):
        return self.current_datetime

    def test_set_alarm_success(self):
        expected_time = dt.time(7, 30)
        alarm = self.alarm_manager.set_alarm("07:30")
        self.assertIsNotNone(alarm)
        self.assertEqual(alarm.time, expected_time)
        self.assertEqual(len(self.alarm_manager.alarms), 1)

    def test_set_alarm_invalid_time(self):
        alarm = self.alarm_manager.set_alarm("25:90")
        self.assertIsNone(alarm)
        self.assertEqual(len(self.alarm_manager.alarms), 0)

    def test_set_alarm_empty_input(self):
        alarm = self.alarm_manager.set_alarm("")
        self.assertIsNone(alarm)
        self.assertEqual(len(self.alarm_manager.alarms), 0)

    def test_set_alarm_invalid_text(self):
        alarm = self.alarm_manager.set_alarm("abc")
        self.assertIsNone(alarm)
        self.assertEqual(len(self.alarm_manager.alarms), 0)

    def test_set_alarm_invalid_separator(self):
        alarm = self.alarm_manager.set_alarm("7.30")
        self.assertIsNone(alarm)
        self.assertEqual(len(self.alarm_manager.alarms), 0)

    def test_set_alarm_invalid_type(self):
        alarm = self.alarm_manager.set_alarm(None)
        self.assertIsNone(alarm)
        self.assertEqual(len(self.alarm_manager.alarms), 0)

    def test_set_alarm_multiple_alarms(self):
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

    def test_set_alarm_valid_alarm_and_invalid_alarm(self):
        valid_alarm = self.alarm_manager.set_alarm("07:30")
        invalid_alarm = self.alarm_manager.set_alarm("abc")

        self.assertIsNotNone(valid_alarm)
        self.assertIsNone(invalid_alarm)

        self.assertEqual(len(self.alarm_manager.alarms), 1)

    def test_view_alarms_empty(self):
        with patch("builtins.print") as mock_print:
            self.alarm_manager.view_alarms()

        mock_print.assert_called_once_with(
            "There are currently no active alarms set"
        )

    def test_view_alarms(self):
        alarm_1 = self.alarm_manager.set_alarm("7:30")
        alarm_2 = self.alarm_manager.set_alarm("9:00")

        with patch("builtins.print") as mock_print:
            self.alarm_manager.view_alarms()

        self.assertEqual(mock_print.call_count, 2)
        self.assertEqual(mock_print.call_args_list[0].args[0], alarm_1.time)
        self.assertEqual(mock_print.call_args_list[1].args[0], alarm_2.time)

    def test_check_alarms(self):
        self.current_datetime = dt.datetime(2026, 12, 22, 7, 29)
        alarm_1 = self.alarm_manager.set_alarm("7:30")
        fired_alarms = self.alarm_manager.check_alarms()
        self.assertNotIn((alarm_1, self.current_datetime.date()), fired_alarms)

        self.current_datetime = dt.datetime(2026, 12, 22, 7, 31)
        fired_alarms = self.alarm_manager.check_alarms()
        self.assertIn((alarm_1, self.current_datetime.date()), fired_alarms)

    def test_check_alarms_multiple_calls(self):
        alarm_1 = self.alarm_manager.set_alarm("7:30")

        fired_alarms = self.alarm_manager.check_alarms()
        fired_alarms_again = self.alarm_manager.check_alarms()

        self.assertIn((alarm_1, self.current_datetime.date()), fired_alarms)
        self.assertNotIn((alarm_1, self.current_datetime.date()), fired_alarms_again)

    def test_check_alarms_next_day(self):
        alarm_1 = self.alarm_manager.set_alarm("7:30")
        fired_alarms = self.alarm_manager.check_alarms()
        self.assertIn((alarm_1, self.current_datetime.date()), fired_alarms)

        self.current_datetime = dt.datetime(2026, 12, 23, 7, 31)
        fired_alarms = self.alarm_manager.check_alarms()
        self.assertIn((alarm_1, self.current_datetime.date()), fired_alarms)

    def test_check_alarms_exact_time(self):
        self.current_datetime = dt.datetime(2026, 12, 22, 7, 30)
        alarm_1 = self.alarm_manager.set_alarm("7:30")
        fired_alarms = self.alarm_manager.check_alarms()

        self.assertIn((alarm_1, self.current_datetime.date()), fired_alarms)

    def test_remove_alarm_success(self):
        alarm_1 = self.alarm_manager.set_alarm("7:30")
        alarm_2 = self.alarm_manager.set_alarm("9:15")
        alarm_3 = self.alarm_manager.set_alarm("10:00")

        result = self.alarm_manager.remove_alarm(alarm_1)
        self.assertTrue(result)
        self.assertEqual(len(self.alarm_manager.alarms), 2)
        self.assertNotIn(alarm_1, self.alarm_manager.alarms)
        self.assertIn(alarm_2, self.alarm_manager.alarms)
        self.assertIn(alarm_3, self.alarm_manager.alarms)

    def test_remove_alarm_not_found(self):
        alarm_1 = Alarm(dt.time(10, 00))
        alarm_2 = self.alarm_manager.set_alarm("7:30")
        alarm_3 = self.alarm_manager.set_alarm("9:15")

        result = self.alarm_manager.remove_alarm(alarm_1)
        self.assertFalse(result)
        self.assertEqual(len(self.alarm_manager.alarms), 2)
        self.assertNotIn(alarm_1, self.alarm_manager.alarms)
        self.assertIn(alarm_2, self.alarm_manager.alarms)
        self.assertIn(alarm_3, self.alarm_manager.alarms)

    def test_update_missed_alarms_past_date(self):
        alarm = self.alarm_manager.set_alarm("7:30")
        alarm.next_fire_date = dt.date(2026, 12, 21)
        self.alarm_manager.update_missed_alarms()
        self.assertEqual(alarm.next_fire_date, dt.date(2026, 12, 23))

    def test_update_missed_alarms_past_time(self):
        alarm = self.alarm_manager.set_alarm("7:15")
        alarm.next_fire_date = dt.date(2026, 12, 22)
        self.alarm_manager.update_missed_alarms()
        self.assertEqual(alarm.next_fire_date, dt.date(2026, 12, 23))

    def test_update_missed_alarms_future_time(self):
        alarm = self.alarm_manager.set_alarm("8:00")
        alarm.next_fire_date = dt.date(2026, 12, 22)
        self.alarm_manager.update_missed_alarms()
        self.assertEqual(alarm.next_fire_date, dt.date(2026, 12, 22))

    def test_update_missed_alarms_future_date(self):
        alarm = self.alarm_manager.set_alarm("7:30")
        alarm.next_fire_date = dt.date(2026, 12, 23)

        self.alarm_manager.update_missed_alarms()

        self.assertEqual(alarm.next_fire_date, dt.date(2026, 12, 23))
