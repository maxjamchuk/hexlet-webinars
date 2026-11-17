import unittest

from model import Potion


class PotionTests(unittest.TestCase):
    def test_methods_return_same_object(self):
        potion = Potion("Бодрячок")
        self.assertIs(potion.with_effect("скорость"), potion)
        self.assertIs(potion.with_strength(3), potion)
        self.assertIs(potion.with_duration(10), potion)
        self.assertIs(potion.with_color("фиолетовый"), potion)
        self.assertEqual(potion.describe(),
                         "Бодрячок: скорость, сила 3, 10 мин, цвет фиолетовый")
