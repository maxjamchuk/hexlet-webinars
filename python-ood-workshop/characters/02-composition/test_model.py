import unittest
from dataclasses import FrozenInstanceError

from model import Character, Position, Stats


class CharacterTests(unittest.TestCase):
    def test_move_replaces_position_and_preserves_stats(self):
        bob = Character(1, "Боб", Position(10, 20), Stats(80, 100))
        old_position = bob.position
        old_stats = bob.stats
        bob.move_to(Position(11, 20))
        self.assertEqual(old_position, Position(10, 20))
        self.assertIsNot(bob.position, old_position)
        self.assertIs(bob.stats, old_stats)
        self.assertEqual(bob, Character(1, "Копия", Position(0, 0), Stats(1, 1)))
        self.assertNotEqual(bob, Character(2, "Боб", bob.position, bob.stats))

    def test_values_are_immutable(self):
        with self.assertRaises(FrozenInstanceError):
            Position(10, 20).x = 11
        with self.assertRaises(FrozenInstanceError):
            Stats(80, 100).health = 0
        with self.assertRaises(ValueError):
            Character(1, "Боб", Position(10, 20), Stats(80, 100)).move_to((11, 20))
