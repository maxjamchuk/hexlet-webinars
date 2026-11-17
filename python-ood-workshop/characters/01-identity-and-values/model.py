from dataclasses import dataclass


@dataclass(frozen=True)
class Position:
    x: int
    y: int


class Character:
    def __init__(self, character_id, name, position):
        self.character_id = character_id
        self.name = name
        self.position = position

    def __eq__(self, other):
        if not isinstance(other, Character):
            return NotImplemented
        return self.character_id == other.character_id
