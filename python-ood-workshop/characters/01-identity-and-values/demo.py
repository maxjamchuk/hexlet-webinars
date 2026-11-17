from model import Character, Position


if __name__ == "__main__":
    bob = Character(1, "Боб", Position(10, 20))
    other_bob = Character(2, "Боб", Position(10, 20))
    copy = Character(1, "Боб", Position(10, 20))
    print("Координаты равны:", bob.position == other_bob.position)
    print("Разные Бобы равны:", bob == other_bob)
    print("Тот же персонаж равен копии:", bob == copy)
    print("Это один объект в памяти:", bob is copy)
