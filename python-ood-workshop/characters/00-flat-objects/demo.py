from model import Character


if __name__ == "__main__":
    first = Character(1, "Боб", 10, 20)
    second = Character(1, "Боб", 10, 20)
    print("Тот же id, разные объекты:", first == second)
    print("Координаты совпадают:", (first.x, first.y) == (second.x, second.y))
