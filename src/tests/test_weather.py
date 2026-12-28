import datetime as dt
import unittest
from unittest.mock import patch
from alarms import Alarm
from weather import retrieve_weather_data
import io

class WeatherTestCase(unittest.TestCase):
    @patch("weather.urllib.request.urlopen")
    def test_retrieve_weather_data(self, mock_urlopen):
        mock_urlopen.return_value = io.BytesIO(
            b'''{"hourly": {"time": ["2026-12-29T06:00", "2026-12-29T07:00", "2026-12-29T08:00"],
                "temperature_2m": [10.9, 10.5, 11.2],
                "apparent_temperature": [7.0, 7.1, 6.8],
                "precipitation_probability": [19, 8, 12],
                "precipitation": [0.0, 0.3, 0.1]}}'''
        )
        alarm = Alarm(dt.time(7, 30))
        alarm.next_fire_date = dt.date(2026, 12, 29)
        weather_data = retrieve_weather_data(alarm)
        self.assertIsNotNone(weather_data)
        self.assertEqual(weather_data["temperature"], 10.5)
        self.assertEqual(weather_data["apparent_temperature"], 7.1)
        self.assertEqual(weather_data["precipitation_probability"], 8)
        self.assertEqual(weather_data["precipitation"], 0.3)

    @patch("weather.urllib.request.urlopen")
    def test_retrieve_weather_data_midnight(self, mock_urlopen):
        mock_urlopen.return_value = io.BytesIO(
            b'''{"hourly": {"time": ["2026-12-29T00:00", "2026-12-29T06:00", "2026-12-29T07:00", "2026-12-29T08:00"],
                "temperature_2m": [4.5, 10.9, 10.5, 11.2],
                "apparent_temperature": [3.1, 7.0, 7.1, 6.8],
                "precipitation_probability": [4, 19, 8, 12],
                "precipitation": [0.2, 0.0, 0.3, 0.1]}}'''
        )
        alarm = Alarm(dt.time(0, 0))
        alarm.next_fire_date = dt.date(2026, 12, 29)
        weather_data = retrieve_weather_data(alarm)
        self.assertIsNotNone(weather_data)
        self.assertEqual(weather_data["temperature"], 4.5)
        self.assertEqual(weather_data["apparent_temperature"], 3.1)
        self.assertEqual(weather_data["precipitation_probability"], 4)
        self.assertEqual(weather_data["precipitation"], 0.2)

    @patch("weather.urllib.request.urlopen")
    def test_retrieve_weather_data_no_matching_time(self, mock_urlopen):
        mock_urlopen.return_value = io.BytesIO(
            b'''{"hourly": {"time": ["2026-12-29T06:00", "2026-12-29T07:00", "2026-12-29T08:00"],
                "temperature_2m": [10.9, 10.5, 11.2],
                "apparent_temperature": [7.0, 7.1, 6.8],
                "precipitation_probability": [19, 8, 12],
                "precipitation": [0.0, 0.3, 0.1]}}'''
        )
        alarm = Alarm(dt.time(0, 0))
        alarm.next_fire_date = dt.date(2026, 12, 29)
        weather_data = retrieve_weather_data(alarm)
        self.assertIsNone(weather_data)
