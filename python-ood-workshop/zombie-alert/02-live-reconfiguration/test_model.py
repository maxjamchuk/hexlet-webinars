import unittest

from model import ZombieAlarm


class ZombieAlarmTests(unittest.TestCase):
    def test_reconfiguration_keeps_identity_and_other_instance(self):
        north = ZombieAlarm("Север", 10, 100)
        south = ZombieAlarm("Юг", 10, 300)
        original = north
        self.assertIn("спокойно", north.check(7))
        north.set_threshold(5)
        self.assertIs(north, original)
        self.assertIn("ТРЕВОГА", north.check(7))
        self.assertIn("спокойно", south.check(7))

    def test_invalid_update_preserves_state(self):
        alarm = ZombieAlarm("Север", 10, 100)
        for value in (0, -1, True, 1.5):
            with self.subTest(value=value), self.assertRaises(ValueError):
                alarm.set_threshold(value)
            self.assertEqual(alarm.threshold, 10)
        with self.assertRaises(ValueError):
            alarm.check(-1)
