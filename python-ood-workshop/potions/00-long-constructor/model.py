class Potion:
    def __init__(self, name, effect, strength, duration, color):
        self.name = name
        self.effect = effect
        self.strength = strength
        self.duration = duration
        self.color = color

    def describe(self):
        return (f"{self.name}: {self.effect}, сила {self.strength}, "
                f"{self.duration} мин, цвет {self.color}")
