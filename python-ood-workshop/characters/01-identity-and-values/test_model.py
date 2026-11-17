import unittest
from dataclasses import FrozenInstanceError

from model import Character, Position


class CharacterTests(unittest.TestCase):
    def test_value_and_entity_equality(self):
        bob = Character(1, "Боб", Position(10, 20))
        copy = Character(1, "Другой Боб", Position(11, 20))
        other = Character(2, "Боб", Position(10, 20))
        self.assertEqual(bob.position, other.position)
        self.assertEqual(bob, copy)
        self.assertIsNot(bob, copy)
        self.assertNotEqual(bob, other)
        self.assertIs(Character.__eq__(bob, 42), NotImplemented)

    def test_position_is_immutable(self):
        with self.assertRaises(FrozenInstanceError):
            Position(10, 20).x = 11
