import unittest

from model import Potion


class PotionTests(unittest.TestCase):
    def test_description(self):
        potion = Potion("Бодрячок", "скорость", 3, 10, "фиолетовый")
        self.assertEqual(potion.describe(),
                         "Бодрячок: скорость, сила 3, 10 мин, цвет фиолетовый")
