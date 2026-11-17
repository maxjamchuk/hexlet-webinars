from model import Potion


if __name__ == "__main__":
    potion = Potion("Бодрячок", "скорость", 3, 10, "фиолетовый")
    print(potion.describe())
