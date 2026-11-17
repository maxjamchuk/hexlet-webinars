from model import Character, Position, Stats


if __name__ == "__main__":
    bob = Character(1, "Боб", Position(10, 20), Stats(80, 100))
    old_position = bob.position
    print(f"До перемещения: ({bob.position.x}, {bob.position.y}), "
          f"здоровье: {bob.stats.health}/{bob.stats.max_health}")
    bob.move_to(Position(11, 20))
    print(f"После перемещения: ({bob.position.x}, {bob.position.y}), "
          f"здоровье: {bob.stats.health}/{bob.stats.max_health}")
    print(f"Старая позиция: ({old_position.x}, {old_position.y})")
