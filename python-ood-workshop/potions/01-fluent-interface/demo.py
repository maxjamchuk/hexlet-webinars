from model import Potion


if __name__ == "__main__":
    potion = (Potion("Бодрячок")
              .with_effect("скорость")
              .with_strength(3)
              .with_duration(10)
              .with_color("фиолетовый"))
    print(potion.describe())
