import unittest
from alarm_manager import AlarmManager
import datetime as dt
import threading
from unittest.mock import patch
from alarms import Alarm
from collections.abc import Callable

class AlarmMonitorTestCase(unittest.TestCase):
    def setUp(self):
        self.alarm_manager = AlarmManager()
        self.thread = threading.Thread(
            target = self.alarm_manager.alarm_monitor,
            name = "AlarmMonitor"
        )
        self.call_count = 0

    def create_check_alarms_side_effect(self, alarms: list[tuple[Alarm, dt.date]]) -> Callable[[], list[tuple[Alarm, dt.date]]]:
        def side_effect():
            self.call_count += 1
            if self.call_count >= 2:
                self.alarm_manager.stop_event.set()
                return []

            return alarms
        return side_effect

    def test_thread_behaviour(self):
        self.thread.start()
        self.assertTrue(self.thread.is_alive())
        self.alarm_manager.stop_event.set()
        self.thread.join(timeout=2)
        self.assertFalse(self.thread.is_alive())



    @patch("alarm_manager.AlarmManager.check_alarms")
    @patch("alarm_manager.retrieve_weather_data")
    def test_alarm_monitor_weather_available(self, retrieve_weather_data_mock, check_alarms_mock):
        alarm = [(self.alarm_manager.set_alarm("7:30"), dt.date(2026, 12, 29))]

        retrieve_weather_data_mock.return_value = {
            "temperature" : 12.3,
            "apparent_temperature" : 13.7,
            "precipitation_probability" : 26,
            "precipitation" : 1
        }
        check_alarms_mock.side_effect = self.create_check_alarms_side_effect(alarm)

        with patch("builtins.print") as mock_print:
            self.alarm_manager.alarm_monitor()

        printed_output = "\n".join(
            str(call.args[0]) for call in mock_print.call_args_list
        )
        retrieve_weather_data_mock.assert_called_once_with(
            alarm[0][0],
            alarm[0][1]
        )
        self.assertIn("WAKE UP! YOUR ALARM IS RINGING!", printed_output)
        self.assertIn("Weather forecast:", printed_output)
        self.assertIn("Temperature: 12.3 °C", printed_output)

    @patch("alarm_manager.AlarmManager.check_alarms")
    @patch("alarm_manager.retrieve_weather_data")
    def test_alarm_monitor_weather_unavailable(self, retrieve_weather_data_mock, check_alarms_mock):
        alarm = [(self.alarm_manager.set_alarm("7:30"), dt.date(2026, 12, 29))]

        retrieve_weather_data_mock.return_value = None
        check_alarms_mock.side_effect = self.create_check_alarms_side_effect(alarm)

        with patch("builtins.print") as mock_print:
            self.alarm_manager.alarm_monitor()

        printed_output = "\n".join(
            str(call.args[0]) for call in mock_print.call_args_list
        )
        retrieve_weather_data_mock.assert_called_once_with(
            alarm[0][0],
            alarm[0][1]
        )
        self.assertIn("WAKE UP! YOUR ALARM IS RINGING!", printed_output)
        self.assertIn("Weather forecast unavailable.", printed_output)
        self.assertNotIn("Weather forecast:", printed_output)

    @patch("alarm_manager.AlarmManager.check_alarms")
    @patch("alarm_manager.retrieve_weather_data")
    def test_alarm_monitor_multiple_alarms(self, retrieve_weather_data_mock, check_alarms_mock):
        alarms = [(self.alarm_manager.set_alarm("7:30"), dt.date(2026, 12, 29)), (self.alarm_manager.set_alarm("9:15"), dt.date(2026, 12, 29))]

        retrieve_weather_data_mock.return_value = {
            "temperature" : 12.3,
            "apparent_temperature" : 13.7,
            "precipitation_probability" : 26,
            "precipitation" : 1
        }
        check_alarms_mock.side_effect = self.create_check_alarms_side_effect(alarms)

        with patch("builtins.print") as mock_print:
            self.alarm_manager.alarm_monitor()

        printed_output = "\n".join(
            str(call.args[0]) for call in mock_print.call_args_list
        )
        self.assertEqual(retrieve_weather_data_mock.call_count, 2)
        self.assertEqual(retrieve_weather_data_mock.call_args_list[0].args,(alarms[0][0], alarms[0][1]))
        self.assertEqual(retrieve_weather_data_mock.call_args_list[1].args,(alarms[1][0], alarms[1][1]))
        self.assertEqual(printed_output.count("WAKE UP! YOUR ALARM IS RINGING!"), 2)
        self.assertEqual(printed_output.count("Weather forecast:"), 2)
