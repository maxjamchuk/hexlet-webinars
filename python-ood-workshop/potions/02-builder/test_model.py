import unittest
from dataclasses import FrozenInstanceError

from model import Potion, PotionBuilder


class PotionBuilderTests(unittest.TestCase):
    def test_build_returns_separate_immutable_product(self):
        builder = (PotionBuilder("Бодрячок").with_effect("скорость")
                   .with_strength(3).with_duration(10).with_color("фиолетовый"))
        potion = builder.build()
        self.assertIsInstance(potion, Potion)
        self.assertNotIsInstance(potion, PotionBuilder)
        self.assertIsNot(potion, builder)
        self.assertEqual(potion.describe(),
                         "Бодрячок: скорость, сила 3, 10 мин, цвет фиолетовый")
        builder.with_color("зелёный")
        self.assertEqual(potion.color, "фиолетовый")
        with self.assertRaises(FrozenInstanceError):
            potion.color = "зелёный"

    def test_defaults_and_missing_or_invalid_fields(self):
        self.assertEqual((PotionBuilder("Бодрячок").with_effect("скорость")
                          .with_strength(1).with_duration(1).build()).color,
                         "прозрачный")
        with self.assertRaises(ValueError):
            PotionBuilder("Бодрячок").with_strength(3).with_duration(10).build()
        for strength in (None, 0, 6, True, 2.5):
            with self.subTest(strength=strength), self.assertRaises(ValueError):
                (PotionBuilder("Бодрячок").with_effect("скорость")
                 .with_strength(strength).with_duration(10).build())
        for duration in (None, 0, -1, True, 2.5):
            with self.subTest(duration=duration), self.assertRaises(ValueError):
                (PotionBuilder("Бодрячок").with_effect("скорость")
                 .with_strength(3).with_duration(duration).build())
        for name, effect, color in (("", "скорость", "синий"),
                                    ("Бодрячок", "", "синий"),
                                    ("Бодрячок", "скорость", "")):
            with self.subTest(name=name, effect=effect, color=color):
                with self.assertRaises(ValueError):
                    (PotionBuilder(name).with_effect(effect).with_strength(3)
                     .with_duration(10).with_color(color).build())
