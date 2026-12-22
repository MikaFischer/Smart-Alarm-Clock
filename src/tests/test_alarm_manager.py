import unittest
from alarm_manager import AlarmManager
import datetime as dt
from unittest.mock import patch
import io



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
        alarm_1 = self.alarm_manager.set_alarm("7:30")
        with patch("alarm_manager.dt.datetime") as mock_datetime, \
        patch("alarm_manager.dt.date") as mock_date:
            mock_datetime.now.return_value.time.return_value = dt.time(7, 31)
            mock_date.today.return_value = dt.date(2026, 12, 22)
            fired_alarms = self.alarm_manager.check_alarms()

        self.assertIn(alarm_1, fired_alarms)

    def test_check_alarms_multiple_calls(self):
        alarm_1 = self.alarm_manager.set_alarm("7:30")

        with patch("alarm_manager.dt.datetime") as mock_datetime, \
        patch("alarm_manager.dt.date") as mock_date:
            mock_datetime.now.return_value.time.return_value = dt.time(7, 31)
            mock_date.today.return_value = dt.date(2026, 12, 22)

            fired_alarms = self.alarm_manager.check_alarms()
            fired_alarms_again = self.alarm_manager.check_alarms()

        self.assertIn(alarm_1, fired_alarms)
        self.assertNotIn(alarm_1, fired_alarms_again)

    def test_check_alarms_next_day(self):
        alarm_1 = self.alarm_manager.set_alarm("7:30")
        date_1 = dt.date(2026, 12, 22)
        date_2 = dt.date(2026, 12, 23)

        with patch("alarm_manager.dt.datetime") as mock_datetime, \
        patch("alarm_manager.dt.date") as mock_date:
            mock_datetime.now.return_value.time.return_value = dt.time(7, 31)
            mock_date.today.return_value = date_1

            fired_alarms = self.alarm_manager.check_alarms()

            mock_date.today.return_value = date_2

            fired_alarms_next_day = self.alarm_manager.check_alarms()

        self.assertIn(alarm_1, fired_alarms)
        self.assertIn(alarm_1, fired_alarms_next_day)

    def test_check_alarms_exact_time(self):
        alarm_1 = self.alarm_manager.set_alarm("7:30")

        with patch("alarm_manager.dt.datetime") as mock_datetime, \
        patch("alarm_manager.dt.date") as mock_date:
            mock_datetime.now.return_value.time.return_value = dt.time(7, 30)
            mock_date.today.return_value = dt.date(2026, 12, 22)

            fired_alarms = self.alarm_manager.check_alarms()

        self.assertIn(alarm_1, fired_alarms)
