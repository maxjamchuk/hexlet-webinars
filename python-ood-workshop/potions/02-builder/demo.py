from model import PotionBuilder


if __name__ == "__main__":
    potion = (PotionBuilder("Бодрячок")
              .with_effect("скорость")
              .with_strength(3)
              .with_duration(10)
              .with_color("фиолетовый")
              .build())
    print(potion.describe())
