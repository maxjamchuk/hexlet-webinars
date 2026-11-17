import unittest

from model import ZombieAlarm


class ZombieAlarmTests(unittest.TestCase):
    def test_fixed_threshold_boundary(self):
        alarm = ZombieAlarm("Север")
        self.assertIn("спокойно", alarm.check(4))
        self.assertIn("ТРЕВОГА", alarm.check(5))
        self.assertIn("радиус: 100 м", alarm.check(5))

    def test_invalid_count(self):
        for count in (-1, True, 1.5):
            with self.subTest(count=count), self.assertRaises(ValueError):
                ZombieAlarm("Север").check(count)
