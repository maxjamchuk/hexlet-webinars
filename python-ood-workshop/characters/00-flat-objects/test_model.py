import unittest

from model import Character


class CharacterTests(unittest.TestCase):
    def test_default_identity_and_coordinate_values(self):
        first = Character(1, "Боб", 10, 20)
        copy = Character(1, "Боб", 10, 20)
        self.assertIsNot(first, copy)
        self.assertNotEqual(first, copy)
        self.assertEqual((first.x, first.y), (copy.x, copy.y))
