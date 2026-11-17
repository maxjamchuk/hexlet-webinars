from dataclasses import dataclass


@dataclass(frozen=True)
class Position:
    x: int
    y: int


@dataclass(frozen=True)
class Stats:
    health: int
    max_health: int


class Character:
    def __init__(self, character_id, name, position, stats):
        self.character_id = character_id
        self.name = name
        self.position = position
        self.stats = stats

    def __eq__(self, other):
        if not isinstance(other, Character):
            return NotImplemented
        return self.character_id == other.character_id

    def move_to(self, new_position):
        if not isinstance(new_position, Position):
            raise ValueError("new_position должен быть Position")
        self.position = new_position
