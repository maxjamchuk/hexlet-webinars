from dataclasses import dataclass


@dataclass(frozen=True)
class Potion:
    name: str
    effect: str
    strength: int
    duration: int
    color: str

    def describe(self):
        return (f"{self.name}: {self.effect}, сила {self.strength}, "
                f"{self.duration} мин, цвет {self.color}")


class PotionBuilder:
    def __init__(self, name):
        self.name = name
        self.effect = None
        self.strength = None
        self.duration = None
        self.color = "прозрачный"

    def with_effect(self, effect):
        self.effect = effect
        return self

    def with_strength(self, strength):
        self.strength = strength
        return self

    def with_duration(self, duration):
        self.duration = duration
        return self

    def with_color(self, color):
        self.color = color
        return self

    def build(self):
        for name, value in (("name", self.name), ("effect", self.effect),
                            ("color", self.color)):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} должен быть непустой строкой")
        if type(self.strength) is not int or not 1 <= self.strength <= 5:
            raise ValueError("strength должен быть целым числом от 1 до 5")
        if type(self.duration) is not int or self.duration <= 0:
            raise ValueError("duration должен быть положительным целым числом")
        return Potion(self.name, self.effect, self.strength,
                      self.duration, self.color)
