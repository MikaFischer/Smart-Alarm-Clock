import unittest
from alarm_manager import AlarmManager
import datetime as dt
import threading

class AlarmMonitorTestCase(unittest.TestCase):
    def setUp(self):
        self.alarm_manager = AlarmManager()
        self.thread = threading.Thread(
            target = self.alarm_manager.alarm_monitor,
            name = "AlarmMonitor"
        )

    def test_thread_behaviour(self):
        self.thread.start()
        self.assertTrue(self.thread.is_alive())
        self.alarm_manager.stop_event.set()
        self.thread.join(timeout=2)
        self.assertFalse(self.thread.is_alive())
