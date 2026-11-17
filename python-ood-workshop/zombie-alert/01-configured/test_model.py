import unittest

from model import ZombieAlarm


class ZombieAlarmTests(unittest.TestCase):
    def test_boundary_and_independent_settings(self):
        north = ZombieAlarm("Север", 5, 100)
        south = ZombieAlarm("Юг", 10, 300)
        self.assertIn("спокойно", north.check(4))
        self.assertIn("ТРЕВОГА", north.check(5))
        self.assertIn("спокойно", south.check(7))
        self.assertIn("радиус: 300 м", south.check(7))

    def test_invalid_parameters(self):
        for value in (0, -1, True, 2.5, "5"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    ZombieAlarm("Север", value, 100)
                with self.assertRaises(ValueError):
                    ZombieAlarm("Север", 5, value)
        for value in (-1, True, 1.5, "7"):
            with self.subTest(count=value), self.assertRaises(ValueError):
                ZombieAlarm("Север", 5, 100).check(value)
